-- =============================================================================
-- 0031 — Daily tasks (Flutter app): 3 small tasks a day, each pays coins once.
--
--   daily_claims          — one row per user, day (Asia/Tashkent) and task.
--   claim_daily_task(id)  — pays the task's coins once a day; at most 3 tasks a day,
--                           so a user cannot earn more than 3 tasks' coins in a day.
--   my_rewards()          — now also returns 'today' and 'claimed' (tasks paid today).
--
-- The app decides which 3 tasks a user sees and checks that they are done; the
-- server only fixes the price of each task and the daily limit.
-- =============================================================================

create table if not exists daily_claims (
  user_id uuid not null references auth.users (id) on delete cascade,
  day     date not null,
  task    text not null,
  coins   integer not null check (coins > 0),
  primary key (user_id, day, task)
);
alter table daily_claims enable row level security;
revoke all on daily_claims from anon, authenticated;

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
    'prices',  coalesce((select jsonb_object_agg(id, price) from reward_items where price is not null), '{}'::jsonb),
    'today',   to_char((now() at time zone 'Asia/Tashkent')::date, 'YYYY-MM-DD'),
    'claimed', coalesce((select jsonb_agg(task) from daily_claims
                         where user_id = auth.uid() and day = (now() at time zone 'Asia/Tashkent')::date), '[]'::jsonb)
  );
$$;

create or replace function claim_daily_task(p_task text)
returns jsonb
language plpgsql security definer
set search_path = public as $$
declare
  v_today date := (now() at time zone 'Asia/Tashkent')::date;
  v_coins integer := case p_task
    when 'review'   then 15
    when 'quiz'     then 15
    when 'goal'     then 20
    when 'grammar'  then 15
    when 'article'  then 10
    when 'speaking' then 20
    when 'sounds'   then 15
  end;
begin
  perform lock_wallet();
  if v_coins is null then raise exception 'unknown_task' using errcode = '22023'; end if;
  -- A repeat call (lost answer, double tap) pays nothing and is not an error.
  if not exists (select 1 from daily_claims where user_id = auth.uid() and day = v_today and task = p_task) then
    if (select count(*) from daily_claims where user_id = auth.uid() and day = v_today) >= 3 then
      raise exception 'daily_limit' using errcode = '22023';
    end if;
    insert into daily_claims (user_id, day, task, coins) values (auth.uid(), v_today, p_task, v_coins);
    update wallets set coins = coins + v_coins where user_id = auth.uid();
  end if;
  return my_rewards();
end;
$$;

revoke all on function claim_daily_task(text) from public, anon;
grant execute on function claim_daily_task(text) to authenticated;
