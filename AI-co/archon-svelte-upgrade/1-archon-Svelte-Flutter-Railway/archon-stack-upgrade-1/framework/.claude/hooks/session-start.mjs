#!/usr/bin/env node
// SessionStart hook: tiny, once-per-session environment advice injected as context.
import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { homedir } from 'node:os';

const projectDir = process.env.CLAUDE_PROJECT_DIR || process.cwd();
const notes = [];

// 1. Code Mode
if (process.env.CLAUDE_CODE_EXPERIMENTAL_CODE_MODE !== '1') {
  notes.push('Code Mode appears OFF. For bulk audits/edits, ask the user to restart with CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 (see docs/04-CODE-MODE.md); otherwise use scripts or subagents for sweeps.');
}

// 2. Svelte project without Svelte MCP configured → recommend once (CLI fallback always works)
const webPkg = resolve(projectDir, 'apps/web/package.json');
const hasSvelte = existsSync(webPkg) && /"svelte"\s*:/.test(readFileSync(webPkg, 'utf8'));
if (hasSvelte) {
  const read = (p) => (existsSync(p) ? readFileSync(p, 'utf8') : '');
  const configured = /svelte/i.test(read(resolve(projectDir, '.mcp.json')))
    || /@sveltejs\/mcp|mcp\.svelte\.dev/.test(read(resolve(homedir(), '.claude.json')));
  if (!configured) {
    notes.push('Svelte MCP is not configured. Optional: `claude mcp add --scope project svelte -- npx -y @sveltejs/mcp` (or remote https://mcp.svelte.dev/mcp) for interactive docs + svelte-autofixer. To save tokens, prefer the CLI instead: `npx @sveltejs/mcp get-documentation "<section>"` and `npx @sveltejs/mcp svelte-autofixer <file> --svelte-version <x.y.z>`.');
  }
}

// 3. Missing core tooling
for (const [file, hint] of [
  ['scripts/svelte-legacy-check.mjs', 'scripts/svelte-legacy-check.mjs missing — framework upgrade incomplete.'],
]) if (!existsSync(resolve(projectDir, file))) notes.push(hint);

if (notes.length) {
  console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: `Framework notes:\n- ${notes.join('\n- ')}` } }));
}
process.exit(0);
