// =============================================================================
// API layer — single facade for the entire frontend.
//   - Mocks when VITE_USE_MOCK_API=true OR Supabase env vars missing
//   - Calls real Supabase + Edge Functions otherwise
// =============================================================================
import type {
  User, Lesson, VocabWord, QuizQuestion, Badge, LeaderboardEntry,
  ParentChild, ParentalControls, DailyReport, ChildLearning, UserRole,
  DiagnosticQuestion, DiagnosticAnswerCheck, DnaScores, ErrorCategory, ErrorCatalogEntry,
  Subscription, Invoice, RetentionRow, PresenceDaySummary, PresenceDayRow, ListeningAudioRow, LessonDetail, LessonLevel, LessonKind,
  CambridgeBook, CambridgeBookPart, BookKind, TranscriptCue, OnboardingState,
  LessonTrack, IeltsSkill,
} from '@/types';
import { loadTilmo, type Answer, type Ask } from '@/lib/tilmo';
import {
  LEVELS, VOCAB, QUIZ, BADGES, LEADERBOARD,
  PARENT_CHILDREN, PARENTAL_CONTROLS, DAILY_REPORTS, CHILD_LEARNING,
  MOCK_SUBSCRIPTION, MOCK_INVOICES,
} from '@/data/mock';
import { ERROR_CATALOG, DIAGNOSTIC_QUESTIONS } from '@/data/errorDna';
import { supabase, isSupabaseConfigured } from './supabase';
import { isDevEmail, DEV_PASSWORD } from './dev';
import { useDna } from '@/store/dna';
import { useVocabReview } from '@/store/vocabReview';
import type { Memory } from '@/lib/adaptive';

const useMock = (import.meta.env.VITE_USE_MOCK_API ?? 'true') === 'true' || !isSupabaseConfigured();
/** True when running against local mock data — no other real users exist to report on. */
export const isMockMode = useMock;
const wait    = (ms = 250) => new Promise(r => setTimeout(r, ms));

/** Helper: call a Supabase edge function with auth token. */
/** Today's AI allowance is used up (migration 0047): 'check' = marking, 'chat' = AI Tutor. */
export class DailyLimit extends Error {
  constructor(readonly kind: 'check' | 'chat', readonly limit: number, readonly paid: boolean) { super('daily_limit'); }
}

async function fn<T>(name: string, body?: unknown, init: RequestInit = {}): Promise<T> {
  if (!supabase) throw new Error('Supabase not configured');
  const { data: { session } } = await supabase.auth.getSession();
  const url = `${import.meta.env.VITE_SUPABASE_URL}/functions/v1/${name}`;
  const isForm = body instanceof FormData;
  // Content-Type must be OMITTED for FormData — the browser adds it together
  // with the multipart boundary. Sending an empty string produces a header with
  // no boundary, which the edge function then can't parse.
  const headers: Record<string, string> = {
    Authorization: session?.access_token ? `Bearer ${session.access_token}` : `Bearer ${import.meta.env.VITE_SUPABASE_ANON_KEY}`,
    apikey:        import.meta.env.VITE_SUPABASE_ANON_KEY ?? '',
    ...(init.headers as Record<string, string> ?? {}),
  };
  if (!isForm) headers['Content-Type'] = 'application/json';

  const res = await fetch(url, {
    method:  init.method ?? 'POST',
    headers,
    body: isForm ? body : body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ error: res.statusText }));
    if (err.code === 'daily_limit') throw new DailyLimit(err.kind, err.limit, !!err.paid);
    throw new Error(err.error ?? `HTTP ${res.status}`);
  }
  return res.json();
}

// ----------------------- AUTH -----------------------

export const auth = {
  async signIn(email: string, password: string, role: UserRole = 'student'): Promise<User> {
    if (useMock) {
      await wait();
      // Dev-account guard: in mock mode, the dev email is locked behind a
      // specific password configured via VITE_DEV_PASSWORD. Other emails
      // accept anything (it's still a demo).
      if (isDevEmail(email)) {
        if (!DEV_PASSWORD || password !== DEV_PASSWORD) {
          throw new Error('Invalid credentials.');
        }
      }
      // Mock honours the role chosen on the Login screen so the demo lands on
      // the right dashboard. Real Supabase ignores this — the role comes from
      // the profiles row.
      return makeDemoUser(email, role);
    }
    const { data, error } = await supabase!.auth.signInWithPassword({ email, password });
    if (error || !data.user) throw error ?? new Error('Sign-in failed');
    return await loadProfile(data.user.id);
  },

  async signUp(opts: { name: string; email: string; password: string; role: UserRole; age?: number }): Promise<User> {
    if (useMock) {
      await wait();
      // Block someone else from signing up under the dev email.
      if (isDevEmail(opts.email)) {
        throw new Error('This email is reserved.');
      }
      return { ...makeDemoUser(opts.email, opts.role), name: opts.name, age: opts.age };
    }
    const { data, error } = await supabase!.auth.signUp({
      email: opts.email,
      password: opts.password,
      options: { data: { name: opts.name, role: opts.role, age: opts.age } },
    });
    if (error || !data.user) throw error ?? new Error('Sign-up failed');
    // With "Confirm email" on (the Supabase default), signUp succeeds but
    // issues no session until the user clicks the emailed link — loadProfile
    // would fail anyway (RLS has no auth.uid() to match), so surface a
    // distinct, expected state instead of a confusing generic error.
    if (!data.session) throw new Error('EMAIL_CONFIRMATION_REQUIRED');
    // Trigger handle_new_user creates the profile row.
    return await loadProfile(data.user.id);
  },

  async signInWithOAuth(provider: 'google' = 'google') {
    if (useMock) throw new Error('OAuth requires real Supabase');
    return supabase!.auth.signInWithOAuth({ provider });
  },

  async sendOtp(phone: string) {
    if (useMock) { await wait(); console.info('[mock] OTP 123456 sent to', phone); return { ok: true }; }
    return fn<{ ok: true }>('otp-send', { phone });
  },

  async verifyOtp(phone: string, code: string) {
    if (useMock) { await wait(); return { ok: code === '123456' }; }
    const res = await fn<{ ok: boolean; token_hash?: string }>('otp-verify', { phone, code });
    if (res.ok && res.token_hash) {
      const { error } = await supabase!.auth.verifyOtp({ token_hash: res.token_hash, type: 'magiclink' });
      if (error) throw error;
    }
    return res;
  },

  /** Emails a link to /reset-password. */
  async resetPassword(email: string) {
    if (useMock) return wait();
    const { error } = await supabase!.auth.resetPasswordForEmail(email, { redirectTo: 'https://www.ling-row.uz/reset-password' });
    if (error) throw error;
  },

  async hasSession(): Promise<boolean> {
    if (useMock) { await wait(); return true; }
    return !!(await supabase!.auth.getSession()).data.session;
  },

  /** Saves the new password and signs out, so the person logs in with it. */
  async setPassword(password: string) {
    if (useMock) return wait();
    const { error } = await supabase!.auth.updateUser({ password });
    if (error) throw error;
    await supabase!.auth.signOut();
  },

  /** Only this browser: the default scope would also end the session in the learner's phone app. */
  async signOut() { if (!useMock && supabase) await supabase.auth.signOut({ scope: 'local' }); },

  /** Onboarding answers saved on the profile, or null if never saved. */
  async loadOnboarding(userId: string): Promise<OnboardingState | null> {
    if (useMock) return null;
    const { data } = await supabase!.from('profiles')
      .select('goal, level, band_target, exam_date, daily_minutes').eq('id', userId).single();
    if (!data?.goal) return null;
    return {
      goal: data.goal, level: data.level ?? undefined,
      bandTarget: data.band_target == null ? undefined : Number(data.band_target),
      examDate: data.exam_date ?? undefined, dailyMinutes: data.daily_minutes,
    };
  },

  async saveOnboarding(userId: string, o: OnboardingState) {
    if (useMock) return;
    const { error } = await supabase!.from('profiles').update({
      goal: o.goal, level: o.level, band_target: o.bandTarget ?? null,
      exam_date: o.examDate ?? null, daily_minutes: o.dailyMinutes,
    }).eq('id', userId);
    if (error) console.warn('Onboarding was not saved to the profile:', error.message);
  },
};

