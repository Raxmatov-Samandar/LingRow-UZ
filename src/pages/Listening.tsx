// =============================================================================
// Listening test page — Cambridge books uploaded + parsed in the Dev Panel
// (cambridge_books.listening_parts), pick a book then one of its tests.
// Each part's audio is the Dev Panel upload for slot `${bookId}-p${n}`.
// The built-in Cambridge IELTS 18 GT Test 1 is only the fallback when no
// books are available (mock mode, offline).
// =============================================================================
import { useEffect, useMemo, useState, useRef } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useActivity } from '@/store/activity';
import { learning } from '@/lib/api';
import { bookAudioSlot, bookLabel, sortBooks } from '@/lib/cambridgeBooks';
import type { CambridgeBook, CambridgeBookQuestion } from '@/types';
import { LIST_TEST, type ListeningQuestion, type ListeningPart, type ListeningKind } from '@/data/listening/cambridge18-test1';

/** A part as this page renders it: the static shape plus, for uploaded
 *  books, the audio slot and the OCR'd question-paper text. */
type Part = ListeningPart & { audioSlot?: string; paper?: string; image?: string };
interface Test { id: string; source: string; durationMin: number; parts: Part[] }
interface TestEntry { test: Test; book: string; label: string }

const BUILT_IN_BOOK = 'Cambridge IELTS 18 — General Training';

function staticTest(): Test {
  return {
    ...LIST_TEST,
    parts: LIST_TEST.parts.map(p => ({
      ...p,
      // 'audio/c18-t1-p1.mp3' -> slot 'c18-t1-p1'
      audioSlot: p.audioSrc?.split('/').pop()?.replace(/\.mp3$/i, ''),
    })),
  };
}

/** Options printed inline after the question ("... A camping B climbing C
 *  collecting"). Letters must appear in order, so a stray capital "A"
 *  inside the stem doesn't start the list. */
function splitOptions(prompt: string): { stem: string; options: string[] } | null {
  const starts: number[] = [];
  let from = 0;
  for (const letter of 'ABCDEFGHI') {
    const m = new RegExp(`(?:^|\\s)${letter}[\\s.)]+(?=\\S)`).exec(prompt.slice(from));
    if (!m) break;
    const at = from + m.index + (m[0].startsWith(letter) ? 0 : 1);
    starts.push(at);
    from = at + 1;
  }
  if (starts.length < 2) return null;
  const options = starts.map((at, i) => prompt.slice(at, starts[i + 1] ?? prompt.length).trim());
  return { stem: prompt.slice(0, starts[0]).trim(), options };
}

/** Letters listed in a matching box ("A ancient forts", "B waterways", ...). */
function boxLetters(paper: string): string[] {
  const seen = new Set<string>();
  // OCR reads a box's "I" as "|"
  for (const m of paper.matchAll(/^\s*([A-I|])\s+\S/gm)) seen.add(m[1] === '|' ? 'I' : m[1]);
  const letters: string[] = [];
  for (const l of 'ABCDEFGHI') { if (seen.has(l)) letters.push(l); else break; }
  return letters;
}

/** OCR'd answer gaps ("32...........ccccn.con..", "Europe ——") -> "____". */
function cleanPrompt(prompt: string): string {
  return prompt
    .replace(/\d{0,2}\s*(?:[.…_]{3,}[\w.…]*|[—–-]{2,}|\s—\s*$)/g, ' ____ ')
    .replace(/^[*®•·]\s*/, '')
    .replace(/\s{2,}/g, ' ')
    .trim();
}

function toQuestion(raw: CambridgeBookQuestion, paper: string): ListeningQuestion {
  const q = { ...raw, prompt: cleanPrompt(raw.prompt) };
  const answers = q.answers ?? [];
  const isLetter = answers.length > 0 && answers.every(a => /^[A-I]$/.test(a));
  if (q.kind === 'mcq' || isLetter) {
    const split = q.options?.length ? { stem: q.prompt, options: q.options } : splitOptions(q.prompt);
    // bare letters = answer box printed once for the group (matching)
    if (split && split.options.every(o => /^[A-I]$/.test(o))) return { num: q.num, kind: 'matching' as ListeningKind, prompt: split.stem, options: split.options, answers };
    if (split) return { num: q.num, kind: 'mcq', prompt: split.stem, options: split.options, answers };
    const letters = boxLetters(paper);
    if (letters.length >= 2) return { num: q.num, kind: 'matching' as ListeningKind, prompt: q.prompt, options: letters, answers };
  }
  return { num: q.num, kind: 'fill_in', prompt: q.prompt, answers };
}

