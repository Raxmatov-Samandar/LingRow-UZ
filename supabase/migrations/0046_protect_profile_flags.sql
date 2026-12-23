-- =============================================================================
-- 0046 — profiles.is_admin and profiles.plan can no longer be changed by the user.
--
-- The "profiles self update" policy lets people edit their own row, and that row
-- also holds is_admin (Dev Panel access) and plan (paid tariff). A signed-in user
-- could send {"is_admin": true} for their own row and become an administrator.
--
-- The trigger keeps both columns as they were when the change comes from a browser
-- or the app (roles anon / authenticated). Server functions, the service role and
-- the SQL editor run as other roles and still can change them. The other columns of
-- the same request are saved as before, so nothing in the site or the app breaks.
-- =============================================================================

create or replace function protect_profile_flags()
returns trigger
language plpgsql
set search_path = public as $$
begin
  if current_user in ('anon', 'authenticated') then
    if tg_op = 'INSERT' then
      new.is_admin := false;
      new.plan     := 'free';
    else
      new.is_admin := old.is_admin;
      new.plan     := old.plan;
    end if;
  end if;
  return new;
end $$;

drop trigger if exists profiles_protect_flags on profiles;
create trigger profiles_protect_flags
  before insert or update on profiles
  for each row execute function protect_profile_flags();