async function loadProfile(userId: string): Promise<User> {
  const { data, error } = await supabase!.from('profiles').select('*').eq('id', userId).single();
  if (error || !data) throw error ?? new Error('Profile not found');
  return {
    id: data.id, name: data.name, email: data.email, phone: data.phone,
    role: data.role, age: data.age, plan: data.plan, avatarUrl: data.avatar_url,
    createdAt: data.created_at,
  };
}
function makeDemoUser(email: string, role: UserRole): User {
  return {
    id: 'demo-user',
    name: email.split('@')[0] || 'Demo User',
    email,
    role,
    age: role === 'student' ? 14 : role === 'adult' ? 22 : role === 'dtm' ? 17 : 38,
    plan: role === 'student' ? 'teen' : role === 'adult' ? 'ielts' : role === 'dtm' ? 'dtm' : 'family',
    avatarUrl: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=200&q=80',
    createdAt: new Date().toISOString(),
  };
}

// ----------------------- LESSONS / VOCAB / QUIZ -----------------------

export const learning = {
  async getLevels(): Promise<Lesson[]> {
    if (useMock) { await wait(); return LEVELS; }
    const { data } = await supabase!.from('lessons').select('*').order('order_index');
    // Group by level → first lesson per level becomes the "level card".
    const byLevel: Record<string, Lesson> = {};
    for (const row of data ?? []) {
      if (!byLevel[row.level]) {
        byLevel[row.level] = {
          id: row.level, title: row.level[0].toUpperCase() + row.level.slice(1),
          level: row.level, totalLessons: 0, completedLessons: 0,
          type: row.type, description: 'Crystal glass texture',
        };
      }
      byLevel[row.level].totalLessons += 1;
    }
    return Object.values(byLevel);
  },

  async getVocab(): Promise<VocabWord[]> {
    if (useMock) {
      await wait();
      const overrides = useVocabReview.getState().overrides;
      return VOCAB.map(w => ({ ...w, sm2: overrides[w.id] ?? w.sm2 }));
    }
    const { data: { user } } = await supabase!.auth.getUser();
    const { data: words } = await supabase!.from('vocab_words').select('*');
    const { data: states } = user
      ? await supabase!.from('user_vocab').select('*').eq('user_id', user.id)
      : { data: [] as { word_id: string; ease_factor: number; interval_days: number; repetitions: number; next_review: string }[] };
    const stateByWord = new Map((states ?? []).map(s => [s.word_id, s]));
    return (words ?? []).map(w => {
      const s = stateByWord.get(w.id);
      return {
        id: w.id, word: w.word, phonetic: w.phonetic, definition: w.definition,
        example: w.example, level: w.level,
        sm2: s
          ? { easeFactor: s.ease_factor, interval: s.interval_days, repetitions: s.repetitions, nextReview: s.next_review }
          : { easeFactor: 2.5, interval: 1, repetitions: 0, nextReview: new Date().toISOString() },
      };
    });
  },

  /** Words due for review right now (next_review <= now), soonest first. */
  async getDueVocab(): Promise<VocabWord[]> {
    const all = await this.getVocab();
    const now = Date.now();
    return all
      .filter(w => new Date(w.sm2.nextReview).getTime() <= now)
      .sort((a, b) => new Date(a.sm2.nextReview).getTime() - new Date(b.sm2.nextReview).getTime());
  },

  async reviewVocab(wordId: string, quality: 0|1|2|3|4|5) {
    if (useMock) {
      await wait();
      const word = VOCAB.find(w => w.id === wordId);
      const prev = useVocabReview.getState().overrides[wordId] ?? word?.sm2
        ?? { easeFactor: 2.5, interval: 1, repetitions: 0, nextReview: new Date().toISOString() };
      useVocabReview.getState().review(wordId, quality, prev);
      return;
    }
    const { data: { user } } = await supabase!.auth.getUser();
    if (!user) throw new Error('not authenticated');
    await supabase!.rpc('sm2_review', { p_user: user.id, p_word: wordId, p_quality: quality });
  },

  async getQuiz(lessonId?: string): Promise<QuizQuestion[]> {
    if (useMock) { await wait(); return QUIZ; }
    const q = supabase!.from('quiz_questions').select('*').order('order_index');
    const { data } = lessonId ? await q.eq('lesson_id', lessonId) : await q;
    return (data ?? []).map(r => ({
      id: r.id, prompt: r.prompt, options: r.options,
      correctIndex: r.correct_index, explanation: r.explanation,
    }));
  },

  async submitQuiz(opts: { lessonId: string; answers: number[] }): Promise<{ score: number; correct: number; total: number; bandScore?: number }> {
    if (useMock) { await wait(); return { score: 75, correct: 3, total: 4, bandScore: 6.5 }; }
    const questions = await this.getQuiz(opts.lessonId);
    const correct   = questions.filter((q, i) => q.correctIndex === opts.answers[i]).length;
    const score     = (correct / questions.length) * 100;
    const bandScore = +(4.5 + (score / 100) * 4.5).toFixed(1);
    const { data: { user } } = await supabase!.auth.getUser();
    if (user) {
      await supabase!.from('user_quiz_attempts').insert({
        user_id: user.id, lesson_id: opts.lessonId,
        score, total: questions.length, correct,
        answers: opts.answers, band_score: bandScore,
      });
      await supabase!.rpc('award_xp', { p_user: user.id, p_xp: correct * 10 });
    }
    return { score, correct, total: questions.length, bandScore };
  },

  // ---- AI graders (proxied through edge functions) ----
  async gradeWriting(text: string, prompt?: string) {
    if (useMock) {
      await wait(600);
      return {
        score: 93, accuracy: 98, fluency: 95, pronunciation: 92,
        feedback: [
          'Subject-Verb Agreement: well done.',
          'Vocabulary suggestion: "pivotal" or "imperative" instead of "crucial".',
          'Style: vary sentence openings.',
        ],
      };
    }
    return fn<{ score: number; accuracy: number; fluency: number; pronunciation: number; feedback: string[] }>('grade-writing', { text, prompt });
  },

  /** Milliy sertifikat yozma topshirig'i: rasmiy mezon bo'yicha ball. `group` — bitta sinovning qismlari bitta tekshiruv hisoblanadi. */
  async markWriting(task: string, prompt: string, text: string, group?: string): Promise<MlMark> {
    if (useMock) { await wait(700); return { ...MOCK_MARK, mark: Math.min(4, Math.max(1, Math.round(text.split(/\s+/).length / (task === 'w1' ? 13 : task === 'w2' ? 38 : 50)))) }; }
    return checkedMark(await fn<MlMark>('grade-writing', { mode: 'multilevel', task, prompt, text, group }));
  },
  async markSpeaking(part: string, questions: string, audio: Blob, group?: string): Promise<MlMark> {
    if (useMock) { await wait(700); return { ...MOCK_MARK, transcript: 'My best friend is Jasur. We have known each other for ten years because we live in the same street.' }; }
    const fd = new FormData();
    fd.append('audio', audio, audio.type.includes('mp4') ? 'audio.mp4' : 'audio.webm');
    fd.append('target', questions);
    fd.append('mode', 'multilevel');
    fd.append('part', part);
    if (group) fd.append('group', group);
    return checkedMark(await fn<MlMark>('grade-speaking', fd));
  },

  async gradeSpeaking(audio: Blob, target: string) {
    if (useMock) {
      await wait(800);
      return { accuracy: 98, fluency: 95, pronunciation: 92, transcript: 'Yes, I can. There are many restaurant in my city because people like different food.', tip: `Savolga aniq javob berdingiz. Yana bitta misol qo'shing.` };
    }
    const fd = new FormData();
    fd.append('audio', audio, audio.type.includes('mp4') ? 'audio.mp4' : 'audio.webm');
    fd.append('target', target);
    // The target is a question, so the answer is marked as an answer (B2 = IELTS 5.5–6.5), not compared with its words.
    fd.append('mode', 'task');
    fd.append('level', 'B2');
    return fn<{ accuracy: number; fluency: number; pronunciation: number; transcript: string; tip: string }>('grade-speaking', fd);
  },

  /**
   * Build a TIMED transcript for a lesson (Whisper segments → cues).
   * Pass a File for uploads, or a direct media URL. Streaming pages
   * (YouTube/Vimeo) can't be fetched server-side — upload the audio instead.
   */
  async transcribeLesson(source: File | string) {
    if (useMock) {
      await wait(900);
      return {
        cues: [
          { start: 0,   end: 2.4, text: 'Oh, good morning, Miranda.' },
          { start: 2.4, end: 5.1, text: "I don't see my breakfast here." },
          { start: 5.1, end: 8.0, text: 'My eggs — where are my eggs?' },
        ],
        duration: 8,
        language: 'en',
      };
    }
    if (typeof source === 'string') {
      return fn<{ cues: TranscriptCue[]; duration: number; language: string }>('transcribe-lesson', { url: source });
    }
    const fd = new FormData();
    fd.append('media', source, source.name || 'lesson.mp3');
    return fn<{ cues: TranscriptCue[]; duration: number; language: string }>('transcribe-lesson', fd);
  },

  /** slot -> public URL, e.g. { 'c18-t1-p1': 'https://...listening-audio/....mp3' }.
   *  Empty in mock mode -- Listening.tsx falls back to the static /public/audio
   *  path for any slot missing from this map, so nothing breaks pre-upload. */
  async getListeningAudioMap(): Promise<Record<string, string>> {
    if (useMock) return {};
    const { data } = await supabase!.from('listening_audio').select('slot, url');
    return Object.fromEntries((data ?? []).map(r => [r.slot, r.url]));
  },

  /** Individually-viewable lessons published from the Dev Panel, real
   *  Supabase rows (not the local dev-content store). Empty in mock mode --
   *  Lesson.tsx falls back to its own hardcoded demo lesson. */
  async getLessonsList(): Promise<LessonDetail[]> {
    if (useMock) return [];
    const { data, error } = await supabase!.from('lessons').select('*').order('order_index');
    if (error) throw error;
    return (data ?? []).map(mapLessonRow);
  },

  async getLesson(id: string): Promise<LessonDetail | null> {
    if (useMock) return null;
    const { data, error } = await supabase!.from('lessons').select('*').eq('id', id).maybeSingle();
    if (error) throw error;
    return data ? mapLessonRow(data) : null;
  },

  /** Cambridge tests for the IELTS path: ids and numbers only (the full rows
   *  carry the whole parsed book). Built-in tests in mock mode. */
  async getIeltsTests(): Promise<IeltsTestRef[]> {
    const { WRITING_TESTS, SPEAKING_TESTS } = await import('@/data/cambridge/writingSpeaking');
    const own = (list: { book: string; label: string; test: { id: string } }[], book: string, test: number) =>
      list.find(e => e.label === `Test ${test}` && `${book} `.startsWith(`${e.book} `))?.test.id;
    const ref = (book: string, test: number, id: string, has: { reading: boolean; listening: boolean }): IeltsTestRef => ({
      book, test, reading: has.reading ? id : undefined, listening: has.listening ? id : undefined,
      writing: own(WRITING_TESTS, book, test), speaking: own(SPEAKING_TESTS, book, test),
    });
    if (useMock) {
      return [{ ...ref('Cambridge IELTS 18 — General Training', 1, 'camb18-gt-test1', { reading: true, listening: true }), listening: 'camb18-gt-test1-listening' }];
    }
    const { data, error } = await supabase!.from('cambridge_books')
      .select('id, title, source, test_number, reading:parts->0->partNum, listening:listening_parts->0->partNum')
      .eq('kind', 'cambridge_ielts');
    if (error) throw error;
    return ((data ?? []) as unknown as { id: string; title: string; source: string | null; test_number: number | null; reading: number | null; listening: number | null }[])
      .map(r => ref(r.source && r.source !== 'Unknown source' ? r.source : r.title, r.test_number ?? 1, r.id,
                    { reading: r.reading != null, listening: r.listening != null }))
      .sort((a, b) => a.book.localeCompare(b.book, undefined, { numeric: true }) || a.test - b.test);
  },

  /** Dev-uploaded Cambridge Reading test PDFs, parsed + published from the
   *  real cambridge_books table (not the local dev-content store). Empty in
   *  mock mode -- Reading.tsx and Library.tsx fall back to the built-in
   *  Cambridge 18 Test 1 content. */
  async getCambridgeBooksList(): Promise<CambridgeBook[]> {
    if (useMock) return [];
    const { data, error } = await supabase!.from('cambridge_books').select('*').order('created_at', { ascending: false });
    if (error) throw error;
    return (data ?? []).map(mapCambridgeBookRow);
  },
};

