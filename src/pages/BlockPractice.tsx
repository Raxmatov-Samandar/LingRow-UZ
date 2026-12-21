// =============================================================================
// Curriculum block Reading / Listening — taken on the website only.
// The mobile app has no Reading/Listening for curriculum blocks: it reads the
// result from block_progress (same account) and closes the block once both
// parts here are passed. Content: src/data/blocks/practice.json
// (generator: scripts/blocks/make_block_practice.py).
// =============================================================================
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useActivity } from '@/store/activity';
import { useAuth } from '@/store/auth';
import { useProgress } from '@/store/progress';
import { blockPractice, type BlockPart, type BlockResult } from '@/lib/api';
import { cn } from '@/lib/cn';
import { Pause, Play, RotateCcw, SkipBack, SkipForward } from 'lucide-react';
import practice from '@/data/blocks/practice.json';

interface PracticeQuestion { id: string; prompt: string; options: string[]; correctIndex: number; explanation: string }
interface BlockData {
  level: string;
  topic: string;
  reading: { title: string; text: string; questions: PracticeQuestion[] };
  listening: { title: string; lines: { speaker: string; text: string }[]; questions: PracticeQuestion[] };
}

const DATA = practice as { passMark: number; blocks: Record<string, BlockData> };
const BLOCK_IDS = Object.keys(DATA.blocks).sort();
/** Levels that have website practice, in curriculum order. */
const LEVELS = (['beginner', 'elementary', 'intermediate', 'advanced'] as const)
  .filter(l => BLOCK_IDS.some(id => DATA.blocks[id].level === l));
const PARTS: BlockPart[] = ['reading', 'listening'];
const PASS_XP = 20;

export const correctNeeded = (total: number) => Math.ceil(DATA.passMark * total);

const blockNumber = (id: string) => Number(id.split('-')[1] ?? 0);

