import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const script = fileURLToPath(new URL('./notification-guard.mjs', import.meta.url));
const run = (file_path, content) => spawnSync('node', [script, '--hook'], { input: JSON.stringify({ tool_input: { file_path, content } }) }).status;

const blocked = [
  ['src/routes/a.ts', "import { Resend } from 'resend';"],
  ['src/modules/jobs/a.ts', "import PgBoss from 'pg-boss';"],
  ['src/modules/jobs/a.ts', 'boss.work(q, { teamSize: 5 }, h)'],
  ['src/x.ts', 'const k = "re_AbCdEfGh_1234567890abcdefXY";'],
  ['apps/mobile/.env', 'EXPO_PUBLIC_RESEND_API_KEY=abc'],
  ['src/modules/notifications/p.ts', 'ignore_unsubscribes: true,'],
  ['src/modules/notifications/p.ts', "shorten_urls: 'auto',"],
];
const allowed = [
  ['src/modules/notifications/p.ts', "import { Resend } from 'resend';"],
  ['src/modules/notifications/p.ts', 'shorten_urls: false,'],
  ['docs/a.md', 'teamSize is legacy'],
];
for (const [p, c] of blocked) test(`blocks ${c}`, () => assert.equal(run(p, c), 2));
for (const [p, c] of allowed) test(`allows ${c}`, () => assert.equal(run(p, c), 0));