function mapCambridgeBookRow(r: {
  id: string; title: string; kind: string; module: string | null; source: string | null;
  test_number: number | null;
  pdf_url: string; pdf_filename: string; pdf_size: number; num_pages: number; raw_text: string;
  parts: CambridgeBookPart[]; warnings: string[];
  listening_parts: CambridgeBookPart[] | null; listening_warnings: string[] | null;
  created_at: string;
}): CambridgeBook {
  return {
    id: r.id, title: r.title, kind: r.kind as BookKind,
    module: r.module ?? undefined, source: r.source ?? undefined,
    testNumber: r.test_number ?? undefined,
    pdfUrl: r.pdf_url, pdfFilename: r.pdf_filename, pdfSize: r.pdf_size,
    numPages: r.num_pages, rawText: r.raw_text,
    parts: r.parts ?? [], warnings: r.warnings ?? [],
    listeningParts: r.listening_parts ?? [], listeningWarnings: r.listening_warnings ?? [],
    createdAt: r.created_at,
  };
}

/** Block lessons are numbered block * 100 + position ("beg-03" → 301, 302…),
 *  so a new one lands at the end of its block. Others keep the default 0. */
async function nextLessonOrder(blockId?: string): Promise<number> {
  const blockNo = Number(blockId?.match(/-(\d+)$/)?.[1] ?? 0);
  if (!blockNo) return 0;
  const { data, error } = await supabase!.from('lessons').select('order_index')
    .eq('content->>blockId', blockId!).order('order_index', { ascending: false }).limit(1);
  if (error) throw error;
  return Math.max(data?.[0]?.order_index ?? 0, blockNo * 100) + 1;
}

