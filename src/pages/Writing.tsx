import { Trans, useTranslation } from 'react-i18next';
import { ClipboardList, PenLine, Timer } from 'lucide-react';
// =============================================================================
// Writing test page — Cambridge IELTS 10–19 Academic (4 tests each) + C18 GT Test 1.
// Two tasks: Task 1 (chart/letter, 20 min, ≥150 words) + Task 2 (essay, 40 min, ≥250).
// AI feedback per task via /functions/v1/grade-writing (mock fallback).
// =============================================================================
import { useEffect, useMemo, useState, type ReactNode } from 'react';
import { useSearchParams } from 'react-router-dom';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { MetricRing } from '@/components/ui/MetricRing';
import { DailyLimit, learning } from '@/lib/api';
import { AiLimit } from '@/components/ui/AiLimit';
import { useActivity } from '@/store/activity';
import { useSteps } from '@/store/steps';
import type { WritingTest } from '@/data/writing/cambridge18-test1';
import { WRITING_TESTS } from '@/data/cambridge/writingSpeaking';
import { CambridgeTestPicker, pickEntry } from '@/components/ui/CambridgeTestPicker';

interface TaskState {
  text:       string;
  submitted:  boolean;
  result:     null | { score: number; feedback: string[]; accuracy: number; fluency: number; pronunciation: number };
  loading:    boolean;
}

const initial: TaskState = { text: '', submitted: false, result: null, loading: false };

export function Writing() {
  const [params, setParams] = useSearchParams();
  const entry = pickEntry(WRITING_TESTS, params.get('test'));
  const picker = (
    <CambridgeTestPicker entries={WRITING_TESTS} activeId={entry.test.id}
                         onSelect={id => setParams({ test: id }, { replace: true })} />
  );
  // keyed: switching tests resets answers, results and the timer
  return <WritingTestView key={entry.test.id} test={entry.test} picker={picker} />;
}

