-- =============================================================================
-- 0045 — Ochiq daraja testi (/daraja-testi) hisoblagichi.
--
--   Akkauntsiz odam ham test ishlaydi, shuning uchun nechta odam boshlagani, tugatgani, ulashgani va ro'yxatdan
--   o'tgani faqat kunlik umumiy son bo'lib yoziladi: kim ekani, IP yoki javoblari saqlanmaydi.
--   Dev Panel → Statistika'da ko'rinadi. Migratsiya qo'llanmasa test oddiy ishlaydi, faqat sonlar yig'ilmaydi.
-- =============================================================================

create table if not exists level_test_counts (
  day   date not null default current_date,
  event text not null check (event in ('shared_visit', 'start', 'finish', 'share', 'signup')),
  lang  text not null check (lang in ('uz', 'ru', 'en')),
  level text not null default '' check (level in ('', 'A1', 'A2', 'B1', 'B2', 'C1')),
  n     integer not null default 0,
  primary key (day, event, lang, level)
);
-- Siyosat yo'q: jadval faqat quyidagi funksiyalar orqali ishlaydi.
alter table level_test_counts enable row level security;

create or replace function count_level_test(p_event text, p_lang text, p_level text default '')
returns void
language sql security definer volatile
set search_path = public, extensions as $$
  insert into level_test_counts as c (event, lang, level, n) values (p_event, p_lang, coalesce(p_level, ''), 1)
  on conflict (day, event, lang, level) do update set n = c.n + 1;
$$;
revoke all on function count_level_test(text, text, text) from public;
grant execute on function count_level_test(text, text, text) to anon, authenticated;

-- Oxirgi 30 kun: hodisalar bo'yicha jami va chiqqan darajalar.
create or replace function admin_level_test_report()
returns jsonb
language plpgsql security definer stable
set search_path = public, extensions as $$
begin
  if not is_dev_admin() then raise exception 'forbidden'; end if;
  return jsonb_build_object(
    'events', coalesce((select jsonb_object_agg(event, n) from (
      select event, sum(n) as n from level_test_counts where day > current_date - 30 group by event) e), '{}'::jsonb),
    'levels', coalesce((select jsonb_object_agg(level, n) from (
      select level, sum(n) as n from level_test_counts where day > current_date - 30 and event = 'finish' group by level) l), '{}'::jsonb));
end;
$$;
revoke all on function admin_level_test_report() from public, anon;
grant execute on function admin_level_test_report() to authenticated;
