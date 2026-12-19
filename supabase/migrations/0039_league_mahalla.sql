-- =============================================================================
-- 0039 — Weekly league and "Mahalla dasturxoni" (Flutter app).
--
--   league_weeks          — one row per user and week (Monday, Asia/Tashkent): tier and XP.
--   my_league(xp)         — adds XP earned since the last call and returns the table.
--                           No cron: the first call of a new week settles the previous one
--                           (top 3 of a tier move one tier up).
--   mahallas              — a small private group, joined only by its code (max 12 people).
--   mahalla_dishes        — one finished lesson = one dish; at most one per person per day.
--   my_mahalla(), create_mahalla(), join_mahalla(code), leave_mahalla(), bring_dish()
--                         — all return the same state. A table with 7 dishes is full.
--
-- Only the first word of a member's name is returned: no email, no user id, no avatar.
-- Children whose parent turned the leaderboard off are not shown to others in the league
-- and see only their own row. XP is reported by the app, so it is capped per call and per week.
-- =============================================================================

create table if not exists league_weeks (
  user_id    uuid not null references profiles(id) on delete cascade,
  week       date not null,
  tier       smallint not null default 1 check (tier between 1 and 4),
  xp         integer not null default 0 check (xp >= 0),
  updated_at timestamptz not null default now(),
  primary key (user_id, week)
);
create index if not exists league_weeks_table_idx on league_weeks (week, tier, xp desc);
alter table league_weeks enable row level security;
revoke all on league_weeks from anon, authenticated;

create table if not exists mahallas (
  id         uuid primary key default gen_random_uuid(),
  code       text not null unique,
  name       text not null,
  created_at timestamptz not null default now()
);
alter table mahallas enable row level security;
revoke all on mahallas from anon, authenticated;

create table if not exists mahalla_members (
  user_id    uuid primary key references profiles(id) on delete cascade,
  mahalla_id uuid not null references mahallas(id) on delete cascade,
  joined_at  timestamptz not null default now()
);
create index if not exists mahalla_members_group_idx on mahalla_members (mahalla_id);
alter table mahalla_members enable row level security;
revoke all on mahalla_members from anon, authenticated;

create table if not exists mahalla_dishes (
  user_id    uuid not null references profiles(id) on delete cascade,
  day        date not null,
  mahalla_id uuid not null references mahallas(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, day)
);
create index if not exists mahalla_dishes_table_idx on mahalla_dishes (mahalla_id, day);
alter table mahalla_dishes enable row level security;
revoke all on mahalla_dishes from anon, authenticated;

create or replace function league_hidden(p_user uuid)
returns boolean
language sql stable security definer
set search_path = public as $$
  select exists (select 1 from parental_controls where child_id = p_user and not leaderboard_visible);
$$;

create or replace function my_league(p_xp integer default 0)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  v_me     uuid := auth.uid();
  v_today  date := (now() at time zone 'Asia/Tashkent')::date;
  v_week   date := date_trunc('week', v_today)::date;
  v_hidden boolean;
  v_prev   league_weeks;
  v_row    league_weeks;
  v_tier   smallint := 1;
  v_rank   integer;
begin
  if v_me is null or not exists (select 1 from profiles where id = v_me) then
    raise exception 'not_signed_in' using errcode = '42501';
  end if;
  v_hidden := league_hidden(v_me);

  if not exists (select 1 from league_weeks where user_id = v_me and week = v_week) then
    select * into v_prev from league_weeks where user_id = v_me and week < v_week order by week desc limit 1;
    if found then
      v_tier := v_prev.tier;
      if v_prev.xp > 0 and not v_hidden then
        select count(*) + 1 into v_rank from league_weeks l
        where l.week = v_prev.week and l.tier = v_prev.tier
          and (l.xp, l.user_id) > (v_prev.xp, v_prev.user_id) and not league_hidden(l.user_id);
        if v_rank <= 3 then v_tier := least(v_prev.tier + 1, 4); end if;
      end if;
    end if;
    insert into league_weeks (user_id, week, tier) values (v_me, v_week, v_tier) on conflict do nothing;
  end if;

  update league_weeks
  set xp = least(xp + least(greatest(coalesce(p_xp, 0), 0), 1000), 10000), updated_at = now()
  where user_id = v_me and week = v_week
  returning * into v_row;

  return jsonb_build_object(
    'week', to_char(v_week, 'YYYY-MM-DD'),
    'tier', v_row.tier,
    'days_left', v_week + 7 - v_today,
    'rows', (
      with ranked as (
        select l.user_id, l.xp, row_number() over (order by l.xp desc, l.user_id desc) as rank,
               coalesce(nullif(split_part(btrim(p.name), ' ', 1), ''), 'LingRow') as name
        from league_weeks l join profiles p on p.id = l.user_id
        where l.week = v_week and l.tier = v_row.tier and (l.xp > 0 or l.user_id = v_me)
          and (l.user_id = v_me or (not v_hidden and not league_hidden(l.user_id)))
      )
      select jsonb_agg(jsonb_build_object('rank', rank, 'name', name, 'xp', xp, 'me', user_id = v_me) order by rank)
      from ranked where rank <= 20 or user_id = v_me
    )
  );
