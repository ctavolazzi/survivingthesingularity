-- Since 2026-11-29 these live in the project tcj-tracking (organization StS-book), applied there as one migration,
-- site_tracking. The copies in StS-redux are no longer written to.
-- 021: ceilings for the visit log, so a flood can never fill the free database (which also holds the PDF orders).
-- Applied to StS-redux on 2026-11-29 through the Supabase connector (migration name site_visit_room).
-- True while there is room: under 50,000 rows in the last day and the table under 100 MB in all.
create or replace function public.site_visit_room()
returns boolean language sql security definer set search_path = '' as $$
  select pg_total_relation_size('public.site_visit_events') < 100 * 1024 * 1024
     and (select count(*) from public.site_visit_events where at > now() - interval '1 day') < 50000
$$;
revoke all on function public.site_visit_room() from public, anon, authenticated;
grant execute on function public.site_visit_room() to service_role;

create or replace function public.site_visit_log(v text, s integer, t integer, p text, e text, d text, r text, w boolean, x boolean)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.site_visit_room() then return; end if;
  insert into public.site_visit_events (visit, seq, ms, page, event, detail, ref, wide, test)
  values (v, s, t, coalesce(p, ''), e, coalesce(d, ''), coalesce(r, ''), w, coalesce(x, false))
  on conflict (visit, seq) do nothing;
end $$;

-- Several rows of one visit in one call: rows is [[seq, ms, event, detail], ...].
create or replace function public.site_visit_log_many(v text, p text, r text, w boolean, x boolean, rows jsonb)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.site_visit_room() then return; end if;
  insert into public.site_visit_events (visit, seq, ms, page, event, detail, ref, wide, test)
  select v, (i->>0)::int, (i->>1)::int, coalesce(p, ''), i->>2, coalesce(i->>3, ''),
         case when i->>2 = 'view' then coalesce(r, '') else '' end,
         case when i->>2 = 'view' then w else null end, coalesce(x, false)
  from jsonb_array_elements(rows) as i
  on conflict (visit, seq) do nothing;
end $$;
revoke all on function public.site_visit_log_many(text, text, text, boolean, boolean, jsonb) from public, anon, authenticated;
grant execute on function public.site_visit_log_many(text, text, text, boolean, boolean, jsonb) to service_role;
