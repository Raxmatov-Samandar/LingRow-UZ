-- =============================================================================
-- Ro'yxatdan o'tishda "Database error saving new user" (2026-12-10).
--
-- Ilova "Yosh (ixtiyoriy)" maydonini tekshirmay yuboradi; profiles.age da
-- CHECK (age between 6 and 120) bor. Foydalanuvchi tug'ilgan yilini (2008) yoki
-- 5 kabi qiymat yozsa, handle_new_user() dagi INSERT yiqiladi va GoTrue butun
-- ro'yxatdan o'tishni bekor qiladi.
--
-- Endi: yosh faqat 6..120 oralig'ida va son bo'lsa yoziladi, aks holda NULL.
-- Noma'lum rol — 'student'. Ism bo'sh bo'lsa — email boshi.
-- =============================================================================

create or replace function handle_new_user()
returns trigger
language plpgsql security definer
set search_path = public, extensions
as $$
declare
  meta jsonb := coalesce(new.raw_user_meta_data, '{}'::jsonb);
  v_age int;
  v_role user_role := 'student';
begin
  if coalesce(meta->>'age', '') ~ '^\s*\d{1,3}\s*$' then
    v_age := trim(meta->>'age')::int;
    if v_age < 6 or v_age > 120 then v_age := null; end if;
  end if;

  if meta->>'role' in ('student', 'adult', 'dtm', 'parent') then
    v_role := (meta->>'role')::user_role;
  end if;

  insert into profiles (id, name, email, phone, role, age)
  values (
    new.id,
    coalesce(nullif(trim(meta->>'name'), ''), split_part(new.email, '@', 1), 'New user'),
    new.email,
    new.phone,
    v_role,
    v_age
  )
  on conflict (id) do nothing;

  insert into progress (user_id) values (new.id) on conflict do nothing;

  if v_role = 'parent' then
    insert into parent_profiles (user_id, phone) values (new.id, new.phone)
    on conflict do nothing;
  end if;

  return new;
end $$;
