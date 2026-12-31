<!--
  CANONICAL EXAMPLE 3 — SvelteKit + Superforms form using the CONTRACT schema (never a local copy).
  Superforms exposes stores ($form, $errors): this is the allowed exception to "no stores".
  Error text comes from message KEYS resolved by the i18n layer, never English literals.
-->
<script lang="ts">
  import { superForm } from 'sveltekit-superforms';
  import type { SuperValidated, Infer } from 'sveltekit-superforms';
  import { zod4Client } from 'sveltekit-superforms/adapters'; // verify adapter name for installed zod/superforms
  import { UpdateProfileSchema } from '@app/contracts';
  import * as m from '$lib/i18n/messages';
  import { errorMessage } from '$lib/i18n/errors';

  interface Props {
    data: SuperValidated<Infer<typeof UpdateProfileSchema>>;
  }

  let { data }: Props = $props();

  const { form, errors, enhance, submitting, message } = superForm(data, {
    validators: zod4Client(UpdateProfileSchema),
    resetForm: false
  });
</script>

<form method="POST" use:enhance novalidate>
  {#if $message}
    <p role="status">{errorMessage($message)}</p>
  {/if}

  <label for="displayName">{m.profile_display_name_label()}</label>
  <input
    id="displayName"
    name="displayName"
    bind:value={$form.displayName}
    aria-invalid={$errors.displayName ? 'true' : undefined}
    aria-describedby={$errors.displayName ? 'displayName-error' : undefined}
  />
  {#if $errors.displayName}
    <p id="displayName-error" class="error">{errorMessage($errors.displayName[0])}</p>
  {/if}

  <button type="submit" disabled={$submitting}>{m.common_save()}</button>
</form>