function mapLessonRow(r: {
  id: string; title: string; level: string; type: string; description: string | null;
  order_index: number; duration_min: number | null;
  content: { body?: string; mediaUrl?: string; cues?: TranscriptCue[]; blockId?: string; track?: LessonTrack; skill?: IeltsSkill } | null;
  is_published: boolean; created_at: string;
}): LessonDetail {
  return {
    id: r.id, title: r.title, level: r.level as LessonLevel, kind: r.type as LessonKind,
    description: r.description ?? undefined, body: r.content?.body ?? '',
    mediaUrl: r.content?.mediaUrl, cues: r.content?.cues, durationMin: r.duration_min ?? undefined,
    blockId: r.content?.blockId, track: r.content?.track, skill: r.content?.skill,
    orderIndex: r.order_index, isPublished: r.is_published, createdAt: r.created_at,
  };
}

// ----------------------- AI TUTOR (Tilmo) -----------------------

export interface TutorChatMsg { role: 'user' | 'assistant'; content: string; }

/** AI xato qaytarsa (masalan, balans tugagan), shuncha vaqt so'ralmaydi — o'quvchi har safar kutib qolmasin. */
const AI_REST = 5 * 60_000;
let rest: { until: number; user?: string; limit?: DailyLimit } = { until: 0 };
/** Toshkent vaqti bilan yarim tun: kunlik hisob shunda yangilanadi. */
const nextDay = () => { const day = 86_400_000, uz = 5 * 3_600_000; return (Math.floor((Date.now() + uz) / day) + 1) * day - uz; };

export const tutor = {
  /** Kod kiritilgach yoki boshqa hisobga o'tilgach AI qayta so'raladi. */
  reset() { rest = { until: 0 }; },
  /** Bugungi savollar tugagani uchun AI so'ralmayotgan bo'lsa — chegara haqida ma'lumot. */
  limited(): DailyLimit | undefined { return Date.now() < rest.until ? rest.limit : undefined; },
  /**
   * Suhbatdagi oxirgi savolga javob. AI ishlasa — AI, aks holda Tilmo'ning o'z bazasi (lib/tilmo).
   * Tilmo bergan mashqqa javob har doim o'zida tekshiriladi.
   */
  async ask(messages: TutorChatMsg[], question: Ask, section?: 'listening'|'reading'|'writing'|'speaking'): Promise<Answer & { offline: boolean }> {
    const own = async () => ({ ...(await loadTilmo()).answer({ ...question, section }), offline: true });
    if (question.history?.at(-1)?.meta?.quiz) {
      const a = await own();
      if (a.kind === 'natija') return a;
    }
    if (useMock) return own();
    const user = (await supabase!.auth.getSession()).data.session?.user.id;
    if (Date.now() < rest.until && rest.user === user) return own();
    try {
      const res = await fn<{ reply: string; model: string }>('ielts-tutor', { messages, section });
      return res?.reply?.trim() ? { kind: 'ai', text: res.reply, offline: false } : own();
    } catch (e) {
      rest = e instanceof DailyLimit ? { until: nextDay(), user, limit: e } : { until: Date.now() + AI_REST, user };
      return own();
    }
  },
};

// ----------------------- GAMIFICATION -----------------------

export const gamify = {
  async getBadges(): Promise<Badge[]> {
    if (useMock) { await wait(); return BADGES; }
    const { data: { user } } = await supabase!.auth.getUser();
    const { data: prog } = await supabase!.from('progress').select('badges').eq('user_id', user?.id).maybeSingle();
    const earned = new Set(prog?.badges ?? []);
    return BADGES.map(b => ({ ...b, unlocked: earned.has(b.id) }));
  },

  async getLeaderboard(): Promise<LeaderboardEntry[]> {
    if (useMock) { await wait(); return LEADERBOARD; }
    const { data } = await supabase!.from('progress').select('user_id, level, streak, profiles(name)').order('level', { ascending: false }).limit(10);
    return (data ?? []).map((r, i) => {
      const prof = Array.isArray(r.profiles) ? r.profiles[0] : (r.profiles as { name?: string } | null);
      return {
        userId: r.user_id, name: prof?.name ?? 'User',
        countryFlag: '🇺🇿', streak: r.streak, level: r.level, isMe: i === 1,
      };
    });
  },
};

// ----------------------- PARENT MODULE -----------------------

