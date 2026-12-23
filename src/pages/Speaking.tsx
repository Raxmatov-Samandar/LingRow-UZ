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
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { SpeakingOrb } from '@/components/ui/SpeakingOrb';
import { MetricRing } from '@/components/ui/MetricRing';
import { learning } from '@/lib/api';
import { useActivity } from '@/store/activity';
import { useSteps } from '@/store/steps';
import type { SpeakingTest } from '@/data/speaking/test1';
import { SPEAKING_TESTS } from '@/data/cambridge/writingSpeaking';
import { CambridgeTestPicker, pickEntry } from '@/components/ui/CambridgeTestPicker';

type Part = 1 | 2 | 3;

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

  async function submitPart(target: string, audio: Blob) {
    setLoading(true);
    const r = await learning.gradeSpeaking(audio, target);
    const band = +((r.accuracy + r.fluency + r.pronunciation) / 300 * 9).toFixed(1);
    log('speaking_practiced', { part, band, ...r });
    saveStep(`ielts:speaking:${SPEAKING_TEST.id}:${part}`, Math.min(100, Math.max(0, Math.round((r.accuracy + r.fluency + r.pronunciation) / 3))), 100);
    setFeedback(prev => ({ ...prev, [part]: r }));
    setLoading(false);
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

        <section className="grid lg:grid-cols-[minmax(0,1fr)_360px] grid-cols-1 gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <div className="glass-panel min-w-0 overflow-hidden border-white/30 shadow-none after:hidden">
            <div className="h-full overflow-auto p-3 sm:p-6">
              {part === 1 && <Part1 test={SPEAKING_TEST} onPractice={submitPart} loading={loading} feedback={feedback[1]} />}
              {part === 2 && <Part2 test={SPEAKING_TEST} onPractice={submitPart} loading={loading} feedback={feedback[2]} />}
              {part === 3 && <Part3 test={SPEAKING_TEST} onPractice={submitPart} loading={loading} feedback={feedback[3]} />}
            </div>
          </div>

          <aside className="glass-panel p-5 flex flex-col gap-4 overflow-auto">
            <header>
              <p className="text-[10px] tracking-[0.25em] text-slate-400 mb-1">{t('test.aiAssessment')}</p>
              <p className="text-sm text-slate-300">{t('ui.tst.feedbackFrom', { n: part })}</p>
            </header>

            {feedback[part] ? <FeedbackCard fb={feedback[part]!} /> : <Placeholder />}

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

function Part1({ test: SPEAKING_TEST, onPractice, loading, feedback }: { test: SpeakingTest;  onPractice(target: string, audio: Blob): void; loading: boolean; feedback: PartFeedback | null }) {
  const { t } = useTranslation();
  const [topicIdx, setTopicIdx] = useState(0);
  const [qIdx, setQIdx] = useState(0);
  const mic = useAudioRecorder();
  const topic = SPEAKING_TEST.part1[topicIdx];
  const question = topic.questions[qIdx];

  return (
    <div className="flex flex-col gap-4 h-full">
      <div lang="en" className="flex flex-wrap gap-1.5">
        {SPEAKING_TEST.part1.map((t, i) => (
          <button key={t.topic} onClick={() => { setTopicIdx(i); setQIdx(0); }}
                  className={`px-3 py-1.5 rounded-full text-[11px] transition
                              ${i === topicIdx
                                ? 'bg-cosmic-sky/15 border border-cosmic-sky/45 text-cosmic-sky'
                                : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
            {t.topic}
          </button>
        ))}
      </div>

      <div className="glass-soft rounded-2xl p-6 flex-1 flex flex-col items-center justify-center text-center">
        <SpeakingOrb stream={mic.stream} />
        <p className="text-[10px] tracking-[0.25em] text-slate-400 mb-2">{t('ui.tst.question')} {qIdx + 1} / {topic.questions.length}</p>
        <p lang="en" className="text-2xl text-white font-bold leading-snug max-w-xl">{question}</p>

        <div className="flex max-w-full flex-wrap justify-center gap-2 mt-6">
          <button onClick={() => setQIdx(i => Math.max(0, i - 1))} disabled={qIdx === 0}
                  className="btn-ghost disabled:opacity-40">{t('ui.tst.prev')}</button>
          <HoldToSpeak mic={mic} onPractice={audio => onPractice(question, audio)} loading={loading} feedback={feedback} />
          <button onClick={() => setQIdx(i => Math.min(topic.questions.length - 1, i + 1))}
                  disabled={qIdx === topic.questions.length - 1}
                  className="btn-ghost disabled:opacity-40">{t('ui.tst.next')}</button>
        </div>
      </div>
    </div>
  );
}

// ───────────────────────── Part 2 ─────────────────────────

function Part2({ test: SPEAKING_TEST, onPractice, loading, feedback }: { test: SpeakingTest;  onPractice(target: string, audio: Blob): void; loading: boolean; feedback: PartFeedback | null }) {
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

  useEffect(() => {
    if (phase === 'speak') startRecording();
  }, [phase]); // eslint-disable-line

  async function finish() {
    const audio = await stopRecording();
    if (audio) onPractice(p2.cueCard, audio);
  }

  function start() { setPhase('prep'); setSeconds(p2.prepSec); }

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

      <div className="flex-1 flex flex-col items-center justify-center text-center">
        {phase === 'idle' && (
          <>
            <p className="text-slate-300 mb-4"><Trans i18nKey="ui.tst.prepare" components={{ b: <b /> }} /></p>
            <button className="btn-mint" onClick={start}>{t('ui.tst.startPart2')}</button>
            {micError && <p className="mt-3 text-xs text-rose-300">{micError}</p>}
          </>
        )}
        {phase === 'prep' && (
          <>
            <p className="text-[10px] tracking-[0.25em] text-cosmic-sky mb-1">{t('ui.tst.preparation')}</p>
            <p className="text-6xl font-extrabold text-white tabular-nums">{seconds}</p>
            <p className="text-sm text-slate-400 mt-2">{t('ui.tst.prepHint')}</p>
          </>
        )}
        {phase === 'speak' && (
          <>
            <SpeakingOrb stream={stream} />
            {micError && <p className="text-xs text-rose-300">{micError}</p>}
            <p className="text-[10px] tracking-[0.25em] text-cosmic-mint mb-1">{t('ui.tst.speakNow')}</p>
            <p className="text-6xl font-extrabold text-cosmic-mint tabular-nums">{seconds}</p>
            <p className="text-sm text-slate-400 mt-2">{t('ui.tst.speakHint')}</p>
            <button className="btn-ghost mt-4" onClick={() => { setPhase('done'); finish(); }}>{t('ui.tst.finishEarly')}</button>
          </>
        )}
        {phase === 'done' && (
          <>
            <p className="text-3xl mb-2"><InlineIcon>🎤</InlineIcon></p>
            <p className="text-white font-bold">{loading ? t('ui.tst.recSent') : t('ui.tst.recDone')}</p>
            {feedback && <p className="mt-2 text-sm text-slate-300">"{feedback.tip}"</p>}
            <button className="btn-ghost mt-4" onClick={() => { setPhase('idle'); setSeconds(p2.prepSec); }}>{t('ui.tst.tryAgain')}</button>
          </>
        )}
      </div>
    </div>
  );
}

// ───────────────────────── Part 3 ─────────────────────────

function Part3({ test: SPEAKING_TEST, onPractice, loading, feedback }: { test: SpeakingTest;  onPractice(target: string, audio: Blob): void; loading: boolean; feedback: PartFeedback | null }) {
  const { t } = useTranslation();
  const [qIdx, setQIdx] = useState(0);
  const mic = useAudioRecorder();
  // all discussion themes as one question list; the current theme is shown above
  const qs = SPEAKING_TEST.part3.flatMap(g => g.questions.map(q => ({ theme: g.theme, q })));
  const { theme, q } = qs[qIdx];
  return (
    <div className="flex flex-col gap-4 h-full">
      <p className="text-[10px] tracking-[0.25em] text-slate-400">{t('ui.tst.discussion')} · <span lang="en">{theme}</span></p>
      <div className="glass-soft rounded-2xl p-6 flex-1 flex flex-col items-center justify-center text-center">
        <SpeakingOrb stream={mic.stream} />
        <p className="text-[10px] tracking-[0.25em] text-slate-400 mb-2">{t('ui.tst.question')} {qIdx + 1} / {qs.length}</p>
        <p lang="en" className="text-xl text-white font-semibold leading-snug max-w-xl">{q}</p>

        <div className="flex gap-2 mt-6 flex-wrap justify-center">
          <button onClick={() => setQIdx(i => Math.max(0, i - 1))} disabled={qIdx === 0}
                  className="btn-ghost disabled:opacity-40">{t('ui.tst.prev')}</button>
          <HoldToSpeak mic={mic} onPractice={audio => onPractice(q, audio)} loading={loading} feedback={feedback} />
          <button onClick={() => setQIdx(i => Math.min(qs.length - 1, i + 1))} disabled={qIdx === qs.length - 1}
                  className="btn-ghost disabled:opacity-40">{t('ui.tst.next')}</button>
        </div>
      </div>
    </div>
  );
}

// ───────────────────────── Hold-to-speak orb ─────────────────────────

function HoldToSpeak({ mic, onPractice, loading }: { mic: ReturnType<typeof useAudioRecorder>; onPractice(audio: Blob): void; loading: boolean; feedback: PartFeedback | null }) {
  const { t } = useTranslation();
  const [holding, setHolding] = useState(false);
  const timerRef = useRef<number | null>(null);
  const { start: startRecording, stop: stopRecording, error: micError } = mic;
  const pressed = useRef(false);
  useEffect(() => () => { if (timerRef.current) clearTimeout(timerRef.current); }, []);

  async function begin() {
    if (pressed.current || loading) return;
    pressed.current = true;
    const ok = await startRecording();
    if (!ok) return;
    setHolding(true);
    timerRef.current = window.setTimeout(() => { finish(); }, 30_000);
  }
  async function finish() {
    if (!pressed.current) return;
    pressed.current = false;
    if (timerRef.current) clearTimeout(timerRef.current);
    setHolding(false);
    const audio = await stopRecording();
    if (audio) onPractice(audio);
  }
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
          if (event.key === ' ' || event.key === 'Enter') { event.preventDefault(); if (!event.repeat) void begin(); }
        }}
        onKeyUp={event => { if (event.key === ' ' || event.key === 'Enter') void finish(); }}
        onBlur={finish}
        disabled={loading}
        className={`touch-none select-none relative inline-flex items-center gap-2.5 px-7 py-3.5 rounded-full text-white font-bold border transition
                    ${holding ? 'border-cosmic-mint bg-cosmic-mint/20 scale-105' : 'border-cosmic-mint/50'}
                    shadow-[0_0_20px_rgba(126,247,211,0.3),inset_0_1px_0_rgba(255,255,255,0.18)]
                    hover:shadow-[0_0_30px_rgba(126,247,211,0.5)]`}
        style={{ background: 'linear-gradient(135deg, rgba(20,30,60,0.7), rgba(15,25,50,0.5))' }}>
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0"/><path d="M12 18v3"/>
        </svg>
        {loading ? t('test.analysing') : holding ? t('test.recording') : t('test.holdToSpeak')}
      </button>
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

function Placeholder() {
  const { t } = useTranslation();
  return (
    <div className="rounded-2xl p-6 text-center text-slate-300/70 border border-white/8 bg-white/[0.03]">
      <p className="text-3xl mb-2"><InlineIcon>🎤</InlineIcon></p>
      <p className="text-sm">{t('ui.tst.tapHold')}</p>
      <p className="text-xs text-slate-400 mt-2">{t('ui.tst.perAxis')}</p>
    </div>
  );
}
