-- =============================================================================
-- 0048 — Two tariffs: Premium (one learner) and Family (a parent and up to 3 children).
--
--   own_plan(user)     — a tariff the account itself has (what active_plan was in 0047).
--   active_plan(user)  — own tariff, or a parent's Family tariff: it covers the first
--                        three children linked to the parent, by the date they were linked.
--   my_plan()          — for a parent it also lists the children and their usage today.
--   redeem_access_code — a Family code is entered on the parent's account, a Premium code
--                        on the learner's; the other account gets a hint, not an error,
--                        and the code stays unused.
--
-- The older names (kids, teen, ielts, corporate) stay in the type, because Postgres cannot
-- remove them; new codes cannot use them, and the site shows them as Premium.
-- 'premium' is not used in this file as a value: a new enum value works only after commit.
-- =============================================================================

alter type user_plan add value if not exists 'premium';

create or replace function own_plan(p_user uuid)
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
revoke all on function own_plan(uuid) from public, anon, authenticated;

-- Children of one parent account, in the order they were linked.
create or replace function family_children(p_parent uuid)
returns table (child_id uuid, place bigint)
language sql stable security definer
set search_path = public as $$
  select pc.child_id, row_number() over (order by pc.linked_at nulls last, pc.id)
  from parent_children pc join parent_profiles pp on pp.id = pc.parent_id
  where pp.user_id = p_parent and pc.is_active and pc.child_id is not null;
$$;
revoke all on function family_children(uuid) from public, anon, authenticated;

create or replace function active_plan(p_user uuid)
returns table (plan user_plan, until timestamptz)
language sql stable security definer
set search_path = public as $$
  select x.plan, x.until from (
    select 0 as pick, o.plan, o.until from own_plan(p_user) o
    union all
    select 1, o.plan, o.until
    from parent_children pc
    join parent_profiles pp on pp.id = pc.parent_id
    cross join lateral own_plan(pp.user_id) o
    where pc.child_id = p_user and pc.is_active and o.plan::text = 'family'
      and exists (select 1 from family_children(pp.user_id) f where f.child_id = p_user and f.place <= 3)
  ) x
  order by x.pick, x.until desc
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
  update profiles set plan = coalesce((select o.plan from own_plan(p_user) o), 'free') where id = p_user;
  return v;
end $$;
revoke all on function add_subscription(uuid, user_plan, int) from public, anon, authenticated;

create or replace function my_plan()
returns jsonb
language sql stable security definer
set search_path = public as $$
  select jsonb_build_object(
    'plan',  coalesce((select a.plan::text from active_plan(auth.uid()) a), 'free'),
    'until', (select a.until from active_plan(auth.uid()) a),
    'from_parent', exists (select 1 from active_plan(auth.uid())) and not exists (select 1 from own_plan(auth.uid())),
    'check', jsonb_build_object('used', coalesce((select used from ai_usage where user_id = auth.uid() and kind = 'check' and day = d.today), 0), 'limit', ai_daily_limit(auth.uid(), 'check')),
    'chat',  jsonb_build_object('used', coalesce((select used from ai_usage where user_id = auth.uid() and kind = 'chat'  and day = d.today), 0), 'limit', ai_daily_limit(auth.uid(), 'chat')),
    'children', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', f.child_id, 'name', p.name, 'covered', f.place <= 3,
        'check', jsonb_build_object('used', coalesce((select used from ai_usage where user_id = f.child_id and kind = 'check' and day = d.today), 0), 'limit', ai_daily_limit(f.child_id, 'check'))
      ) order by f.place)
      from family_children(auth.uid()) f join profiles p on p.id = f.child_id), '[]'::jsonb))
  from (select (now() at time zone 'Asia/Tashkent')::date as today) d
  where auth.uid() is not null;
$$;
revoke all on function my_plan() from public, anon;
grant execute on function my_plan() to authenticated;

create or replace function redeem_access_code(p_code text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  v_user uuid := auth.uid();
  v_code text := regexp_replace(upper(coalesce(p_code, '')), '[^A-Z0-9]', '', 'g');
  v_parent boolean;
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

  select role::text = 'parent' into v_parent from profiles where id = v_user;
  if c.plan::text = 'family' and not coalesce(v_parent, false) then return jsonb_build_object('status', 'parent_only'); end if;
  if c.plan::text <> 'family' and coalesce(v_parent, false) then return jsonb_build_object('status', 'learner_only'); end if;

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
  if p_count is null or p_count not between 1 and 200 or p_use_days is null or p_use_days not between 1 and 730
     or coalesce(p_plan, '') not in ('premium', 'family') then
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
