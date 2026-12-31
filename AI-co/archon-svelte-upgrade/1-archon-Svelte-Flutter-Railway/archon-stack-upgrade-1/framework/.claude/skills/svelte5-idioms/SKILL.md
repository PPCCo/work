---
name: svelte5-idioms
description: How to write, refactor or migrate Svelte components in this project using Svelte 5 runes only. Use when creating or editing .svelte / .svelte.ts files, converting Svelte 3/4 syntax, fixing $effect misuse, building forms with Superforms, or choosing between $state/$derived/$effect/stores.
---

# Svelte 5 idioms

Read `.claude/rules/svelte5.md` (forbidden list + decision table). Then imitate the canonical examples:

- `templates/svelte/DataList.svelte` — props, `$state`, `$derived`, snippets, callback props, keyed each.
- `templates/svelte/OnlineStatus.svelte` — the legitimate `$effect` (external subscription + cleanup).
- `templates/svelte/ProfileForm.svelte` + `profile.page.server.example.ts` — Superforms with the contract schema, message keys.

## Migration recipes (legacy → runes)
```svelte
<!-- BEFORE (never write) -->  export let count = 0;  $: doubled = count * 2;  <button on:click={inc}>
<!-- AFTER -->
let { count = 0 }: { count?: number } = $props();
const doubled = $derived(count * 2);
<button onclick={inc}>
```
- Two-way child→parent: `let { value = $bindable('') } = $props()` and `<Child bind:value />` (sparingly).
- Shared state: `export const cart = new CartState()` in `cart.svelte.ts` where the class has `items = $state<Item[]>([])` and `total = $derived(...)`.
- Reactive collections: `new SvelteMap()`, `new SvelteSet()`.
- Derived from async data: do it in `load`, not in `$effect`.
- "Run when X changes" is usually an event handler or `$derived`; reach for `$effect` last, and return cleanup.

## Self-check loop
1. Write → hooks run fast checks → fix.
2. `node scripts/svelte-legacy-check.mjs <file>`; ESLint; at the end `pnpm check:web`.
3. Unsure about an API? `npx @sveltejs/mcp get-documentation 'svelte/$derived'` (CLI, no MCP server needed). For a second opinion on a component: `npx @sveltejs/mcp svelte-autofixer <file> --svelte-version <x.y.z>` and iterate until it returns no issues/suggestions.
4. For sweeps use the `svelte-auditor` agent / `/audit-svelte`.

## Svelte MCP policy
Optional. The CLI covers docs + autofixer with zero standing token cost. Enable the MCP server (`claude mcp add --scope project svelte -- npx -y @sveltejs/mcp`) only for sessions that need interactive doc exploration; prefer one targeted `get-documentation` call over loading broad sections.
