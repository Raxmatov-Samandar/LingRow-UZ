-- =============================================================================
-- 0047 — One-time tariff codes and the daily AI allowance.
--
--   ai_limits(plan state)     — how many AI checks (Writing / Speaking) and AI Tutor
--                               questions a person has per day (Asia/Tashkent).
--   ai_usage                  — what was used today. Written only by the server: the old
--                               counter was ai_feedback, whose rows a learner can delete.
--   take_ai_use / return_ai_use — called by the edge functions before / after a failed call.
--   my_plan()                 — the caller's tariff, its last day and today's usage.
--   access_codes              — one code opens one tariff for one account, once.
--   redeem_access_code(code)  — called on the website; wrong attempts are limited.
--   admin_create_codes, admin_list_codes, admin_block_code — Dev Panel → Codes.
--
-- A tariff is a row in subscriptions whose period includes today. A second code or
-- payment starts when the current period ends, so nobody loses paid days.
-- =============================================================================

-- ── Tariff ───────────────────────────────────────────────────────────────────

create or replace function active_plan(p_user uuid)
returns table (plan user_plan, until timestamptz)
language sql stable security definer
set search_path = public as $$
  select s.plan, (select max(current_period_end) from subscriptions where user_id = p_user and status = 'active')
  from subscriptions s
  where s.user_id = p_user and s.status = 'active'
    and now() >= s.current_period_start and now() < s.current_period_end
  order by s.current_period_end desc
  limit 1;
$$;
revoke all on function active_plan(uuid) from public, anon, authenticated;

create or replace function add_subscription(p_user uuid, p_plan user_plan, p_days int)
returns subscriptions
language plpgsql security definer
set search_path = public as $$
declare
  v_from timestamptz;
  v      subscriptions;
begin
  perform 1 from profiles where id = p_user for update;   -- two codes at once must not overlap
  select greatest(now(), max(current_period_end)) into v_from
  from subscriptions where user_id = p_user and status = 'active';
  v_from := coalesce(v_from, now());
  insert into subscriptions (user_id, plan, current_period_start, current_period_end)
  values (p_user, p_plan, v_from, v_from + make_interval(days => p_days))
  returning * into v;
  update profiles set plan = coalesce((select a.plan from active_plan(p_user) a), 'free') where id = p_user;
  return v;
end $$;
revoke all on function add_subscription(uuid, user_plan, int) from public, anon, authenticated;

-- Payme / Click finish a payment through this function (0011); it now adds days the same way.
create or replace function perform_payment(p_payment_id uuid, p_plan text)
returns void
language plpgsql security definer
set search_path = public, extensions as $$
declare
  v_user   uuid;
  v_status payment_status;
begin
  select user_id, status into v_user, v_status from payments where id = p_payment_id for update;
  if v_user is null then
    raise exception 'payment % not found', p_payment_id;
  end if;
  if v_status = 'paid' then return; end if;                -- a repeated webhook adds nothing
  update payments set status = 'paid', updated_at = now() where id = p_payment_id;
  perform add_subscription(v_user, p_plan::user_plan, 30);
end $$;
revoke all on function perform_payment(uuid, text) from public, anon, authenticated;
grant execute on function perform_payment(uuid, text) to service_role;

-- ── Daily AI allowance ───────────────────────────────────────────────────────

create table if not exists ai_usage (
  user_id uuid not null references profiles(id) on delete cascade,
  day     date not null,
  kind    text not null check (kind in ('check', 'chat')),
  used    integer not null default 0 check (used >= 0),
  primary key (user_id, day, kind)
);
alter table ai_usage enable row level security;
revoke all on ai_usage from anon, authenticated;

create or replace function ai_daily_limit(p_user uuid, p_kind text)
returns integer
language sql stable security definer
set search_path = public as $$
  select case
    when coalesce((select is_admin from profiles where id = p_user), false) then 300
    when exists (select 1 from active_plan(p_user)) then case p_kind when 'chat' then 30 else 20 end
    else case p_kind when 'chat' then 5 else 3 end
  end;
$$;
revoke all on function ai_daily_limit(uuid, text) from public, anon, authenticated;

-- One full certificate mock is marked part by part (up to 4 calls) but counts as one check.
create table if not exists ai_usage_groups (
  user_id uuid not null references profiles(id) on delete cascade,
  day     date not null,
  grp     text not null,
  calls   integer not null default 1,
  primary key (user_id, day, grp)
);
alter table ai_usage_groups enable row level security;
revoke all on ai_usage_groups from anon, authenticated;

