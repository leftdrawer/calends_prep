-- Prepare guest-only data and Google roles while the existing client still runs.
-- Do not remove the current anon policy until 002 is ready.
begin;

create table if not exists public.sangbogi_access (
  email text primary key,
  role text not null check (role in ('owner', 'mother')),
  constraint sangbogi_access_lower_email check (email = lower(email))
);
alter table public.sangbogi_access enable row level security;
revoke all on public.sangbogi_access from public, anon, authenticated;

create or replace function public.sangbogi_my_role()
returns text language sql stable security definer set search_path = '' as $$
  select coalesce((
    select a.role from public.sangbogi_access as a
    where a.email = lower(auth.jwt()->>'email')
      and auth.jwt()->'app_metadata'->>'provider' = 'google'
    limit 1
  ), 'guest');
$$;
revoke all on function public.sangbogi_my_role() from public;
grant execute on function public.sangbogi_my_role() to authenticated;

create table if not exists public.sangbogi_guest (
  key text primary key,
  value text not null
);
alter table public.sangbogi_guest enable row level security;
revoke all on public.sangbogi_guest from public, anon, authenticated;
grant select on public.sangbogi_guest to anon, authenticated;
drop policy if exists sangbogi_guest_read on public.sangbogi_guest;
create policy sangbogi_guest_read on public.sangbogi_guest
  for select to anon, authenticated using (true);

-- This snapshot matches the existing guest gift/history screen. It contains
-- no preparation status, purchase source, memo, approval or change history.
create or replace function public.sangbogi_guest_snapshot(source_value text)
returns text language plpgsql stable set search_path = '' as $$
declare
  source jsonb;
  result jsonb := '{"bought":{},"stock":{},"shop":{},"list":{}}'::jsonb;
  item_id text;
  item jsonb;
  shop_item jsonb;
  list_item record;
  gifts jsonb;
