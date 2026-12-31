<script lang="ts">
  let { items }: { items: { id: string; name: string }[] } = $props();
  let query = $state('');
  let filtered = $state<{ id: string; name: string }[]>([]);
  let total = $state(0);

  // WRONG: mirrors other state inside an effect. These must be $derived.
  $effect(() => {
    filtered = items.filter((i) => i.name.includes(query));
    total = filtered.length;
  });
</script>

<input bind:value={query} />
<p>{total}</p>
