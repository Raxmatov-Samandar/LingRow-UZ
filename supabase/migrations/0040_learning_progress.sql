-- =============================================================================
-- 0040 — Yagona o'quv yo'li natijalari (docs/oquv-oqimi.md).
--
--   Sayt natijalarni avval qurilmada saqlaydi, keyin shu jadvalga yozadi: o'quvchi
--   boshqa qurilmadan kirganda ham to'xtagan joyidan davom etadi. Qadam id'lari:
--     lesson:beg-01, video:a1-01-1, exam:beginner,
--     ielts:reading:<test>, math:math-5, native:imlo, history:5-1, past:matematika …
--   Blok Reading/Listening bu yerga yozilmaydi — ular block_progress (0025) da,
--   mobil ilova o'sha jadvalni o'qiydi.
--
--   Har foydalanuvchi faqat o'z qatorlarini ko'radi va yozadi; eng yaxshi natija saqlanadi.
-- =============================================================================

create table if not exists learning_progress (
  user_id    uuid not null references profiles(id) on delete cascade,
  step_id    text not null check (step_id ~ '^[a-z]+:.+' and length(step_id) <= 80),
  correct    integer not null check (correct >= 0),
  total      integer not null check (total > 0 and total <= 1000 and correct <= total),
  updated_at timestamptz not null default now(),
  primary key (user_id, step_id)
);

alter table learning_progress enable row level security;

drop policy if exists learning_progress_select_own on learning_progress;
create policy learning_progress_select_own on learning_progress
  for select to authenticated using (user_id = auth.uid());

drop policy if exists learning_progress_insert_own on learning_progress;
create policy learning_progress_insert_own on learning_progress
  for insert to authenticated with check (user_id = auth.uid());

drop policy if exists learning_progress_update_own on learning_progress;
create policy learning_progress_update_own on learning_progress
  for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());

-- Hamma natija bitta so'rovda: {"lesson:beg-01": [12, 15], …} (1000 qator chegarasi yo'q).
create or replace function my_learning_progress()
returns jsonb
language sql security invoker stable
set search_path = public, extensions as $$
  select coalesce(jsonb_object_agg(step_id, jsonb_build_array(correct, total)), '{}'::jsonb)
  from learning_progress where user_id = auth.uid();
$$;
revoke all on function my_learning_progress() from public, anon;
grant execute on function my_learning_progress() to authenticated;

-- p_rows: {"lesson:beg-01": [12, 15], …}, ko'pi bilan 500 ta. Eng yaxshi natija saqlanadi.
create or replace function save_learning_progress(p_rows jsonb)
returns void
language plpgsql security invoker volatile
set search_path = public, extensions as $$
begin
  if (select count(*) from jsonb_object_keys(p_rows)) > 500 then
    raise exception 'too many rows';
  end if;
  insert into learning_progress (user_id, step_id, correct, total, updated_at)
  select auth.uid(), key, (value->>0)::integer, (value->>1)::integer, now()
  from jsonb_each(p_rows)
  on conflict (user_id, step_id) do update set
    correct = excluded.correct, total = excluded.total, updated_at = now()
  where excluded.correct::numeric / excluded.total > learning_progress.correct::numeric / learning_progress.total;
end;
$$;
revoke all on function save_learning_progress(jsonb) from public, anon;
grant execute on function save_learning_progress(jsonb) to authenticated;
