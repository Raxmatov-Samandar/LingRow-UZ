// /exam/:level — daraja yakuniy imtihoni: 30 savol, 80% — o'tdi, keyingi daraja ochiladi.
import { useEffect, useMemo, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowRight, GraduationCap, Lock, Timer } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { PaperQuestion } from '@/components/path/PaperQuestion'
import { stageName } from '@/components/path/parts'
import { EXAM_PASS, EXAM_UNLOCK, LEVEL_IDS, nextLevel, passedAt } from '@/lib/path/levels'
import { useLevelsPath } from '@/lib/path/usePath'
import { historyNow, itemKey, remember } from '@/lib/adaptive'
import { ForecastCard, WeakAfterTest } from '@/components/path/learner'
import { examForecast } from '@/lib/forecast'
import { loadLessons } from '@/lib/path/exercise'
import { useHistory } from '@/lib/path/useLearner'
import { learn, topicOf } from '@/lib/skills'
import { learnText, textAnswer } from '@/lib/textSkill'
import { retakeExam, type ExamQuestion } from '@/lib/path/retakeExam'
import { shuffleOptions } from '@/lib/shuffle'
import { useActivity } from '@/store/activity'
import { useAuth } from '@/store/auth'
import { useProgress } from '@/store/progress'
import { useSteps } from '@/store/steps'
import type { LessonLevel } from '@/types'

interface Section { id: 'grammar' | 'vocab' | 'reading'; passageTitle?: string; passage?: string; questions: ExamQuestion[] }
interface ExamData { durationMin: number; sections: Section[] }

const loadExams = async () => (await import('@/data/path/exams.json')).default as unknown as { levels: Record<LessonLevel, ExamData> }
const PASS_XP = 200

export function LevelExam() {
  const { level } = useParams()
  const id = LEVEL_IDS.find(l => l === level)
  if (!id) return <Navigate to="/tests" replace />
  return <ExamGate key={id} level={id} />
}

function ExamGate({ level }: { level: LessonLevel }) {
  const { t, i18n } = useTranslation()
  const { stages, loading, error } = useLevelsPath()
  const { data, isError } = useQuery({ queryKey: ['level-exams'], queryFn: loadExams, staleTime: Infinity })
  const [started, setStarted] = useState(false)
  const stage = stages.find(s => s.id === level)!
  const exam = stage.exam!
  const name = stageName(t, stage)
  const standard = data?.levels[level]
  const [retake, setRetake] = useState<ExamData | null>(null)
  const paper = retake ?? standard
  const taken = useSteps(s => !!s.results[`exam:${level}`])
  const start = async () => {
    // Birinchi urinish hammaga bir xil, qayta topshirishda savollar almashadi.
    if (taken && standard) setRetake(await retakeExam(level, standard, historyNow(), w => t('path.examWord', { w }), i18n.language.startsWith('ru')).catch(() => standard))
    setStarted(true)
  }
  const total = paper?.sections.reduce((n, s) => n + s.questions.length, 0) ?? 0
  // Prognoz: mavzular modeli va daraja so'zlarining xotirasidan.
  const history = useHistory()
  const lessons = useQuery({ queryKey: ['block-lessons', level], queryFn: () => loadLessons(level), staleTime: Infinity })
  const needed = Math.ceil(EXAM_PASS * total)
  const forecast = useMemo(() => (standard && lessons.data
    ? examForecast(standard.sections, Object.values(lessons.data).flatMap(l => l.words.map(w => w[0])), needed, history) : null),
  [standard, lessons.data, needed, history])
  const allowed = exam.unlocked && stage.state !== 'locked'

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🎓" bannerTitle={t('path.examTitle', { stage: name })} bannerSubtitle={t('path.examSub')} />
        {started && paper ? <ExamRun level={level} paper={paper} total={total} name={name} /> : (
          <div className="flex-1 min-h-0 overflow-auto grid place-items-center p-2">
            <section className="glass-panel w-full max-w-xl p-6 sm:p-8">
              <span className="grid place-items-center w-14 h-14 rounded-2xl bg-white/10 text-cosmic-mint">
                {allowed ? <GraduationCap aria-hidden className="w-8 h-8" /> : <Lock aria-hidden className="w-7 h-7" />}
              </span>
              <h1 className="mt-4 text-2xl font-extrabold text-white">{t('path.examTitle', { stage: name })}</h1>
              {loading || (!paper && !isError) ? <p role="status" className="mt-3 text-sm text-slate-300">{t('common.loading')}</p>
                : error || isError ? <p role="status" className="mt-3 text-sm text-amber-300">{t('path.loadError')}</p>
                : allowed ? (
                  <>
                    <ul className="mt-4 flex flex-col gap-2 text-sm text-slate-200 list-disc pl-5">
                      <li>{t('path.examRule1', { n: total, m: paper!.durationMin })}</li>
                      <li>{t('path.examRule2', { c: Math.ceil(EXAM_PASS * total), n: total })}</li>
                      <li>{t('path.examRule3')}</li>
                    </ul>
                    {forecast && !exam.step.done && <ForecastCard forecast={forecast} needed={needed} />}
                    <button type="button" onClick={start} className="btn-mint mt-6">{t('path.examStart')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} /></button>
                  </>
                ) : (
                  <>
                    <p className="mt-3 text-sm text-slate-300">
                      {stage.state === 'locked' ? t('path.examPrevFirst') : t('path.examLockedLong', { p: EXAM_UNLOCK * 100, c: stage.doneUnits, n: exam.needed })}
                    </p>
                    {forecast && stage.state !== 'locked' && <ForecastCard forecast={forecast} needed={needed} />}
                    <Link to={`/tests/${stage.state === 'locked' ? '' : level}`} className="btn-mint mt-6">{t('path.toTests')}</Link>
                  </>
                )}
            </section>
          </div>
        )}
      </AppShell>
    </>
  )
}

