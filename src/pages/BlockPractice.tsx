// =============================================================================
// Curriculum block Reading / Listening — taken on the website only.
// The mobile app has no Reading/Listening for curriculum blocks: it reads the
// result from block_progress (same account) and closes the block once both
// parts here are passed. Content: src/data/blocks/practice.json
// (generator: scripts/blocks/make_block_practice.py).
// =============================================================================
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useActivity } from '@/store/activity';
import { useProgress } from '@/store/progress';
import { blockPractice, type BlockPart, type BlockResult } from '@/lib/api';
import { cn } from '@/lib/cn';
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
    // True/False keeps its natural order.
    const options = q.options.length === 2 && q.options.includes('True') ? ['True', 'False'] : shuffle(q.options);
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
  const doneBlocks = BLOCK_IDS.filter(id => PARTS.every(p => byKey.get(`${id}:${p}`)?.passed)).length;

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🧩" bannerTitle={t('blocks.title')} bannerSubtitle={t('blocks.subtitle')} />
        <section className="glass-panel p-5 sm:p-6 flex-1 min-h-0 overflow-auto">
          <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
            <div>
              <h2 className="text-lg font-semibold text-white">{t('blocks.levelBeginner')}</h2>
              <p className="text-sm text-slate-300">{t('blocks.appNote', { n: correctNeeded(5) })}</p>
            </div>
            <span className="text-sm text-slate-200 rounded-full bg-white/10 px-3 py-1">
              {t('blocks.doneCount', { done: doneBlocks, total: BLOCK_IDS.length })}
            </span>
          </div>
          {error && <p className="text-sm text-amber-300 mb-3">{t('blocks.loadError')}</p>}
          <div className="grid gap-3 grid-cols-1 lg:grid-cols-2">
            {BLOCK_IDS.map(id => {
              const b = DATA.blocks[id];
              return (
                <div key={id} className="crystal-card p-4 flex flex-col gap-3" data-testid={`block-${id}`}>
                  <div>
                    <div className="text-xs uppercase tracking-wide text-slate-400">{t('blocks.blockN', { n: blockNumber(id) })}</div>
                    <div className="text-base font-semibold text-white">{b.topic}</div>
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

/** Reads the dialogue aloud: speaker A — US voice, B — UK voice. */
function useDialogue(lines: { speaker: string; text: string }[]) {
  const [playing, setPlaying] = useState(false);
  const [line, setLine] = useState(-1);
  const cancelled = useRef(false);
  const supported = typeof window !== 'undefined' && 'speechSynthesis' in window;

  const stop = useCallback(() => {
    cancelled.current = true;
    if (supported) window.speechSynthesis.cancel();
    setPlaying(false);
    setLine(-1);
  }, [supported]);

  useEffect(() => () => { cancelled.current = true; if (supported) window.speechSynthesis.cancel(); }, [supported]);

  const play = useCallback(() => {
    if (!supported) return;
    const synth = window.speechSynthesis;
    synth.cancel();
    cancelled.current = false;
    const voices = synth.getVoices().filter(v => v.lang.startsWith('en'));
    const pick = (lang: string) => voices.find(v => v.lang.replace('_', '-') === lang) ?? voices[0];
    const us = pick('en-US');
    const uk = pick('en-GB');
    setPlaying(true);
    const speak = (i: number) => {
      if (cancelled.current) return;
      if (i >= lines.length) { setPlaying(false); setLine(-1); return; }
      setLine(i);
      const u = new SpeechSynthesisUtterance(lines[i].text);
      const v = lines[i].speaker === 'A' ? us : uk;
      if (v) u.voice = v;
      u.lang = lines[i].speaker === 'A' ? 'en-US' : 'en-GB';
      u.rate = 0.9;
      u.onend = () => setTimeout(() => speak(i + 1), 350);
      u.onerror = () => { setPlaying(false); setLine(-1); };
      synth.speak(u);
    };
    speak(0);
  }, [lines, supported]);

  return { supported, playing, line, play, stop };
}

function PracticeRun({ blockId, part }: { blockId: string; part: BlockPart }) {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const log = useActivity(s => s.log);
  const addXp = useProgress(s => s.addXp);
  const block = DATA.blocks[blockId];
  const content = part === 'reading' ? block.reading : block.listening;
  const [questions] = useState(() => shuffledQuestions(content.questions));
  const [answers, setAnswers] = useState<(number | null)[]>(() => questions.map(() => null));
  const [submitted, setSubmitted] = useState(false);
  const [save, setSave] = useState<'idle' | 'saving' | 'saved' | 'error'>('idle');
  const [plays, setPlays] = useState(0);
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
          <button type="button" onClick={() => navigate('/blocks')}
                  className="text-sm text-slate-300 hover:text-white mb-4">← {t('blocks.back')}</button>

          <div className="grid gap-5 grid-cols-1 lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
            <div className="crystal-card p-5">
              <h2 className="text-lg font-semibold text-white mb-3">{content.title}</h2>
              {part === 'reading' ? (
                <p className="text-slate-100 leading-7 whitespace-pre-line">{block.reading.text}</p>
              ) : (
                <div className="flex flex-col gap-3">
                  <p className="text-sm text-slate-300">{t('blocks.listenHint')}</p>
                  {!dialogue.supported && <p className="text-sm text-amber-300">{t('blocks.noTts')}</p>}
                  <div className="flex gap-2">
                    <button type="button" disabled={!dialogue.supported}
                      onClick={() => { if (dialogue.playing) dialogue.stop(); else { setPlays(n => n + 1); dialogue.play(); } }}
                      className="rounded-xl px-4 py-2 bg-sky-500/80 hover:bg-sky-500 text-white font-medium active:scale-[0.97] disabled:opacity-40">
                      {dialogue.playing ? t('blocks.stop') : plays === 0 ? t('blocks.play') : t('blocks.replay')}
                    </button>
                    {dialogue.playing && (
                      <span className="self-center text-sm text-slate-300">
                        {t('blocks.lineOf', { i: dialogue.line + 1, n: block.listening.lines.length })}
                      </span>
                    )}
                  </div>
                  {submitted && (
                    <div className="mt-2 flex flex-col gap-1.5" data-testid="transcript">
                      <div className="text-xs uppercase tracking-wide text-slate-400">{t('blocks.transcript')}</div>
                      {block.listening.lines.map((l, i) => (
                        <p key={i} className="text-sm text-slate-100"><b className="text-slate-300">{l.speaker}:</b> {l.text}</p>
                      ))}
                    </div>
                  )}
                </div>
              )}
            </div>

            <div className="flex flex-col gap-3">
              {questions.map((q, qi) => (
                <div key={q.id} className="crystal-card p-4">
                  <div className="text-sm font-medium text-white mb-2">{qi + 1}. {q.prompt}</div>
                  <div className="flex flex-wrap gap-2">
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
                    <p className="text-xs text-slate-300 mt-2">{q.explanation}</p>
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
                      <button type="button" onClick={() => { setAnswers(questions.map(() => null)); setSubmitted(false); setSave('idle'); setPlays(0); }}
                        className="rounded-lg px-3 py-1.5 text-sm bg-white/10 hover:bg-white/15 text-white">{t('blocks.again')}</button>
                    )}
                    <Link to="/blocks" className="rounded-lg px-3 py-1.5 text-sm bg-white/10 hover:bg-white/15 text-white">{t('blocks.back')}</Link>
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