function devBookToTest(book: CambridgeBook): Test {
  return {
    id: book.id,
    source: `${bookLabel(book)} — Test ${book.testNumber ?? 1} — Listening`,
    durationMin: 30,
    parts: book.listeningParts.map((p, i) => {
      const n = p.partNum || i + 1;
      const first = p.questions[0]?.num, last = p.questions[p.questions.length - 1]?.num;
      return {
        partNum: n as Part['partNum'],
        title: first != null ? `Part ${n} — Questions ${first}–${last}` : `Part ${n}`,
        groupTitle: /^part\s*\d+$/i.test(p.title) ? undefined : p.title,
        // the parser's intro is often just "Questions 1-10" -- the header says that
        intro: p.intro && !/^questions?\s*\d+\s*[-–]\s*\d+$/i.test(p.intro.trim()) ? p.intro : undefined,
        audioSlot: bookAudioSlot(book.id, n),
        paper: p.passage?.trim() || undefined,
        image: p.image,
        questions: p.questions.map(q => toQuestion(q, p.passage ?? '')),
      };
    }),
  };
}

const norm = (s: string) => s.trim().toLowerCase().replace(/\s+/g, ' ');

function isCorrect(q: ListeningQuestion, given: string) {
  if (!given || q.answers.length === 0) return false;
  return q.answers.some(a => norm(a) === norm(given));
}

