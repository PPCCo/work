<!--
  CANONICAL EXAMPLE 2 — the ONLY legitimate use of $effect: syncing with something outside Svelte
  (browser events), with cleanup. Derived values still use $derived.
-->
<script lang="ts">
  import * as m from '$lib/i18n/messages';

  interface Props {
    /** Notified when connectivity changes. */
    onchange?: (online: boolean) => void;
  }

  let { onchange }: Props = $props();

  // Initial value is read once on the client; SSR assumes online.
  let online = $state(typeof navigator === 'undefined' ? true : navigator.onLine);

  // Derived label: no effect needed.
  const label = $derived(online ? m.status_online() : m.status_offline());

  // Side effect: subscribe to browser events and ALWAYS return a cleanup function.
  $effect(() => {
    const update = () => {
      online = navigator.onLine;
      onchange?.(online);
    };
    window.addEventListener('online', update);
    window.addEventListener('offline', update);
    return () => {
      window.removeEventListener('online', update);
      window.removeEventListener('offline', update);
    };
  });
</script>

<p role="status" data-online={online}>{label}</p>
