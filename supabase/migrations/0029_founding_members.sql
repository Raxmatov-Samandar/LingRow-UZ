-- =============================================================================
-- "Birinchi a'zo" badge: the first 100 people on the app waitlist (0028).
--   app_waitlist.founding — has one of the 100 places (given at sign-up; a deleted
--                           row frees its place for the next person who signs up).
--   app_waitlist.user_id, badge_at — the account that received the badge, and when.
--   claim_founding_badge() — called by the app. Gives the badge when the caller's
--                            confirmed account email has a place; true = has it.
-- Dev Panel → Waitlist lists the badge holders: they get 1 free month of Premium
-- when Premium launches.
-- =============================================================================

alter table app_waitlist add column if not exists founding boolean not null default false;
alter table app_waitlist add column if not exists user_id uuid unique references auth.users (id) on delete set null;
alter table app_waitlist add column if not exists badge_at timestamptz;

-- People who signed up before this migration (only on the first run).
update app_waitlist set founding = true
where not exists (select 1 from app_waitlist where founding)
  and id in (select id from app_waitlist order by created_at, id limit 100);

create or replace function join_waitlist(
  p_name text, p_email text, p_goal text,
  p_wants_test boolean default false, p_lang text default 'uz', p_source text default null
) returns void
language plpgsql security definer
set search_path = public as $$
declare
  v_email text := lower(trim(p_email));
  v_name  text := left(trim(p_name), 80);
begin
  if v_email is null or char_length(v_email) > 254
     or v_email !~ '^[^@[:space:],;<>"]+@[^@[:space:],;<>"]+\.[^@[:space:],;<>".]{2,}$' then
    raise exception 'invalid_email' using errcode = '22023';
  end if;
  if coalesce(v_name, '') = '' then
    raise exception 'invalid_name' using errcode = '22023';
  end if;
  -- One sign-up at a time, so two people cannot both take the 100th place.
  perform pg_advisory_xact_lock(hashtext('app_waitlist'));
  -- Crude flood guard: a script cannot fill the table.
  if (select count(*) from app_waitlist where created_at > now() - interval '1 hour') >= 300 then
    raise exception 'too_many' using errcode = '54000';
  end if;

  insert into app_waitlist as w (email, name, goal, wants_test, lang, source, founding)
  values (
    v_email, v_name,
    case when p_goal in ('ielts', 'dtm', 'general') then p_goal else 'general' end,
    coalesce(p_wants_test, false),
    case when p_lang in ('uz', 'ru', 'en') then p_lang else 'uz' end,
    nullif(left(trim(p_source), 40), ''),
    (select count(*) from app_waitlist where founding) < 100
  )
  on conflict (email) do update
    set wants_test = w.wants_test or excluded.wants_test;
end;
$$;

create or replace function claim_founding_badge()
returns boolean
language plpgsql security definer
set search_path = public as $$
begin
  if auth.uid() is null then return false; end if;
  -- Already received: stays with the account even if its email changes later.
  if exists (select 1 from app_waitlist where user_id = auth.uid() and founding) then return true; end if;

  update app_waitlist w
     set user_id = u.id, badge_at = coalesce(w.badge_at, now())
    from auth.users u
   where u.id = auth.uid()
     and u.email_confirmed_at is not null
     and w.email = lower(u.email)
     and w.founding
     and w.user_id is null;
  return found;
end;
$$;
revoke all on function claim_founding_badge() from public, anon;
grant execute on function claim_founding_badge() to authenticated;
