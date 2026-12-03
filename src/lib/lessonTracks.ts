import type { IeltsSkill, LessonDetail, LessonTrack } from '@/types';

export const LESSON_TRACKS: LessonTrack[] = ['grammar', 'ielts'];
export const IELTS_SKILLS: IeltsSkill[] = ['reading', 'listening', 'speaking', 'writing'];

/** Section a lesson belongs to. Rows published before `track` existed are
 *  guessed: curriculum-block lessons are grammar, reading/speaking/writing
 *  lessons are IELTS, everything else grammar. */
export function lessonTrack(l: LessonDetail): LessonTrack {
  if (l.track) return l.track;
  if (l.skill) return 'ielts';
  if (l.blockId) return 'grammar';
  return l.kind === 'reading' || l.kind === 'speaking' || l.kind === 'writing' ? 'ielts' : 'grammar';
}

/** IELTS skill of a lesson; videos without one count as listening. */
export function lessonSkill(l: LessonDetail): IeltsSkill {
  if (l.skill) return l.skill;
  return l.kind === 'reading' || l.kind === 'speaking' || l.kind === 'writing' ? l.kind : 'listening';
}