function ExamRun({ level, paper, total, name }: { level: LessonLevel; paper: ExamData; total: number; name: string }) {
  const { t } = useTranslation()
  const [sections] = useState(() => paper.sections.map(s => ({ ...s, questions: s.questions.map(shuffleOptions) })))
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [left, setLeft] = useState(paper.durationMin * 60)
  const [done, setDone] = useState(false)
  const [confirm, setConfirm] = useState(false)
  const current = useAuth(s => s.onboarding.level) ?? 'beginner'
  const setLevel = useAuth(s => s.setLevel)
  const before = useSteps(s => s.results[`exam:${level}`])
  const save = useSteps(s => s.save)
  const log = useActivity(s => s.log)
  const addXp = useProgress(s => s.addXp)
  const right = (q: ExamQuestion) => answers[q.id] === q.options[q.correctIndex]
  const all = useMemo(() => sections.flatMap(s => s.questions), [sections])
  const correct = all.filter(right).length
  const answered = all.filter(q => answers[q.id]).length
  const passed = passedAt(EXAM_PASS, { correct, total })
  const next = nextLevel(level)

  const finish = () => {
    if (done) return
    setDone(true)
    save(`exam:${level}`, correct, total)
    // So'z savollari ilovadagi takrorlash bilan umumiy: bilmagani navbatga tushadi, bilgani — faqat avval o'rganilgan bo'lsa.
    const known = historyNow()
    learn(all.flatMap(q => { const lesson = topicOf(q.id); return lesson ? [{ lesson, ok: right(q), guess: 1 / q.options.length, item: q.item ?? itemKey('exam', q.id) }] : [] }))
    // O'qish matni — Reading ko'nikmasiga; matn o'zgarmaydi, shuning uchun faqat birinchi topshirishda.
    if (!before) learnText('reading', sections.flatMap(s => (s.id === 'reading' ? s.questions.map(q => textAnswer(q, right(q), itemKey('rl', q.id), level)) : [])), { level: current })
    remember(Object.fromEntries(all.flatMap(q => (q.word && (!right(q) || known[q.word]) ? [[q.word, right(q)]] : []))))
    log('quiz_submitted', { lesson: `exam:${level}`, score: Math.round((correct / total) * 100), correct, total, passed })
    if (passed && !passedAt(EXAM_PASS, before)) addXp(PASS_XP)
    // Faqat hozirgi daraja imtihoni oldinga siljitadi: pastkisini qayta topshirish darajani tushirmaydi.
    if (passed && next && current === level) setLevel(next)
  }

  useEffect(() => {
    if (done) return
    const id = window.setInterval(() => setLeft(s => Math.max(0, s - 1)), 1000)
    return () => window.clearInterval(id)
  }, [done])
  useEffect(() => { if (left === 0) finish() }, [left]) // eslint-disable-line react-hooks/exhaustive-deps

  let num = 0
  return (
    <div className="flex-1 min-h-0 overflow-auto">
      <div className="mx-auto flex w-full max-w-3xl flex-col gap-4 pb-6">
        {done ? (
          <section data-testid="exam-result" className="glass-panel p-6 sm:p-8">
            <h2 className={`text-2xl font-extrabold ${passed ? 'text-cosmic-mint' : 'text-amber-300'}`}>
              {passed ? t('path.examWin', { stage: name }) : t('path.examFail')}
            </h2>
            <p className="mt-1 text-lg font-bold text-white">{t('blocks.score', { c: correct, n: total })}</p>
            <p className="mt-2 text-sm text-slate-300">
              {!passed ? t('path.examFailHint', { n: Math.ceil(EXAM_PASS * total) }) : next ? t('path.examWinNext', { stage: stageName(t, { id: next }) }) : t('path.examWinLast')}
            </p>
            <dl className="mt-4 grid gap-2 sm:grid-cols-3">
              {sections.map(s => (
                <div key={s.id} className="rounded-xl border border-white/12 bg-white/[0.04] px-4 py-3">
                  <dt className="text-xs text-slate-400">{t(`path.examPart.${s.id}`)}</dt>
                  <dd className="text-lg font-bold text-white tabular-nums">{s.questions.filter(right).length}/{s.questions.length}</dd>
                </div>
              ))}
            </dl>
            <Link to={passed && next ? `/learn/${next}` : `/learn/${level}`} className="btn-mint mt-6">
              {passed && next ? t('path.toNextLevel') : t('path.toLessons')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} />
            </Link>
          </section>
        ) : (
          <div className="glass-panel sticky top-0 z-20 flex items-center justify-between gap-3 px-4 py-3 text-sm text-white">
            <span className="flex items-center gap-2 font-bold tabular-nums"><Timer aria-hidden className="w-4 h-4 text-cosmic-mint" />{String(Math.floor(left / 60)).padStart(2, '0')}:{String(left % 60).padStart(2, '0')}</span>
            <span className="text-slate-300">{t('dtm.history.school.answered', { n: answered, total })}</span>
          </div>
        )}
        {done && <WeakAfterTest only={l => all.some(q => topicOf(q.id) === l)} />}
        {sections.map(s => {
          const shown = done ? s.questions.filter(q => !right(q)) : s.questions
          return shown.length > 0 && (
            <section key={s.id} className="paper-panel flex flex-col gap-3">
              <h2 className="text-lg font-bold text-slate-900">{t(`path.examPart.${s.id}`)}{done && ` · ${t('path.mistakesOnly')}`}</h2>
              {s.passage && (
                <div lang="en" className="rounded-xl border border-blue-300/70 bg-blue-50/80 p-4 text-[15px] leading-7 text-slate-800">
                  <h3 className="mb-1.5 font-bold text-slate-900">{s.passageTitle}</h3>
                  <p className="whitespace-pre-line">{s.passage}</p>
                </div>
              )}
              {shown.map(q => (
                <PaperQuestion key={q.id} num={++num} prompt={q.prompt} options={q.options} value={answers[q.id]}
                  onChange={v => { setConfirm(false); setAnswers(a => ({ ...a, [q.id]: v })) }}
                  checked={done ? { right: false, answer: q.options[q.correctIndex], explain: q.explanation } : undefined} />
              ))}
            </section>
          )
        })}
        {!done && (
          <div className="flex flex-col items-start gap-2">
            {confirm && <p role="alert" className="text-sm text-amber-300">{t('path.examUnanswered', { n: total - answered })}</p>}
            <button type="button" onClick={() => (answered < total && !confirm ? setConfirm(true) : finish())} className="btn-mint">
              {confirm ? t('path.examFinishAnyway') : t('path.examFinish')}
            </button>
          </div>
        )}
      </div>
    </div>
  )
}
