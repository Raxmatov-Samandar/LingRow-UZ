-- =============================================================================
-- Sayt bo'yicha umumiy sozlamalar (kalit → JSON qiymat). Birinchi kalit:
--   login_scene — kirish sahifasi manzarasi: "auto" (joriy faslga qarab) yoki
--   "spring" | "summer" | "autumn" | "winter" | "new-year".
-- Yangi yil manzarasi avtomatik yoqilmaydi — egasi Dev Panel'dan qo'lda yoqadi.
--
-- O'qish hammaga ochiq (login sahifasi kirishdan oldin o'qiydi, anon ham),
-- yozish faqat is_dev_admin() (0014) uchun.
-- =============================================================================

create table if not exists site_settings (
  key        text primary key,
  value      jsonb not null,
  updated_at timestamptz not null default now()
);

alter table site_settings enable row level security;

create policy "site settings readable"
  on site_settings for select
  to anon, authenticated
  using (true);

create policy "site settings admin write"
  on site_settings for all
  to authenticated
  using (is_dev_admin())
  with check (is_dev_admin());

insert into site_settings (key, value) values ('login_scene', '"auto"')
on conflict (key) do nothing;
