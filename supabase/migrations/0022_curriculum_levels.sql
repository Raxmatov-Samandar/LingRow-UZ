-- =============================================================================
-- Curriculum levels: Beginner (A1) -> Elementary (A2) -> Intermediate (B1-B2)
-- -> Advanced (C1). "mastery" is retired: its lessons and profiles move to
-- "advanced". The enum value itself stays (Postgres cannot drop enum values
-- without rebuilding the type), but nothing should write it any more.
-- =============================================================================

alter type lesson_level add value if not exists 'elementary' before 'intermediate';

update lessons set level = 'advanced' where level = 'mastery';

update profiles set level = 'advanced' where level = 'mastery';
alter table profiles drop constraint if exists profiles_level_check;
alter table profiles add constraint profiles_level_check
  check (level in ('beginner', 'elementary', 'intermediate', 'advanced'));