end;
$$;

create or replace function my_mahalla()
returns jsonb
language plpgsql stable security definer
set search_path = public as $$
declare
  v_today date := (now() at time zone 'Asia/Tashkent')::date;
  v_week  date := date_trunc('week', v_today)::date;
  v_id    uuid;
begin
  if auth.uid() is null then raise exception 'not_signed_in' using errcode = '42501'; end if;
  select mahalla_id into v_id from mahalla_members where user_id = auth.uid();
  if v_id is null then return jsonb_build_object('mahalla', null); end if;
  return jsonb_build_object('mahalla', (
    select jsonb_build_object(
      'code', m.code,
      'name', m.name,
      'week', to_char(v_week, 'YYYY-MM-DD'),
      'members', (
        select jsonb_agg(jsonb_build_object(
          'name', coalesce(nullif(split_part(btrim(p.name), ' ', 1), ''), 'LingRow'),
          'me', mm.user_id = auth.uid(),
          'dishes', (select count(*) from mahalla_dishes d
                     where d.user_id = mm.user_id and d.mahalla_id = m.id and d.day >= v_week),
          'today', exists (select 1 from mahalla_dishes d
                           where d.user_id = mm.user_id and d.day = v_today)
        ) order by mm.joined_at)
        from mahalla_members mm join profiles p on p.id = mm.user_id where mm.mahalla_id = m.id),
      'dishes', coalesce((
        select jsonb_agg(x.name order by x.created_at) from (
          select coalesce(nullif(split_part(btrim(p.name), ' ', 1), ''), 'LingRow') as name, d.created_at
          from mahalla_dishes d join profiles p on p.id = d.user_id
          where d.mahalla_id = m.id and d.day >= v_week order by d.created_at limit 7) x), '[]'::jsonb)
    ) from mahallas m where m.id = v_id));
end;
$$;

create or replace function join_mahalla(p_code text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare v_id uuid;
begin
  if auth.uid() is null then raise exception 'not_signed_in' using errcode = '42501'; end if;
  if exists (select 1 from mahalla_members where user_id = auth.uid()) then
    raise exception 'already_member' using errcode = '22023';
  end if;
  -- The row lock keeps two people from taking the last place at once.
  select id into v_id from mahallas where code = upper(btrim(coalesce(p_code, ''))) for update;
  if v_id is null then raise exception 'unknown_code' using errcode = '22023'; end if;
  if (select count(*) from mahalla_members where mahalla_id = v_id) >= 12 then
    raise exception 'mahalla_full' using errcode = '22023';
  end if;
  insert into mahalla_members (user_id, mahalla_id) values (auth.uid(), v_id);
  return my_mahalla();
end;
$$;

create or replace function create_mahalla()
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare v_code text := upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 8));
begin
  if auth.uid() is null then raise exception 'not_signed_in' using errcode = '42501'; end if;
  if exists (select 1 from mahalla_members where user_id = auth.uid()) then
    raise exception 'already_member' using errcode = '22023';
  end if;
  insert into mahallas (code, name)
  select v_code, coalesce(nullif(split_part(btrim(name), ' ', 1), ''), 'LingRow') from profiles where id = auth.uid();
  return join_mahalla(v_code);
end;
$$;

create or replace function leave_mahalla()
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare v_id uuid;
begin
  delete from mahalla_members where user_id = auth.uid() returning mahalla_id into v_id;
  if v_id is not null and not exists (select 1 from mahalla_members where mahalla_id = v_id) then
    delete from mahallas where id = v_id;
  end if;
  return my_mahalla();
end;
$$;

-- Called after a finished lesson. A second lesson on the same day changes nothing.
create or replace function bring_dish()
returns jsonb
language plpgsql security definer
set search_path = public as $$
begin
  insert into mahalla_dishes (user_id, day, mahalla_id)
  select user_id, (now() at time zone 'Asia/Tashkent')::date, mahalla_id
  from mahalla_members where user_id = auth.uid()
  on conflict do nothing;
  return my_mahalla();
end;
$$;

revoke all on function league_hidden(uuid) from public, anon, authenticated;
revoke all on function my_league(integer), my_mahalla(), create_mahalla(), join_mahalla(text), leave_mahalla(), bring_dish() from public, anon;
grant execute on function my_league(integer), my_mahalla(), create_mahalla(), join_mahalla(text), leave_mahalla(), bring_dish() to authenticated;
