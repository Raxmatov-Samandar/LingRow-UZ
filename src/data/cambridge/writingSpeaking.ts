// =============================================================================
// Cambridge IELTS 10–19 (Academic) — Writing + Speaking, 4 tests per book.
// Text OCR'd from the book pages and hand-checked; Task 1 charts are cropped
// page images in /public/cambridge/writing/. Data: writing-speaking.json.
// The older Cambridge 18 General Training Test 1 (letter) stays available too.
// =============================================================================
import raw from './writing-speaking.json';
import { WRITING_TEST, type WritingTest } from '@/data/writing/cambridge18-test1';
import { SPEAKING_TEST, type SpeakingTest } from '@/data/speaking/test1';

interface RawTest {
  book: number;
  test: number;
  writing: {
    task1: { title: string; prompt: string; image: string };
    task2: { title: string; prompt: string; hint: string };
  };
  speaking: {
    part1: { topic: string; questions: string[] };
    part2: { cueCard: string; bullets: string[]; closing: string };
    part3: { theme: string; questions: string[] }[];
  };
}

export interface CambridgeEntry<T> {
  book: string;      // selector label, e.g. "Cambridge IELTS 16"
  label: string;     // "Test 1"
  test: T;
}

const TESTS = (raw as RawTest[]).slice().sort((a, b) => b.book - a.book || a.test - b.test);
const bookLabel = (n: number) => `Cambridge IELTS ${n}`;

export const WRITING_TESTS: CambridgeEntry<WritingTest>[] = [
  ...TESTS.map(r => ({
    book: bookLabel(r.book),
    label: `Test ${r.test}`,
    test: {
      id: `camb${r.book}-ac-test${r.test}-writing`,
      source: `Cambridge IELTS ${r.book} — Academic — Test ${r.test} — Writing`,
      durationMin: 60,
      tasks: [
        { taskNum: 1 as const, durationMin: 20, minWords: 150, title: r.writing.task1.title,
          prompt: r.writing.task1.prompt, image: r.writing.task1.image },
        { taskNum: 2 as const, durationMin: 40, minWords: 250, title: r.writing.task2.title,
          prompt: r.writing.task2.prompt, hints: [r.writing.task2.hint] },
      ],
    },
  })),
  { book: 'Cambridge IELTS 18 — General Training', label: 'Test 1', test: WRITING_TEST },
];

export const SPEAKING_TESTS: CambridgeEntry<SpeakingTest>[] = [
  ...TESTS.map(r => ({
    book: bookLabel(r.book),
    label: `Test ${r.test}`,
    test: {
      id: `camb${r.book}-test${r.test}-speaking`,
      source: `Cambridge IELTS ${r.book} — Test ${r.test} — Speaking`,
      durationMin: [11, 14] as [number, number],
      part1: [{ topic: r.speaking.part1.topic, questions: r.speaking.part1.questions }],
      part2: { ...r.speaking.part2, prepSec: 60, speakSec: 120 },
      part3: r.speaking.part3,
    },
  })),
  { book: 'LingRow Mock', label: 'Test 1', test: SPEAKING_TEST },
];
