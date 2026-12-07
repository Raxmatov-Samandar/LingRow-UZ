-- =============================================================================
-- 0026 — Daily activity history for the Dev Panel pilot tab.
--
-- 0024 only kept profiles.last_seen_at (the latest heartbeat), so someone who
-- opened the app in the morning vanished from "online" and left no trace.
--
--   presence_days            — one row per user per day (Asia/Tashkent):
--                              first/last seen, heartbeat count (~minutes in
--                              the app), platforms ('web' / 'app').
--   ping_online()            — unchanged signature (old clients), now also
--                              writes the day row.
--   ping_online(p_platform)  — same, with the platform label.
--   auth.refresh_tokens trigger — the Play build 8 app has no heartbeat, but
--                              every app open / hourly token refresh inserts a
--                              refresh token, so that counts as "seen" too.
--                              Fully exception-safe: it can never break sign-in.
--   admin_presence_history(p_days) — users per day (chart / day chips).
--   admin_presence_day(p_day)      — who was active on that day.
-- Both admin functions are gated by is_dev_admin(), like 0024.
-- =============================================================================

create table if not exists presence_days (
  user_id    uuid        not null references auth.users (id) on delete cascade,
  day        date        not null,
  first_seen timestamptz not null,
  last_seen  timestamptz not null,
  pings      integer     not null default 0,
  platforms  text[]      not null default '{}',
  primary key (user_id, day)
);
create index if not exists presence_days_day_idx on presence_days (day);
alter table presence_days enable row level security;   -- no policies: only via the functions below

create or replace function record_presence(p_user uuid, p_at timestamptz, p_platform text, p_ping boolean)
returns void
language plpgsql security definer volatile
set search_path = public, extensions as $$
begin
  if p_user is null then return; end if;
  insert into presence_days (user_id, day, first_seen, last_seen, pings, platforms)
  values (p_user, (p_at at time zone 'Asia/Tashkent')::date, p_at, p_at,
          case when p_ping then 1 else 0 end,
          case when p_platform is null then '{}'::text[] else array[p_platform] end)
  on conflict (user_id, day) do update set
    first_seen = least(presence_days.first_seen, excluded.first_seen),
    last_seen  = greatest(presence_days.last_seen, excluded.last_seen),
    pings      = presence_days.pings + excluded.pings,
    platforms  = case when p_platform is null or p_platform = any (presence_days.platforms)
                      then presence_days.platforms
                      else presence_days.platforms || p_platform end;
end;
$$;
revoke all on function record_presence(uuid, timestamptz, text, boolean) from public, anon, authenticated;

-- Heartbeat: old signature (Flutter build with 0024 heartbeat, web before this deploy).
create or replace function ping_online()
returns void
language plpgsql security definer volatile
set search_path = public, extensions as $$
begin
  update profiles set last_seen_at = now() where id = auth.uid();
  perform record_presence(auth.uid(), now(), null, true);
end;
$$;
revoke all on function ping_online() from public, anon;
grant execute on function ping_online() to authenticated;

create or replace function ping_online(p_platform text)
returns void
language plpgsql security definer volatile
set search_path = public, extensions as $$
begin
  update profiles set last_seen_at = now() where id = auth.uid();
  perform record_presence(auth.uid(), now(),
    case when p_platform in ('web', 'app') then p_platform end, true);
end;
$$;
revoke all on function ping_online(text) from public, anon;
grant execute on function ping_online(text) to authenticated;

-- Token refresh = the app (or site) was opened. Platform from the session's user agent.
create or replace function presence_from_refresh_token()
returns trigger
language plpgsql security definer volatile
set search_path = public, extensions as $$
declare
  v_user uuid;
  v_ua   text;
begin
  begin
    v_user := nullif(new.user_id, '')::uuid;
    begin
      select to_jsonb(s) ->> 'user_agent' into v_ua from auth.sessions s where s.id = new.session_id;
    exception when others then v_ua := null;
    end;
    perform record_presence(v_user, now(),
      case when v_ua ilike '%dart%' or v_ua ilike '%okhttp%' then 'app'
           when v_ua ilike '%mozilla%' then 'web' end,
      false);
    update profiles set last_seen_at = greatest(coalesce(last_seen_at, now()), now()) where id = v_user;
  exception when others then
    null;   -- never block authentication
  end;
  return null;
