import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Speaking test page — full IELTS format with three parts.
// Tests: Cambridge IELTS 10–19 (4 each, from the books) + the LingRow mock.
//   Part 1 (4-5 min): Personal interview, multiple topics
//   Part 2 (3-4 min): 1-min prep + 2-min monologue from a cue card
//   Part 3 (4-5 min): Discussion related to Part 2 topic
// AI feedback per part via /functions/v1/grade-speaking (mock fallback).
// =============================================================================
import { useEffect, useRef, useState, type ReactNode } from 'react';
import { useSearchParams } from 'react-router-dom';
import { Trans, useTranslation } from 'react-i18next';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { SpeakingTilmo } from '@/components/ui/SpeakingTilmo';
import { MetricRing } from '@/components/ui/MetricRing';
import { TalkCard } from '@/components/speaking/TalkCard';
import { useSpace } from '@/components/speaking/useSpace';
import { useTalk, type Talk } from '@/components/speaking/useTalk';
import { plainQuestion, type Next } from '@/lib/tilmo/reply';
import { DailyLimit, learning } from '@/lib/api';
import { AiLimit } from '@/components/ui/AiLimit';
import { useActivity } from '@/store/activity';
import { useSteps } from '@/store/steps';
import type { SpeakingTest } from '@/data/speaking/test1';
import { SPEAKING_TESTS } from '@/data/cambridge/writingSpeaking';
import { CambridgeTestPicker, pickEntry } from '@/components/ui/CambridgeTestPicker';

type Part = 1 | 2 | 3;

/** After a failed grading request the server is left alone for a while; Tilmo answers by himself. */
const AI_REST = 5 * 60_000;
let aiRestUntil = 0;

interface PartFeedback {
  accuracy: number; fluency: number; pronunciation: number;
  tip: string; transcript?: string;
}

// ───────────────────────── Real microphone recording ─────────────────────────
// Records real audio via MediaRecorder — previously this page sent an empty
// Blob([], {type:'audio/webm'}) to grade-speaking on every submission, so no
// actual voice was ever captured or graded, mock mode or not.
function useAudioRecorder() {
  const { t } = useTranslation();
  const recorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const request = useRef(0);
  const [stream, setStream] = useState<MediaStream | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function start(): Promise<boolean> {
    const attempt = ++request.current;
    let input: MediaStream | undefined;
    setError(null);
    try {
      input = await navigator.mediaDevices.getUserMedia({ audio: true });
      if (attempt !== request.current) {
        input.getTracks().forEach(track => track.stop());
        setError(t('ui.tst.keepHolding'));   // released before the microphone was ready
        return false;
      }
      const recorder = new MediaRecorder(input);
      const chunks: Blob[] = [];
      chunksRef.current = chunks;
      recorder.ondataavailable = event => { if (event.data.size) chunks.push(event.data); };
      recorder.start();
      recorderRef.current = recorder;
      setStream(input);
      return true;
    } catch {
      input?.getTracks().forEach(track => track.stop());
      if (attempt === request.current) setError(t('ui.tst.micUnavailable'));
      return false;
    }
  }

  function stop(): Promise<Blob | null> {
    ++request.current;
    const recorder = recorderRef.current;
    recorderRef.current = null;
    setStream(null);
    if (!recorder || recorder.state === 'inactive') return Promise.resolve(null);
    return new Promise(resolve => {
      const chunks = chunksRef.current;
      recorder.onstop = () => {
        recorder.stream.getTracks().forEach(track => track.stop());
        resolve(chunks.length ? new Blob(chunks, { type: recorder.mimeType }) : null);
      };
      recorder.stop();
    });
  }

  useEffect(() => () => {
    ++request.current;
    const recorder = recorderRef.current;
    if (recorder && recorder.state !== 'inactive') recorder.stop();
    recorder?.stream.getTracks().forEach(track => track.stop());
    recorderRef.current = null;
  }, []);

  return { start, stop, error, stream };
}

