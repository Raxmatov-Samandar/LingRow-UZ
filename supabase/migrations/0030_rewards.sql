-- =============================================================================
-- 0030 — Coins, chests, shop and streak freezes (Flutter app).
--
--   reward_chests  — every chest: one small per curriculum block, one big per level.
--   reward_items   — what can be won or bought. price null = not for sale.
--                    Prices can be edited here; the app reads them.
--   wallets, user_items, chest_opens, streak_freezes — per user. No policies:
--   the app reads and changes them only through the functions below, so a user
--   cannot give themselves coins or pick what is inside a chest.
--
--   my_rewards()             — everything the app shows.
--   open_chest(p_chest)      — once per chest; a repeat call returns the same reward.
--   buy_reward(p_item)       — pays with coins.
--   use_streak_freeze(days)  — covers missed days.
--
-- A small chest needs the block's Reading and Listening passed on the site
-- (block_progress); a big one needs that for 80% of the level's blocks. The
-- in-app quiz and level exam are checked by the app only.
-- Coins are never sold for money and cannot be turned into money.
-- =============================================================================

create table if not exists reward_chests (
  id    text primary key,
  level text not null,
  big   boolean not null default false
);
insert into reward_chests (id, level, big)
select p.prefix || '-' || lpad(n::text, 2, '0'), p.level, false
from (values ('beg', 'beginner', 12), ('ele', 'elementary', 12), ('int', 'intermediate', 16), ('adv', 'advanced', 12)) p (prefix, level, blocks),
     generate_series(1, p.blocks) n
union all
select 'level-' || l, l, true from unnest(array['beginner', 'elementary', 'intermediate', 'advanced']) l
on conflict (id) do nothing;

create table if not exists reward_items (
  id    text primary key,
  kind  text not null check (kind in ('freeze', 'frame', 'avatar', 'badge')),
  price integer check (price > 0)
);
insert into reward_items (id, kind, price) values
  ('freeze', 'freeze', 200),
  ('frame_mint', 'frame', 400), ('frame_fire', 'frame', 400), ('frame_ice', 'frame', 400),
  ('frame_galaxy', 'frame', 500), ('frame_gold', 'frame', 600),
  ('avatar_reader', 'avatar', 800), ('avatar_runner', 'avatar', 800), ('avatar_archer', 'avatar', 800),
  ('avatar_singer', 'avatar', 800), ('avatar_jumper', 'avatar', 800), ('avatar_graduate', 'avatar', 800),
  ('champion_beginner', 'badge', null), ('champion_elementary', 'badge', null),
  ('champion_intermediate', 'badge', null), ('champion_advanced', 'badge', null)
on conflict (id) do nothing;

create table if not exists wallets (
  user_id uuid primary key references auth.users (id) on delete cascade,
  coins   integer not null default 0 check (coins >= 0),
  freezes integer not null default 0 check (freezes >= 0)
);
create table if not exists user_items (
  user_id    uuid not null references auth.users (id) on delete cascade,
  item_id    text not null references reward_items (id),
  source     text not null check (source in ('chest', 'shop')),
  created_at timestamptz not null default now(),
  primary key (user_id, item_id)
);
create table if not exists chest_opens (
  user_id   uuid not null references auth.users (id) on delete cascade,
  chest_id  text not null references reward_chests (id),
  reward    jsonb not null,
  opened_at timestamptz not null default now(),
  primary key (user_id, chest_id)
);
create table if not exists streak_freezes (
  user_id uuid not null references auth.users (id) on delete cascade,
  day     date not null,
  primary key (user_id, day)
);

alter table reward_chests  enable row level security;
alter table reward_items   enable row level security;
alter table wallets        enable row level security;
alter table user_items     enable row level security;
alter table chest_opens    enable row level security;
alter table streak_freezes enable row level security;
revoke all on reward_chests, reward_items, wallets, user_items, chest_opens, streak_freezes from anon, authenticated;

create or replace function my_rewards()
returns jsonb
language sql security definer stable
set search_path = public as $$
  select jsonb_build_object(
    'coins',   coalesce((select coins from wallets where user_id = auth.uid()), 0),
    'freezes', coalesce((select freezes from wallets where user_id = auth.uid()), 0),
    'items',   coalesce((select jsonb_agg(item_id) from user_items where user_id = auth.uid()), '[]'::jsonb),
    'opened',  coalesce((select jsonb_agg(chest_id) from chest_opens where user_id = auth.uid()), '[]'::jsonb),
    'frozen',  coalesce((select jsonb_agg(to_char(day, 'YYYY-MM-DD')) from streak_freezes where user_id = auth.uid()), '[]'::jsonb),
    'prices',  coalesce((select jsonb_object_agg(id, price) from reward_items where price is not null), '{}'::jsonb)
  );
$$;

