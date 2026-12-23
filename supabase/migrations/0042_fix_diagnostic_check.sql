-- =============================================================================
-- 0042 — Error DNA: javobni tekshirish bitta obyekt qaytaradi.
--
--   0010 dagi funksiya "returns table" edi: Supabase uni [{…}] ro'yxat qilib beradi, sayt va
--   ilova esa bitta obyekt kutadi. Natijada saytda har javob "Noto'g'ri" bo'lib, izohsiz chiqardi,
--   ilovada (Play'dagi build 11 ham) test birinchi javobda to'xtab qolardi.
--   Shu migratsiya ikkalasini ham ilovani yangilamasdan tuzatadi.
-- =============================================================================

drop function if exists check_diagnostic_answer(uuid, int);

create function check_diagnostic_answer(p_question_id uuid, p_selected_index int)
returns jsonb
language sql security definer stable
set search_path = public, extensions as $$
  select jsonb_build_object(
    'correct', p_selected_index = q.correct_index,
    'correct_index', q.correct_index,
    'explanation', q.explanation)
  from diagnostic_questions q
  where q.id = p_question_id;
$$;
revoke all on function check_diagnostic_answer(uuid, int) from public, anon;
grant execute on function check_diagnostic_answer(uuid, int) to authenticated;