function WritingTestView({ test: WRITING_TEST, picker }: { test: WritingTest; picker: ReactNode }) {
  const { t } = useTranslation();
  const log = useActivity(s => s.log);
  const saveStep = useSteps(s => s.save);

  const [taskIdx, setTaskIdx] = useState<0 | 1>(0);
  const [t1, setT1] = useState<TaskState>(initial);
  const [t2, setT2] = useState<TaskState>(initial);
  const [timeLeft, setTimeLeft] = useState(WRITING_TEST.durationMin * 60);
  const [running, setRunning]   = useState(false);          // ← manual start

  const task = WRITING_TEST.tasks[taskIdx];
  const state = taskIdx === 0 ? t1 : t2;
  const setState = (next: TaskState) => (taskIdx === 0 ? setT1(next) : setT2(next));

  // Master timer (60 min) — only ticks while `running` is true.
  useEffect(() => {
    if (!running) return;
    const id = setInterval(() => {
      setTimeLeft(t => {
        if (t <= 1) { setRunning(false); return 0; }
        return t - 1;
      });
    }, 1000);
    return () => clearInterval(id);
  }, [running]);

  function resetTimer() {
    setRunning(false);
    setTimeLeft(WRITING_TEST.durationMin * 60);
  }

  const [failed, setFailed] = useState<DailyLimit | 'down' | null>(null);
  const wordCount = useMemo(() => state.text.trim().split(/\s+/).filter(Boolean).length, [state.text]);
  const meetsMin  = wordCount >= task.minWords;

  async function submit() {
    setState({ ...state, loading: true });
    setFailed(null);
    let r: Awaited<ReturnType<typeof learning.gradeWriting>>;
    try {
      r = await learning.gradeWriting(state.text, task.prompt);
    } catch (e) {
      setFailed(e instanceof DailyLimit ? e : 'down');   // the text stays in the editor
      setState({ ...state, loading: false });
      return;
    }
    const band = +(4.5 + (r.score / 100) * 4.5).toFixed(1);
    log('writing_submitted', { task: task.taskNum, score: r.score, band, words: wordCount });
    saveStep(`ielts:writing:${WRITING_TEST.id}:${task.taskNum}`, Math.min(100, Math.max(0, Math.round(r.score))), 100);
    setState({ text: state.text, submitted: true, result: r, loading: false });
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={WRITING_TEST.source} bannerSubtitle={t('ui.tst.writingSub')} />
        {picker}

        {/* Task tabs + master timer */}
        <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
          <div className="flex gap-1.5">
            {WRITING_TEST.tasks.map((tk, i) => (
              <button key={tk.taskNum} onClick={() => setTaskIdx(i as 0 | 1)}
                      className={`px-3.5 py-1.5 rounded-full text-xs font-bold transition
                                  ${i === taskIdx
                                    ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                    : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]'}`}>
                Task {tk.taskNum} · {tk.durationMin} {t('ui.lib.minShort')}<span className="hidden sm:inline"> · ≥{tk.minWords} {t('ui.tst.wShort')}</span>
              </button>
            ))}
          </div>
          <div className="ml-auto flex items-center gap-2">
            <span className={`text-xs font-mono tabular-nums ${timeLeft < 600 ? 'text-rose-300' : 'text-slate-300'}`}>
              <Timer aria-hidden="true" size={15} className="inline-block align-text-bottom" /> {fmt(timeLeft)}
            </span>

            <button
              onClick={() => setRunning(r => !r)}
              disabled={timeLeft === 0}
              className={`px-3 py-1 rounded-full text-[11px] font-bold transition disabled:opacity-50
                          ${running
                            ? 'bg-rose-400/15 border border-rose-400/45 text-rose-300 hover:bg-rose-400/25'
                            : 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint hover:bg-cosmic-mint/25'}`}
              title={running ? t('ui.tst.pauseTimer') : t('ui.tst.startTimer')}
            >
              {running ? t('test.pause') : timeLeft < WRITING_TEST.durationMin * 60 ? t('test.resume') : t('test.start')}
            </button>

            <button
              onClick={resetTimer}
              disabled={timeLeft === WRITING_TEST.durationMin * 60}
              className="px-2.5 py-1 rounded-full text-[11px] border border-white/10 text-slate-400 hover:bg-white/[0.05] disabled:opacity-40"
              title={t('ui.tst.resetTimer')}
            >
              ↻
            </button>

            <span className="text-xs text-slate-400 ml-2">
              {t('test.words')} <b className={meetsMin ? 'text-cosmic-mint' : 'text-rose-300'}>{wordCount}</b> / {task.minWords}
            </span>
          </div>
        </div>

        <section className="grid lg:grid-cols-[1fr_420px] grid-cols-1 gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          {/* Paper editor */}
          <article className="rounded-3xl p-7 min-h-[460px] flex flex-col gap-4 relative overflow-auto"
                   style={{ background: 'linear-gradient(180deg,#f5efe1 0%,#ede5d2 100%)', color: '#1a1f3a',
                            border: '1px solid rgba(255,255,255,0.18)',
                            boxShadow: '0 18px 50px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.5)' }}>
            <header lang="en">
              <p className="text-[10px] tracking-[0.25em] text-slate-600 mb-1">WRITING TASK {task.taskNum}</p>
              <p className="text-sm text-slate-700 mb-3">You should spend about <b>{task.durationMin} minutes</b> on this task. Write at least <b>{task.minWords}</b> words.</p>

              <div className="rounded-xl p-4 bg-white/70 border border-black/5 mb-4">
                <h3 className="font-bold text-slate-900 mb-2">{task.title}</h3>
                <p className="text-sm whitespace-pre-line leading-relaxed">{task.prompt}</p>
                {task.image && (
                  <a href={task.image} target="_blank" rel="noreferrer" className="block mt-3">
                    <img src={task.image} alt={task.title} loading="lazy"
                         className="w-full max-h-[520px] object-contain rounded-lg bg-white border border-black/10" />
                  </a>
                )}
                {task.bullets && task.bullets.length > 0 && (
                  <>
                    <p className="mt-3 text-xs font-bold text-slate-700">In your letter:</p>
                    <ul className="list-disc list-inside text-sm space-y-1 mt-1">
                      {task.bullets.map(b => <li key={b}>{b}</li>)}
                    </ul>
                  </>
                )}
                {task.hints && (
                  <ul className="mt-3 text-xs text-slate-600 list-disc list-inside space-y-0.5">
                    {task.hints.map(h => <li key={h}>{h}</li>)}
                  </ul>
                )}
              </div>
            </header>

            <textarea
              lang="en"
              value={state.text}
              onChange={e => setState({ ...state, text: e.target.value })}
              disabled={state.submitted}
              placeholder={task.starter ?? t('ui.tst.startWriting')}
              className="flex-1 min-h-[220px] bg-transparent border-0 outline-none resize-none text-[15px] leading-7 px-2"
            />

            {failed && (failed === 'down' ? <p role="alert" className="text-sm font-semibold text-rose-700">{t('cert.aiError')}</p> : <AiLimit limit={failed} paper />)}
            <div className="flex justify-end">
              <button onClick={submit}
                      disabled={state.loading || state.submitted || !state.text.trim()}
                      className="rounded-full px-7 py-3 text-sm font-bold text-white transition-transform hover:-translate-y-0.5 disabled:opacity-50 disabled:cursor-not-allowed"
                      style={{ background: 'linear-gradient(180deg, #2c6cf2, #1f4dc7)',
                               boxShadow: '0 8px 22px rgba(44,108,242,0.4)' }}>
                {state.loading ? t('test.grading') : state.submitted ? t('test.submitted') : t('ui.tst.submitTask', { n: task.taskNum })}
              </button>
            </div>
          </article>

          {/* Feedback */}
          <aside className="flex flex-col gap-3.5 overflow-auto pr-1">
            {state.result ? (
              <>
                <div className="glass-panel p-4 flex items-center justify-between gap-4">
                  <div>
                    <p className="text-xs text-slate-400">{t('test.overallScore')}</p>
                    <p className="text-4xl font-extrabold text-white">{state.result.score}%</p>
                    <p className="text-[11px] text-cosmic-mint mt-0.5">≈ Band {(4.5 + state.result.score / 100 * 4.5).toFixed(1)}</p>
                  </div>
                  <div className="flex gap-2">
                    <MetricRing value={state.result.accuracy} label={t('test.accuracy')} color="blue" />
                    <MetricRing value={state.result.fluency} label={t('test.fluency')} color="green" />
                    <MetricRing value={state.result.pronunciation} label={t('test.style')} color="green" />
                  </div>
                </div>

                {state.result.feedback.map((line, i) => (
                  <div key={i} className="glass-panel p-3.5">
                    <h5 className="text-xs font-bold text-cosmic-mint mb-1">{t('test.aiFeedback')} #{i + 1}</h5>
                    <p className="text-[12.5px] text-slate-200 leading-relaxed">{line}</p>
                  </div>
                ))}
              </>
            ) : (
              <div className="glass-panel p-6 text-center text-slate-300/80">
                <PenLine aria-hidden="true" size={30} className="mx-auto mb-2" />
                <p className="text-sm">{task.taskNum === 2 ? t('ui.tst.writeEssay') : task.image ? t('ui.tst.writeReport') : t('ui.tst.writeLetter')}</p>
                <p className="text-xs text-slate-400 mt-2">{t('ui.tst.hitSubmit', { n: task.taskNum })}</p>
              </div>
            )}

            {!state.result && (
              <div className="glass-panel p-4">
                <p className="text-xs text-slate-400 mb-2"><ClipboardList aria-hidden="true" size={14} className="inline-block align-text-bottom" /> {t('test.quickChecklist').replace(/^\S+\s/, '')}</p>
                <ul className="text-[12px] text-slate-300 space-y-1">
                  <li>• {task.taskNum === 2 ? t('ui.tst.ck1b') : task.image ? t('ui.tst.ck1c') : t('ui.tst.ck1a')}</li>
                  <li>• {t('ui.tst.ck2')}</li>
                  <li>• {t('ui.tst.ck3')}</li>
                  <li>• {t('ui.tst.ck4')}</li>
                  <li>• <Trans i18nKey="ui.tst.aimWords" values={{ n: task.minWords }} components={{ b: <b /> }} /></li>
                </ul>
              </div>
            )}
          </aside>
        </section>
      </AppShell>
    </>
  );
}

function fmt(s: number): string {
  const m = Math.floor(s / 60); const sec = s % 60;
  return `${String(m).padStart(2,'0')}:${String(sec).padStart(2,'0')}`;
}
