-- ILLUSTRATIVE migration SQL (goes inside a Prisma migration created with --create-only).
-- Pattern: enable RLS in the SAME migration that creates the table; default deny; explicit roles;
-- wrap auth.uid() in (select ...) for per-statement evaluation.

alter table public.documents enable row level security;
alter table public.documents force row level security;

create policy "documents_select_member"
  on public.documents for select
  to authenticated
  using (
    exists (
      select 1 from public.memberships m
      where m.organization_id = documents.organization_id
        and m.profile_id = (select auth.uid())
    )
  );

create policy "documents_insert_admin"
  on public.documents for insert
  to authenticated
  with check (
    exists (
      select 1 from public.memberships m
      where m.organization_id = documents.organization_id
        and m.profile_id = (select auth.uid())
        and m.role in ('OWNER', 'ADMIN')
    )
  );

-- No policy for anon => anon is denied. No update/delete policy => denied until deliberately added.

-- Companion pgTAP test lives in supabase/tests/documents_rls.test.sql and must cover:
-- member allowed, non-member denied, anon denied, cross-tenant denied, non-admin insert denied.
