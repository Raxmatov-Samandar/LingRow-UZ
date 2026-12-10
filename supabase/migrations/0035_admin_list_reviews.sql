-- Dev Panel → Fikrlar: hamma fikrlar muallif ismi bilan.
-- profiles RLS adminga boshqalarning ismini bermaydi, shuning uchun security definer
-- funksiya; faqat is_dev_admin() uchun ishlaydi.
create or replace function public.admin_list_reviews()
returns table (
  id uuid,
  user_id uuid,
  name text,
  rating smallint,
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
    select r.id, r.user_id, p.name, r.rating, r.body, r.hidden, r.created_at
      from app_reviews r
      left join profiles p on p.id = r.user_id
     order by r.created_at desc;
end;
$$;

revoke all on function public.admin_list_reviews() from public, anon;
grant execute on function public.admin_list_reviews() to authenticated;