-- Creates the wallet if needed and locks it: one change at a time per user.
create or replace function lock_wallet()
returns wallets
language plpgsql security definer
set search_path = public as $$
declare w wallets;
begin
  if auth.uid() is null then raise exception 'not_signed_in' using errcode = '42501'; end if;
  insert into wallets (user_id) values (auth.uid()) on conflict do nothing;
  select * into w from wallets where user_id = auth.uid() for update;
  return w;
end;
$$;

create or replace function open_chest(p_chest text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  c         reward_chests;
  v_reward  jsonb;
  v_need    integer;
  v_passed  integer;
  v_coins   integer;
  v_freezes integer := 0;
  v_item    text;
  v_badge   text;
begin
  perform lock_wallet();
  select * into c from reward_chests where id = p_chest;
  if not found then raise exception 'unknown_chest' using errcode = '22023'; end if;

  select reward into v_reward from chest_opens where user_id = auth.uid() and chest_id = c.id;
  if not found then
    select count(*) into v_passed from (
      select b.block_id from block_progress b
      join reward_chests r on r.id = b.block_id and not r.big
      where b.user_id = auth.uid() and b.passed
        and (case when c.big then r.level = c.level else r.id = c.id end)
      group by b.block_id having count(distinct b.part) = 2
    ) done;
    v_need := case when c.big
      then (select ceil(count(*) * 0.8) from reward_chests where level = c.level and not big)
      else 1 end;
    if v_passed < v_need then raise exception 'not_ready' using errcode = '22023'; end if;

    if c.big then
      v_coins := 300 + floor(random() * 201);   -- 300–500
      v_freezes := 2;
      v_badge := 'champion_' || c.level;
    else
      v_coins := 20 + floor(random() * 41);     -- 20–60
      if random() < 0.20 then v_freezes := 1; end if;
    end if;
    if c.big or random() < 0.05 then
      select i.id into v_item from reward_items i
      where i.kind in ('frame', 'avatar') and i.price is not null
        and not exists (select 1 from user_items u where u.user_id = auth.uid() and u.item_id = i.id)
      order by random() limit 1;
      -- Owns everything already: coins instead.
      if v_item is null then v_coins := v_coins + 200; end if;
    end if;

    insert into user_items (user_id, item_id, source)
    select auth.uid(), x, 'chest' from unnest(array[v_item, v_badge]) x where x is not null
    on conflict do nothing;
    update wallets set coins = coins + v_coins, freezes = freezes + v_freezes where user_id = auth.uid();
    v_reward := jsonb_build_object('coins', v_coins, 'freezes', v_freezes, 'item', v_item, 'badge', v_badge);
    insert into chest_opens (user_id, chest_id, reward) values (auth.uid(), c.id, v_reward);
  end if;
  return jsonb_build_object('reward', v_reward, 'state', my_rewards());
end;
$$;

create or replace function buy_reward(p_item text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  w wallets;
  i reward_items;
begin
  w := lock_wallet();
  select * into i from reward_items where id = p_item and price is not null;
  if not found then raise exception 'unknown_item' using errcode = '22023'; end if;
  if i.kind = 'freeze' and w.freezes >= 5 then raise exception 'freeze_limit' using errcode = '22023'; end if;
  if exists (select 1 from user_items where user_id = auth.uid() and item_id = i.id) then
    raise exception 'already_owned' using errcode = '22023';
  end if;
  if w.coins < i.price then raise exception 'not_enough_coins' using errcode = '22023'; end if;

  update wallets set coins = coins - i.price,
                     freezes = freezes + case when i.kind = 'freeze' then 1 else 0 end
  where user_id = auth.uid();
  if i.kind <> 'freeze' then
    insert into user_items (user_id, item_id, source) values (auth.uid(), i.id, 'shop');
  end if;
  return my_rewards();
end;
$$;

create or replace function use_streak_freeze(p_days date[])
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  w       wallets;
  v_today date := (now() at time zone 'Asia/Tashkent')::date;
  v_used  integer;
begin
  w := lock_wallet();
  if exists (select 1 from unnest(p_days) d where d is null or d > v_today or d < v_today - 30) then
    raise exception 'bad_day' using errcode = '22023';
  end if;
  insert into streak_freezes (user_id, day) select auth.uid(), d from unnest(p_days) d on conflict do nothing;
  get diagnostics v_used = row_count;
  if v_used > w.freezes then raise exception 'not_enough_freezes' using errcode = '22023'; end if;
  update wallets set freezes = freezes - v_used where user_id = auth.uid();
  return my_rewards();
end;
$$;

revoke all on function lock_wallet() from public, anon, authenticated;
revoke all on function my_rewards(), open_chest(text), buy_reward(text), use_streak_freeze(date[]) from public, anon;
grant execute on function my_rewards(), open_chest(text), buy_reward(text), use_streak_freeze(date[]) to authenticated;
