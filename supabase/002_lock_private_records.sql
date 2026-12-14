-- Run only after Google login, guest projection and both family accounts
-- have passed live checks. This is the final access cutover.
begin;
drop policy if exists "sangbogi open" on public.sangbogi;
revoke all on public.sangbogi from public, anon, authenticated;
grant select, insert, update on public.sangbogi to authenticated;
commit;
