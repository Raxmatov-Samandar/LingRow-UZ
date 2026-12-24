import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Reading test page — driven by real Cambridge IELTS 18 GT Test 1 content by
// default, or a Cambridge-style PDF the dev has uploaded + parsed in
// /dev (Books tab). Layout follows the official format: passage on the left,
// questions on the right, section + part navigation, 60-min countdown,
// end-of-test scoring.
// =============================================================================
import { useEffect, useMemo, useRef, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useActivity } from '@/store/activity';
import { useSteps } from '@/store/steps';
import { PathNext } from '@/components/path/parts';
import { useWordNotes } from '@/store/wordNotes';
import { learning } from '@/lib/api';
import { getLang } from '@/i18n';
import { itemKey } from '@/lib/adaptive';
import { bookLabel, sortBooks, splitOptions } from '@/lib/cambridgeBooks';
import { bandOf } from '@/lib/ieltsBand';
import { ieltsDifficulty, learnText, TEXT_TYPES, type TextType } from '@/lib/textSkill';
import { NewWords, TypeReview } from '@/components/path/textSkill';
import { useAuth } from '@/store/auth';
import type { CambridgeBook } from '@/types';
import { AnnotatedText } from '@/components/ui/AnnotatedText';
import {
  TEST, type ReadingTest, type ReadingSection, type ReadingPart,
  type ReadingQuestion, type QuestionKind,
} from '@/data/reading/cambridge18-test1';

const VALID_KINDS = new Set<QuestionKind>([
  'tfng', 'paragraph_match', 'note_completion', 'table_completion', 'heading_match', 'summary_completion', 'mcq',
]);

const TYPE: Record<QuestionKind, TextType> = {
  tfng: 'tf', mcq: 'choice', paragraph_match: 'match', heading_match: 'heading', note_completion: 'gap', table_completion: 'gap', summary_completion: 'gap',
};
const guessOf = (q: ReadingQuestion) => (TYPE[q.kind] === 'gap' ? 0.02 : TYPE[q.kind] === 'tf' ? 1 / 3 : 1 / Math.max(2, q.options?.length ?? 4));
const passageText = (p: ReadingPart) => (Array.isArray(p.passage) ? p.passage.map(x => x.text).join('\n') : p.passage);

const BUILT_IN_BOOK = 'Cambridge IELTS 18 — General Training';

interface TestEntry { test: ReadingTest; book: string; label: string }

/** Diagrams of the "Label the diagram" groups, cut from the books: book-test-passage. */
const DIAGRAMS = new Set(['c11-t1-r2', 'c11-t2-r1', 'c16-t4-r1']);
const readingDiagram = (book: CambridgeBook, part: number) => {
  const id = `c${/IELTS (\d+)/.exec(book.title)?.[1]}-t${book.testNumber}-r${part}`;
  return DIAGRAMS.has(id) ? `/cambridge/reading/${id}.webp` : undefined;
};

/**
 * Turns a dev-uploaded, heuristically-parsed Cambridge PDF into the same
 * shape Reading.tsx already renders. The parser is a best-effort text
 * extraction (see src/lib/pdfParser.ts). Answers come from the book's
 * answer-key appendix (src/lib/answerKeyParser.ts) or are typed in the Dev
 * Panel; a question OCR couldn't key has empty `answers` and is rendered but
 * excluded from auto-grading below instead of being marked wrong.
 */
function devBookToReadingTest(book: CambridgeBook): ReadingTest {
  const sections: ReadingSection[] = book.parts.map((p, i) => {
    const yesNo = p.questions.some(q => q.kind === 'tfng' && (q.answers ?? []).some(a => /^(yes|no)$/i.test(a.trim())));
    return {
    num: (Math.min(i + 1, 3) as 1 | 2 | 3),
    title: `Section ${i + 1}`,
    parts: [{
      partNum: p.partNum,
      title: p.title,
      intro: p.intro,
      passage: p.passage || '(No passage text was extracted from this page range.)',
      questions: p.questions.map((q): ReadingQuestion => {
        const kind = VALID_KINDS.has(q.kind as QuestionKind) ? (q.kind as QuestionKind) : 'mcq';
        const split = kind === 'mcq' && !q.options?.length ? splitOptions(q.prompt) : null;
        return {
          num: q.num,
          kind,
          prompt: split ? split.stem : q.prompt,
          // Writer's-views passages are keyed YES/NO/NOT GIVEN, not TRUE/FALSE.
          options: kind === 'tfng' ? (yesNo ? ['Yes', 'No', 'Not Given'] : undefined) : split ? split.options : q.options,
          answers: q.answers ?? [],
          instructions: q.instructions,
          image: /^label the diagrams?/i.test(q.instructions ?? '') ? p.image ?? readingDiagram(book, p.partNum) : undefined,
        };
      }),
    }],
  };
  });

  const baseSource = bookLabel(book);
  return {
    id: book.id,
    source: book.testNumber != null ? `${baseSource} — Test ${book.testNumber}` : baseSource,
    module: book.module === 'AC' ? 'AC' : 'GT',
    durationMin: 60,
    sections: sections.length > 0 ? sections : [{ num: 1, title: 'Section 1', parts: [{ partNum: 1, title: book.title, passage: '(Nothing was parsed from this PDF.)', questions: [] }] }],
  };
}

