import type { LessonDetail } from '@/types';
import type { LessonQuestion } from '@/components/lesson/LessonQuiz';
import data from '@/data/lessonQuiz.json';

export interface LessonQuizSet { block: string; title: string; rule: string; questions: LessonQuestion[]; }

const SETS = data as LessonQuizSet[];
/** Titles are typed by hand in the Dev Panel: ignore case, spacing and apostrophe style. */
const norm = (s: string) => s.toLowerCase().replace(/[\u2018\u2019\u02BB\u02BC`]/g, "'").replace(/\s+/g, ' ').trim();

/** The mini-test written for a video lesson (scripts/lessons), if there is one. */
export function findLessonQuiz(lesson: LessonDetail): LessonQuizSet | undefined {
  const title = norm(lesson.title);
  return SETS.find(s => norm(s.title) === title && (!lesson.blockId || s.block === lesson.blockId));
}