export const parentApi = {
  async getChildren(_parentId: string): Promise<ParentChild[]> {
    if (useMock) { await wait(); return PARENT_CHILDREN; }
    const { data } = await supabase!
      .from('parent_children')
      .select('*, child:profiles!parent_children_child_id_fkey(name, age, avatar_url)')
      .eq('is_active', true);
    return (data ?? []).map(r => ({
      id: r.id, parentId: r.parent_id, childId: r.child_id,
      name: r.child?.name ?? '', age: r.child?.age ?? 0,
      linkedAt: r.linked_at ?? r.created_at, isActive: r.is_active,
      avatarUrl: r.child?.avatar_url,
    }));
  },

  async createLinkCode(_parentId: string, childName: string, childPhone?: string) {
    if (useMock) {
      await wait();
      return { code: String(Math.floor(100000 + Math.random() * 900000)) };
    }
    return fn<{ code: string }>('parent-link-code', { childName, childPhone });
  },

  async redeemLinkCode(code: string) {
    if (useMock) { await wait(); return { ok: true }; }
    return fn<{ ok: true }>('parent-link-redeem', { code });
  },

  async getControls(childId: string): Promise<ParentalControls> {
    const fallback: ParentalControls = {
      childId, dailyLimitMins: 60, allowedFrom: '15:00', allowedTo: '21:00',
      aiChatEnabled: false, leaderboardVisible: true,
      notifyDailySummary: true, notifyMissedSession: true, notifyNewBadge: true,
    };
    if (useMock) { await wait(); return PARENTAL_CONTROLS[childId] ?? fallback; }
    const { data } = await supabase!.from('parental_controls').select('*').eq('child_id', childId).maybeSingle();
    if (!data) return fallback;
    return {
      childId: data.child_id,
      dailyLimitMins: data.daily_limit_mins,
      allowedFrom: data.allowed_from, allowedTo: data.allowed_to,
      aiChatEnabled: data.ai_chat_enabled,
      leaderboardVisible: data.leaderboard_visible,
      notifyDailySummary: data.notify_daily_summary,
      notifyMissedSession: data.notify_missed_session,
      notifyNewBadge: data.notify_new_badge,
    };
  },

  async updateControls(c: ParentalControls): Promise<ParentalControls> {
    if (useMock) { await wait(); PARENTAL_CONTROLS[c.childId] = c; return c; }
    await supabase!.from('parental_controls').upsert({
      child_id: c.childId,
      daily_limit_mins: c.dailyLimitMins,
      allowed_from: c.allowedFrom, allowed_to: c.allowedTo,
      ai_chat_enabled: c.aiChatEnabled,
      leaderboard_visible: c.leaderboardVisible,
      notify_daily_summary: c.notifyDailySummary,
      notify_missed_session: c.notifyMissedSession,
      notify_new_badge: c.notifyNewBadge,
    });
    return c;
  },

  /** Farzandning mavzulari, so'zlari va Reading/Listening darajasi (migratsiya 0044). */
  async getLearning(childId: string): Promise<ChildLearning> {
    if (useMock) { await wait(); return CHILD_LEARNING[childId] ?? { skills: {}, texts: {}, words: { total: 0, due: 0, week: 0 }, mistakes: 0 }; }
    const { data, error } = await supabase!.rpc('child_learning', { p_child: childId });
    if (error) throw error;
    return data as ChildLearning;
  },

  async getReports(childId: string): Promise<DailyReport[]> {
    if (useMock) { await wait(); return DAILY_REPORTS.filter(r => r.childId === childId); }
    const { data } = await supabase!.from('daily_reports').select('*').eq('child_id', childId).order('date');
    return (data ?? []).map(r => ({
      id: r.id, childId: r.child_id, date: r.date,
      minutesSpent: r.minutes_spent, lessonsDone: r.lessons_done,
      xpEarned: r.xp_earned, streakMaintained: r.streak_maintained,
    }));
  },
};

// ----------------------- PAYMENTS (initiate from frontend) -----------------------

export const billing = {
  /** Build a Payme checkout URL. The user is redirected; Payme calls our merchant function. */
  paymeCheckoutUrl(opts: { userId: string; plan: 'premium' | 'family'; amountUzs: number }) {
    const merchant = import.meta.env.VITE_PAYME_MERCHANT_ID ?? '';
    const params = new URLSearchParams({
      m: merchant,
      'ac.user_id': opts.userId,
      'ac.plan':    opts.plan,
      a:            String(opts.amountUzs * 100),    // tiyin
      l:            'en',
      c:            window.location.origin + '/parent/billing?status=ok',
    });
    const b64 = btoa(params.toString());
    return `https://checkout.paycom.uz/${b64}`;
  },

  /** Click checkout URL. */
  clickCheckoutUrl(opts: { userId: string; orderId: string; amountUzs: number }) {
    const merchantId = import.meta.env.VITE_CLICK_MERCHANT_ID ?? '';
    const serviceId  = import.meta.env.VITE_CLICK_SERVICE_ID  ?? '';
    const ret        = encodeURIComponent(window.location.origin + '/parent/billing?status=ok');
    return `https://my.click.uz/services/pay?service_id=${serviceId}&merchant_id=${merchantId}&amount=${opts.amountUzs}&transaction_param=${opts.orderId}&return_url=${ret}`;
  },

  async getCurrentSubscription(): Promise<Subscription | null> {
    if (useMock) { await wait(); return MOCK_SUBSCRIPTION; }
    const { data: { user } } = await supabase!.auth.getUser();
    if (!user) return null;
    const { data } = await supabase!.from('subscriptions').select('*')
      .eq('user_id', user.id).order('current_period_end', { ascending: false }).limit(1).maybeSingle();
    if (!data) return null;
    return { plan: data.plan, currentPeriodEnd: data.current_period_end, cancelAtPeriodEnd: data.cancel_at_period_end };
  },

  async getInvoices(): Promise<Invoice[]> {
    if (useMock) { await wait(); return MOCK_INVOICES; }
    const { data: { user } } = await supabase!.auth.getUser();
    if (!user) return [];
    const { data } = await supabase!.from('payments').select('*')
      .eq('user_id', user.id).order('created_at', { ascending: false }).limit(10);
    return (data ?? []).map(p => ({ id: p.id, date: p.created_at, amountUzs: p.amount_uzs, status: p.status }));
  },

  async cancelSubscription(): Promise<{ ok: true }> {
    if (useMock) { await wait(); MOCK_SUBSCRIPTION.cancelAtPeriodEnd = true; return { ok: true }; }
    const { error } = await supabase!.rpc('cancel_own_subscription');
    if (error) throw error;
    return { ok: true };
  },
};

// ----------------------- UZBEK ERROR DNA -----------------------

