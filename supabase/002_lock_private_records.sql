-- Run after the guest projection and the owner's Google login have passed
-- live checks. The mother's account can be tested later; do not postpone
-- blocking anonymous base-table access while waiting for that login.
begin;
drop policy if exists "sangbogi open" on public.sangbogi;
revoke all on public.sangbogi from public, anon, authenticated;
grant select, insert, update on public.sangbogi to authenticated;
commit;
