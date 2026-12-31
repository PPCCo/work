#!/usr/bin/env node
// PostToolUse hook for Edit|Write|MultiEdit: fast, per-file checks so Claude self-corrects immediately.
// Heavy whole-project checks (svelte-check, tsc, codegen drift) run in stop-gate.mjs.
// Exit 2 + stderr => Claude sees the failures. Set FRAMEWORK_SVELTE_CHECK_EVERY_EDIT=1 to also run svelte-check here.
import { readFileSync, existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { relative, resolve } from 'node:path';

const input = JSON.parse(readFileSync(0, 'utf8') || '{}');
const file = input.tool_input?.file_path;
const projectDir = process.env.CLAUDE_PROJECT_DIR || process.cwd();
if (!file) process.exit(0);
const abs = resolve(projectDir, file);
if (!existsSync(abs)) process.exit(0);
const rel = relative(projectDir, abs).split('\\').join('/');
if (/(^|\/)(node_modules|generated|\.svelte-kit|dist)\//.test(rel)) process.exit(0);

const run = (cmd, args, timeout = 120_000) =>
  spawnSync(cmd, args, { cwd: projectDir, encoding: 'utf8', timeout, shell: false });

const problems = [];
const notes = [];

const isSvelte = /\.svelte(\.(ts|js))?$/.test(rel);
const isTsLike = /\.(ts|tsx|js|mjs|svelte)$/.test(rel);

if (isSvelte) {
  const checker = resolve(projectDir, 'scripts/svelte-legacy-check.mjs');
  if (existsSync(checker)) {
    const r = run('node', [checker, abs]);
    if (r.status === 1) problems.push(`svelte-legacy-check:\n${r.stdout.trim()}`);
  }
  if (process.env.FRAMEWORK_SVELTE_CHECK_EVERY_EDIT === '1') {
    const r = run('pnpm', ['-s', 'exec', 'svelte-check', '--threshold', 'error', '--output', 'machine'], 300_000);
    if (r.status && r.status !== 0) problems.push(`svelte-check:\n${(r.stdout || r.stderr).trim().slice(0, 3000)}`);
  }
}

if (isTsLike && !/\.d\.ts$/.test(rel)) {
  // ESLint on just this file (fast). Skip quietly if ESLint isn't installed yet.
  const r = run('pnpm', ['-s', 'exec', 'eslint', '--no-warn-ignored', '--max-warnings', '0', abs], 120_000);
  if (r.error?.code !== 'ENOENT' && r.status === 1) problems.push(`eslint:\n${(r.stdout || r.stderr).trim().slice(0, 3000)}`);
}

if (/\.prisma$/.test(rel)) {
  const r = run('pnpm', ['-s', 'exec', 'prisma', 'validate']);
  if (r.status && r.status !== 0) problems.push(`prisma validate:\n${(r.stdout + r.stderr).trim().slice(0, 2000)}`);
  notes.push('Prisma schema changed: run `pnpm codegen`, then `pnpm codegen:check`, DB integration tests and RLS tests.');
}

if (/packages\/i18n\/messages\/messages-.*\.json$/.test(rel)) {
  const r = run('node', [resolve(projectDir, 'scripts/check-messages.mjs'), resolve(projectDir, 'packages/i18n/messages')]);
  if (r.status === 1) problems.push(`check-messages:\n${(r.stderr + r.stdout).trim()}`);
}

if (problems.length) {
  console.error(`Post-edit checks failed for ${rel}. Fix these before continuing:\n\n${problems.join('\n\n')}`);
  process.exit(2);
}
if (notes.length) {
  console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: notes.join(' ') } }));
}
process.exit(0);