export const dna = {
  /** Reference catalog — same static content in both mock and real mode. */
  getCatalog(): ErrorCatalogEntry[] {
    return ERROR_CATALOG;
  },

  /** The whole bank without the answer key; AdaptiveDiagnostic picks 20 from it. */
  async getQuestions(): Promise<DiagnosticQuestion[]> {
    if (useMock) {
      await wait();
      return DIAGNOSTIC_QUESTIONS.map(({ id, category, prompt, options }) => ({ id, category, prompt, options }));
    }
    const { data } = await supabase!.rpc('sample_diagnostic_quiz', { p_per_category: 8 });
    return (data ?? []).map((q: { id: string; category: ErrorCategory; prompt: string; options: string[] }) => ({
      id: q.id, category: q.category, prompt: q.prompt, options: q.options,
    }));
  },

  /** Reveals whether a single answer was right, plus the Uzbek explanation —
   *  fetched one question at a time, right after the learner answers it, so
   *  the full answer key never ships with the question set. */
  async checkAnswer(questionId: string, selectedIndex: number): Promise<DiagnosticAnswerCheck> {
    if (useMock) {
      await wait(150);
      const q = DIAGNOSTIC_QUESTIONS.find(q => q.id === questionId);
      if (!q) throw new Error('question not found');
      return { correct: selectedIndex === q.correctIndex, correctIndex: q.correctIndex, explanation: q.explanation };
    }
    const { data, error } = await supabase!.rpc('check_diagnostic_answer', {
      p_question_id: questionId, p_selected_index: selectedIndex,
    });
    if (error) throw error;
    // 0042 gacha server bitta qatorli ro'yxat qaytarardi, keyin — obyekt.
    const row = Array.isArray(data) ? data[0] : data;
    return { correct: row.correct, correctIndex: row.correct_index, explanation: row.explanation };
  },

  async submitDiagnostic(answers: { questionId: string; selectedIndex: number }[]) {
    if (useMock) {
      await wait(500);
      const byCat: Partial<Record<ErrorCategory, { total: number; correct: number }>> = {};
      for (const a of answers) {
        const q = DIAGNOSTIC_QUESTIONS.find(q => q.id === a.questionId);
        if (!q) continue;
        const bucket = (byCat[q.category] ??= { total: 0, correct: 0 });
        bucket.total += 1;
        if (a.selectedIndex === q.correctIndex) bucket.correct += 1;
      }
      const scores: DnaScores = {};
      for (const [cat, { total, correct }] of Object.entries(byCat) as [ErrorCategory, { total: number; correct: number }][]) {
        scores[cat] = Math.round((correct / total) * 100);
      }
      useDna.getState().recordAttempt(scores);
      const entries = Object.entries(scores) as [ErrorCategory, number][];
      // Mastery score: higher = stronger, so the weakest category is the MIN.
      const weakestCategory = entries.length ? entries.reduce((a, b) => (b[1] < a[1] ? b : a))[0] : null;
      return { scores, weakestCategory, narrative: undefined as string | undefined };
    }
    const res = await fn<{ scores: DnaScores; weakest_category: string | null; narrative?: string }>('dna-diagnostic', {
      answers: answers.map(a => ({ question_id: a.questionId, selected_index: a.selectedIndex })),
    });
    return {
      scores: res.scores,
      weakestCategory: (res.weakest_category as ErrorCategory | null) ?? null,
      narrative: res.narrative,
    };
  },

  async getScores(): Promise<DnaScores> {
    if (useMock) { await wait(); return useDna.getState().scores; }
    const { data: { user } } = await supabase!.auth.getUser();
    if (!user) return {};
    const { data } = await supabase!.from('user_dna_scores').select('*').eq('user_id', user.id);
    const scores: DnaScores = {};
    for (const row of data ?? []) scores[row.category as ErrorCategory] = row.score;
    return scores;
  },

  async getRecommendedLessons(limit = 6): Promise<Lesson[]> {
    if (useMock) { await wait(); return LEVELS.slice(0, limit); }
    const { data: { user } } = await supabase!.auth.getUser();
    if (!user) return [];
    const { data } = await supabase!.rpc('recommended_lessons_for', { p_user: user.id, p_limit: limit });
    return (data ?? []).map((row: { id: string; title: string; level: string; type: string; description?: string }) => ({
      id: row.id, title: row.title, level: row.level as Lesson['level'],
      totalLessons: 1, completedLessons: 0, type: row.type as Lesson['type'], description: row.description,
    }));
  },
};

// ----------------------- ADMIN (dev-account only) -----------------------

