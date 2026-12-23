-- =============================================================================
-- 0044 — O'quvchi modelining ikki yangi qo'llanishi.
--
--   1) child_learning — ota-ona sahifasidagi "O'zlashtirish" kartasi: ulangan farzandning mavzulari, so'zlari va
--      Reading/Listening darajasi. word_memory (0041) faqat egasiga ochiq, shuning uchun ota-ona uni shu funksiya
--      orqali, faqat umumlashtirilgan holda o'qiydi (so'zlarning o'zi berilmaydi — faqat soni).
--
--   2) Savol qiyinligi: har o'quvchining har savolga BIRINCHI javobi va model kutgan ehtimol yoziladi; yig'indisidan
--      savol kutilganidan qancha qiyin yoki oson ekani chiqadi. Javob kam bo'lsa tuzatish nolga yaqin (±0 dan
--      boshlanadi), shuning uchun foydalanuvchi kam paytda ham zarari yo'q. Dev Panel → Savollar kutilganidan ancha
--      yomon natijali savollarni ko'rsatadi: odatda bu noto'g'ri kalit yoki ikki ma'noli savol.
--
--   Migratsiya qo'llanmasa sayt va ilova oddiy ishlaydi: karta ko'rinmaydi, qiyinlik tuzatishi nol bo'ladi.
-- =============================================================================

-- ── 1. Ota-onaga farzandning o'zlashtirishi ──────────────────────────────────

create or replace function child_learning(p_child uuid)
returns jsonb
language plpgsql security definer stable
set search_path = public, extensions as $$
begin
  if auth.uid() is null or not is_parent_of(p_child) then
    raise exception 'forbidden';
  end if;
  return (
    select jsonb_build_object(
      'role', p.role, 'goal', p.goal, 'level', p.level,
      -- {"beg-04": [ehtimol × 100, oxirgi javob (ms), javoblar soni], …}
      'skills', coalesce((
        select jsonb_object_agg(substr(m.word, 8), jsonb_build_array(m.stability, round(extract(epoch from m.reviewed_at) * 1000)::bigint, m.reps))
        from word_memory m where m.user_id = p.id and starts_with(m.word, '#skill:')), '{}'::jsonb),
      -- {"reading": [(bilim + 10) × 100, 1 + 3 × noaniqlik, oxirgi javob (ms), javoblar, IELTS javoblari], …}
      'texts', coalesce((
        select jsonb_object_agg(substr(m.word, 7), jsonb_build_array(m.stability, m.difficulty, round(extract(epoch from m.reviewed_at) * 1000)::bigint, m.reps, m.lapses))
        from word_memory m where m.user_id = p.id and starts_with(m.word, '#text:')), '{}'::jsonb),
      'words', (
        select jsonb_build_object(
          'total', count(*),
          'due',   count(*) filter (where m.reviewed_at + m.stability * interval '1 day' <= now()),
          'week',  count(*) filter (where m.reviewed_at > now() - interval '7 days'))
        from word_memory m where m.user_id = p.id and not starts_with(m.word, '#')),
      'mistakes', (
        select count(*) from word_memory m
        where m.user_id = p.id and starts_with(m.word, '#ex:') and m.lapses > 0 and m.stability <= 21))
    from profiles p where p.id = p_child);
end;
$$;
revoke all on function child_learning(uuid) from public, anon;
grant execute on function child_learning(uuid) to authenticated;

-- ── 2. Savol qiyinligi ───────────────────────────────────────────────────────

create table if not exists question_answers (
  user_id    uuid not null references profiles(id) on delete cascade,
  item       text not null check (length(item) between 3 and 80),
  ok         boolean not null,
  expected   real not null check (expected between 0 and 1),
  created_at timestamptz not null default now(),
  primary key (user_id, item)
);
-- Yig'indi: javoblar, to'g'rilari, kutilgan to'g'ri javoblar va shu javoblar beradigan aniqlik (Σ p(1−p)).
create table if not exists question_stats (
  item     text primary key,
  n        integer not null default 0,
  ok       integer not null default 0,
  expected double precision not null default 0,
  info     double precision not null default 0
);
-- Siyosat yo'q: ikkala jadval faqat quyidagi funksiyalar orqali ishlaydi.
alter table question_answers enable row level security;
alter table question_stats   enable row level security;

