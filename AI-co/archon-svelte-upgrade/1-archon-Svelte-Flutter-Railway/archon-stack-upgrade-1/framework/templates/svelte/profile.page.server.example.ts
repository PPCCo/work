// CANONICAL EXAMPLE — +page.server.ts for the profile form (rename to +page.server.ts in the route).
// Pattern: validate with the contract schema, call the API through the generated server client,
// map API problem+json to form errors by CODE (message key), never leak raw errors.
import { fail, redirect } from '@sveltejs/kit';
import { message, setError, superValidate } from 'sveltekit-superforms';
import { zod4 } from 'sveltekit-superforms/adapters'; // verify adapter name for installed zod/superforms
import { UpdateProfileSchema } from '@app/contracts';
import { apiFor, isProblem } from '$lib/server/api';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals, fetch }) => {
  const { user } = await locals.safeGetSession(); // validated user, not an unverified cookie session
  if (!user) redirect(303, '/login');

  const api = apiFor({ fetch, accessToken: locals.accessToken });
  const profile = await api.profiles.getMe();
  return { form: await superValidate(profile, zod4(UpdateProfileSchema)) };
};

export const actions: Actions = {
  default: async ({ request, locals, fetch }) => {
    const { user } = await locals.safeGetSession();
    if (!user) redirect(303, '/login');

    const form = await superValidate(request, zod4(UpdateProfileSchema));
    if (!form.valid) return fail(400, { form });

    try {
      await apiFor({ fetch, accessToken: locals.accessToken }).profiles.updateMe(form.data);
    } catch (e) {
      if (isProblem(e) && e.code === 'profile.display_name_taken') {
        return setError(form, 'displayName', 'profile.display_name_taken');
      }
      throw e; // unexpected: handled by hooks.server.ts handleError (logged, generic message)
    }
    return message(form, 'profile.saved');
  }
};
