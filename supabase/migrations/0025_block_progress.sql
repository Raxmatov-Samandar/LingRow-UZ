-- =============================================================================
-- 0025 — O'quv dasturi bloklari bo'yicha Reading/Listening natijalari.
--
--   Reading va Listening mashqlari faqat saytda (kompyuterda) topshiriladi.
--   Natija shu jadvalga yoziladi; mobil ilova uni o'qib blokni "bajarildi" deb
--   ko'rsatadi va blokni yopishga ruxsat beradi (akkaunt bitta).
--
--   Har foydalanuvchi faqat o'z qatorlarini ko'radi va yozadi. Eng yaxshi natija
--   saqlanadi: o'tilgan qism qayta topshirilganda "passed" false bo'lib qolmaydi.
-- =============================================================================

create table if not exists block_progress (
  user_id    uuid not null references profiles(id) on delete cascade,
  block_id   text not null,
  part       text not null check (part in ('reading', 'listening')),
  correct    integer not null check (correct >= 0),
  total      integer not null check (total > 0 and correct <= total),
  passed     boolean not null default false,
  updated_at timestamptz not null default now(),
  primary key (user_id, block_id, part)
);

alter table block_progress enable row level security;

drop policy if exists block_progress_select_own on block_progress;
create policy block_progress_select_own on block_progress
  for select to authenticated using (user_id = auth.uid());

drop policy if exists block_progress_insert_own on block_progress;
create policy block_progress_insert_own on block_progress
  for insert to authenticated with check (user_id = auth.uid());

drop policy if exists block_progress_update_own on block_progress;
create policy block_progress_update_own on block_progress
  for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());

-- Natijani yozish: eng yaxshi to'g'ri javoblar soni va "passed" saqlanadi.
create or replace function submit_block_result(p_block text, p_part text, p_correct integer, p_total integer, p_passed boolean)
returns void
language sql security invoker volatile
set search_path = public, extensions as $$
  insert into block_progress (user_id, block_id, part, correct, total, passed, updated_at)
  values (auth.uid(), p_block, p_part, p_correct, p_total, p_passed, now())
  on conflict (user_id, block_id, part) do update set
    correct    = greatest(block_progress.correct, excluded.correct),
    total      = excluded.total,
    passed     = block_progress.passed or excluded.passed,
    updated_at = now();
$$;
revoke all on function submit_block_result(text, text, integer, integer, boolean) from public, anon;
grant execute on function submit_block_result(text, text, integer, integer, boolean) to authenticated;
