import type { LessonDetail } from '@/types';
import type { LessonQuestion } from '@/components/lesson/LessonQuiz';
import data from '@/data/lessonQuiz.json';

export interface LessonQuizSet { id: string; block: string; title: string; rule: string; questions: LessonQuestion[]; }

/** Words and phrases of one video lesson, shown beside and under the player. */
export interface LessonPractice {
  words:   { word: string; ipa: string; uz: string; ru: string; defEn: string; defUz: string }[];
  phrases: { en: string; uz: string }[];
}

/** Loaded on demand: ~200 KB for all lessons. */
export async function loadLessonPractice(id: string): Promise<LessonPractice | null> {
  const data = (await import('@/data/lessonPractice.json')).default as unknown as {
    lessons: Record<string, { words: string[]; phrases: [string, string][] }>;
    words:   Record<string, Omit<LessonPractice['words'][number], 'word'>>;
  };
  const p = data.lessons[id];
  return p ? { words: p.words.map(word => ({ word, ...data.words[word] })), phrases: p.phrases.map(([en, uz]) => ({ en, uz })) } : null;
}

const SETS = data as LessonQuizSet[];
/** Titles are typed by hand in the Dev Panel: ignore case, spacing and apostrophe style. */
const norm = (s: string) => s.toLowerCase().replace(/[\u2018\u2019\u02BB\u02BC`]/g, "'").replace(/\s+/g, ' ').trim();

/** The mini-test written for a video lesson (scripts/lessons), if there is one. */
export function findLessonQuiz(lesson: LessonDetail): LessonQuizSet | undefined {
  const title = norm(lesson.title);
  return SETS.find(s => norm(s.title) === title && (!lesson.blockId || s.block === lesson.blockId));
}
