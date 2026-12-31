<!--
  CANONICAL EXAMPLE 1 — props, $derived, $state, snippets, callback props, keyed each.
  Imitate this for presentational/list components.
  Illustrative: `m` is the generated i18n message accessor; adapt the import to the project's i18n package.
-->
<script lang="ts" generics="T extends { id: string; name: string }">
  import type { Snippet } from 'svelte';
  import * as m from '$lib/i18n/messages';

  interface Props {
    items: T[];
    /** Called when the user picks an item. Callback prop — never createEventDispatcher. */
    onselect: (item: T) => void;
    /** Optional snippet for custom row content; receives the item. */
    row?: Snippet<[T]>;
    /** Optional snippet rendered when there are no matches. */
    empty?: Snippet;
  }

  let { items, onselect, row, empty }: Props = $props();

  let query = $state('');

  // Computed value => $derived (NOT $effect + assignment).
  const normalised = $derived(query.trim().toLowerCase());
  const visible = $derived(
    normalised ? items.filter((item) => item.name.toLowerCase().includes(normalised)) : items
  );
</script>

<div class="data-list">
  <label for="data-list-search">{m.common_search_label()}</label>
  <input id="data-list-search" type="search" bind:value={query} autocomplete="off" />

  <ul aria-live="polite">
    {#each visible as item (item.id)}
      <li>
        <button type="button" onclick={() => onselect(item)}>
          {#if row}
            {@render row(item)}
          {:else}
            {item.name}
          {/if}
        </button>
      </li>
    {:else}
      <li>
        {#if empty}
          {@render empty()}
        {:else}
          {m.common_no_results()}
        {/if}
      </li>
    {/each}
  </ul>
</div>
