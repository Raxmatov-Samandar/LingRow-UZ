-- =============================================================================
-- DTM fanlari sahifalaridagi "Maktab darsliklari" (5–11-sinf).
-- Dev Panel → DTM orqali qo'shiladi: PDF (public bucket) yoki rasmiy manbaga havola.
-- Eski DTM PDF'lari faqat dev brauzerida (localStorage) saqlanardi va
-- foydalanuvchilarga ko'rinmasdi — bu jadval hamma uchun (0018 bilan bir xil yo'l).
-- =============================================================================

create table if not exists public.school_textbooks (
  id           uuid primary key default gen_random_uuid(),
  subject      text not null check (subject in ('math', 'english', 'native', 'history')),
  grade        smallint not null check (grade between 1 and 11),
  title        text not null check (char_length(btrim(title)) between 2 and 160),
  pdf_url      text,
  pdf_filename text,
  pdf_size     bigint,
  external_url text check (external_url is null or external_url ~ '^https://'),
  created_at   timestamptz not null default now(),
  check (pdf_url is not null or external_url is not null)
);
create index if not exists school_textbooks_subject_idx on public.school_textbooks (subject, grade);

alter table public.school_textbooks enable row level security;

drop policy if exists "school textbooks readable by authenticated" on public.school_textbooks;
create policy "school textbooks readable by authenticated"
  on public.school_textbooks for select
  using (auth.role() = 'authenticated');

drop policy if exists "school textbooks admin write" on public.school_textbooks;
create policy "school textbooks admin write"
  on public.school_textbooks for all
  using (is_dev_admin())
  with check (is_dev_admin());

insert into storage.buckets (id, name, public)
values ('school-textbooks', 'school-textbooks', true)
on conflict (id) do nothing;

drop policy if exists "school textbooks bucket public read" on storage.objects;
create policy "school textbooks bucket public read"
  on storage.objects for select
  using (bucket_id = 'school-textbooks');

drop policy if exists "school textbooks bucket admin write" on storage.objects;
create policy "school textbooks bucket admin write"
  on storage.objects for insert
  with check (bucket_id = 'school-textbooks' and is_dev_admin());

drop policy if exists "school textbooks bucket admin delete" on storage.objects;
create policy "school textbooks bucket admin delete"
  on storage.objects for delete
  using (bucket_id = 'school-textbooks' and is_dev_admin());
