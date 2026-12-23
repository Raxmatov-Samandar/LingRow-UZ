-- =============================================================================
-- 0041 — So'zlar xotirasi (takrorlash, "Bilim daraxti").
--
--   Ilova har so'zning xotira holatini (FSRS-5: barqarorlik va qiyinlik) avval telefonda
--   saqlaydi, keyin shu jadvalga yozadi: telefon almashsa yoki ilova o'chirilsa ham daraxt
--   yo'qolmaydi. Bitta so'zda oxirgi takrorlangan holat qoladi.
--
--   Eski user_vocab (0001) lug'atning serverdagi id'lariga bog'langan va ilova so'zlariga
--   mos kelmaydi, shuning uchun alohida jadval. Migratsiya qo'llanmasa ilova oddiy ishlaydi,
--   faqat so'zlar shu telefonda qoladi.
-- =============================================================================

create table if not exists word_memory (
  user_id     uuid not null references profiles(id) on delete cascade,
  word        text not null check (length(word) between 1 and 80),
  stability   real not null check (stability > 0 and stability <= 4000),
  difficulty  real not null check (difficulty between 1 and 10),
  reviewed_at timestamptz not null,
  reps        integer not null default 1 check (reps >= 0),
  lapses      integer not null default 0 check (lapses >= 0),
  primary key (user_id, word)
);

alter table word_memory enable row level security;

drop policy if exists word_memory_select_own on word_memory;
create policy word_memory_select_own on word_memory
  for select to authenticated using (user_id = auth.uid());

drop policy if exists word_memory_insert_own on word_memory;
create policy word_memory_insert_own on word_memory
  for insert to authenticated with check (user_id = auth.uid());

drop policy if exists word_memory_update_own on word_memory;
create policy word_memory_update_own on word_memory
  for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());

-- Hammasi bitta so'rovda: {"journey": [barqarorlik, qiyinlik, vaqt_ms, takrorlar, unutishlar], …}
create or replace function my_word_memory()
returns jsonb
language sql security invoker stable
set search_path = public, extensions as $$
  select coalesce(jsonb_object_agg(word, jsonb_build_array(
    stability, difficulty, round(extract(epoch from reviewed_at) * 1000)::bigint, reps, lapses)), '{}'::jsonb)
  from word_memory where user_id = auth.uid();
$$;
revoke all on function my_word_memory() from public, anon;
grant execute on function my_word_memory() to authenticated;

-- p_rows — o'sha ko'rinishda, ko'pi bilan 500 so'z. Eskiroq holat yangisini bosib ketmaydi;
-- kelajakdagi vaqt (telefon soati noto'g'ri) hozirgi vaqtga tushiriladi.
create or replace function save_word_memory(p_rows jsonb)
returns void
language plpgsql security invoker volatile
set search_path = public, extensions as $$
begin
  if (select count(*) from jsonb_object_keys(p_rows)) > 500 then
    raise exception 'too many rows';
  end if;
  insert into word_memory (user_id, word, stability, difficulty, reviewed_at, reps, lapses)
  select auth.uid(), key, (value->>0)::real, (value->>1)::real,
         least(to_timestamp((value->>2)::double precision / 1000), now()),
         (value->>3)::integer, (value->>4)::integer
  from jsonb_each(p_rows)
  on conflict (user_id, word) do update set
    stability = excluded.stability, difficulty = excluded.difficulty, reviewed_at = excluded.reviewed_at,
    reps = excluded.reps, lapses = excluded.lapses
  where excluded.reviewed_at > word_memory.reviewed_at;
end;
$$;
revoke all on function save_word_memory(jsonb) from public, anon;
grant execute on function save_word_memory(jsonb) to authenticated;