function shuffle<T>(xs: T[]): T[] {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Options are stored with the correct answer first; show them shuffled. */
function shuffledQuestions(qs: PracticeQuestion[]) {
  return qs.map(q => {
    const correct = q.options[q.correctIndex];
    // True / False (/ Not given) keeps its natural order.
    const options = q.options.includes('True')
      ? ['True', 'False', 'Not given'].filter(o => q.options.includes(o))
      : shuffle(q.options);
    return { ...q, options, correctIndex: options.indexOf(correct) };
  });
}

function useResults() {
  const [results, setResults] = useState<BlockResult[] | null>(null);
  const [error, setError] = useState(false);
  const reload = useCallback(() => {
    blockPractice.getResults().then(setResults).catch(() => { setError(true); setResults([]); });
  }, []);
  useEffect(reload, [reload]);
  return { results, error, reload };
}

export function BlockPractice() {
  const { blockId, part } = useParams();
  if (blockId && DATA.blocks[blockId] && (part === 'reading' || part === 'listening')) {
    return <PracticeRun key={`${blockId}-${part}`} blockId={blockId} part={part} />;
  }
  return <BlockList />;
}

function BlockList() {
  const { t } = useTranslation();
  const { results, error } = useResults();
  const byKey = useMemo(() => new Map((results ?? []).map(r => [`${r.blockId}:${r.part}`, r])), [results]);
  const [params, setParams] = useSearchParams();
  const userLevel = useAuth(s => s.onboarding.level);
  // ?level= survives going into a block and back; otherwise open the learner's own level.
  const level = LEVELS.find(l => l === params.get('level')) ?? LEVELS.find(l => l === userLevel) ?? LEVELS[0];
  const ids = BLOCK_IDS.filter(id => DATA.blocks[id].level === level);
  const doneBlocks = ids.filter(id => PARTS.every(p => byKey.get(`${id}:${p}`)?.passed)).length;

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🧩" bannerTitle={t('blocks.title')} bannerSubtitle={t('blocks.subtitle')} />
        <section className="glass-panel p-5 sm:p-6 flex-1 min-h-0 overflow-auto">
          <div className="flex flex-wrap gap-2 mb-4">
            {LEVELS.map(l => (
              <button key={l} type="button" aria-pressed={l === level}
                onClick={() => setParams({ level: l }, { replace: true })}
                className={cn('rounded-full px-4 py-1.5 text-sm border transition active:scale-[0.97]',
                  l === level ? 'border-sky-400 bg-sky-400/20 text-white' : 'border-white/15 bg-white/5 text-slate-200 hover:bg-white/10')}>
                {t(`onboarding.level.${l}`)}
              </button>
            ))}
          </div>
          <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
            <div>
              <h2 className="text-lg font-semibold text-white">{t('blocks.levelTitle', { level: t(`onboarding.level.${level}`), n: ids.length })}</h2>
              <p className="text-sm text-slate-300">{t('blocks.appNote', { n: correctNeeded(5) })}</p>
            </div>
            <span className="text-sm text-slate-200 rounded-full bg-white/10 px-3 py-1">
              {t('blocks.doneCount', { done: doneBlocks, total: ids.length })}
            </span>
          </div>
          {error && <p className="text-sm text-amber-300 mb-3">{t('blocks.loadError')}</p>}
          <div className="grid gap-3 grid-cols-1 lg:grid-cols-2">
            {ids.map(id => {
              const b = DATA.blocks[id];
              return (
                <div key={id} className="crystal-card p-4 flex flex-col gap-3" data-testid={`block-${id}`}>
                  <div>
                    <div className="text-xs uppercase tracking-wide text-slate-400">{t('blocks.blockN', { n: blockNumber(id) })}</div>
                    <div lang="uz" className="text-base font-semibold text-white">{b.topic}</div>
                  </div>
                  <div className="grid grid-cols-2 gap-2">
                    {PARTS.map(p => {
                      const r = byKey.get(`${id}:${p}`);
                      return (
                        <Link key={p} to={`/blocks/${id}/${p}`}
                          className={cn('rounded-xl px-3 py-2 text-sm border transition active:scale-[0.97]',
                            r?.passed ? 'border-emerald-400/50 bg-emerald-400/10 text-emerald-100'
                                      : 'border-white/15 bg-white/5 text-slate-100 hover:bg-white/10')}>
                          <div className="font-medium">{p === 'reading' ? 'Reading' : 'Listening'}</div>
                          <div className="text-xs opacity-80">
                            {r == null ? (results == null ? '…' : t('blocks.notTaken'))
                              : r.passed ? t('blocks.passed', { c: r.correct, n: r.total })
                              : t('blocks.tryAgain', { c: r.correct, n: r.total })}
                          </div>
                        </Link>
                      );
                    })}
                  </div>
                </div>
              );
            })}
          </div>
        </section>
      </AppShell>
    </>
  );
}

/** Reads the dialogue aloud: speaker A — US voice, B — UK voice. Line-based player
 *  (play / pause / seek to a line / speed); pause stops the current line and resumes from its start. */
type PlayerStatus = 'idle' | 'playing' | 'paused' | 'ended';
const RATES = [0.75, 0.9, 1] as const;

