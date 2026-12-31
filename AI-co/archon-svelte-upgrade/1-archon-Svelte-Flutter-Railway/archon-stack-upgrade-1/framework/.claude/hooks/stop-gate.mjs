#!/usr/bin/env node
// Stop hook: before Claude finishes a turn, run whole-project checks for the areas that changed.
// If anything fails, block the stop so Claude fixes it. Loop-safe via stop_hook_active.
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';

const input = JSON.parse(readFileSync(0, 'utf8') || '{}');
if (input.stop_hook_active) process.exit(0);

const cwd = process.env.CLAUDE_PROJECT_DIR || process.cwd();
const sh = (cmd, args, timeout = 280_000) => spawnSync(cmd, args, { cwd, encoding: 'utf8', timeout });

const git = sh('git', ['status', '--porcelain']);
if (git.status !== 0) process.exit(0); // not a git repo: nothing to gate on
const changed = git.stdout.split('\n').map((l) => l.slice(3).trim()).filter(Boolean);
if (!changed.length) process.exit(0);

const touched = (re) => changed.some((f) => re.test(f));
const hasScript = (name) => {
  try { return Boolean(JSON.parse(readFileSync(`${cwd}/package.json`, 'utf8')).scripts?.[name]); } catch { return false; }
};

const checks = [];
if (touched(/^apps\/web\/|^packages\/(contracts|i18n)\//) && hasScript('check:web')) checks.push(['check:web']);
if (touched(/^apps\/api\/|^packages\/(contracts|db)\//) && hasScript('check:api')) checks.push(['check:api']);
if (touched(/schema\.prisma$|^packages\/contracts\/|^packages\/i18n\//) && hasScript('codegen:check')) checks.push(['codegen:check']);
if (touched(/^apps\/mobile\//) && hasScript('check:mobile')) checks.push(['check:mobile']);

const failures = [];
for (const [script] of checks) {
  const r = sh('pnpm', ['-s', script]);
  if (r.status !== 0) failures.push(`pnpm ${script} failed:\n${(r.stdout + r.stderr).trim().slice(-2500)}`);
}

if (failures.length) {
  console.log(JSON.stringify({
    decision: 'block',
    reason: `Quality gate failed. Fix before finishing:\n\n${failures.join('\n\n')}`,
  }));
}
process.exit(0);