create or replace function take_ai_use(p_user uuid, p_kind text, p_group text default null)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  v_day   date := (now() at time zone 'Asia/Tashkent')::date;
  v_grp   text := nullif(left(p_group, 40), '');
  v_limit int  := ai_daily_limit(p_user, p_kind);
  v_paid  boolean := exists (select 1 from active_plan(p_user));
  v_used  int;
begin
  if v_grp is not null then
    update ai_usage_groups set calls = calls + 1 where user_id = p_user and day = v_day and grp = v_grp and calls < 4;
    if found then
      select used into v_used from ai_usage where user_id = p_user and day = v_day and kind = p_kind;
      return jsonb_build_object('ok', true, 'used', coalesce(v_used, 0), 'limit', v_limit, 'paid', v_paid);
    end if;
  end if;
  insert into ai_usage as u (user_id, day, kind, used) values (p_user, v_day, p_kind, 1)
  on conflict (user_id, day, kind) do update set used = u.used + 1 where u.used < v_limit
  returning used into v_used;
  if v_used is not null and v_grp is not null then
    insert into ai_usage_groups (user_id, day, grp) values (p_user, v_day, v_grp) on conflict do nothing;
  end if;
  return jsonb_build_object('ok', v_used is not null, 'used', coalesce(v_used, v_limit), 'limit', v_limit, 'paid', v_paid);
end $$;
revoke all on function take_ai_use(uuid, text, text) from public, anon, authenticated;
grant execute on function take_ai_use(uuid, text, text) to service_role;

create or replace function return_ai_use(p_user uuid, p_kind text, p_group text default null)
returns void
language plpgsql security definer
set search_path = public as $$
declare
  v_day date := (now() at time zone 'Asia/Tashkent')::date;
  v_grp text := nullif(left(p_group, 40), '');
begin
  if v_grp is not null then
    update ai_usage_groups set calls = calls - 1 where user_id = p_user and day = v_day and grp = v_grp and calls > 1;
    if found then return; end if;
    delete from ai_usage_groups where user_id = p_user and day = v_day and grp = v_grp;
  end if;
  update ai_usage set used = greatest(0, used - 1) where user_id = p_user and kind = p_kind and day = v_day;
end $$;
revoke all on function return_ai_use(uuid, text, text) from public, anon, authenticated;
grant execute on function return_ai_use(uuid, text, text) to service_role;

create or replace function my_plan()
returns jsonb
language sql stable security definer
set search_path = public as $$
  select jsonb_build_object(
    'plan',  coalesce((select a.plan::text from active_plan(auth.uid()) a), 'free'),
    'until', (select a.until from active_plan(auth.uid()) a),
    'check', jsonb_build_object('used', coalesce((select used from ai_usage where user_id = auth.uid() and kind = 'check' and day = d.today), 0), 'limit', ai_daily_limit(auth.uid(), 'check')),
    'chat',  jsonb_build_object('used', coalesce((select used from ai_usage where user_id = auth.uid() and kind = 'chat'  and day = d.today), 0), 'limit', ai_daily_limit(auth.uid(), 'chat')))
  from (select (now() at time zone 'Asia/Tashkent')::date as today) d
  where auth.uid() is not null;
$$;
revoke all on function my_plan() from public, anon;
grant execute on function my_plan() to authenticated;

-- ── Codes ────────────────────────────────────────────────────────────────────

create table if not exists access_codes (
  id          uuid primary key default gen_random_uuid(),
  code        text not null unique check (code ~ '^LR[A-HJ-NP-Z2-9]{10}$'),
  plan        user_plan not null check (plan <> 'free'),
  days        integer not null check (days between 1 and 366),
  note        text,
  use_before  timestamptz not null,                       -- an unused code stops working after this
  created_at  timestamptz not null default now(),
  created_by  uuid references profiles(id) on delete set null,
  blocked_at  timestamptz,
  redeemed_at timestamptz,
  redeemed_by uuid references profiles(id) on delete set null,
  subscription_id uuid references subscriptions(id) on delete set null
);
create index if not exists access_codes_created_idx on access_codes (created_at desc);
alter table access_codes enable row level security;
revoke all on access_codes from anon, authenticated;

create table if not exists access_code_misses (
  user_id uuid not null references profiles(id) on delete cascade,
  at      timestamptz not null default now()
);
create index if not exists access_code_misses_idx on access_code_misses (user_id, at);
alter table access_code_misses enable row level security;
revoke all on access_code_misses from anon, authenticated;

