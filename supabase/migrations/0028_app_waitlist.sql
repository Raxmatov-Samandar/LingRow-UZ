-- =============================================================================
-- Android app waitlist (public page /app).
--   app_waitlist     — one row per email. Visitors cannot read or write it.
--   join_waitlist()  — the only way in, callable without an account. It gives the
--                      same answer for new and known emails, so it cannot be used
--                      to check whether someone signed up, and a repeat sign-up
--                      never overwrites the first name / goal.
-- Admins (is_dev_admin) read, mark as invited and delete rows in the Dev Panel.
-- =============================================================================

create table if not exists app_waitlist (
  id          uuid primary key default gen_random_uuid(),
  email       text not null unique check (email = lower(email) and char_length(email) <= 254),
  name        text not null check (char_length(name) between 1 and 80),
  goal        text not null check (goal in ('ielts', 'dtm', 'general')),
  wants_test  boolean not null default false,
  lang        text not null default 'uz' check (lang in ('uz', 'ru', 'en')),
  source      text check (char_length(source) <= 40),
  invited_at  timestamptz,
  created_at  timestamptz not null default now()
);
create index if not exists app_waitlist_created_idx on app_waitlist (created_at desc);

alter table app_waitlist enable row level security;
revoke all on app_waitlist from anon;

drop policy if exists "admins manage waitlist" on app_waitlist;
create policy "admins manage waitlist" on app_waitlist
  for all to authenticated
  using (is_dev_admin())
  with check (is_dev_admin());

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
  -- Crude flood guard: a script cannot fill the table.
  if (select count(*) from app_waitlist where created_at > now() - interval '1 hour') >= 300 then
    raise exception 'too_many' using errcode = '54000';
  end if;

  insert into app_waitlist as w (email, name, goal, wants_test, lang, source)
  values (
    v_email, v_name,
    case when p_goal in ('ielts', 'dtm', 'general') then p_goal else 'general' end,
    coalesce(p_wants_test, false),
    case when p_lang in ('uz', 'ru', 'en') then p_lang else 'uz' end,
    nullif(left(trim(p_source), 40), '')
  )
  on conflict (email) do update
    set wants_test = w.wants_test or excluded.wants_test;
end;
$$;
revoke all on function join_waitlist(text, text, text, boolean, text, text) from public;
grant execute on function join_waitlist(text, text, text, boolean, text, text) to anon, authenticated;