export function Listening() {
  const { t } = useTranslation();
  const log = useActivity(s => s.log);
  const [searchParams] = useSearchParams();

  const [devBooks,    setDevBooks]    = useState<CambridgeBook[]>([]);
  const [booksLoaded, setBooksLoaded] = useState(false);
  const [audioMap,    setAudioMap]    = useState<Record<string, string>>({});

  useEffect(() => {
    learning.getCambridgeBooksList()
      .then(books => setDevBooks(sortBooks(books.filter(b => b.kind === 'cambridge_ielts' && b.listeningParts.length > 0))))
      .finally(() => setBooksLoaded(true));
    learning.getListeningAudioMap().then(setAudioMap);
  }, []);

  const entries = useMemo<TestEntry[]>(
    () => devBooks.length > 0
      ? devBooks.map((b, i) => ({ test: devBookToTest(b), book: bookLabel(b), label: `Test ${b.testNumber ?? i + 1}` }))
      : [{ test: staticTest(), book: BUILT_IN_BOOK, label: 'Test 1' }],
    [devBooks]
  );
  const books = useMemo(() => [...new Set(entries.map(e => e.book))], [entries]);

  const [testId,    setTestId]    = useState(searchParams.get('test') ?? '');
  const activeEntry = entries.find(e => e.test.id === testId) ?? entries[0];
  const test        = activeEntry.test;
  const bookTests   = entries.filter(e => e.book === activeEntry.book);

  const [partIdx,   setPartIdx]   = useState(0);
  const [answers,   setAnswers]   = useState<Record<number, string>>({});
  const [submitted, setSubmitted] = useState(false);
  const [timeLeft,  setTimeLeft]  = useState(30 * 60);
  const [running,   setRunning]   = useState(false);                  // manual start

  function selectTest(id: string) {
    setTestId(id);
    setPartIdx(0);
    setAnswers({});
    setSubmitted(false);
    setRunning(false);
    setTimeLeft((entries.find(e => e.test.id === id)?.test.durationMin ?? 30) * 60);
  }

  const part = test.parts[Math.min(partIdx, test.parts.length - 1)];
  // Prefer the Supabase upload for the part's slot; the built-in test
  // falls back to its static /public/audio path.
  const partSlot = part?.audioSlot ?? '';
  const partAudioSrc = audioMap[partSlot] ?? (part?.audioSrc ? `/${part.audioSrc}` : undefined);
  const partAudioUploaded = !!audioMap[partSlot];

  // Countdown — only when running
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
    setTimeLeft(test.durationMin * 60);
  }

  // Questions with no answer key are shown but left out of grading.
  const allQuestions = useMemo(() => test.parts.flatMap(p => p.questions), [test]);
  const gradable = useMemo(() => allQuestions.filter(q => q.answers.length > 0), [allQuestions]);
  const correct = useMemo(
    () => gradable.filter(q => isCorrect(q, answers[q.num] ?? '')).length,
    [gradable, answers]
  );
  const total = gradable.length;
  const band  = bandFromScore(correct);

  function handleSubmit() {
    setSubmitted(true);
    log('quiz_submitted', { lesson: `${test.id}-listening`, score: total ? Math.round((correct / total) * 100) : 0, correct, total });
  }

  if (!booksLoaded || !part) {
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
        <Topbar variant="banner" bannerTitle={test.source} bannerSubtitle={`Approx. 30 minutes · ${test.parts.length} parts · ${allQuestions.length} questions`} />

        {/* Test selector — pick a book, then one of its tests */}
        {entries.length > 1 && (
          <div className="glass-panel px-4 py-2.5 flex items-center gap-2 flex-wrap">
            <span className="text-[10px] tracking-[0.2em] text-slate-400">BOOK</span>
            <select
              value={activeEntry.book}
              onChange={e => {
                const first = entries.find(x => x.book === e.target.value);
                if (first) selectTest(first.test.id);
              }}
              className="input-glass text-xs py-1.5 px-2.5 w-auto"
            >
              {books.map(b => <option key={b} value={b}>{b}</option>)}
            </select>
            {bookTests.length > 1 && (
              <div className="flex gap-1.5 flex-wrap">
                {bookTests.map(e => (
                  <button key={e.test.id}
                          onClick={() => selectTest(e.test.id)}
                          className={`px-3 py-1.5 rounded-full text-xs font-bold transition active:scale-[0.97]
                                      ${e.test.id === test.id
                                        ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                        : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                    {e.label}
                  </button>
                ))}
              </div>
            )}
          </div>
        )}

        {/* Part nav + timer */}
        <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
          <div className="flex gap-1.5">
            {test.parts.map((p, i) => (
              <button key={p.partNum}
                      onClick={() => setPartIdx(i)}
                      className={`px-3 py-1.5 rounded-full text-xs font-bold transition
                                  ${i === partIdx
                                    ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                    : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                Part {p.partNum}
              </button>
            ))}
          </div>

          <div className="ml-auto flex items-center gap-2">
            <span className={`text-xs font-mono tabular-nums ${timeLeft < 300 ? 'text-rose-300' : 'text-slate-300'}`}>
              ⏱ {fmt(timeLeft)}
            </span>

            <button
              onClick={() => setRunning(r => !r)}
              disabled={timeLeft === 0 || submitted}
              className={`px-3 py-1 rounded-full text-[11px] font-bold transition disabled:opacity-50
                          ${running
                            ? 'bg-rose-400/15 border border-rose-400/45 text-rose-300 hover:bg-rose-400/25'
                            : 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint hover:bg-cosmic-mint/25'}`}
              title={running ? 'Pause timer' : 'Start timer'}>
              {running ? '❚❚ Pause' : timeLeft < test.durationMin * 60 ? '▶ Resume' : '▶ Start'}
            </button>
            <button onClick={resetTimer}
                    disabled={timeLeft === test.durationMin * 60 || submitted}
                    title="Reset timer"
                    className="px-2.5 py-1 rounded-full text-[11px] border border-white/10 text-slate-400 hover:bg-white/[0.05] disabled:opacity-40">
              ↻
            </button>

            <span className="text-xs text-slate-400 ml-2">
              Answered: <b className="text-white">{Object.values(answers).filter(Boolean).length}</b>/{allQuestions.length}
            </span>
            <button onClick={handleSubmit}
                    disabled={submitted}
                    className="btn-primary text-xs px-4 py-1.5 disabled:opacity-50">
              {submitted ? `Band ${band.toFixed(1)} · ${correct}/${total}` : 'Submit'}
            </button>
          </div>
        </div>

        {/* Audio + Questions — PAPER STYLE */}
        <section className="grid lg:grid-cols-[1.05fr_1fr] grid-cols-1 gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <div className="paper-panel flex flex-col gap-5 overflow-auto">
            <header>
              <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">{part.title}</p>
              {part.groupTitle && <h2 className="text-xl font-bold text-slate-900">{part.groupTitle}</h2>}
              {part.scenario && <p className="text-sm text-slate-700 italic mt-1">{part.scenario}</p>}
            </header>

            <AudioPlayer key={`${test.id}-${part.partNum}`} src={partAudioSrc} label={`Part ${part.partNum} audio`} />

            {part.intro && (
              <div className="rounded-xl px-4 py-3 bg-white/70 border border-slate-300 text-[13px] text-slate-800 leading-relaxed">
                {part.intro}
              </div>
            )}

            {part.image && (
              <img src={part.image} alt={part.groupTitle ?? part.title} loading="lazy"
                   className="w-full rounded-xl border border-slate-300 bg-white" />
            )}

            {part.paper && (
              <div className="rounded-xl px-4 py-3 bg-white/70 border border-slate-300">
                <p className="text-[10px] tracking-[0.2em] text-slate-500 mb-2">QUESTION PAPER</p>
                <p className="text-[12.5px] text-slate-800 leading-relaxed whitespace-pre-wrap">{part.paper}</p>
              </div>
            )}

            <div className="text-[12px] text-slate-600 leading-6">
              <p className="mb-1"><b className="text-slate-800">Tip:</b> press play, then answer in real-time. Pause if you need a moment.</p>
              {!partAudioUploaded && <p>No audio for this part yet — answers are still graded.</p>}
            </div>
          </div>

          <aside className="paper-panel overflow-auto flex flex-col gap-3">
            {part.questions.length > 0 && (
              <p className="text-[10px] tracking-[0.25em] text-slate-500">
                QUESTIONS {part.questions[0].num}–{part.questions[part.questions.length - 1].num}
              </p>
            )}
            {part.questions.map(q => (
              <QItem key={q.num} q={q}
                     value={answers[q.num] ?? ''}
                     onChange={(v) => setAnswers({ ...answers, [q.num]: v })}
                     submitted={submitted}
                     correct={submitted && isCorrect(q, answers[q.num] ?? '')} />
            ))}

            {submitted && <ScoreBox part={part} correct={correct} total={total} band={band} answers={answers} />}
          </aside>
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Audio player ─────────────────────────

function AudioPlayer({ src, label }: { src?: string; label: string }) {
  const audioRef = useRef<HTMLAudioElement>(null);
  const [playing, setPlaying] = useState(false);
  const [time,    setTime]    = useState(0);
  const [duration, setDuration] = useState(0);
  const [loaded,  setLoaded]  = useState(false);
  const [err,     setErr]     = useState<string | null>(null);

  useEffect(() => {
    const a = audioRef.current;
    if (!a) return;
    setPlaying(false); setTime(0); setDuration(0); setLoaded(false); setErr(null);
    const onLoaded = () => { setDuration(a.duration); setLoaded(true); setErr(null); };
    const onTime   = () => setTime(a.currentTime);
    const onPlay   = () => setPlaying(true);
    const onPause  = () => setPlaying(false);
    const onError  = () => setErr('Audio file not found. Upload it via Dev Panel → Audio.');
    a.addEventListener('loadedmetadata', onLoaded);
    a.addEventListener('timeupdate',     onTime);
    a.addEventListener('play',           onPlay);
    a.addEventListener('pause',          onPause);
    a.addEventListener('error',          onError);
    return () => {
      a.removeEventListener('loadedmetadata', onLoaded);
      a.removeEventListener('timeupdate',     onTime);
      a.removeEventListener('play',           onPlay);
      a.removeEventListener('pause',          onPause);
      a.removeEventListener('error',          onError);
    };
  }, [src]);

  function toggle() {
    const a = audioRef.current;
    if (!a) return;
    if (a.paused) a.play().catch(() => setErr('Browser blocked autoplay or file missing.'));
    else          a.pause();
  }
  function seek(pct: number) {
    const a = audioRef.current;
    if (!a || !duration) return;
    a.currentTime = duration * pct;
  }

  return (
    <div className="rounded-2xl p-4 bg-white/70 border border-slate-300">
      <audio ref={audioRef} src={src} preload="metadata" />
      <div className="flex items-center gap-3">
        <button onClick={toggle}
                className="w-12 h-12 rounded-full grid place-items-center bg-blue-600 shadow-[0_4px_14px_rgba(37,99,235,0.4)] text-white">
          {playing
            ? <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>
            : <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>}
        </button>

        <div className="flex-1">
          <div className="flex items-center justify-between text-[10px] text-slate-600 mb-1">
            <span>{label}</span>
            <span className="font-mono tabular-nums">{fmt(Math.floor(time))} / {duration ? fmt(Math.floor(duration)) : '--:--'}</span>
          </div>
          <div className="h-1.5 rounded-full bg-slate-300 cursor-pointer relative"
               onClick={(e) => {
                 const rect = e.currentTarget.getBoundingClientRect();
                 seek((e.clientX - rect.left) / rect.width);
               }}>
            <div className="h-full rounded-full bg-blue-600"
                 style={{ width: duration ? `${(time / duration) * 100}%` : '0%' }} />
          </div>
        </div>
      </div>
      {!loaded && err && (
        <p className="mt-2 text-[11px] text-rose-700">⚠ {err}</p>
      )}
    </div>
  );
}

// ───────────────────────── Question item ─────────────────────────

function QItem({
  q, value, onChange, submitted, correct,
}: { q: ListeningQuestion; value: string; onChange(v: string): void; submitted: boolean; correct: boolean }) {
  const wrong = submitted && value && !correct;
  const right = submitted && correct;
  return (
    <div className={`rounded-xl p-3 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10'
                       : wrong ? 'border-rose-500/60 bg-rose-500/10'
                       : 'border-slate-300 bg-white/60'}`}>
      <p className="text-[12.5px] text-slate-800 mb-2">
        <b className="text-slate-900 mr-2">{q.num}.</b>{q.prompt}
      </p>

      {q.kind === 'fill_in' && (
        <input value={value} onChange={e => onChange(e.target.value)} disabled={submitted}
               placeholder={q.wordLimit ? `≤ ${q.wordLimit} word${q.wordLimit > 1 ? 's' : ''}` : 'answer'}
               className="paper-input" />
      )}

      {(q.kind === 'mcq' || q.kind === 'matching') && q.options && (
        <div className={`flex gap-1.5 ${q.kind === 'mcq' ? 'flex-col' : 'flex-wrap'}`}>
          {q.options.map(opt => {
            const letter = opt.match(/^([A-Z])\b/)?.[1] ?? opt[0];
            return (
              <button key={opt} disabled={submitted}
                      onClick={() => onChange(letter)}
                      className={`text-left rounded-lg px-3 py-1.5 text-[12px] transition
                                  ${q.kind === 'mcq' ? 'w-full' : ''}
                                  ${value.toUpperCase() === letter
                                    ? 'bg-blue-600 border border-blue-700 text-white'
                                    : 'border border-slate-300 text-slate-700 bg-white hover:bg-slate-100'}`}>
                {opt}
              </button>
            );
          })}
        </div>
      )}

      {q.kind === 'pick_two' && q.options && (
        <PickTwo options={q.options} value={value} onChange={onChange} disabled={submitted} />
      )}

      {submitted && !correct && q.answers.length > 0 && (
        <p className="text-[11px] text-rose-700 mt-2">Correct: <b>{q.answers.join(' / ')}</b></p>
      )}
    </div>
  );
}

function PickTwo({ options, value, onChange, disabled }: { options: string[]; value: string; onChange(v: string): void; disabled: boolean }) {
  const picked = new Set(value.split(',').map(s => s.trim()).filter(Boolean));
  function toggle(letter: string) {
    if (disabled) return;
    if (picked.has(letter))      picked.delete(letter);
    else if (picked.size < 2)    picked.add(letter);
    else { picked.clear(); picked.add(letter); }
    onChange(Array.from(picked).join(','));
  }
  return (
    <div className="flex gap-1.5 flex-wrap">
      {options.map(opt => {
        const letter = opt.match(/^([A-Z])\b/)?.[1] ?? opt[0];
        return (
          <button key={opt} disabled={disabled}
                  onClick={() => toggle(letter)}
                  className={`rounded-lg px-3 py-1.5 text-[12px] transition
                              ${picked.has(letter)
                                ? 'bg-blue-600 border border-blue-700 text-white'
                                : 'border border-slate-300 text-slate-700 bg-white hover:bg-slate-100'}`}>
            {opt}
          </button>
        );
      })}
    </div>
  );
}

// ───────────────────────── Score box ─────────────────────────

function ScoreBox({ part, correct, total, band, answers }: { part: ListeningPart; correct: number; total: number; band: number; answers: Record<number, string> }) {
  const partRight = part.questions.filter(q => isCorrect(q, answers[q.num] ?? '')).length;
  return (
    <div className="rounded-2xl p-4 border-2 border-emerald-500/50 bg-emerald-500/10 mt-1">
      <p className="text-sm font-bold text-emerald-700 mb-1">Test complete</p>
      <p className="text-[13px] text-slate-800">Overall: <b className="text-slate-900">{correct}/{total}</b> · band <b className="text-slate-900">{band.toFixed(1)}</b></p>
      <p className="text-[11px] text-slate-600 mt-1">This part: {partRight}/{part.questions.length}</p>
    </div>
  );
}

function fmt(s: number): string {
  const m = Math.floor(s / 60); const sec = s % 60;
  return `${String(m).padStart(2,'0')}:${String(sec).padStart(2,'0')}`;
}

/** Cambridge GT Listening band conversion (rough). */
function bandFromScore(c: number): number {
  if (c >= 39) return 9.0;
  if (c >= 37) return 8.5;
  if (c >= 35) return 8.0;
  if (c >= 32) return 7.5;
  if (c >= 30) return 7.0;
  if (c >= 26) return 6.5;
  if (c >= 23) return 6.0;
  if (c >= 18) return 5.5;
  if (c >= 16) return 5.0;
  if (c >= 12) return 4.5;
  return 4.0;
}
