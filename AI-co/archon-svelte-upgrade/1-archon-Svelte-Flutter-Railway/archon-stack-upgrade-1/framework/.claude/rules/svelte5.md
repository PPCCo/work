---
paths:
  - "**/*.svelte"
  - "**/*.svelte.ts"
  - "**/*.svelte.js"
---

# Svelte 5 — runes only

This project uses **Svelte 5 runes mode exclusively**. Svelte 3/4 syntax is a defect, not a style choice. Hooks and lint will reject it; do not write it in the first place.

## Forbidden (legacy) → required

| Never write | Write instead |
|---|---|
| `export let foo` | `let { foo } = $props()` (typed with an `interface Props`) |
| `$: x = a + b` | `const x = $derived(a + b)` (`$derived.by(() => …)` for multi-statement) |
| `$: { sideEffect() }` | `$effect(() => { … })` — only for real side effects |
| `on:click={…}`, `on:input` | `onclick={…}`, `oninput={…}` (event attributes) |
| `createEventDispatcher` | callback props: `onsave?: (v: T) => void` |
| `<slot />`, `<slot name>` , `let:` | `{@render children?.()}` and `Snippet` props |
| `$$props`, `$$restProps`, `$$slots` | `let { a, ...rest } = $props()` |
| `import { page } from '$app/stores'` | `import { page } from '$app/state'` |
| `writable()` for component-local or derived data | `$state` / `$derived` |
| `beforeUpdate` / `afterUpdate` | `$effect.pre` / `$effect` (rarely needed) |
| `new Component({ target })` | `mount(Component, { target })` / `hydrate` |
| `<svelte:component this={C}>` | `<C />` (components are dynamic by default) |
| `bind:this` + imperative DOM for things CSS/props can do | Declarative markup |

## Reactivity decision table

1. **Is it computed from other reactive values?** → `$derived`. Never `$effect` + assignment.
2. **Is it input from a parent?** → `$props` (use `$bindable` only for genuine two-way form-like components).
3. **Is it local mutable UI state?** → `$state` (use `$state.raw` for large immutable data you replace wholesale).
4. **Is it shared across components?** → a class or object with `$state` fields in a `*.svelte.ts` module. A `svelte/store` is allowed **only** when a library's API is store-based (e.g. Superforms) — put it behind a small wrapper.
5. **Is it a reaction to something outside Svelte** (DOM API, network, subscription, timer, analytics, third-party widget)? → `$effect`, and **return a cleanup function** for anything you start.
6. **Is it a response to a user action?** → do it in the event handler, not an effect.

`$effect` must never assign `$state` that is derivable from other state. If you are tempted, you want `$derived`. Reactive collections: `SvelteMap`, `SvelteSet`, `SvelteDate` from `svelte/reactivity`.

## Component conventions

- `<script lang="ts">` always. `interface Props` above `$props()`.
- Keyed `{#each items as item (item.id)}` for any list that can reorder or change.
- Use `{#snippet}` / `Snippet` for composition; `children` for default content.
- No user-facing string literals — use message functions from the i18n package.
- Interactive elements are real `<button>`/`<a>`/`<input>`; every input has a `<label>`; no `onclick` on `<div>`.
- Async UI: use `{#await}` or `load` data; handle loading, empty and error states explicitly. `<svelte:boundary>` around risky subtrees.
- Do not use experimental features (`await` expressions in markup, remote functions) unless the project has opted in via ADR.

## Workflow (mandatory)

1. Before writing a non-trivial component, read the canonical examples in `templates/svelte/` and imitate them.
2. If unsure of an API, run `npx @sveltejs/mcp get-documentation '<section>'` (CLI; no MCP server needed) rather than guessing from memory.
3. After editing: the post-edit hook runs fast checks; the Stop gate runs `svelte-check`. Fix every reported issue. Optionally run `npx @sveltejs/mcp svelte-autofixer <file> --svelte-version <x.y.z>` and iterate until no issues/suggestions remain.
4. Never silence a diagnostic with `// @ts-ignore` / `svelte-ignore` without a comment explaining why and a link to an issue.