-- p_rows: {"#ex:beg-01:abc": [1, 0.62], …} — to'g'rimi va kutilgan ehtimol, ko'pi bilan 200 ta.
-- Bitta o'quvchidan har savolga faqat birinchi javob hisobga olinadi.
create or replace function save_question_answers(p_rows jsonb)
returns void
language plpgsql security definer volatile
set search_path = public, extensions as $$
begin
  if auth.uid() is null then raise exception 'forbidden'; end if;
  if (select count(*) from jsonb_object_keys(p_rows)) > 200 then raise exception 'too many rows'; end if;
  if (select count(*) from question_answers where user_id = auth.uid()) > 20000 then return; end if;
  with fresh as (
    insert into question_answers as a (user_id, item, ok, expected)
    select auth.uid(), key, (value->>0)::integer = 1, least(0.98, greatest(0.02, (value->>1)::real))
    from jsonb_each(p_rows)
    where key ~ '^#(ex|place|exam|dna|dtm|rl):.' and length(key) <= 80
    on conflict do nothing
    returning a.item, a.ok, a.expected
  )
  insert into question_stats as s (item, n, ok, expected, info)
  select f.item, 1, f.ok::integer, f.expected, f.expected * (1 - f.expected) from fresh f order by f.item
  on conflict (item) do update set
    n = s.n + 1, ok = s.ok + excluded.ok, expected = s.expected + excluded.expected, info = s.info + excluded.info;
end;
$$;
revoke all on function save_question_answers(jsonb) from public, anon;
grant execute on function save_question_answers(jsonb) to authenticated;

-- Har savolning tuzatishi (logit; musbat — kutilganidan qiyin). Butun mavzuga xos siljish (modelning o'z xatosi)
-- ayirib tashlanadi, qolgani nolga tortiladi: prior dispersiyasi 0,5 (Σ p(1−p) ga 2 qo'shiladi).
create or replace function question_offsets()
returns table (item text, n integer, ok integer, expected double precision, harder double precision, z double precision)
language sql security definer stable
set search_path = public, extensions as $$
  with g as (
    select s.*, sum(s.expected - s.ok) over w / nullif(sum(s.info) over w, 0) as bias
    from question_stats s
    window w as (partition by regexp_replace(s.item, '[:-][^:-]*$', ''))
  )
  select g.item, g.n, g.ok, g.expected,
         greatest(-2, least(2, (g.expected - g.ok - coalesce(g.bias, 0) * g.info) / (g.info + 2))),
         -- shu mavzuning boshqa savollariga nisbatan necha standart og'ish yaxshi (+) yoki yomon (−)
         (g.ok - g.expected + coalesce(g.bias, 0) * g.info) / sqrt(nullif(g.info, 0))
  from g;
$$;
revoke all on function question_offsets() from public, anon, authenticated;

create or replace function question_difficulty()
returns jsonb
language sql security definer stable
set search_path = public, extensions as $$
  select coalesce(jsonb_object_agg(item, round(harder::numeric, 2)), '{}'::jsonb)
  from question_offsets() where n >= 5 and abs(harder) >= 0.1;
$$;
revoke all on function question_difficulty() from public, anon;
grant execute on function question_difficulty() to authenticated;

-- Dev Panel: umumiy sonlar va shubhali savollar (kutilganidan sezilarli yomon natija).
create or replace function admin_question_report()
returns jsonb
language plpgsql security definer stable
set search_path = public, extensions as $$
begin
  if not is_dev_admin() then raise exception 'forbidden'; end if;
  return jsonb_build_object(
    'answers', (select count(*) from question_answers),
    'learners', (select count(distinct user_id) from question_answers),
    'items', (select count(*) from question_stats),
    'measured', (select count(*) from question_stats where n >= 5),
    'rows', coalesce((
      select jsonb_agg(jsonb_build_object('item', r.item, 'n', r.n, 'ok', r.ok, 'expected', round(r.expected::numeric, 1), 'z', round(r.z::numeric, 1)) order by r.z)
      from (
        select o.* from question_offsets() o where o.n >= 5 and o.z <= -2 order by o.z limit 40
      ) r), '[]'::jsonb));
end;
$$;
revoke all on function admin_question_report() from public, anon;
grant execute on function admin_question_report() to authenticated;
