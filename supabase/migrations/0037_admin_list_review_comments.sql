-- Dev Panel → Reviews → Izohlar: hamma izohlar muallif ismi va qaysi fikrga yozilgani bilan.
-- profiles RLS adminga boshqalarning ismini bermaydi — shuning uchun security definer,
-- faqat is_dev_admin(). Yashirish/o'chirish — review_comments policy'lari orqali (0036).
create or replace function public.admin_list_review_comments()
returns table (
  id uuid,
  review_id uuid,
  review_body text,
  name text,
  body text,
  hidden boolean,
  created_at timestamptz
)
language plpgsql
stable
security definer
set search_path = public
as $$
begin
  if not is_dev_admin() then
    raise exception 'forbidden';
  end if;
  return query
    select c.id, c.review_id, r.body, p.name, c.body, c.hidden, c.created_at
      from review_comments c
      join app_reviews r on r.id = c.review_id
      left join profiles p on p.id = c.user_id
     order by c.created_at desc;
end;
$$;

revoke all on function public.admin_list_review_comments() from public, anon;
grant execute on function public.admin_list_review_comments() to authenticated;
