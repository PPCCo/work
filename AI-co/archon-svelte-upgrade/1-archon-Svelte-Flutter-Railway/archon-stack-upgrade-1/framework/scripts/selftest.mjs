#!/usr/bin/env node
/**
 * Framework self-test: proves the guardrails CATCH bad input and ACCEPT canonical input.
 * Run from the repo root:  node scripts/selftest.mjs
 * Add a fixture + expectation here whenever a new guardrail is added. Exit 1 if any expectation fails.
 */
import { spawnSync } from 'node:child_process';
import { readdirSync } from 'node:fs';
import { resolve, join } from 'node:path';

const root = process.env.CLAUDE_PROJECT_DIR || process.cwd();
const results = [];
const expect = (name, ok, detail = '') => results.push({ name, ok, detail });

const node = (args, input) =>
  spawnSync('node', args, { cwd: root, encoding: 'utf8', input, env: { ...process.env, CLAUDE_PROJECT_DIR: root } });

// 1) Svelte legacy checker -------------------------------------------------
const legacy = node(['scripts/svelte-legacy-check.mjs', 'selftest-fixtures/bad-legacy.svelte']);
for (const id of ['legacy-export-let', 'legacy-reactive-label', 'legacy-event-dispatcher', 'legacy-app-stores',
  'legacy-dollar-props', 'legacy-on-directive', 'legacy-slot', 'legacy-svelte-component']) {
  expect(`checker flags ${id}`, legacy.stdout.includes(`[${id}]`));
}
expect('checker exits 1 on legacy file', legacy.status === 1);

const sync = node(['scripts/svelte-legacy-check.mjs', 'selftest-fixtures/bad-effect-sync.svelte']);
expect('checker flags $effect state-sync', sync.stdout.includes('[effect-state-sync]'));

const canon = node(['scripts/svelte-legacy-check.mjs', '--strict', 'templates/svelte']);
expect('canonical Svelte examples pass --strict', canon.status === 0, canon.stdout.trim().split('\n').slice(-6).join('\n'));

// 2) PreToolUse guard ---------------------------------------------------------
const guard = (tool_input) => node(['.claude/hooks/pre-edit-guard.mjs'], JSON.stringify({ tool_name: 'Write', tool_input }));
const mustBlock = (name, tool_input) => { const r = guard(tool_input); expect(`guard blocks: ${name}`, r.status === 2, r.stderr.trim()); };
const mustAllow = (name, tool_input) => { const r = guard(tool_input); expect(`guard allows: ${name}`, r.status === 0, r.stderr.trim()); };

mustBlock('edit to generated dir', { file_path: 'packages/contracts/generated/user.ts', content: 'x' });
mustBlock('edit to .env', { file_path: '.env.local', content: 'A=1' });
mustBlock('edit to lockfile', { file_path: 'pnpm-lock.yaml', content: 'x' });
mustBlock('Stripe live key in content', { file_path: 'apps/api/src/billing.ts', content: 'const k = "sk_live_' + 'a'.repeat(24) + '";' });
mustBlock('private key in content', { file_path: 'apps/api/k.ts', content: '-----BEGIN PRIVATE KEY-----' });
mustBlock('prisma-client-js generator', { file_path: 'packages/db/schema.prisma', content: 'generator client {\n  provider = "prisma-client-js"\n}' });
mustBlock('$queryRawUnsafe', { file_path: 'apps/api/src/x.ts', content: 'await prisma.$queryRawUnsafe(sql)' });
mustBlock('secret via PUBLIC_ env', { file_path: 'apps/web/.env.example', content: 'PUBLIC_STRIPE_SECRET_KEY=abc' });
mustBlock('legacy Svelte content', { file_path: 'apps/web/src/lib/A.svelte', content: '<script>export let a = 1;</script>' });
mustBlock('legacy on: directive', { file_path: 'apps/web/src/lib/B.svelte', content: '<button on:click={go}>x</button>' });
mustAllow('clean runes component', { file_path: 'apps/web/src/lib/C.svelte', content: '<script lang="ts">let { a }: { a: number } = $props(); const b = $derived(a * 2);</script>\n<p>{b}</p>' });
mustAllow('.env.example', { file_path: '.env.example', content: 'DATABASE_URL=postgresql://user:pass@localhost:5432/db' });

// 3) Messages checker ---------------------------------------------------------
const msgBad = node(['scripts/check-messages.mjs', 'selftest-fixtures/messages-bad']);
expect('messages: bad catalogue fails', msgBad.status === 1);
for (const frag of ['missing key "b"', 'placeholder mismatch for "a.hello"', 'extra key "c"'])
  expect(`messages reports ${frag}`, msgBad.stderr.includes(frag), msgBad.stderr.trim());
const msgGood = node(['scripts/check-messages.mjs', 'templates/i18n']);
expect('messages: template catalogue passes', msgGood.status === 0, msgGood.stderr.trim());

// Report ------------------------------------------------------------------------
let failed = 0;
for (const r of results) {
  if (!r.ok) failed++;
  console.log(`${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${!r.ok && r.detail ? `\n      ${r.detail.replace(/\n/g, '\n      ')}` : ''}`);
}
console.log(`\nselftest: ${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);