-- Answers with a status instead of an error: an error would roll back the miss counter.
create or replace function redeem_access_code(p_code text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  v_user uuid := auth.uid();
  v_code text := regexp_replace(upper(coalesce(p_code, '')), '[^A-Z0-9]', '', 'g');
  c      access_codes;
  s      subscriptions;
begin
  if v_user is null then raise exception 'unauthorized' using errcode = '42501'; end if;
  if (select count(*) from access_code_misses where user_id = v_user and at > now() - interval '1 hour') >= 10 then
    return jsonb_build_object('status', 'too_many');
  end if;

  select * into c from access_codes where code = v_code for update;
  if c.id is null or c.blocked_at is not null then
    insert into access_code_misses (user_id) values (v_user);
    return jsonb_build_object('status', 'wrong');
  end if;
  if c.redeemed_at is not null then
    if c.redeemed_by is distinct from v_user then insert into access_code_misses (user_id) values (v_user); end if;
    return jsonb_build_object('status', case when c.redeemed_by = v_user then 'yours' else 'used' end);
  end if;
  if c.use_before < now() then return jsonb_build_object('status', 'expired'); end if;

  s := add_subscription(v_user, c.plan, c.days);
  update access_codes set redeemed_at = now(), redeemed_by = v_user, subscription_id = s.id where id = c.id;
  delete from access_code_misses where user_id = v_user;
  return jsonb_build_object('status', 'ok', 'plan', c.plan, 'days', c.days, 'until', s.current_period_end);
end $$;
revoke all on function redeem_access_code(text) from public, anon;
grant execute on function redeem_access_code(text) to authenticated;

create or replace function admin_create_codes(p_count int, p_plan text, p_days int, p_note text default null, p_use_days int default 90)
returns text[]
language plpgsql security definer
set search_path = public as $$
declare
  abc  constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';   -- 32 signs, without 0 O 1 I
  made text[] := '{}';
  v    text;
  b    bytea;
begin
  if not is_dev_admin() then raise exception 'forbidden' using errcode = '42501'; end if;
  if p_count is null or p_count not between 1 and 200 or p_use_days is null or p_use_days not between 1 and 730 then
    raise exception 'invalid' using errcode = '22023';
  end if;
  while cardinality(made) < p_count loop
    b := decode(replace(gen_random_uuid()::text, '-', ''), 'hex');   -- bytes 6 and 8 hold the uuid version
    select 'LR' || string_agg(substr(abc, get_byte(b, i) % 32 + 1, 1), '' order by i) into v
    from unnest(array[0, 1, 2, 3, 4, 5, 9, 10, 11, 12]) i;
    insert into access_codes (code, plan, days, note, use_before, created_by)
    values (v, p_plan::user_plan, p_days, nullif(left(trim(p_note), 120), ''), now() + make_interval(days => p_use_days), auth.uid())
    on conflict (code) do nothing;
    if found then made := made || v; end if;
  end loop;
  return made;
end $$;
revoke all on function admin_create_codes(int, text, int, text, int) from public, anon;
grant execute on function admin_create_codes(int, text, int, text, int) to authenticated;

create or replace function admin_list_codes()
returns table (id uuid, code text, plan text, days int, note text, use_before timestamptz, created_at timestamptz, blocked_at timestamptz, redeemed_at timestamptz, redeemed_email text)
language plpgsql stable security definer
set search_path = public as $$
begin
  if not is_dev_admin() then raise exception 'forbidden' using errcode = '42501'; end if;
  return query
    select c.id, c.code, c.plan::text, c.days, c.note, c.use_before, c.created_at, c.blocked_at, c.redeemed_at, p.email::text
    from access_codes c left join profiles p on p.id = c.redeemed_by
    order by c.created_at desc, c.code limit 1000;
end $$;
revoke all on function admin_list_codes() from public, anon;
grant execute on function admin_list_codes() to authenticated;

-- Only an unused code can be blocked; days that were already given stay.
create or replace function admin_block_code(p_id uuid, p_blocked boolean)
returns void
language plpgsql security definer
set search_path = public as $$
begin
  if not is_dev_admin() then raise exception 'forbidden' using errcode = '42501'; end if;
  update access_codes set blocked_at = case when p_blocked then now() end where id = p_id and redeemed_at is null;
end $$;
revoke all on function admin_block_code(uuid, boolean) from public, anon;
grant execute on function admin_block_code(uuid, boolean) to authenticated;