export function Reading() {
  const { t } = useTranslation();
  const log = useActivity(s => s.log);
  const saveStep = useSteps(s => s.save);
  const [searchParams] = useSearchParams();
  const [devBooks, setDevBooks] = useState<CambridgeBook[]>([]);
  const [booksLoaded, setBooksLoaded] = useState(false);

  useEffect(() => {
    learning.getCambridgeBooksList().then(books =>
      setDevBooks(sortBooks(books.filter(b => b.kind === 'cambridge_ielts' && b.parts.length > 0)))
    ).finally(() => setBooksLoaded(true));
  }, []);

  const entries = useMemo<TestEntry[]>(
    // The built-in General Training test is hidden while uploaded books
    // exist (GT books will be uploaded separately); it stays as the
    // fallback when there are none (mock mode, offline).
    () => devBooks.length > 0
      ? devBooks.map((b, i) => ({
          test: devBookToReadingTest(b),
          book: bookLabel(b),
          label: `Test ${b.testNumber ?? i + 1}`,
        }))
      : [{ test: TEST, book: BUILT_IN_BOOK, label: 'Test 1' }],
    [devBooks]
  );
  const availableTests = useMemo(() => entries.map(e => e.test), [entries]);
  const books = useMemo(() => [...new Set(entries.map(e => e.book))], [entries]);

  const [testId, setTestId] = useState(searchParams.get('test') ?? '');
  const activeTest = availableTests.find(t => t.id === testId) ?? availableTests[0];
  const activeBook = entries.find(e => e.test.id === activeTest.id)?.book ?? entries[0].book;
  const bookTests = entries.filter(e => e.book === activeBook);

  const [sectionIdx, setSectionIdx] = useState(0);
  const [partIdx,    setPartIdx]    = useState(0);
  const [answers,    setAnswers]    = useState<Record<number, string>>({});
  const [submitted,  setSubmitted]  = useState(false);
  const [timeLeft,   setTimeLeft]   = useState(activeTest.durationMin * 60);
  const [running,    setRunning]    = useState(false);                      // manual start
  const passageRef = useRef<HTMLDivElement>(null);

  function selectTest(id: string) {
    setTestId(id);
    setSectionIdx(0);
    setPartIdx(0);
    setAnswers({});
    setSubmitted(false);
    setRunning(false);
    const t = availableTests.find(x => x.id === id);
    setTimeLeft((t?.durationMin ?? 60) * 60);
  }

  const section = activeTest.sections[Math.min(sectionIdx, activeTest.sections.length - 1)];
  const part    = section.parts[Math.min(partIdx, section.parts.length - 1)];
  const hasQuestions = part.questions.length > 0;

  // ── Countdown — only when running ───────────────────────────────────────
  useEffect(() => {
    if (!running || submitted) return;
    const id = setInterval(() => {
      setTimeLeft(t => {
        if (t <= 1) { setRunning(false); return 0; }
        return t - 1;
      });
    }, 1000);
    return () => clearInterval(id);
  }, [running, submitted]);
  useEffect(() => { if (timeLeft === 0 && !submitted) handleSubmit(); }, [timeLeft]); // eslint-disable-line

  function resetTimer() {
    setRunning(false);
    setTimeLeft(activeTest.durationMin * 60);
  }

  // log opening on mount
  useEffect(() => { if (booksLoaded) log('reading_completed', { passage: activeTest.source }); }, [activeTest.id, booksLoaded]); // eslint-disable-line

  // Reset scroll on section change
  useEffect(() => { passageRef.current?.scrollTo({ top: 0 }); }, [sectionIdx, partIdx]);

  // ── Score ──────────────────────────────────────────────────────────────
  // Questions with no extracted answer key (heuristic PDF parse) are shown
  // but excluded from grading — they'd otherwise always score as "wrong".
  const allQuestions = useMemo(
    () => activeTest.sections.flatMap(s => s.parts.flatMap(p => p.questions)),
    [activeTest]
  );
  const gradableQuestions = useMemo(() => allQuestions.filter(q => q.answers.length > 0), [allQuestions]);

  function isCorrect(q: ReadingQuestion, given: string): boolean | null {
    if (q.answers.length === 0) return null; // ungraded — no answer key available
    if (!given) return false;
    const norm = given.trim().toLowerCase();
    return q.answers.some(a => a.toLowerCase() === norm);
  }
  const correct = useMemo(
    () => gradableQuestions.filter(q => isCorrect(q, answers[q.num] ?? '') === true).length,
    [gradableQuestions, answers]
  );
  const total = gradableQuestions.length;
  const band  = bandOf('reading', activeTest.module, correct, total);
  const results = useSteps(s => s.results);
  const ownLevel = useAuth(s => s.onboarding.level);
  /** Hech bo'lmasa bitta javob berilgan bo'limlar: ochilmagan bo'lim — bilmaslik emas, ishlanmagan degani. */
  const tried = activeTest.sections.map((s, i) => ({ i, questions: s.parts.flatMap(p => p.questions).filter(q => q.answers.length > 0) }))
    .filter(s => s.questions.some(q => answers[q.num]));
  const byType = TEXT_TYPES.flatMap(type => {
    const own = tried.flatMap(s => s.questions).filter(q => TYPE[q.kind] === type);
    return own.length ? [{ type, total: own.length, right: own.filter(q => isCorrect(q, answers[q.num] ?? '')).length }] : [];
  });
  /** Zaif turdan eng ko'p savoli bor, hali topshirilmagan bo'lim. */
  function nextOfType(type: TextType) {
    let best: { entry: TestEntry; section: number; count: number } | null = null;
    for (const entry of entries) {
      if (entry.test.id === activeTest.id || results[`ielts:reading:${entry.test.id}`]) continue;
      entry.test.sections.forEach((s, section) => {
        const count = s.parts.flatMap(p => p.questions).filter(q => TYPE[q.kind] === type && q.answers.length > 0).length;
        if (count >= 3 && count > (best?.count ?? 0)) best = { entry, section, count };
      });
    }
    const b = best as { entry: TestEntry; section: number; count: number } | null;
    return b && { label: `${b.entry.book} · ${b.entry.label} · Section ${b.section + 1}`, count: b.count, go: () => { selectTest(b.entry.test.id); setSectionIdx(b.section); } };
  }

  // ?type=heading — shu savol turi ko'p bo'lgan, hali topshirilmagan bo'lim darhol ochiladi (Milliy sertifikat rejasidan).
  useEffect(() => {
    const type = TEXT_TYPES.find(x => x === searchParams.get('type'));
    if (booksLoaded && type && !searchParams.get('test')) nextOfType(type)?.go();
  }, [booksLoaded]); // eslint-disable-line

  function handleSubmit() {
    setSubmitted(true);
    log('quiz_submitted', { lesson: activeTest.id, score: total > 0 ? Math.round((correct / total) * 100) : 0, correct, total });
    // Reading ko'nikmasi faqat birinchi topshirishdan o'lchanadi (keyin javoblar tanish bo'ladi).
    if (!results[`ielts:reading:${activeTest.id}`]) {
      learnText('reading', tried.flatMap(s => s.questions.map(q => ({
        item: itemKey('rl', `${activeTest.id}-r${q.num}`), type: TYPE[q.kind], ok: isCorrect(q, answers[q.num] ?? '') === true, guess: guessOf(q),
        difficulty: ieltsDifficulty('reading', activeTest.module, s.i),
      }))), { level: ownLevel, ielts: true });
    }
    // Bo'sh topshirilgan (yoki vaqti tugagan) test yo'lda bajarilgan hisoblanmaydi.
    if (Object.values(answers).some(Boolean)) saveStep(`ielts:reading:${activeTest.id}`, correct, total);
  }

  // ── UI ─────────────────────────────────────────────────────────────────
  // Don't flash the built-in fallback test while the uploaded books load.
  if (!booksLoaded) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <div className="glass-panel px-4 py-6 text-sm text-slate-400">{t('common.loading')}</div>
        </AppShell>
      </>
    );
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={activeTest.source} bannerSubtitle={t('ui.tst.readingSub', { min: activeTest.durationMin, module: activeTest.module === 'AC' ? t('ui.tst.academic') : t('ui.tst.general') })} />

        {/* Test selector — pick a book, then one of its tests */}
        {availableTests.length > 1 && (
          <div className="glass-panel px-4 py-2.5 flex items-center gap-2 flex-wrap">
            <span className="text-[10px] tracking-[0.2em] text-slate-400">{t('ui.layout.book')}</span>
            <select
              value={activeBook}
              onChange={e => {
                const first = entries.find(x => x.book === e.target.value);
                if (first) selectTest(first.test.id);
              }}
              className="input-glass text-xs py-1.5 px-2.5 w-auto"
            >
              {books.map(b => (
                <option key={b} value={b}>{b}</option>
              ))}
            </select>
            {bookTests.length > 1 && (
              <div className="flex gap-1.5 flex-wrap">
                {bookTests.map(e => (
                  <button key={e.test.id}
                          onClick={() => selectTest(e.test.id)}
                          className={`px-3 py-1.5 rounded-full text-xs font-bold transition active:scale-[0.97]
                                      ${e.test.id === activeTest.id
                                        ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                        : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                    {e.label}
                  </button>
                ))}
              </div>
            )}
          </div>
        )}

        {/* Section / part navigator + timer */}
        <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
          <div className="flex gap-1.5">
            {activeTest.sections.map((s, i) => (
              <button key={i}
                      onClick={() => { setSectionIdx(i); setPartIdx(0); }}
                      className={`px-3 py-1.5 rounded-full text-xs font-bold transition
                                  ${i === sectionIdx
                                    ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                    : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                Section {s.num}
              </button>
            ))}
          </div>

          {section.parts.length > 1 && (
            <>
              <span className="text-slate-600">·</span>
              <div className="flex gap-1.5">
                {section.parts.map((p, i) => (
                  <button key={i}
                          onClick={() => setPartIdx(i)}
                          className={`px-2.5 py-1 rounded-full text-[11px] transition
                                      ${i === partIdx
                                        ? 'bg-cosmic-sky/15 border border-cosmic-sky/45 text-cosmic-sky'
                                        : 'border border-white/8 text-slate-400 hover:bg-white/[0.05]'}`}>
                    Part {p.partNum}
                  </button>
                ))}
              </div>
            </>
          )}

          <div className="ml-auto flex items-center gap-2">
            <span className={`text-xs font-mono tabular-nums ${timeLeft < 300 ? 'text-rose-300' : 'text-slate-300'}`}>
              <InlineIcon>⏱</InlineIcon> {fmt(timeLeft)}
            </span>

            <button
              onClick={() => setRunning(r => !r)}
              disabled={timeLeft === 0 || submitted}
              className={`px-3 py-1 rounded-full text-[11px] font-bold transition disabled:opacity-50
                          ${running
                            ? 'bg-rose-400/15 border border-rose-400/45 text-rose-300 hover:bg-rose-400/25'
                            : 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint hover:bg-cosmic-mint/25'}`}
              title={running ? t('ui.tst.pauseTimer') : t('ui.tst.startTimer')}>
              {running ? t('test.pause') : timeLeft < activeTest.durationMin * 60 ? t('test.resume') : t('test.start')}
            </button>
            <button onClick={resetTimer}
                    disabled={timeLeft === activeTest.durationMin * 60 || submitted}
                    title={t('ui.tst.resetTimer')}
                    className="px-2.5 py-1 rounded-full text-[11px] border border-white/10 text-slate-400 hover:bg-white/[0.05] disabled:opacity-40">
              ↻
            </button>

            <span className="text-xs text-slate-400 ml-2">
              {t('test.answered')} <b className="text-white">{Object.keys(answers).length}</b>/{total}
            </span>
            <button onClick={handleSubmit}
                    disabled={submitted}
                    className="btn-primary text-xs px-4 py-1.5 disabled:opacity-50">
              {submitted ? (total > 0 ? `Band ${band.toFixed(1)} · ${correct}/${total}` : t('test.submitted')) : t('test.submit')}
            </button>
          </div>
        </div>

        {/* Two-column passage / questions — PAPER STYLE for focus */}
        <section className="grid lg:grid-cols-2 grid-cols-1 gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <article lang="en" className="paper-panel overflow-auto" ref={passageRef}>
            <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">{section.title}</p>
            <h2 className="text-xl font-bold text-slate-900 mb-1">{part.title}</h2>
            {part.subtitle && <p className="text-sm text-slate-700 italic mb-3">{part.subtitle}</p>}

            <div className="text-[14px] leading-7 text-slate-800">
              {Array.isArray(part.passage)
                ? part.passage.map(p => (
                    <div key={p.label} className="mb-4">
                      <p>
                        <span className="inline-block w-6 h-6 mr-2 rounded-md bg-slate-900/10 text-slate-900 text-center font-bold">{p.label}</span>
                        {p.title && <b className="text-slate-900">{p.title}</b>}
                      </p>
                      <div className="mt-1"><AnnotatedText>{p.text}</AnnotatedText></div>
                    </div>
                  ))
                : <AnnotatedText>{part.passage}</AnnotatedText>}
            </div>
            <NotesSummary />
          </article>

          <aside lang="en" className="paper-panel overflow-auto flex flex-col gap-4">
            {hasQuestions ? (
              <>
                <p lang={getLang()} className="text-[10px] tracking-[0.25em] text-slate-500">
                  {t('test.questions')} {part.questions[0].num}–{part.questions[part.questions.length - 1].num}
                </p>
                {part.intro && (
                  <div className="rounded-xl border border-slate-300 bg-white/70 p-3.5 text-[13px] leading-6 text-slate-800 whitespace-pre-line">
                    {part.intro}
                  </div>
                )}
                {part.questions.map(q => (
                  <QuestionItem key={q.num} q={q}
                                value={answers[q.num] ?? ''}
                                onChange={(v) => setAnswers({ ...answers, [q.num]: v })}
                                submitted={submitted}
                                gradeState={submitted ? isCorrect(q, answers[q.num] ?? '') : null} />
                ))}
              </>
            ) : (
              <p lang={getLang()} className="text-sm text-slate-600 italic">{t('ui.tst.noQuestions')}</p>
            )}

            {submitted && <ScoreSummary correct={correct} total={total} band={band} />}
            {submitted && <TypeReview part="reading" module={activeTest.module} results={byType} next={nextOfType} />}
            {submitted && <NewWords key={`${activeTest.id}-${sectionIdx}-${partIdx}`} id={`${activeTest.id}:${sectionIdx}:${partIdx}`} title={t('practice.text.missedWords')} text={passageText(part)} tone="paper" max={12} />}
            {submitted && <PathNext stageId="ielts" stepId={`ielts:reading:${activeTest.id}`} tone="paper" />}
          </aside>
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Question rendering ─────────────────────────

function QuestionItem({
  q, value, onChange, submitted, gradeState,
}: {
  q: ReadingQuestion;
  value: string;
  onChange: (v: string) => void;
  submitted: boolean;
  /** true = correct, false = incorrect, null = no answer key to grade against */
  gradeState: boolean | null;
}) {
  const { t } = useTranslation();
  const ungraded = submitted && gradeState === null;
  const wrong = submitted && gradeState === false && value;
  const right = submitted && gradeState === true;

  return (
    <>
    {q.instructions && (
      <div className="rounded-xl border border-slate-300 bg-slate-900/[0.04] p-3.5 text-[13px] leading-6 text-slate-800 whitespace-pre-line">
        {q.instructions}
      </div>
    )}
    {q.image && (
      <a href={q.image} target="_blank" rel="noreferrer" className="block">
        <img lang="en" src={q.image} alt={q.instructions?.split('\n').filter(Boolean).pop()} loading="lazy"
             className="w-full rounded-xl border border-slate-300 bg-white" />
      </a>
    )}
    <div className={`rounded-xl p-3.5 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10'
                       : wrong ? 'border-rose-500/60 bg-rose-500/10'
                       : 'border-slate-300 bg-white/60'}`}>
      <p className="text-[13px] text-slate-800 mb-2 leading-snug">
        <b className="text-slate-900 mr-2">{q.num}.</b>
        {q.prompt}
      </p>

      {q.kind === 'tfng' && (
        <div className="flex gap-1.5 flex-wrap">
          {(q.options?.length ? q.options : ['True', 'False', 'Not Given']).map(opt => (
            <Choice key={opt} text={opt}
                    selected={value.toLowerCase() === opt.toLowerCase()}
                    onClick={() => onChange(opt)}
                    disabled={submitted} />
          ))}
        </div>
      )}

      {(q.kind === 'paragraph_match' || q.kind === 'mcq' || q.kind === 'heading_match') && q.options && (
        <div className={`flex gap-1.5 flex-wrap ${q.kind === 'mcq' ? 'flex-col' : ''}`}>
          {q.options.map((opt) => {
            const optLetter = opt.match(/^([A-Z]|i{1,3}|iv|v|vi{1,3}|ix|x)\b/)?.[1] ?? opt;
            const display = q.kind === 'mcq' ? opt : opt.length <= 3 ? opt : opt;
            return (
              <Choice key={opt}
                      text={display}
                      selected={value.toLowerCase() === optLetter.toLowerCase()}
                      onClick={() => onChange(optLetter)}
                      disabled={submitted}
                      wide={q.kind === 'mcq'} />
            );
          })}
        </div>
      )}

      {(q.kind === 'note_completion' || q.kind === 'table_completion' || q.kind === 'summary_completion') && (
        <input
          type="text"
          value={value}
          onChange={e => onChange(e.target.value)}
          disabled={submitted}
          placeholder={q.wordLimit ? t('ui.tst.typeLimit', { n: q.wordLimit }) : t('test.typeAnswer')}
          className="paper-input"
        />
      )}

      {ungraded && (
        <p lang={getLang()} className="text-[11px] text-slate-500 mt-2 italic">{t('ui.tst.ungraded')}</p>
      )}
      {wrong && (
        <p className="text-[11px] text-rose-700 mt-2">
          <span lang={getLang()}>{t('test.correctIs')}</span> <b>{q.answers.join(' / ')}</b>
        </p>
      )}
    </div>
    </>
  );
}

// ───────────────────────── Saved word notes summary ─────────────────────────

function NotesSummary() {
  const { t } = useTranslation();
  const notes = useWordNotes(s => s.notes);
  const remove = useWordNotes(s => s.remove);
  const list = Object.values(notes);
  if (list.length === 0) return null;

  return (
    <details className="mt-6 border-t border-slate-300 pt-4">
      <summary lang={getLang()} className="text-[11px] uppercase tracking-wider text-slate-500 cursor-pointer hover:text-slate-700">
        <InlineIcon>📒</InlineIcon> {t('ui.tst.savedWords', { n: list.length })}
      </summary>
      <div className="mt-3 grid grid-cols-1 sm:grid-cols-2 gap-2">
        {list.map(n => (
          <div key={n.word}
               className="rounded-lg p-2.5 bg-amber-50 border border-amber-200 text-[12px] flex items-start gap-2">
            <div className="flex-1 min-w-0">
              <p className="font-bold text-slate-900 lowercase">{n.word}</p>
              {n.translation && <p lang="" className="text-slate-700">{n.translation}</p>}
              {n.note && <p lang="" className="text-slate-500 italic mt-0.5">— {n.note}</p>}
            </div>
            <button onClick={() => remove(n.word)}
                    className="text-slate-400 hover:text-rose-600 leading-none text-base"
                    title={t('common.delete')}>×</button>
          </div>
        ))}
      </div>
    </details>
  );
}

function Choice({
  text, selected, onClick, disabled, wide,
}: { text: string; selected: boolean; onClick(): void; disabled: boolean; wide?: boolean }) {
  return (
    <button onClick={onClick} disabled={disabled}
            className={`text-left rounded-lg px-3 py-1.5 text-[12px] transition
                        ${wide ? 'w-full' : ''}
                        ${selected
                          ? 'bg-blue-600 border border-blue-700 text-white'
                          : 'border border-slate-300 text-slate-700 bg-white hover:bg-slate-100'}
                        disabled:opacity-80 disabled:cursor-default`}>
      {text}
    </button>
  );
}

function ScoreSummary({ correct, total, band }: { correct: number; total: number; band: number }) {
  const { t } = useTranslation();
  return (
    <div lang={getLang()} className="rounded-2xl p-4 border-2 border-emerald-500/50 bg-emerald-500/10 mt-2">
      <p className="text-sm font-bold text-emerald-700 mb-1">{t('test.testComplete')}</p>
      {total > 0 ? (
        <p className="text-[13px] text-slate-800">
          {t('test.overall')} <b className="text-slate-900">{correct}/{total}</b> · {t('test.estimatedBand')} <b className="text-slate-900">{band.toFixed(1)}</b>
        </p>
      ) : (
        <p className="text-[13px] text-slate-800">{t('ui.tst.noKey')}</p>
      )}
    </div>
  );
}

// ───────────────────────── helpers ─────────────────────────

function fmt(seconds: number): string {
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}
