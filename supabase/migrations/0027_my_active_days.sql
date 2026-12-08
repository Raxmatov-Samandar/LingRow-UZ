-- =============================================================================
-- Streak in the Flutter app: the days the signed-in user opened the app or the
-- site (presence_days, 0026; Asia/Tashkent). Lets the streak survive a reinstall
-- or a new phone and count days spent on the website.
-- Returns a JSON array of 'YYYY-MM-DD' strings, only for the caller.
-- =============================================================================

create or replace function my_active_days()
returns jsonb
language sql security definer stable
set search_path = public as $$
  select coalesce(jsonb_agg(to_char(day, 'YYYY-MM-DD') order by day), '[]'::jsonb)
  from presence_days
  where user_id = auth.uid();
$$;
revoke all on function my_active_days() from public, anon;
grant execute on function my_active_days() to authenticated;