end;
$$;

do $$
begin
  drop trigger if exists lingrow_presence_on_refresh on auth.refresh_tokens;
  create trigger lingrow_presence_on_refresh
    after insert on auth.refresh_tokens
    for each row execute function presence_from_refresh_token();
exception when others then
  raise notice 'refresh-token trigger not created (%): app opens of builds without heartbeat will not be recorded', sqlerrm;
end $$;

-- Backfill what we already know (best effort).
-- Aggregated per user/day first: one INSERT may not update the same row twice.
do $$
begin
  insert into presence_days (user_id, day, first_seen, last_seen, pings, platforms)
  select user_id, day, min(t), max(t), 0,
         coalesce(array_agg(distinct pl) filter (where pl is not null), '{}')
  from (
    select s.user_id, x.t, (x.t at time zone 'Asia/Tashkent')::date as day,
           case when to_jsonb(s) ->> 'user_agent' ilike '%dart%' then 'app'
                when to_jsonb(s) ->> 'user_agent' ilike '%mozilla%' then 'web' end as pl
    from auth.sessions s
    cross join lateral (select coalesce((to_jsonb(s) ->> 'refreshed_at')::timestamptz, s.updated_at, s.created_at) as t) x
    where x.t is not null
  ) q
  group by user_id, day
  on conflict (user_id, day) do update set
    first_seen = least(presence_days.first_seen, excluded.first_seen),
    last_seen  = greatest(presence_days.last_seen, excluded.last_seen),
    platforms  = (select coalesce(array_agg(distinct e), '{}') from unnest(presence_days.platforms || excluded.platforms) e);
exception when others then
  raise notice 'sessions backfill skipped (%)', sqlerrm;
end $$;

insert into presence_days (user_id, day, first_seen, last_seen)
select p.id, (p.last_seen_at at time zone 'Asia/Tashkent')::date, p.last_seen_at, p.last_seen_at
from profiles p
where p.last_seen_at is not null and exists (select 1 from auth.users u where u.id = p.id)
on conflict (user_id, day) do update set
  first_seen = least(presence_days.first_seen, excluded.first_seen),
  last_seen  = greatest(presence_days.last_seen, excluded.last_seen);

-- ── Admin read functions ─────────────────────────────────────────────────────

create or replace function admin_presence_history(p_days integer default 14)
returns table (day date, users integer, app_users integer, web_users integer)
language sql security definer stable
set search_path = public, extensions as $$
  select d::date,
         count(pd.user_id)::int,
         count(pd.user_id) filter (where 'app' = any (pd.platforms))::int,
         count(pd.user_id) filter (where 'web' = any (pd.platforms))::int
  from generate_series((now() at time zone 'Asia/Tashkent')::date - (least(greatest(p_days, 1), 90) - 1),
                       (now() at time zone 'Asia/Tashkent')::date, interval '1 day') d
  left join presence_days pd on pd.day = d::date
  where is_dev_admin()
  group by d
  order by d desc;
$$;
revoke all on function admin_presence_history(integer) from public, anon;
grant execute on function admin_presence_history(integer) to authenticated;

create or replace function admin_presence_day(p_day date default null)
returns table (
  user_id    uuid,
  name       text,
  email      text,
  role       user_role,
  first_seen timestamptz,
  last_seen  timestamptz,
  pings      integer,
  platforms  text[],
  online     boolean
)
language sql security definer stable
set search_path = public, extensions as $$
  select pd.user_id, coalesce(p.name, u.email, '—'), coalesce(p.email, u.email), p.role,
         pd.first_seen, pd.last_seen, pd.pings, pd.platforms,
         coalesce(p.last_seen_at > now() - interval '2 minutes', false)
  from presence_days pd
  join auth.users u on u.id = pd.user_id
  left join profiles p on p.id = pd.user_id
  where is_dev_admin()
    and pd.day = coalesce(p_day, (now() at time zone 'Asia/Tashkent')::date)
  order by pd.last_seen desc;
$$;
revoke all on function admin_presence_day(date) from public, anon;
grant execute on function admin_presence_day(date) to authenticated;
