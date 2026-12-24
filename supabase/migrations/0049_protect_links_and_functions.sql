-- =============================================================================
-- 0049 — Closing three holes found while auditing the write rules (2026-12-24).
--
-- 1. parent_children could be written by any signed-in user: knowing a learner's id was
--    enough to become their "parent" and read their email, age and results. Links are made
--    only by the edge functions parent-link-code / parent-link-redeem (service role), so the
--    two policies are not needed. The site and the app only read this table.
-- 2. award_xp and sm2_review took any user id and did not check the caller.
--    The bodies are the live ones, with the check added.
-- 3. submit_diagnostic, build_daily_reports and weekly_dna_refresh are called only by edge
--    functions, but anybody could run them.
-- =============================================================================

drop policy if exists "parent children insert" on parent_children;
drop policy if exists "parent children update" on parent_children;

create or replace function award_xp(p_user uuid, p_xp integer)
returns progress
language plpgsql security definer
set search_path = public, extensions as $$
declare
  p progress;
begin
  -- only for yourself; the server (service role) may act for anyone
  if coalesce(auth.role(), '') <> 'service_role' and p_user is distinct from auth.uid() then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  insert into progress (user_id, xp, streak, level, last_active_date)
  values (p_user, p_xp, 1, 1, current_date)
  on conflict (user_id) do update
    set xp     = progress.xp + p_xp,
        level  = greatest(1, ((progress.xp + p_xp) / 1000)::int),
        streak = case
                   when progress.last_active_date = current_date          then progress.streak
                   when progress.last_active_date = current_date - 1      then progress.streak + 1
                   else 1
                 end,
        last_active_date = current_date
  returning * into p;
  return p;
end $$;
revoke all on function award_xp(uuid, integer) from public, anon;
grant execute on function award_xp(uuid, integer) to authenticated, service_role;

create or replace function sm2_review(p_user uuid, p_word uuid, p_quality integer)
returns user_vocab
language plpgsql security definer
set search_path = public, extensions as $$
declare
  v user_vocab;
  ef numeric(4,2);
  reps integer;
  interv integer;
begin
  -- only for yourself; the server (service role) may act for anyone
  if coalesce(auth.role(), '') <> 'service_role' and p_user is distinct from auth.uid() then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  if p_quality < 0 or p_quality > 5 then
    raise exception 'quality must be 0..5';
  end if;

  select * into v from user_vocab where user_id = p_user and word_id = p_word;

  if not found then
    insert into user_vocab(user_id, word_id) values (p_user, p_word) returning * into v;
  end if;

  -- failed → reset
  if p_quality < 3 then
    reps   := 0;
    interv := 1;
    ef     := greatest(1.3, v.ease_factor - 0.20);
  else
    reps := v.repetitions + 1;
    if    reps = 1 then interv := 1;
    elsif reps = 2 then interv := 6;
    else  interv := round(v.interval_days * v.ease_factor);
    end if;
    ef := greatest(1.3, v.ease_factor + (0.1 - (5 - p_quality)*(0.08 + (5 - p_quality)*0.02)));
  end if;

  update user_vocab
     set repetitions   = reps,
         interval_days = interv,
         ease_factor   = ef,
         next_review   = now() + (interv || ' days')::interval,
         last_quality  = p_quality
   where user_id = p_user and word_id = p_word
   returning * into v;

  return v;
end $$;
revoke all on function sm2_review(uuid, uuid, integer) from public, anon;
grant execute on function sm2_review(uuid, uuid, integer) to authenticated, service_role;

revoke all on function submit_diagnostic(uuid, jsonb) from public, anon, authenticated;
grant execute on function submit_diagnostic(uuid, jsonb) to service_role;
revoke all on function build_daily_reports(date) from public, anon, authenticated;
grant execute on function build_daily_reports(date) to service_role;
revoke all on function weekly_dna_refresh() from public, anon, authenticated;
grant execute on function weekly_dna_refresh() to service_role;
