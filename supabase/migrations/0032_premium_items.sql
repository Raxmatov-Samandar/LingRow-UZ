-- =============================================================================
-- 0032 — Premium shop items (Flutter app): an animated gold frame and an
-- animated gold avatar. Bought with coins only (coins are never sold for money).
--
--   frame_premium   1500 coins
--   avatar_premium  2000 coins
--
-- Premium items are shop-only: open_chest() no longer picks them as a chest
-- prize. The rest of open_chest() is unchanged from 0030.
-- =============================================================================

insert into reward_items (id, kind, price) values
  ('frame_premium', 'frame', 1500),
  ('avatar_premium', 'avatar', 2000)
on conflict (id) do update set kind = excluded.kind, price = excluded.price;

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
        and i.id not in ('frame_premium', 'avatar_premium')   -- premium: shop only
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
