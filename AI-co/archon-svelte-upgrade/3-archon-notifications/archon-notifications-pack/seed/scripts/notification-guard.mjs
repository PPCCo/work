#!/usr/bin/env node
// One rule engine, two uses:
//   PreToolUse hook:  node notification-guard.mjs --hook      (reads hook JSON on stdin; exit 2 blocks)
//   CI / local scan:  node notification-guard.mjs <dir> ...   (exit 1 on findings)
// A hook is a fast early warning. The CI scan is the enforcement.
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const CODE = /\.(m?[jt]sx?|cjs|cts|svelte|json|ya?ml|toml)$|(^|\/)\.env[^/]*$/;
const SKIP = /(^|\/)(node_modules|dist|build|\.svelte-kit|\.git|\.claude)(\/|$)|pnpm-lock|package-lock|yarn\.lock|notification-guard/;
const SDK_HOME = /(^|\/)(notifications|jobs)\//; // adjust to the project layout

const RULES = [
  ['secret-resend', /\bre_[A-Za-z0-9]{6,}_[A-Za-z0-9]{16,}|\bwhsec_[A-Za-z0-9+/]{24,}/, 'Hard-coded Resend or webhook secret. Use the environment or secret store.'],
  ['secret-twilio', /\b(AC|SK)[0-9a-f]{32}\b/, 'Hard-coded Twilio SID. Use the environment or secret store.'],
  ['public-secret', /\b(PUBLIC_|EXPO_PUBLIC_|VITE_)\w*(RESEND|TWILIO|MOBILE_?MESSAGE|EXPO_ACCESS)\w*/, 'Provider credential exposed to client bundles.'],
  ['pgboss-legacy', /\b(teamSize|teamConcurrency|teamRefill|newJobCheckInterval(Seconds)?|onComplete\s*:\s*true|expireIn(Minutes|Hours))\b|import\s+PgBoss\s+from\s+['"]pg-boss|require\(\s*['"]pg-boss/, 'Removed or legacy pg-boss API. See the pg-boss skill; use `import { PgBoss } from "pg-boss"`.'],
  ['mm-simple-api', /simple\/send-sms\.php/, 'Simple API puts credentials in the URL. Use POST /v1/messages.'],
  ['insecure-url', /http:\/\/(api\.)?(mobilemessage|resend|twilio|exp\.host)/, 'Provider calls must use HTTPS.'],
  ['unsubscribe-bypass', /ignore_unsubscribes['"]?\s*:\s*true/, 'Bypassing unsubscribes is forbidden.'],
  ['link-rewrite', /shorten_?[Uu]rls['"]?\s*:\s*(true|['"]auto['"])/, 'Link rewriting needs a reviewed exception; never on signing or auth links.'],
  ['tls-off', /rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['"]?0/, 'TLS verification must stay on.'],
];
const BOUNDARY = /(from\s+|require\(\s*|import\(\s*)['"](pg-boss|resend|twilio|expo-server-sdk)['"]/;

export function check(path, text) {
  if (!CODE.test(path) || SKIP.test(path)) return [];
  const out = [];
  text.split('\n').forEach((line, i) => {
    if (/notification-guard-allow:\s*\S+/.test(line)) return;
    for (const [id, re, msg] of RULES) if (re.test(line)) out.push(`${path}:${i + 1} [${id}] ${msg}`);
    if (BOUNDARY.test(line) && !SDK_HOME.test(path) && !/\.(test|spec)\./.test(path)) {
      out.push(`${path}:${i + 1} [boundary] Provider and queue SDKs are imported only inside the notifications/jobs modules.`);
    }
  });
  return out;
}

function walk(p, out = []) {
  if (SKIP.test(p)) return out;
  if (statSync(p).isDirectory()) for (const f of readdirSync(p)) walk(join(p, f), out);
  else if (CODE.test(p)) out.push(...check(p, readFileSync(p, 'utf8')));
  return out;
}

const args = process.argv.slice(2);
if (args[0] === '--hook') {
  let input;
  try { input = JSON.parse(readFileSync(0, 'utf8')); }
  catch { process.stderr.write('notification-guard: unreadable hook input; blocked.\n'); process.exit(2); }
  const t = input.tool_input ?? {};
  const text = [t.content, t.new_string, ...(t.edits ?? []).map((e) => e.new_string)].filter(Boolean).join('\n');
  const found = check(String(t.file_path ?? ''), text);
  if (found.length) { process.stderr.write(found.join('\n') + '\n'); process.exit(2); }
} else {
  const found = (args.length ? args : ['.']).flatMap((p) => walk(p));
  if (found.length) { console.error(found.join('\n')); process.exit(1); }
  console.log('notification-guard: clean');
}