function useDialogue(lines: { speaker: string; text: string }[]) {
  const [status, setStatus] = useState<PlayerStatus>('idle');
  const [line, setLine] = useState(0);
  const [frac, setFrac] = useState(0);
  const [rate, setRate] = useState<number>(0.9);
  const run = useRef(0);
  const supported = typeof window !== 'undefined' && 'speechSynthesis' in window;

  useEffect(() => () => { run.current++; if (supported) window.speechSynthesis.cancel(); }, [supported]);

  const playFrom = useCallback((start: number, r: number = rate) => {
    if (!supported || !lines.length) return;
    const synth = window.speechSynthesis;
    const token = ++run.current;
    synth.cancel();
    const voices = synth.getVoices().filter(v => v.lang.startsWith('en'));
    const pick = (lang: string) => voices.find(v => v.lang.replace('_', '-') === lang) ?? voices[0];
    const us = pick('en-US');
    const uk = pick('en-GB');
    setStatus('playing');
    const speak = (i: number) => {
      if (token !== run.current) return;
      if (i >= lines.length) { setStatus('ended'); setLine(lines.length - 1); setFrac(1); return; }
      setLine(i);
      setFrac(0);
      const text = lines[i].text;
      const u = new SpeechSynthesisUtterance(text);
      const v = lines[i].speaker === 'A' ? us : uk;
      if (v) u.voice = v;
      u.lang = lines[i].speaker === 'A' ? 'en-US' : 'en-GB';
      u.rate = r;
      u.onboundary = e => { if (token === run.current) setFrac(Math.min(1, e.charIndex / text.length)); };
      u.onend = () => { if (token !== run.current) return; setFrac(1); setTimeout(() => speak(i + 1), 350); };
      u.onerror = () => { if (token === run.current) setStatus('paused'); };
      synth.speak(u);
    };
    speak(Math.max(0, Math.min(start, lines.length - 1)));
  }, [lines, rate, supported]);

  const pause = useCallback(() => {
    run.current++;
    if (supported) window.speechSynthesis.cancel();
    setFrac(0);
    setStatus('paused');
  }, [supported]);

  const stop = useCallback(() => {
    run.current++;
    if (supported) window.speechSynthesis.cancel();
    setStatus('idle');
    setLine(0);
    setFrac(0);
  }, [supported]);

  const toggle = useCallback(() => {
    if (status === 'playing') pause();
    else playFrom(status === 'paused' ? line : 0);
  }, [status, line, pause, playFrom]);

  const seek = useCallback((i: number) => {
    if (status === 'playing') playFrom(i);
    else { setLine(Math.max(0, Math.min(i, lines.length - 1))); setFrac(0); setStatus(s => (s === 'idle' || s === 'ended' ? 'paused' : s)); }
  }, [status, lines.length, playFrom]);

  const cycleRate = useCallback(() => {
    const next = RATES[(RATES.indexOf(rate as typeof RATES[number]) + 1) % RATES.length];
    setRate(next);
    if (status === 'playing') playFrom(line, next);
  }, [rate, status, line, playFrom]);

  return { supported, status, playing: status === 'playing', line, frac, rate, toggle, seek, stop, cycleRate, count: lines.length };
}

/** Audio-player style controls for the TTS dialogue. */
function DialoguePlayer({ d }: { d: ReturnType<typeof useDialogue> }) {
  const { t } = useTranslation();
  const started = d.status !== 'idle';
  const shownLine = started ? d.line + 1 : 0;
  return (
    <div className="rounded-2xl border border-white/15 bg-white/5 p-3 sm:p-4" data-testid="dialogue-player">
      <div className="flex gap-1 h-2" role="group" aria-label={t('blocks.transcript')}>
        {Array.from({ length: d.count }, (_, i) => {
          const fill = !started ? 0 : i < d.line ? 1 : i > d.line ? 0 : d.status === 'ended' ? 1 : d.frac;
          return (
            <button key={i} type="button" disabled={!d.supported} onClick={() => d.seek(i)}
              aria-label={t('blocks.lineOf', { i: i + 1, n: d.count })}
              className="relative flex-1 h-full rounded-full bg-white/15 overflow-hidden hover:bg-white/25">
              <span className="absolute inset-y-0 left-0 bg-sky-400 transition-[width] duration-200"
                    style={{ width: `${fill * 100}%` }} />
            </button>
          );
        })}
      </div>
      <div className="mt-3 flex items-center gap-2">
        <button type="button" disabled={!d.supported || shownLine <= 1}
          onClick={() => d.seek(d.line - 1)} aria-label={t('blocks.prevLine')}
          className="grid place-items-center w-9 h-9 rounded-full text-slate-200 hover:bg-white/10 disabled:opacity-30">
          <SkipBack size={18} />
        </button>
        <button type="button" disabled={!d.supported}
          onClick={d.toggle}
          aria-label={d.playing ? t('blocks.pause') : t('blocks.play')}
          className="grid place-items-center w-12 h-12 rounded-full bg-sky-500 hover:bg-sky-400 text-white shadow-lg shadow-sky-500/30 active:scale-95 disabled:opacity-40">
          {d.playing ? <Pause size={22} fill="currentColor" /> : d.status === 'ended' ? <RotateCcw size={22} /> : <Play size={22} fill="currentColor" className="ml-0.5" />}
        </button>
        <button type="button" disabled={!d.supported || !started || d.line >= d.count - 1}
          onClick={() => d.seek(d.line + 1)} aria-label={t('blocks.nextLine')}
          className="grid place-items-center w-9 h-9 rounded-full text-slate-200 hover:bg-white/10 disabled:opacity-30">
          <SkipForward size={18} />
        </button>
        <div className="flex-1 min-w-0 pl-1 text-xs text-slate-300 leading-tight">
          <div className="whitespace-nowrap">{t('blocks.lineOf', { i: shownLine, n: d.count })}</div>
          {d.status === 'paused' && <div className="text-slate-400">{t('blocks.paused')}</div>}
        </div>
        <button type="button" disabled={!d.supported} onClick={d.cycleRate}
          aria-label={t('blocks.speed')}
          className="shrink-0 rounded-lg px-2 py-1 text-xs font-semibold text-slate-200 border border-white/15 hover:bg-white/10 disabled:opacity-40">
          {d.rate}×
        </button>
      </div>
    </div>
  );
}

