<script>
  import { createEventDispatcher } from 'svelte';
  import { page } from '$app/stores';
  export let items = [];
  export let query = '';
  const dispatch = createEventDispatcher();

  $: filtered = items.filter((i) => i.name.includes(query));
  $: console.log(filtered.length, $$props);
</script>

<slot name="header" />
<ul>
  {#each filtered as item}
    <li on:click={() => dispatch('select', item)}>{item.name}</li>
  {/each}
</ul>
<svelte:component this={items[0]?.component} />