export function Speaking() {
  const [params, setParams] = useSearchParams();
  const entry = pickEntry(SPEAKING_TESTS, params.get('test'));
  const picker = (
    <CambridgeTestPicker entries={SPEAKING_TESTS} activeId={entry.test.id}
                         onSelect={id => setParams({ test: id }, { replace: true })} />
  );
  // keyed: switching tests resets parts, recordings and feedback
  return <SpeakingTestView key={entry.test.id} test={entry.test} picker={picker} />;
}

function SpeakingTestView({ test: SPEAKING_TEST, picker }: { test: SpeakingTest; picker: ReactNode }) {
  const { t } = useTranslation();
  const log = useActivity(s => s.log);
  const saveStep = useSteps(s => s.save);

  const [part, setPart] = useState<Part>(1);
  const [feedback, setFeedback] = useState<Record<Part, PartFeedback | null>>({ 1: null, 2: null, 3: null });
  const [loading,  setLoading]  = useState(false);
  const [aiDown, setAiDown] = useState(false);
  const [limit, setLimit] = useState<DailyLimit | null>(null);
  const latest = useRef(0);
  const talk = useTalk();
  const { clear } = talk;
  useEffect(() => { clear(); }, [part, clear]);

  /** Marks the recording on the server. Resolves to the transcript, or null when the AI is not available. */
  async function submitPart(target: string, audio: Blob): Promise<string | null> {
    if (Date.now() < aiRestUntil) { setAiDown(true); return null; }
    const id = ++latest.current;
    setLoading(true);
    let r: PartFeedback;
    try {
      r = await learning.gradeSpeaking(audio, target);
    } catch (e) {
      if (e instanceof DailyLimit) setLimit(e);
      else { aiRestUntil = Date.now() + AI_REST; setAiDown(true); }
      if (id === latest.current) setLoading(false);
      return null;
    }
    setAiDown(false);
    setLimit(null);
    const band = +((r.accuracy + r.fluency + r.pronunciation) / 300 * 9).toFixed(1);
    log('speaking_practiced', { part, band, ...r });
    saveStep(`ielts:speaking:${SPEAKING_TEST.id}:${part}`, Math.min(100, Math.max(0, Math.round((r.accuracy + r.fluency + r.pronunciation) / 3))), 100);
    if (id === latest.current) { setFeedback(prev => ({ ...prev, [part]: r })); setLoading(false); }
    return r.transcript ?? null;
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={SPEAKING_TEST.source} bannerSubtitle={t('ui.tst.speakingSub', { a: SPEAKING_TEST.durationMin[0], b: SPEAKING_TEST.durationMin[1] })} />
        {picker}

        {/* Part nav */}
        <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
          <div className="flex gap-1.5">
            {([1, 2, 3] as Part[]).map(p => (
              <button key={p} onClick={() => setPart(p)}
                      className={`px-4 py-1.5 rounded-full text-xs font-bold transition
                                  ${p === part
                                    ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                    : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                Part {p} {feedback[p] && '✓'}
              </button>
            ))}
          </div>
          <span className="ml-auto text-xs text-slate-400">
            {part === 1 && t('ui.tst.p1Desc')}
            {part === 2 && t('ui.tst.p2Desc')}
            {part === 3 && t('ui.tst.p3Desc')}
          </span>
        </div>

        <section className="grid lg:grid-cols-[minmax(0,1fr)_360px] grid-cols-1 auto-rows-max lg:auto-rows-auto gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <div className="glass-panel min-w-0 overflow-hidden border-white/30 shadow-none after:hidden">
            <div className="h-full overflow-auto p-3 sm:p-6">
              {part === 1 && <Part1 test={SPEAKING_TEST} onPractice={submitPart} talk={talk} />}
              {part === 2 && <Part2 test={SPEAKING_TEST} onPractice={submitPart} talk={talk} />}
              {part === 3 && <Part3 test={SPEAKING_TEST} onPractice={submitPart} talk={talk} />}
            </div>
          </div>

          <aside className="glass-panel p-5 flex flex-col gap-4 overflow-auto">
            <header>
              <p className="text-[10px] tracking-[0.25em] text-slate-400 mb-1">{t('test.aiAssessment')}</p>
              <p className="text-sm text-slate-300">{t('ui.tst.feedbackFrom', { n: part })}</p>
            </header>

            <TalkCard talk={talk} />
            {loading && <p role="status" className="text-sm text-slate-300">{t('test.analysing')}</p>}
            {limit && !loading && <AiLimit limit={limit} />}
            {aiDown && !limit && !loading && <p className="text-xs text-slate-300">{t('ui.tst.aiDown')}</p>}
            {feedback[part] ? <FeedbackCard fb={feedback[part]!} /> : !aiDown && !limit && !loading && <p className="text-xs text-slate-400">{t('ui.tst.perAxis')}</p>}

            <div className="glass-soft rounded-2xl p-3 text-[11px] text-slate-400 mt-auto">
              <InlineIcon>{t('ui.tst.micNote')}</InlineIcon>
            </div>
          </aside>
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Part 1 ─────────────────────────

const NOTHING = Promise.resolve(null);
interface PartProps { test: SpeakingTest; onPractice(target: string, audio: Blob): Promise<string | null>; talk: Talk }

function Part1({ test: SPEAKING_TEST, onPractice, talk }: PartProps) {
  const { t } = useTranslation();
  const [topicIdx, setTopicIdx] = useState(0);
  const [qIdx, setQIdx] = useState(0);
  const mic = useAudioRecorder();
  const topic = SPEAKING_TEST.part1[topicIdx];
  const question = topic.questions[qIdx];
  const following = SPEAKING_TEST.part1[topicIdx + 1];
  const next: Next | undefined = qIdx < topic.questions.length - 1 ? { q: topic.questions[qIdx + 1] }
    : following && { q: following.questions[0], intro: `Now let's talk about ${plainQuestion(following.topic.replace('&', 'and')).toLowerCase()}.` };
  const goNext = () => { if (qIdx < topic.questions.length - 1) setQIdx(qIdx + 1); else { setTopicIdx(topicIdx + 1); setQIdx(0); } };

  return (
    <div className="flex flex-col gap-4 h-full">
      <div lang="en" className="flex flex-wrap gap-1.5">
        {SPEAKING_TEST.part1.map((t, i) => (
          <button key={t.topic} onClick={() => { talk.hush(); setTopicIdx(i); setQIdx(0); }}
                  className={`px-3 py-1.5 rounded-full text-[11px] transition
                              ${i === topicIdx
                                ? 'bg-cosmic-sky/15 border border-cosmic-sky/45 text-cosmic-sky'
                                : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
            {t.topic}
          </button>
        ))}
      </div>

      <div className="glass-soft rounded-2xl p-4 sm:p-6 flex-1 flex flex-col items-center justify-center text-center">
        <SpeakingTilmo stream={mic.stream} speech={talk.talker} thinking={talk.phase === 'thinking'} />
        <QuestionNav at={qIdx} total={topic.questions.length} onGo={i => { talk.hush(); setQIdx(i); }} />
        <p lang="en" className="text-xl xl:text-2xl text-white font-bold leading-snug max-w-xl">{question}</p>

        <div className="mt-4 max-w-full sm:mt-5">
          <HoldToSpeak mic={mic} talk={talk} onAnswer={audio => talk.answer(audio, { question, part: 1, next, onNext: goNext, server: audio ? onPractice(question, audio) : NOTHING })} />
        </div>
      </div>
    </div>
  );
}

// ───────────────────────── Part 2 ─────────────────────────

function Part2({ test: SPEAKING_TEST, onPractice, talk }: PartProps) {
  const { t } = useTranslation();
  const p2 = SPEAKING_TEST.part2;
  const [phase, setPhase] = useState<'idle' | 'prep' | 'speak' | 'done'>('idle');
  const [seconds, setSeconds] = useState(p2.prepSec);
  const { start: startRecording, stop: stopRecording, error: micError, stream } = useAudioRecorder();

  useEffect(() => {
    if (phase === 'idle' || phase === 'done') return;
    const id = setInterval(() => {
      setSeconds(s => {
        if (s <= 1) {
          if (phase === 'prep') { setPhase('speak'); return p2.speakSec; }
          setPhase('done');
          finish();
          return 0;
        }
        return s - 1;
      });
    }, 1000);
    return () => clearInterval(id);
  }, [phase]); // eslint-disable-line

  // the cue card is long: on a phone bring the timer into view when a phase starts
  const stage = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (phase === 'speak') void startRecording().then(ok => { if (ok) talk.listen(); });
    if (phase === 'prep' || phase === 'speak') stage.current?.scrollIntoView({ block: 'nearest' });
  }, [phase]); // eslint-disable-line

  async function finish() {
    const audio = await stopRecording();
    void talk.answer(audio, { question: p2.cueCard, part: 2, server: audio ? onPractice(p2.cueCard, audio) : NOTHING });
  }

  function start() { talk.prepare(); setPhase('prep'); setSeconds(p2.prepSec); }
  function speak() { talk.prepare(); setPhase('speak'); setSeconds(p2.speakSec); }
  function end() { setPhase('done'); void finish(); }
  // a two-minute talk is too long to hold a key: here each press moves on to the next step
  useSpace(() => { if (phase === 'idle') start(); else if (phase === 'prep') speak(); else if (phase === 'speak') end(); });

  return (
    <div className="flex flex-col gap-4 h-full">
      <div lang="en" className="rounded-2xl p-5 border-2 border-dashed border-cosmic-mint/40 bg-cosmic-mint/[0.04]">
        <p className="text-[10px] tracking-[0.25em] text-cosmic-mint mb-2">CUE CARD</p>
        <p className="text-xl font-bold text-white">{p2.cueCard}</p>
        <p className="mt-3 text-sm text-slate-300">You should say:</p>
        <ul className="mt-1 list-disc list-inside text-sm text-slate-200 space-y-0.5">
          {p2.bullets.map(b => <li key={b}>{b}</li>)}
        </ul>
        <p className="mt-2 text-sm text-slate-300">{p2.closing}</p>
      </div>

      <div ref={stage} className="flex-1 flex flex-col items-center justify-center text-center">
        {phase === 'idle' && (
          <>
            <p className="text-slate-300 mb-4"><Trans i18nKey="ui.tst.prepare" components={{ b: <b /> }} /></p>
            <button className="btn-mint" onClick={start}>{t('ui.tst.startPart2')}<SpaceKey /></button>
            {micError && <p className="mt-3 text-xs text-rose-300">{micError}</p>}
          </>
        )}
        {phase === 'prep' && (
          <>
            <p className="text-[10px] tracking-[0.25em] text-cosmic-sky mb-1">{t('ui.tst.preparation')}</p>
            <p className="text-6xl font-extrabold text-white tabular-nums">{seconds}</p>
            <p className="text-sm text-slate-400 mt-2">{t('ui.tst.prepHint')}</p>
            <button className="btn-ghost mt-4" onClick={speak}>{t('ui.tst.speakEarly')}<SpaceKey /></button>
          </>
        )}
        {phase === 'speak' && (
          <>
            <div className="flex items-center justify-center gap-3 sm:gap-6">
              <SpeakingTilmo stream={stream} size="md" />
              <div className="min-w-[7rem]">
                <p className="text-[10px] tracking-[0.25em] text-cosmic-mint mb-1">{t('ui.tst.speakNow')}</p>
                <p className="text-6xl font-extrabold text-cosmic-mint tabular-nums">{seconds}</p>
              </div>
            </div>
            {micError && <p className="text-xs text-rose-300">{micError}</p>}
            <p className="text-sm text-slate-400 mt-2">{t('ui.tst.speakHint')}</p>
            <button className="btn-ghost mt-4" onClick={end}>{t('ui.tst.finishEarly')}<SpaceKey /></button>
          </>
        )}
        {phase === 'done' && (
          <>
            <SpeakingTilmo stream={null} speech={talk.talker} thinking={talk.phase === 'thinking'} size="md" />
            <p className="text-white font-bold">{talk.phase === 'thinking' ? t('ui.tst.tilmoThinking') : talk.phase === 'talking' ? t('ui.tst.tilmoTalking') : t('ui.tst.recDone')}</p>
            <button className="btn-ghost mt-4" onClick={() => { talk.hush(); setPhase('idle'); setSeconds(p2.prepSec); }}>{t('ui.tst.tryAgain')}</button>
          </>
        )}
      </div>
    </div>
  );
}

// ───────────────────────── Part 3 ─────────────────────────

function Part3({ test: SPEAKING_TEST, onPractice, talk }: PartProps) {
  const { t } = useTranslation();
  const [qIdx, setQIdx] = useState(0);
  const mic = useAudioRecorder();
  // all discussion themes as one question list; the current theme is shown above
  const qs = SPEAKING_TEST.part3.flatMap(g => g.questions.map(q => ({ theme: g.theme, q })));
  const { theme, q } = qs[qIdx];
  return (
    <div className="flex flex-col gap-4 h-full">
      <p className="text-[10px] tracking-[0.25em] text-slate-400">{t('ui.tst.discussion')} · <span lang="en">{theme}</span></p>
      <div className="glass-soft rounded-2xl p-4 sm:p-6 flex-1 flex flex-col items-center justify-center text-center">
        <SpeakingTilmo stream={mic.stream} speech={talk.talker} thinking={talk.phase === 'thinking'} />
        <QuestionNav at={qIdx} total={qs.length} onGo={i => { talk.hush(); setQIdx(i); }} />
        <p lang="en" className="text-xl text-white font-semibold leading-snug max-w-xl">{q}</p>

        <div className="mt-4 max-w-full sm:mt-5">
          <HoldToSpeak mic={mic} talk={talk} onAnswer={audio => talk.answer(audio, { question: q, part: 3, next: qs[qIdx + 1] && { q: qs[qIdx + 1].q }, onNext: () => setQIdx(qIdx + 1), server: audio ? onPractice(q, audio) : NOTHING })} />
        </div>
      </div>
    </div>
  );
}

// ───────────────────────── Hold-to-speak orb ─────────────────────────

/** Question counter with arrows on both sides. */
function QuestionNav({ at, total, onGo }: { at: number; total: number; onGo(index: number): void }) {
  const { t } = useTranslation();
  const arrow = 'grid h-9 w-9 place-items-center rounded-full border border-white/15 text-slate-200 transition hover:bg-white/10 active:scale-95 disabled:opacity-30';
  const name = (key: string) => t(key).replace(/[←→]/g, '').trim();
  return (
    <div className="mb-2 flex items-center justify-center gap-3">
      <button type="button" className={arrow} disabled={at === 0} onClick={() => onGo(at - 1)} aria-label={name('ui.tst.prev')} title={name('ui.tst.prev')}><ChevronLeft aria-hidden className="h-4 w-4" /></button>
      <p className="min-w-[6.5rem] text-xs tabular-nums text-slate-300">{t('ui.tst.question')} {at + 1} / {total}</p>
      <button type="button" className={arrow} disabled={at === total - 1} onClick={() => onGo(at + 1)} aria-label={name('ui.tst.next')} title={name('ui.tst.next')}><ChevronRight aria-hidden className="h-4 w-4" /></button>
    </div>
  );
}

/** Keyboard hint, only where there is a mouse and so most likely a keyboard. */
function SpaceKey() {
  return <kbd className="ml-2 hidden rounded-md border border-current px-1.5 py-0.5 font-sans text-[11px] font-semibold leading-none opacity-70 [@media(hover:hover)]:inline-block">Space</kbd>;
}

function HoldToSpeak({ mic, talk, onAnswer }: { mic: ReturnType<typeof useAudioRecorder>; talk: Talk; onAnswer(audio: Blob | null): void }) {
  const { t } = useTranslation();
  const [holding, setHolding] = useState(false);
  const timerRef = useRef<number | null>(null);
  const { start: startRecording, stop: stopRecording, error: micError } = mic;
  const pressed = useRef(false);
  useEffect(() => () => { if (timerRef.current) clearTimeout(timerRef.current); }, []);

  async function begin() {
    if (pressed.current) return;
    pressed.current = true;
    talk.prepare();   // Tilmo stops talking as soon as the learner wants to speak
    const ok = await startRecording();
    if (!ok) return;
    talk.listen();
    setHolding(true);
    timerRef.current = window.setTimeout(() => { finish(); }, 30_000);
  }
  async function finish() {
    if (!pressed.current) return;
    pressed.current = false;
    if (timerRef.current) clearTimeout(timerRef.current);
    setHolding(false);
    onAnswer(await stopRecording());
  }
  useSpace(() => void begin(), () => void finish());
  return (
    <div className="flex flex-col items-center gap-2">
      <button
        onPointerDown={event => {
          if (!event.isPrimary || event.button !== 0) return;
          event.currentTarget.setPointerCapture(event.pointerId);
          void begin();
        }}
        onPointerUp={finish} onPointerCancel={finish} onLostPointerCapture={finish}
        onKeyDown={event => {
          if (event.key === 'Enter') { event.preventDefault(); if (!event.repeat) void begin(); }
        }}
        onKeyUp={event => { if (event.key === 'Enter') void finish(); }}
        onBlur={finish}
        className={`touch-none select-none relative inline-flex items-center gap-2.5 px-7 lg:px-4 xl:px-7 py-3.5 rounded-full text-white lg:text-sm xl:text-base font-bold border transition
                    ${holding ? 'border-cosmic-mint bg-cosmic-mint/20 scale-105' : 'border-cosmic-mint/50'}
                    shadow-[0_0_20px_rgba(126,247,211,0.3),inset_0_1px_0_rgba(255,255,255,0.18)]
                    hover:shadow-[0_0_30px_rgba(126,247,211,0.5)]`}
        style={{ background: 'linear-gradient(135deg, rgba(20,30,60,0.7), rgba(15,25,50,0.5))' }}>
        <svg className="shrink-0" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0"/><path d="M12 18v3"/>
        </svg>
        {holding ? t('test.recording') : talk.phase === 'thinking' ? t('ui.tst.tilmoThinking') : talk.phase === 'talking' ? t('ui.tst.tilmoTalking') : t('test.holdToSpeak')}
        {!holding && talk.phase === 'idle' && <span className="lg:hidden xl:inline"><SpaceKey /></span>}
      </button>
      <span className="hidden text-slate-300 lg:block xl:hidden"><SpaceKey /></span>
      {micError && <p className="text-xs text-rose-300">{micError}</p>}
    </div>
  );
}

// ───────────────────────── Feedback card ─────────────────────────

function FeedbackCard({ fb }: { fb: PartFeedback }) {
  const { t } = useTranslation();
  const band = +((fb.accuracy + fb.fluency + fb.pronunciation) / 300 * 9).toFixed(1);
  return (
    <>
      <div className="rounded-2xl p-4 border border-cosmic-mint/40 bg-cosmic-mint/10">
        <p className="text-xs text-slate-300/80">{t('test.estimatedBandLabel')}</p>
        <p className="text-3xl font-extrabold text-white">{band.toFixed(1)}</p>
      </div>
      <div className="flex gap-2 flex-wrap">
        <MetricRing value={fb.accuracy} label={t('test.accuracy')} color="blue" />
        <MetricRing value={fb.fluency} label={t('test.fluency')} color="green" />
        <MetricRing value={fb.pronunciation} label={t('test.pronunciation')} color="green" />
      </div>
      <div className="glass-soft rounded-2xl p-3 text-sm text-slate-200">
        <p className="font-bold text-white mb-1">{t('test.feedbackTip')}</p>
        {fb.tip}
      </div>
    </>
  );
}