function PracticeRun({ blockId, part }: { blockId: string; part: BlockPart }) {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const log = useActivity(s => s.log);
  const addXp = useProgress(s => s.addXp);
  const block = DATA.blocks[blockId];
  const listUrl = `/blocks?level=${block.level}`;
  const content = part === 'reading' ? block.reading : block.listening;
  const [questions] = useState(() => shuffledQuestions(content.questions));
  const [answers, setAnswers] = useState<(number | null)[]>(() => questions.map(() => null));
  const [submitted, setSubmitted] = useState(false);
  const [save, setSave] = useState<'idle' | 'saving' | 'saved' | 'error'>('idle');
  const { results } = useResults();
  const prev = results?.find(r => r.blockId === blockId && r.part === part);
  const dialogue = useDialogue(part === 'listening' ? block.listening.lines : []);

  const correct = questions.filter((q, i) => answers[i] === q.correctIndex).length;
  const total = questions.length;
  const passed = correct >= correctNeeded(total);
  const allAnswered = answers.every(a => a != null);
  const partLabel = part === 'reading' ? 'Reading' : 'Listening';

  const store = useCallback(() => {
    setSave('saving');
    blockPractice.submit(blockId, part, correct, total, passed)
      .then(() => setSave('saved'))
      .catch(() => setSave('error'));
  }, [blockId, part, correct, total, passed]);

  const submit = () => {
    dialogue.stop();
    setSubmitted(true);
    log(part === 'reading' ? 'reading_completed' : 'quiz_submitted', { block: blockId, part, correct, total, passed });
    if (passed && !prev?.passed) addXp(PASS_XP);
    store();
  };

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={part === 'reading' ? '📖' : '🎧'}
                bannerTitle={`${t('blocks.blockN', { n: blockNumber(blockId) })} · ${partLabel}`}
                bannerSubtitle={block.topic} />
        <section className="glass-panel p-5 sm:p-6 flex-1 min-h-0 overflow-auto">
          <button type="button" onClick={() => navigate(listUrl)}
                  className="text-sm text-slate-300 hover:text-white mb-4">← {t('blocks.back')}</button>

          <div className="grid gap-5 grid-cols-1 lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
            <div className="crystal-card p-5">
              <h2 lang="en" className="text-lg font-semibold text-white mb-3">{content.title}</h2>
              {part === 'reading' ? (
                <p lang="en" className="text-slate-100 leading-7 whitespace-pre-line">{block.reading.text}</p>
              ) : (
                <div className="flex flex-col gap-3">
                  <p className="text-sm text-slate-300">{t('blocks.listenHint')}</p>
                  {!dialogue.supported && <p className="text-sm text-amber-300">{t('blocks.noTts')}</p>}
                  <DialoguePlayer d={dialogue} />
                  {submitted && (
                    <div className="mt-2 flex flex-col gap-1.5" data-testid="transcript">
                      <div className="text-xs uppercase tracking-wide text-slate-400">{t('blocks.transcript')}</div>
                      {block.listening.lines.map((l, i) => (
                        <p lang="en" key={i} className="text-sm text-slate-100"><b className="text-slate-300">{l.speaker}:</b> {l.text}</p>
                      ))}
                    </div>
                  )}
                </div>
              )}
            </div>

            <div className="flex flex-col gap-3">
              {questions.map((q, qi) => (
                <div key={q.id} className="crystal-card p-4">
                  <div lang="en" className="text-sm font-medium text-white mb-2">{qi + 1}. {q.prompt}</div>
                  <div lang="en" className="flex flex-wrap gap-2">
                    {q.options.map((o, oi) => {
                      const chosen = answers[qi] === oi;
                      const right = submitted && oi === q.correctIndex;
                      const wrong = submitted && chosen && oi !== q.correctIndex;
                      return (
                        <button key={o} type="button" disabled={submitted}
                          onClick={() => setAnswers(a => a.map((x, i) => (i === qi ? oi : x)))}
                          className={cn('rounded-lg px-3 py-1.5 text-sm border transition active:scale-[0.97]',
                            right ? 'border-emerald-400 bg-emerald-400/20 text-emerald-50'
                            : wrong ? 'border-rose-400 bg-rose-400/20 text-rose-50'
                            : chosen ? 'border-sky-400 bg-sky-400/20 text-white'
                            : 'border-white/15 bg-white/5 text-slate-100 hover:bg-white/10')}>
                          {o}
                        </button>
                      );
                    })}
                  </div>
                  {submitted && answers[qi] !== q.correctIndex && (
                    <p lang="en" className="text-xs text-slate-300 mt-2">{q.explanation}</p>
                  )}
                </div>
              ))}

              {!submitted ? (
                <button type="button" disabled={!allAnswered} onClick={submit}
                  className="rounded-xl px-4 py-3 bg-emerald-500/85 hover:bg-emerald-500 text-white font-semibold active:scale-[0.97] disabled:opacity-40">
                  {t('blocks.submit')}
                </button>
              ) : (
                <div className={cn('crystal-card p-4', passed ? 'ring-1 ring-emerald-400/60' : 'ring-1 ring-amber-400/60')} data-testid="result">
                  <div className="text-lg font-semibold text-white">
                    {passed ? t('blocks.resultPassed') : t('blocks.resultFailed', { n: correctNeeded(total) })}
                  </div>
                  <div className="text-sm text-slate-200">{t('blocks.score', { c: correct, n: total })}</div>
                  {passed && !prev?.passed && <div className="text-sm text-emerald-300">+{PASS_XP} XP</div>}
                  <div className="text-xs text-slate-300 mt-2">
                    {save === 'saving' ? t('blocks.saving')
                      : save === 'saved' ? t('blocks.saved')
                      : save === 'error' ? (
                        <span className="text-amber-300">
                          {t('blocks.saveError')}{' '}
                          <button type="button" className="underline" onClick={store}>{t('blocks.retry')}</button>
                        </span>
                      ) : null}
                  </div>
                  <div className="flex flex-wrap gap-2 mt-3">
                    {!passed && (
                      <button type="button" onClick={() => { setAnswers(questions.map(() => null)); setSubmitted(false); setSave('idle'); dialogue.stop(); }}
                        className="rounded-lg px-3 py-1.5 text-sm bg-white/10 hover:bg-white/15 text-white">{t('blocks.again')}</button>
                    )}
                    <Link to={listUrl} className="rounded-lg px-3 py-1.5 text-sm bg-white/10 hover:bg-white/15 text-white">{t('blocks.back')}</Link>
                  </div>
                </div>
              )}
            </div>
          </div>
        </section>
      </AppShell>
    </>
  );
}
