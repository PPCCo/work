#!/usr/bin/env node
/**
 * Svelte legacy-syntax and idiom-drift checker (heuristic, fast, zero dependencies).
 *
 * CLI:   node scripts/svelte-legacy-check.mjs [--strict] <file|dir> [...]
 * Module: import { checkSource } from './svelte-legacy-check.mjs'
 *
 * Exit code 1 when any `error` finding exists (or any finding with --strict).
 * This complements ESLint (no-restricted-syntax), svelte-check and the Svelte autofixer;
 * it does not replace them.
 */
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, extname } from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT_RULES = [
  { id: 'legacy-export-let', level: 'error', re: /^\s*export\s+let\s+/m,
    msg: '`export let` is Svelte 3/4. Use `let { prop } = $props()`.' },
  { id: 'legacy-reactive-label', level: 'error', re: /^\s*\$:\s*/m,
    msg: '`$:` is legacy. Use `$derived` for computed values; `$effect` only for side effects.' },
  { id: 'legacy-event-dispatcher', level: 'error', re: /\bcreateEventDispatcher\b/,
    msg: '`createEventDispatcher` is legacy. Use callback props.' },
  { id: 'legacy-lifecycle', level: 'error', re: /\b(beforeUpdate|afterUpdate)\b/,
    msg: '`beforeUpdate`/`afterUpdate` are legacy. Use `$effect.pre` / `$effect` (rarely needed).' },
  { id: 'legacy-dollar-props', level: 'error', re: /\$\$(props|restProps|slots)\b/,
    msg: '`$$props`/`$$restProps`/`$$slots` are legacy. Use `$props()` with rest/destructuring.' },
  { id: 'legacy-app-stores', level: 'error', re: /from\s+['"]\$app\/stores['"]/,
    msg: '`$app/stores` is deprecated. Use `$app/state`.' },
  { id: 'legacy-component-new', level: 'error', re: /\bnew\s+[A-Z]\w*\s*\(\s*\{\s*[^}]*\btarget\b/,
    msg: 'Class-style component instantiation is legacy. Use `mount()`/`hydrate()`.' },
  { id: 'store-usage', level: 'warn', re: /from\s+['"]svelte\/store['"]/,
    msg: 'svelte/store: allowed only for state shared across components or library APIs (e.g. Superforms). Prefer `$state` in a `.svelte.ts` module.' },
];

const TEMPLATE_RULES = [
  { id: 'legacy-on-directive', level: 'error', re: /<[A-Za-z][^<>]*\son:[A-Za-z]+/s,
    msg: '`on:event` directive is legacy. Use event attributes (`onclick={...}`).' },
  { id: 'legacy-slot', level: 'error', re: /<slot[\s>/]/,
    msg: '`<slot>` is legacy. Use snippets and `{@render ...}`.' },
  { id: 'legacy-let-directive', level: 'error', re: /<[A-Za-z][^<>]*\slet:[A-Za-z]+/s,
    msg: '`let:` slot props are legacy. Use snippet parameters.' },
  { id: 'legacy-svelte-component', level: 'error', re: /<svelte:(component|self)\b/,
    msg: '`<svelte:component>`/`<svelte:self>` are legacy in runes mode. Use the component directly / import self.' },
  { id: 'unkeyed-each', level: 'warn', re: /\{#each\s+[^}]*?\sas\s+[^}()]*\}/,
    msg: '`{#each}` without a key. Add `(item.id)` for lists that can change.' },
  { id: 'raw-html', level: 'warn', re: /\{@html\s/,
    msg: '`{@html}` requires server-side sanitised input. Confirm and justify in a comment.' },
  { id: 'click-on-non-interactive', level: 'warn', re: /<(div|span|li|p)\b[^<>]*\sonclick=/s,
    msg: 'Click handler on a non-interactive element. Use <button>/<a> (accessibility).' },
];

function splitSvelte(source) {
  const scripts = [];
  let template = source.replace(/<script\b[^>]*>([\s\S]*?)<\/script>/gi, (m, body, offset) => {
    scripts.push({ body, offset: offset + m.indexOf(body) });
    return ' '.repeat(m.length).replace(/ /g, (c, i) => (m[i] === '\n' ? '\n' : ' '));
  });
  template = template.replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, (m) =>
    m.replace(/[^\n]/g, ' '));
  return { scripts, template };
}

const lineOf = (text, index) => text.slice(0, index).split('\n').length;

function matchBraces(text, openIndex) {
  let depth = 0;
  for (let i = openIndex; i < text.length; i++) {
    const c = text[i];
    if (c === '{') depth++;
    else if (c === '}') { depth--; if (depth === 0) return i; }
  }
  return -1;
}

/** Replace the bodies of nested arrow/function blocks (below the outer braces) with spaces, preserving offsets. */
function blankNestedFunctions(body) {
  const chars = body.split('');
  const re = /(=>\s*\{|function\s*\w*\s*\([^)]*\)\s*\{)/g;
  let m;
  while ((m = re.exec(body)) !== null) {
    const open = m.index + m[0].length - 1;
    const close = matchBraces(body, open);
    if (close === -1) continue;
    for (let i = open + 1; i < close; i++) if (chars[i] !== '\n') chars[i] = ' ';
    re.lastIndex = close;
  }
  return chars.join('');
}

function effectSyncFindings(scriptBody, baseOffset, fullSource) {
  const findings = [];
  const stateNames = [...scriptBody.matchAll(/\blet\s+(\w+)(?:\s*:\s*[^=]+)?\s*=\s*\$state(?:\.raw)?\b/g)].map((m) => m[1]);
  if (!stateNames.length) return findings;
  for (const m of scriptBody.matchAll(/\$effect(?:\.pre)?\s*\(/g)) {
    const open = scriptBody.indexOf('{', m.index);
    if (open === -1) continue;
    const close = matchBraces(scriptBody, open);
    if (close === -1) continue;
    const rawBody = scriptBody.slice(open, close + 1);
    // Ignore assignments inside nested functions (event handlers/callbacks): those are legitimate
    // external-event updates. Only flag assignments made synchronously in the effect body itself.
    const body = blankNestedFunctions(rawBody);
    for (const name of stateNames) {
      const assign = new RegExp(`(^|[^.\\w$])${name}\\s*(?:[-+*/%]|\\*\\*|\\|\\||&&|\\?\\?)?=(?!=)`, 'm');
      const hit = assign.exec(body);
      if (hit) {
        findings.push({
          id: 'effect-state-sync', level: 'warn',
          line: lineOf(fullSource, baseOffset + open + hit.index),
          msg: `\`$effect\` assigns \`${name}\` ($state). If it mirrors other state, use \`$derived\`. Effects are for DOM/network/subscriptions only.`,
        });
      }
    }
  }
  return findings;
}

export function checkSource(source, filename = 'Component.svelte') {
  const findings = [];
  const isSvelteFile = filename.endsWith('.svelte');
  const regions = isSvelteFile
    ? splitSvelte(source).scripts
    : [{ body: source, offset: 0 }];

  for (const { body, offset } of regions) {
    // strip comments so commented-out legacy code does not trigger
    const clean = body.replace(/\/\*[\s\S]*?\*\//g, (m) => m.replace(/[^\n]/g, ' '))
                      .replace(/(^|[^:])\/\/.*$/gm, (m, p) => p + ' '.repeat(m.length - p.length));
    for (const r of SCRIPT_RULES) {
      const re = new RegExp(r.re.source, r.re.flags.includes('g') ? r.re.flags : r.re.flags + 'g');
      for (const m of clean.matchAll(re)) {
        findings.push({ id: r.id, level: r.level, line: lineOf(source, offset + m.index), msg: r.msg });
      }
    }
    findings.push(...effectSyncFindings(clean, offset, source));
  }

  if (isSvelteFile) {
    const { template } = splitSvelte(source);
    const clean = template.replace(/<!--[\s\S]*?-->/g, (m) => m.replace(/[^\n]/g, ' '));
    for (const r of TEMPLATE_RULES) {
      const re = new RegExp(r.re.source, r.re.flags.includes('g') ? r.re.flags : r.re.flags + 'g');
      for (const m of clean.matchAll(re)) {
        findings.push({ id: r.id, level: r.level, line: lineOf(source, m.index), msg: r.msg });
      }
    }
  }
  return findings.sort((a, b) => a.line - b.line);
}

function walk(path, out = []) {
  const st = statSync(path);
  if (st.isDirectory()) {
    for (const name of readdirSync(path)) {
      if (['node_modules', '.svelte-kit', 'dist', 'build', '.git', 'generated', '.vercel'].includes(name)) continue;
      walk(join(path, name), out);
    }
  } else if (/\.svelte$|\.svelte\.(ts|js)$/.test(path)) {
    out.push(path);
  }
  return out;
}

function main() {
  const args = process.argv.slice(2);
  const strict = args.includes('--strict');
  const targets = args.filter((a) => !a.startsWith('--'));
  if (!targets.length) {
    console.error('usage: svelte-legacy-check.mjs [--strict] <file|dir> ...');
    process.exit(2);
  }
  let errors = 0, warns = 0;
  for (const t of targets) {
    for (const file of walk(t)) {
      for (const f of checkSource(readFileSync(file, 'utf8'), file)) {
        f.level === 'error' ? errors++ : warns++;
        console.log(`${file}:${f.line}  ${f.level.toUpperCase()}  [${f.id}] ${f.msg}`);
      }
    }
  }
  console.log(`\nsvelte-legacy-check: ${errors} error(s), ${warns} warning(s)`);
  process.exit(errors > 0 || (strict && warns > 0) ? 1 : 0);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) main();
