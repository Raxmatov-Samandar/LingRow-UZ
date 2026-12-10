-- =============================================================================
-- Foydalanuvchi fikrlari (ilova → Profil → "Fikr bildirish").
--   app_reviews     — har bir fikr: baho (1–5) va matn. Egasi o'zinikini ko'radi va o'chiradi.
--   submit_review() — yozishning yagona yo'li (kuniga 5 tadan ko'p emas).
--   get_review()    — ochiq: QR / havola orqali ling-row.uz/r/<id> sahifasi o'qiydi.
--                     Faqat ism (birinchi so'z), avatar, baho, matn, sana va fikrlar soni qaytadi —
--                     email, user_id va boshqa ma'lumot chiqmaydi.
-- Adminlar (is_dev_admin) fikrni yashirishi (hidden) yoki o'chirishi mumkin.
-- =============================================================================

create table if not exists app_reviews (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references profiles(id) on delete cascade,
  rating      smallint not null check (rating between 1 and 5),
  body        text not null check (char_length(btrim(body)) between 10 and 600),
  hidden      boolean not null default false,
  created_at  timestamptz not null default now()
);
create index if not exists app_reviews_user_idx on app_reviews (user_id, created_at desc);

alter table app_reviews enable row level security;
revoke all on app_reviews from anon;

drop policy if exists "own reviews read" on app_reviews;
create policy "own reviews read" on app_reviews
  for select to authenticated using (user_id = auth.uid() or is_dev_admin());

drop policy if exists "own reviews delete" on app_reviews;
create policy "own reviews delete" on app_reviews
  for delete to authenticated using (user_id = auth.uid() or is_dev_admin());

drop policy if exists "admins update reviews" on app_reviews;
create policy "admins update reviews" on app_reviews
  for update to authenticated using (is_dev_admin()) with check (is_dev_admin());

create or replace function submit_review(p_rating int, p_body text)
returns uuid
language plpgsql security definer
set search_path = public as $$
declare
  v_id   uuid;
  v_body text := btrim(coalesce(p_body, ''));
begin
  if auth.uid() is null then
    raise exception 'not_authenticated' using errcode = '42501';
  end if;
  if p_rating is null or p_rating < 1 or p_rating > 5 then
    raise exception 'invalid_rating' using errcode = '22023';
  end if;
  if char_length(v_body) < 10 or char_length(v_body) > 600 then
    raise exception 'invalid_body' using errcode = '22023';
  end if;
  if (select count(*) from app_reviews
      where user_id = auth.uid() and created_at > now() - interval '1 day') >= 5 then
    raise exception 'too_many' using errcode = '54000';
  end if;

  insert into app_reviews (user_id, rating, body)
  values (auth.uid(), p_rating, v_body)
  returning id into v_id;
  return v_id;
end $$;

create or replace function get_review(p_id uuid)
returns jsonb
language sql stable security definer
set search_path = public as $$
  select jsonb_build_object(
    'id',         r.id,
    'name',       coalesce(nullif(split_part(btrim(p.name), ' ', 1), ''), 'LingRow'),
    'avatar_url', p.avatar_url,
    'rating',     r.rating,
    'body',       r.body,
    'created_at', r.created_at,
    'reviews',    (select count(*) from app_reviews x where x.user_id = r.user_id and not x.hidden)
  )
  from app_reviews r
  join profiles p on p.id = r.user_id
  where r.id = p_id and not r.hidden;
$$;

revoke all on function submit_review(int, text) from public, anon;
grant execute on function submit_review(int, text) to authenticated;
grant execute on function get_review(uuid) to anon, authenticated;
