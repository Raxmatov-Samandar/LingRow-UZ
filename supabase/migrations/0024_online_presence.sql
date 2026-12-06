-- =============================================================================
-- 0024 — Real-time "online" status for the Dev Panel pilot tab.
--
--   profiles.last_seen_at  — bumped by the app every ~60 s while it is open
--                            (web: visible tab; Flutter: app in foreground).
--   ping_online()          — the heartbeat; touches only the caller's own row.
--   admin_retention_summary — now also returns last_seen_at and online
--                            (seen within the last 2 minutes). Admin-only as before.
-- =============================================================================

alter table profiles add column if not exists last_seen_at timestamptz;

create or replace function ping_online()
returns void
language sql security definer volatile
set search_path = public, extensions as $$
  update profiles set last_seen_at = now() where id = auth.uid();
$$;
revoke all on function ping_online() from public, anon;
grant execute on function ping_online() to authenticated;

-- Return type changes, so the function has to be dropped and recreated.
drop function if exists admin_retention_summary(user_role);

create function admin_retention_summary(p_role user_role default null)
returns table (
  user_id           uuid,
  name              text,
  email             text,
  role              user_role,
  signed_up_at      timestamptz,
  days_since_signup integer,
  last_active_date  date,
  active_today      boolean,
  streak            integer,
  xp                integer,
  last_seen_at      timestamptz,
  online            boolean
)
language sql security definer stable
set search_path = public, extensions as $$
  select
    p.id, p.name, p.email, p.role, p.created_at,
    (current_date - p.created_at::date)::int,
    pr.last_active_date,
    pr.last_active_date = current_date
      or p.last_seen_at::date = current_date,
    coalesce(pr.streak, 0),
    coalesce(pr.xp, 0),
    p.last_seen_at,
    coalesce(p.last_seen_at > now() - interval '2 minutes', false)
  from profiles p
  left join progress pr on pr.user_id = p.id
  where is_dev_admin()
    and (p_role is null or p.role = p_role)
  order by p.last_seen_at desc nulls last, p.created_at desc;
$$;
revoke all on function admin_retention_summary(user_role) from public, anon;
grant execute on function admin_retention_summary(user_role) to authenticated;
