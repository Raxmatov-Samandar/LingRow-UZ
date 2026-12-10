-- Fikr sahifasi (/r/:id) tugmalari: yurak (like) va izohlar.
-- Like — akkauntsiz ham (QR skanerlagan har kim): brauzerdagi tasodifiy qurilma
-- identifikatori bilan, bitta qurilmadan bitta. Izoh — faqat akkaunt bilan.
-- Jadvallarga to'g'ridan-to'g'ri kirish yo'q: hammasi security definer funksiyalar orqali.

create table if not exists public.review_likes (
  review_id uuid not null references public.app_reviews(id) on delete cascade,
  device text not null check (char_length(device) between 16 and 64),
  created_at timestamptz not null default now(),
  primary key (review_id, device)
);
alter table public.review_likes enable row level security;
revoke all on public.review_likes from anon, authenticated;

create table if not exists public.review_comments (
  id uuid primary key default gen_random_uuid(),
  review_id uuid not null references public.app_reviews(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  body text not null check (char_length(btrim(body)) between 1 and 300),
  hidden boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists review_comments_review_idx on public.review_comments (review_id, created_at);
create index if not exists review_comments_user_idx on public.review_comments (user_id, created_at desc);
alter table public.review_comments enable row level security;
revoke all on public.review_comments from anon;

drop policy if exists "review comments delete own or admin" on public.review_comments;
create policy "review comments delete own or admin" on public.review_comments
  for delete to authenticated using (user_id = auth.uid() or is_dev_admin());
drop policy if exists "review comments admin select" on public.review_comments;
create policy "review comments admin select" on public.review_comments
  for select to authenticated using (user_id = auth.uid() or is_dev_admin());
drop policy if exists "review comments admin update" on public.review_comments;
create policy "review comments admin update" on public.review_comments
  for update to authenticated using (is_dev_admin()) with check (is_dev_admin());

-- Like soni, shu qurilma bosganmi, izohlar soni.
create or replace function public.get_review_social(p_id uuid, p_device text)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  select jsonb_build_object(
    'likes',    (select count(*) from review_likes where review_id = p_id),
    'liked',    exists (select 1 from review_likes where review_id = p_id and device = p_device),
    'comments', (select count(*) from review_comments where review_id = p_id and not hidden)
  )
  where exists (select 1 from app_reviews where id = p_id and not hidden);
$$;

-- Yurakni bosish / qaytarish. Natija: {liked, likes}.
create or replace function public.toggle_review_like(p_id uuid, p_device text)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_liked boolean;
begin
  if p_device is null or char_length(p_device) not between 16 and 64 then
    raise exception 'invalid_device';
  end if;
  if not exists (select 1 from app_reviews where id = p_id and not hidden) then
    raise exception 'not_found';
  end if;
  delete from review_likes where review_id = p_id and device = p_device;
  if found then
    v_liked := false;
  else
    insert into review_likes (review_id, device) values (p_id, p_device);
    v_liked := true;
  end if;
  return jsonb_build_object(
    'liked', v_liked,
    'likes', (select count(*) from review_likes where review_id = p_id)
  );
end;
$$;

-- Izohlar ro'yxati: ism (birinchi so'z), matn, sana, mine — o'zimnikimi.
create or replace function public.get_review_comments(p_id uuid)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'id', c.id,
           'name', coalesce(nullif(split_part(btrim(p.name), ' ', 1), ''), 'LingRow'),
           'body', c.body,
           'created_at', c.created_at,
           'mine', c.user_id = auth.uid()
         ) order by c.created_at), '[]'::jsonb)
    from review_comments c
    join profiles p on p.id = c.user_id
   where c.review_id = p_id and not c.hidden
     and exists (select 1 from app_reviews where id = p_id and not hidden);
$$;

-- Izoh qo'shish (akkaunt kerak, kuniga 20 tagacha).
create or replace function public.add_review_comment(p_id uuid, p_body text)
returns uuid
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_body text := btrim(coalesce(p_body, ''));
  v_id uuid;
begin
  if v_uid is null then raise exception 'not_authenticated'; end if;
  if char_length(v_body) not between 1 and 300 then raise exception 'invalid_body'; end if;
  if not exists (select 1 from app_reviews where id = p_id and not hidden) then
    raise exception 'not_found';
  end if;
  if (select count(*) from review_comments
       where user_id = v_uid and created_at > now() - interval '1 day') >= 20 then
    raise exception 'too_many';
  end if;
  insert into review_comments (review_id, user_id, body) values (p_id, v_uid, v_body)
  returning id into v_id;
  return v_id;
end;
$$;

revoke all on function public.get_review_social(uuid, text) from public;
revoke all on function public.toggle_review_like(uuid, text) from public;
revoke all on function public.get_review_comments(uuid) from public;
revoke all on function public.add_review_comment(uuid, text) from public, anon;
grant execute on function public.get_review_social(uuid, text) to anon, authenticated;
grant execute on function public.toggle_review_like(uuid, text) to anon, authenticated;
grant execute on function public.get_review_comments(uuid) to anon, authenticated;
grant execute on function public.add_review_comment(uuid, text) to authenticated;