export const admin = {
  /** Per-user retention snapshot for the pilot-validation dashboard. Server
   *  enforces the admin check (admin_retention_summary rejects non-admins by
   *  returning zero rows) — this is not a client-side-only gate.
   *  Mock mode has no other users to report on, so it always returns []. */
  async getRetentionSummary(role?: UserRole): Promise<RetentionRow[]> {
    if (useMock) { await wait(); return []; }
    const { data, error } = await supabase!.rpc('admin_retention_summary', { p_role: role ?? null });
    if (error) throw error;
    return (data ?? []).map((r: {
      user_id: string; name: string; email: string | null; role: UserRole;
      signed_up_at: string; days_since_signup: number; last_active_date: string | null;
      active_today: boolean; streak: number; xp: number;
      last_seen_at?: string | null; online?: boolean;
    }) => ({
      userId: r.user_id, name: r.name, email: r.email, role: r.role,
      signedUpAt: r.signed_up_at, daysSinceSignup: r.days_since_signup,
      lastActiveDate: r.last_active_date, activeToday: r.active_today,
      streak: r.streak, xp: r.xp,
      lastSeenAt: r.last_seen_at ?? null, online: r.online ?? false,
    }));
  },

  /** Users per day for the last N days (migration 0026; admin-only on the server). */
  async getPresenceHistory(days = 14): Promise<PresenceDaySummary[]> {
    if (useMock) { await wait(); return []; }
    const { data, error } = await supabase!.rpc('admin_presence_history', { p_days: days });
    if (error) throw error;
    return (data ?? []).map((r: { day: string; users: number; app_users: number; web_users: number }) => ({
      day: r.day, users: r.users, appUsers: r.app_users, webUsers: r.web_users,
    }));
  },

  /** Everyone active on one day (YYYY-MM-DD, Tashkent), latest first. */
  async getPresenceDay(day: string): Promise<PresenceDayRow[]> {
    if (useMock) { await wait(); return []; }
    const { data, error } = await supabase!.rpc('admin_presence_day', { p_day: day });
    if (error) throw error;
    return (data ?? []).map((r: {
      user_id: string; name: string; email: string | null; role: UserRole | null;
      first_seen: string; last_seen: string; pings: number; platforms: string[] | null; online: boolean;
    }) => ({
      userId: r.user_id, name: r.name, email: r.email, role: r.role,
      firstSeen: r.first_seen, lastSeen: r.last_seen, pings: r.pings,
      platforms: r.platforms ?? [], online: r.online,
    }));
  },

  /** Real per-user retention needs a real backend — mock mode has no other
   *  users, and Listening audio uploads need somewhere real to land, so all
   *  three functions below throw a clear message instead of silently no-op'ing. */
  async listListeningAudio(): Promise<ListeningAudioRow[]> {
    if (useMock) return [];
    const { data, error } = await supabase!.from('listening_audio').select('*').order('slot');
    if (error) throw error;
    return (data ?? []).map(r => ({
      slot: r.slot, url: r.url, filename: r.filename,
      sizeBytes: r.size_bytes, uploadedAt: r.uploaded_at,
    }));
  },

  async uploadListeningAudio(slot: string, file: File): Promise<ListeningAudioRow> {
    if (useMock) throw new Error('Audio yuklash faqat real backend rejimida ishlaydi (mock rejimda emas).');
    const path = `${slot}-${Date.now()}.mp3`;
    const up = await supabase!.storage.from('listening-audio').upload(path, file, { contentType: file.type || 'audio/mpeg' });
    if (up.error) throw up.error;
    const { data: pub } = supabase!.storage.from('listening-audio').getPublicUrl(path);
    const row = {
      slot, url: pub.publicUrl, filename: file.name, size_bytes: file.size,
    };
    const { data, error } = await supabase!.from('listening_audio').upsert(row).select().single();
    if (error) throw error;
    return { slot: data.slot, url: data.url, filename: data.filename, sizeBytes: data.size_bytes, uploadedAt: data.uploaded_at };
  },

  async removeListeningAudio(slot: string): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.from('listening_audio').delete().eq('slot', slot);
    if (error) throw error;
  },

  /** Publishes into the real `lessons` table (same table Dashboard's level
   *  cards already read from) so it's visible to every real user, not just
   *  the founder's own browser. */
  async publishLesson(input: {
    title: string; level: LessonLevel; kind: LessonKind; description?: string;
    body: string; mediaUrl?: string; durationMin?: number; cues?: TranscriptCue[]; blockId?: string;
    track?: LessonTrack; skill?: IeltsSkill;
  }): Promise<LessonDetail> {
    if (useMock) throw new Error('Dars nashr qilish faqat real backend rejimida ishlaydi (mock rejimda emas).');
    const orderIndex = await nextLessonOrder(input.blockId);
    const { data, error } = await supabase!.from('lessons').insert({
      title: input.title, level: input.level, type: input.kind,
      description: input.description ?? null,
      duration_min: input.durationMin ?? null,
      order_index: orderIndex,
      content: {
        body: input.body, mediaUrl: input.mediaUrl, cues: input.cues, blockId: input.blockId,
        track: input.track, skill: input.track === 'ielts' ? input.skill : undefined,
      },
      is_published: true,
    }).select().single();
    if (error) throw error;
    return mapLessonRow(data);
  },

  /** Attach or replace the timed transcript on an existing lesson. */
  async saveLessonCues(id: string, cues: TranscriptCue[]): Promise<void> {
    if (useMock) throw new Error('Faqat real backend rejimida ishlaydi.');
    const { data, error: readErr } = await supabase!
      .from('lessons').select('content').eq('id', id).single();
    if (readErr) throw readErr;
    const content = { ...(data?.content ?? {}), cues };
    const { error } = await supabase!.from('lessons').update({ content }).eq('id', id);
    if (error) throw error;
  },

  /** Position in the lesson lists (site and app sort by it, smallest first). */
  async setLessonOrder(id: string, orderIndex: number): Promise<void> {
    if (useMock) throw new Error('Faqat real backend rejimida ishlaydi.');
    const { error } = await supabase!.from('lessons').update({ order_index: orderIndex }).eq('id', id);
    if (error) throw error;
  },

  /** Attach a lesson to a curriculum block ("beg-01"), or detach it with ''. */
  async setLessonBlock(id: string, blockId: string): Promise<void> {
    if (useMock) throw new Error('Faqat real backend rejimida ishlaydi.');
    const { data, error: readErr } = await supabase!
      .from('lessons').select('content').eq('id', id).single();
    if (readErr) throw readErr;
    const content = { ...(data?.content ?? {}), blockId: blockId || undefined };
    const { error } = await supabase!.from('lessons').update({ content }).eq('id', id);
    if (error) throw error;
  },

  async removeLesson(id: string): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.from('lessons').delete().eq('id', id);
    if (error) throw error;
  },

  async listCambridgeBooks(): Promise<CambridgeBook[]> {
    if (useMock) return [];
    const { data, error } = await supabase!.from('cambridge_books').select('*').order('created_at', { ascending: false });
    if (error) throw error;
    return (data ?? []).map(mapCambridgeBookRow);
  },

  /** Uploads the PDF to Storage, then inserts the parsed result. The parsing
   *  itself (extractPdfText / parseCambridgeReading) stays client-side in
   *  the Dev Panel -- this just persists whatever it produced. */
  async uploadCambridgeBook(input: {
    title: string; kind: BookKind; module?: string; source?: string; testNumber?: number; file: File;
    numPages: number; rawText: string; parts: CambridgeBookPart[]; warnings: string[];
    listeningParts?: CambridgeBookPart[]; listeningWarnings?: string[];
  }): Promise<CambridgeBook> {
    if (useMock) throw new Error('Kitob yuklash faqat real backend rejimida ishlaydi (mock rejimda emas).');
    const path = `${Date.now()}-${input.file.name}`;
    const up = await supabase!.storage.from('cambridge-books').upload(path, input.file, { contentType: 'application/pdf' });
    if (up.error) throw up.error;
    const { data: pub } = supabase!.storage.from('cambridge-books').getPublicUrl(path);
    const { data, error } = await supabase!.from('cambridge_books').insert({
      title: input.title, kind: input.kind, module: input.module ?? null, source: input.source ?? null,
      test_number: input.testNumber ?? null,
      pdf_url: pub.publicUrl, pdf_filename: input.file.name, pdf_size: input.file.size,
      num_pages: input.numPages, raw_text: input.rawText, parts: input.parts, warnings: input.warnings,
      listening_parts: input.listeningParts ?? [], listening_warnings: input.listeningWarnings ?? [],
    }).select().single();
    if (error) throw error;
    return mapCambridgeBookRow(data);
  },

  /** Re-parse in place (same PDF, freshly extracted text/parts) -- no new
   *  upload. `target` picks which skill's fields get touched: 'reading'
   *  updates the shared numPages/rawText/module/source plus `parts`
   *  (unchanged behavior from before Listening existed); 'listening' only
   *  touches listening_parts/listening_warnings, since it was very likely
   *  OCR'd from a different page range and shouldn't overwrite the Reading
   *  pass's numPages/rawText. */
  async updateCambridgeBook(id: string, target: 'reading' | 'listening', patch: {
    numPages: number; rawText: string; module?: string; source?: string;
    parts: CambridgeBookPart[]; warnings: string[];
  }): Promise<CambridgeBook> {
    if (useMock) throw new Error('Kitobni qayta tahlil qilish faqat real backend rejimida ishlaydi.');
    const update = target === 'reading'
      ? {
          num_pages: patch.numPages, raw_text: patch.rawText,
          module: patch.module ?? null, source: patch.source ?? null,
          parts: patch.parts, warnings: patch.warnings,
        }
      : { listening_parts: patch.parts, listening_warnings: patch.warnings };
    const { data, error } = await supabase!.from('cambridge_books').update(update).eq('id', id).select().single();
    if (error) throw error;
    return mapCambridgeBookRow(data);
  },

  async removeCambridgeBook(id: string): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.from('cambridge_books').delete().eq('id', id);
    if (error) throw error;
  },
};

// ── Sayt sozlamalari (site_settings, migratsiya 0023) ───────────────────────
// Mock rejimda (yoki jadval hali yo'q bo'lsa) localStorage ishlatiladi.
const LOGIN_SCENE_KEY = 'lr-login-scene';

export const siteSettings = {
  /** Kirish sahifasi manzarasi: "auto" yoki aniq fasl / "new-year". Xatoda null. */
  async getLoginScene(): Promise<string | null> {
    if (useMock) return localStorage.getItem(LOGIN_SCENE_KEY);
    const { data, error } = await supabase!
      .from('site_settings').select('value').eq('key', 'login_scene').maybeSingle();
    if (error) return null;
    return typeof data?.value === 'string' ? data.value : null;
  },

  /** Faqat Dev Panel (is_dev_admin) — server RLS bilan tekshiriladi. */
  async setLoginScene(scene: string): Promise<void> {
    if (useMock) { localStorage.setItem(LOGIN_SCENE_KEY, scene); return; }
    const { error } = await supabase!
      .from('site_settings')
      .upsert({ key: 'login_scene', value: scene, updated_at: new Date().toISOString() });
    if (error) throw error;
  },
};