begin
  source := source_value::jsonb;
  if pg_catalog.jsonb_typeof(source) <> 'object' then return result::text; end if;
  foreach item_id in array array['g_ssal','dambae','g_sweets','g_sul'] loop
    item := source->'bought'->item_id;
    shop_item := source->'shop'->item_id;
    if item->>'on' = 'true' and shop_item->>'gift' = 'true' then
      result := pg_catalog.jsonb_set(result, array['bought',item_id],
        pg_catalog.jsonb_build_object('on',true));
    end if;
    if shop_item->>'gift' = 'true' and nullif(pg_catalog.btrim(shop_item->>'name'),'') is not null then
      result := pg_catalog.jsonb_set(result, array['shop',item_id],
        pg_catalog.jsonb_build_object('name',shop_item->>'name','gift',true));
    end if;
  end loop;

  for list_item in select key, value from pg_catalog.jsonb_each(
    case when pg_catalog.jsonb_typeof(source->'stock') = 'object' then source->'stock' else '{}'::jsonb end
  ) loop
    if list_item.value->>'state' = 'gift' then
      result := pg_catalog.jsonb_set(result, array['stock',list_item.key], '{"state":"gift"}'::jsonb);
      shop_item := source->'shop'->list_item.key;
      result := pg_catalog.jsonb_set(result, array['shop',list_item.key],
        pg_catalog.jsonb_build_object('name',shop_item->>'name'));
    end if;
  end loop;

  for list_item in select key, value from pg_catalog.jsonb_each(
    case when pg_catalog.jsonb_typeof(source->'list') = 'object' then source->'list' else '{}'::jsonb end
  ) loop
    if list_item.key = 'g_etc' then
      select coalesce(pg_catalog.jsonb_agg(pg_catalog.jsonb_build_object(
        'name', case when pg_catalog.jsonb_typeof(x) = 'string' then x #>> '{}' else x->>'name' end,
        'who', case when pg_catalog.jsonb_typeof(x) = 'object' then x->>'who' else '' end
      )), '[]'::jsonb) into gifts
      from pg_catalog.jsonb_array_elements(
        case when pg_catalog.jsonb_typeof(list_item.value->'items') = 'array' then list_item.value->'items' else '[]'::jsonb end
      ) as entries(x)
      where nullif(pg_catalog.btrim(case when pg_catalog.jsonb_typeof(x) = 'string' then x #>> '{}' else x->>'name' end),'') is not null;
    else
      select coalesce(pg_catalog.jsonb_agg(pg_catalog.jsonb_build_object('name',x->>'name','src',x->>'src')), '[]'::jsonb)
        into gifts
      from pg_catalog.jsonb_array_elements(
        case when pg_catalog.jsonb_typeof(list_item.value->'items') = 'array' then list_item.value->'items' else '[]'::jsonb end
      ) as entries(x)
      where pg_catalog.jsonb_typeof(x) = 'object' and x->>'src' like 'gift:%'
        and nullif(pg_catalog.btrim(x->>'name'),'') is not null;
    end if;
    if pg_catalog.jsonb_array_length(gifts) > 0 then
      result := pg_catalog.jsonb_set(result, array['list',list_item.key],
        pg_catalog.jsonb_build_object('items',gifts));
    end if;
  end loop;
  return result::text;
exception when others then
  return '{"bought":{},"stock":{},"shop":{},"list":{}}';
end;
$$;
revoke all on function public.sangbogi_guest_snapshot(text) from public, anon, authenticated;

create or replace function public.sangbogi_publish_guest()
returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if tg_op = 'DELETE' then
    delete from public.sangbogi_guest where key = old.key;
    return old;
  end if;
  if tg_op = 'UPDATE' and old.key <> new.key then
    delete from public.sangbogi_guest where key = old.key;
  end if;
  if new.key like 'sangbogi:cycle:%' or new.key like 'sangbogi:event:%' then
    insert into public.sangbogi_guest(key,value)
      values (new.key,public.sangbogi_guest_snapshot(new.value))
    on conflict (key) do update set value = excluded.value;
  end if;
  return new;
end;
$$;
revoke all on function public.sangbogi_publish_guest() from public, anon, authenticated;
drop trigger if exists sangbogi_publish_guest on public.sangbogi;
create trigger sangbogi_publish_guest after insert or update or delete on public.sangbogi
  for each row execute function public.sangbogi_publish_guest();

insert into public.sangbogi_guest(key,value)
select key,public.sangbogi_guest_snapshot(value) from public.sangbogi
where key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'
on conflict (key) do update set value = excluded.value;

grant select,insert,update on public.sangbogi to authenticated;
drop policy if exists sangbogi_family_read on public.sangbogi;
create policy sangbogi_family_read on public.sangbogi for select to authenticated
  using (public.sangbogi_my_role() in ('owner','mother'));
drop policy if exists sangbogi_family_insert on public.sangbogi;
create policy sangbogi_family_insert on public.sangbogi for insert to authenticated
  with check (
    (public.sangbogi_my_role() = 'owner' and
      (key = 'sangbogi:picked' or key like 'sangbogi:calendar:%' or key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
    or (public.sangbogi_my_role() = 'mother' and
      (key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
  );
drop policy if exists sangbogi_family_update on public.sangbogi;
create policy sangbogi_family_update on public.sangbogi for update to authenticated
  using (
    (public.sangbogi_my_role() = 'owner' and
      (key = 'sangbogi:picked' or key like 'sangbogi:calendar:%' or key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
    or (public.sangbogi_my_role() = 'mother' and
      (key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
  )
  with check (
    (public.sangbogi_my_role() = 'owner' and
      (key = 'sangbogi:picked' or key like 'sangbogi:calendar:%' or key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
    or (public.sangbogi_my_role() = 'mother' and
      (key like 'sangbogi:cycle:%' or key like 'sangbogi:event:%'))
  );
commit;