// ----------------------- CURRICULUM BLOCK PRACTICE -----------------------
// Reading/Listening for curriculum blocks is taken on the website only; the
// Flutter app reads block_progress to mark the block done (same account).

export type BlockPart = 'reading' | 'listening';
export interface BlockResult { blockId: string; part: BlockPart; correct: number; total: number; passed: boolean; updatedAt: string; }

/** One Cambridge test: the id each skill page opens with `?test=`. */
export interface IeltsTestRef {
  book: string; test: number;
  listening?: string; reading?: string; writing?: string; speaking?: string;
}

const MOCK_BLOCK_KEY = 'lingrow-block-progress';
const readMockBlocks = (): BlockResult[] => {
  try { return JSON.parse(localStorage.getItem(MOCK_BLOCK_KEY) ?? '[]') as BlockResult[]; } catch { return []; }
};

export const blockPractice = {
  async getResults(): Promise<BlockResult[]> {
    if (useMock) return readMockBlocks();
    const { data, error } = await supabase!.from('block_progress').select('block_id, part, correct, total, passed, updated_at');
    if (error) throw error;
    return (data ?? []).map(r => ({
      blockId: r.block_id, part: r.part as BlockPart, correct: r.correct, total: r.total,
      passed: r.passed, updatedAt: r.updated_at,
    }));
  },

  /** Keeps the best score; a passed part stays passed. */
  async submit(blockId: string, part: BlockPart, correct: number, total: number, passed: boolean): Promise<void> {
    if (useMock) {
      const rows = readMockBlocks();
      const prev = rows.find(r => r.blockId === blockId && r.part === part);
      const next: BlockResult = {
        blockId, part, total,
        correct: Math.max(prev?.correct ?? 0, correct),
        passed: (prev?.passed ?? false) || passed,
        updatedAt: new Date().toISOString(),
      };
      localStorage.setItem(MOCK_BLOCK_KEY, JSON.stringify([...rows.filter(r => r !== prev), next]));
      return;
    }
    const { error } = await supabase!.rpc('submit_block_result', {
      p_block: blockId, p_part: part, p_correct: correct, p_total: total, p_passed: passed,
    });
    if (error) throw error;
  },
};

// ----------------------- LEARNING PATH RESULTS -----------------------
// Every other path step (lessons, mini-tests, exams, IELTS and DTM tests),
// migration 0040. Used only by lib/learningSync.ts.

/** Savollar tarixi (word_memory, 0041) — ilova bilan umumiy. */
export const itemMemory = {
  async getAll(): Promise<Record<string, Memory> | null> {
    if (useMock) return null;
    const { data, error } = await supabase!.rpc('my_word_memory');
    if (error) throw error;
    return (data ?? {}) as Record<string, Memory>;
  },
  async save(rows: Record<string, Memory>): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.rpc('save_word_memory', { p_rows: rows });
    if (error) throw error;
  },
};

/** Savol qiyinligi (migratsiya 0044, lib/calibration.ts). */
export const calibrationApi = {
  async save(rows: Record<string, [0 | 1, number]>): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.rpc('save_question_answers', { p_rows: rows });
    if (error) throw error;
  },
  /** Savol kaliti → tuzatish (logit). null — namuna rejimi. */
  async difficulty(): Promise<Record<string, number> | null> {
    if (useMock) return null;
    const { data, error } = await supabase!.rpc('question_difficulty');
    if (error) throw error;
    return (data ?? {}) as Record<string, number>;
  },
  /** Dev Panel → Savollar. */
  async report(): Promise<QuestionReport> {
    if (useMock) return MOCK_QUESTION_REPORT;
    const { data, error } = await supabase!.rpc('admin_question_report');
    if (error) throw error;
    return data as QuestionReport;
  },
};
export interface MlMark {
  mark: number; level: string; reason: string; next: string; missing: string[]
  feedback: { wrong: string; right: string; note: string }[]
  transcript?: string
}
/** Serverdagi funksiya eski bo'lsa, u boshqa shakldagi javob qaytaradi — ball sifatida qabul qilinmaydi. */
function checkedMark(m: MlMark): MlMark {
  if (typeof m?.mark !== 'number' || !Array.isArray(m.feedback) || !Array.isArray(m.missing)) throw new Error('grading failed');
  return m;
}
const MOCK_MARK: MlMark = {
  mark: 3, level: 'B1', reason: "Topshiriq bajarilgan, lekin murakkab gaplar kam, shuning uchun keyingi ballga yetmadi.", next: "Kamida ikkita gapni although yoki because bilan bog'lang.",
  missing: [], feedback: [{ wrong: 'I am agree with you', right: 'I agree with you', note: "agree — fe'l, oldidan am kerak emas." }],
};

/** Ochiq daraja testi hisoblagichi (migratsiya 0045): faqat umumiy kunlik sonlar. */
export const levelTestStats = {
  async count(event: string, lang: string, level = ''): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.rpc('count_level_test', { p_event: event, p_lang: lang, p_level: level });
    if (error) throw error;
  },
  async report(): Promise<{ events: Record<string, number>; levels: Record<string, number> }> {
    if (useMock) return { events: { shared_visit: 40, start: 120, finish: 87, share: 21, signup: 14 }, levels: { A1: 20, A2: 31, B1: 24, B2: 9, C1: 3 } };
    const { data, error } = await supabase!.rpc('admin_level_test_report');
    if (error) throw error;
    return data as { events: Record<string, number>; levels: Record<string, number> };
  },
};
export interface QuestionReport {
  answers: number; learners: number; items: number; measured: number;
  /** `z` — necha standart og'ish yomon (manfiy). */
  rows: { item: string; n: number; ok: number; expected: number; z: number }[];
}
const MOCK_QUESTION_REPORT: QuestionReport = {
  answers: 1240, learners: 18, items: 610, measured: 74,
  rows: [{ item: '#place:a2-3', n: 12, ok: 3, expected: 8.4, z: -3.1 }, { item: '#exam:elementary-grammar-4', n: 9, ok: 3, expected: 6.2, z: -2.2 }],
};

export const learningProgress = {
  /** 'YYYY-MM-DD' days the learner opened the app or the site (0027). */
  async getActiveDays(): Promise<string[]> {
    if (useMock) return [];
    const { data, error } = await supabase!.rpc('my_active_days');
    if (error) throw error;
    return (data ?? []) as string[];
  },

  /** null = nothing to sync with (mock mode). Throws when the server can't answer. */
  async getAll(): Promise<Record<string, { correct: number; total: number }> | null> {
    if (useMock) return null;
    const { data, error } = await supabase!.rpc('my_learning_progress');
    if (error) throw error;
    return Object.fromEntries(Object.entries((data ?? {}) as Record<string, [number, number]>)
      .map(([id, [correct, total]]) => [id, { correct, total }]));
  },

  async save(rows: Record<string, { correct: number; total: number }>): Promise<void> {
    if (useMock) return;
    const { error } = await supabase!.rpc('save_learning_progress', {
      p_rows: Object.fromEntries(Object.entries(rows).map(([id, r]) => [id, [r.correct, r.total]])),
    });
    if (error) throw error;
  },
};
