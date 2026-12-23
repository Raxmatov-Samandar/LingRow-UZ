// /milliy-sertifikat/sinov/:skill — bitta bo'lim imtihondagidek: rasmiy vaqt, audio ikki marta, izohlar faqat oxirida.
import { useEffect, useRef, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowLeft } from 'lucide-react'
import { AppShell } from '@/components/layout/AppShell'
import { Cosmos } from '@/components/layout/Cosmos'
import { clock, MarkCard, SpeakingRun, speakingTarget, WritingBox } from '@/components/multilevel/Marking'
import { ObjectiveView } from '@/components/multilevel/ObjectiveView'
import { Script } from '@/components/multilevel/Script'
import { SKILL_NAME } from '@/components/multilevel/facts'
import { GUIDE, loadVariant, MOCK } from '@/data/multilevel'
import type { Variant } from '@/data/multilevel/types'
import { getLang } from '@/i18n'
import { cn } from '@/lib/cn'
import { DailyLimit, learning } from '@/lib/api'
import { AiLimit } from '@/components/ui/AiLimit'
import { canSpeak, useExamAudio } from '@/lib/examAudio'
import { isRight, levelOf, objectiveScore, PARTS, readyPart, SKILLS, speakingScore, writingScore, type ObjectiveId, type Skill, type SpeakingId, type WritingId } from '@/lib/multilevel'
import { CERT, countWords, mockPath, submitMark, submitSheets, writingPrompt } from '@/lib/multilevelHooks'
import { saveWork, setCert, useCertState } from '@/store/multilevel'

const MINUTES: Record<Skill, number> = { listening: 45, reading: 60, writing: 60, speaking: 15 }
/** Audiodan oldin savollarni o'qishga (rasmiy testda 15–30 soniya). */
const READ_MS: Record<string, number> = { l1: 15_000, l2: 20_000, l3: 20_000, l4: 20_000, l5: 30_000, l6: 30_000 }
const short = (id: string) => GUIDE[id as keyof typeof GUIDE][getLang()][0]
const saveScore = (skill: Skill, raw: number, score: number) => setCert(s => ({ mock: { ...s.mock, [skill]: { raw, score, at: Date.now() } } }))

export function CertificateMock() {
  const { skill = '' } = useParams()
  const { t } = useTranslation()
  const { data } = useQuery({ queryKey: ['multilevel', MOCK], queryFn: () => loadVariant(MOCK), staleTime: Infinity })
  const [started, setStarted] = useState(false)
  const s = SKILLS.find(x => x === skill)
  useEffect(() => setStarted(false), [skill])
  if (!s) return <Navigate to={CERT} replace />
  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="min-h-0 flex-1 overflow-auto pb-24 lg:pb-6">
          <div className="mx-auto w-full max-w-6xl">
            <Link to={CERT} className="mb-3 ml-14 inline-flex h-11 items-center gap-2 text-sm font-bold text-slate-200 hover:text-white lg:ml-0"><ArrowLeft aria-hidden className="h-4 w-4" />{t('cert.back')}</Link>
            <div className="paper-panel !p-4 sm:!p-6">
              {!started ? (
                <div className="max-w-[70ch]">
                  <h1 className="text-2xl font-extrabold text-slate-900">{t('cert.mockOf', { skill: SKILL_NAME[s] })}</h1>
                  <p className="mt-2 text-[15.5px] leading-relaxed text-slate-700">{t(`cert.mockRule.${s}`)}</p>
                  {s === 'listening' && !canSpeak() && <p role="alert" className="mt-3 font-semibold text-rose-700">{t('cert.noVoice')}</p>}
                  <button type="button" className="btn-paper mt-5" disabled={!data || (s === 'listening' && !canSpeak())} onClick={() => setStarted(true)}>{t('cert.mockStart', { n: MINUTES[s] })}</button>
                </div>
              ) : !data ? null : s === 'writing' ? <Writing data={data} /> : s === 'speaking' ? <Speaking data={data} /> : <Sheets data={data} skill={s} />}
            </div>
          </div>
        </div>
      </AppShell>
    </>
  )
}

/** Vaqt tugasa — `onEnd` bir marta. */
function useDeadline(minutes: number, running: boolean, onEnd: () => void) {
  const ends = useRef(Date.now() + minutes * 60_000), [left, setLeft] = useState(minutes * 60), end = useRef(onEnd)
  end.current = onEnd
  useEffect(() => {
    if (!running) return
    const timer = window.setInterval(() => {
      const s = Math.max(0, Math.round((ends.current - Date.now()) / 1000))
      setLeft(s)
      if (!s) { window.clearInterval(timer); end.current() }
    }, 1000)
    return () => window.clearInterval(timer)
  }, [running])
  return left
}
const Tabs = ({ ids, at, onPick, note, left }: { ids: string[]; at: number; onPick: (i: number) => void; note?: (i: number) => string; left?: number }) => (
  <div className="sticky top-0 z-10 -mx-4 -mt-4 mb-5 flex flex-wrap items-center gap-2 rounded-t-[22px] border-b border-slate-400/50 bg-[#f5efe1] px-4 py-3 sm:-mx-6 sm:-mt-6 sm:px-6">
    {ids.map((id, i) => <button key={id} type="button" aria-pressed={i === at} title={short(id)} aria-label={short(id)} onClick={() => onPick(i)} className={cn('h-10 min-w-10 rounded-lg px-3 text-sm font-bold tabular-nums transition', i === at ? 'bg-slate-900 text-white' : 'bg-white/70 text-slate-800 hover:bg-white')}>{i + 1}{note && <span className={cn('ml-1.5 font-normal', i === at ? 'text-slate-300' : 'text-slate-500')}>{note(i)}</span>}</button>)}
    {left !== undefined && <p role="timer" className={cn('ml-auto text-xl font-extrabold tabular-nums', left < 300 ? 'text-rose-700' : 'text-slate-900')}>{clock(left)}</p>}
  </div>
)

function Score({ skill, score, detail }: { skill: Skill; score: number; detail: string }) {
  const { t } = useTranslation()
  const { mock } = useCertState(), done = SKILLS.every(s => mock[s]), next = SKILLS.find(s => !mock[s])
  const total = Math.round(SKILLS.reduce((n, s) => n + (mock[s]?.score ?? 0), 0) / 4)
  return (
    <section data-testid="mock-score" className="mb-6 text-slate-800">
      <h1 className="text-[17px] font-bold text-slate-700">{t('cert.mockOf', { skill: SKILL_NAME[skill] })}</h1>
      <p className="text-5xl font-extrabold tabular-nums text-slate-900">{Math.round(score)}<span className="text-2xl text-slate-500"> / 75</span>{levelOf(Math.round(score)) && <span className="ml-4">{levelOf(Math.round(score))}</span>}</p>
      <p className="mt-2 max-w-[70ch] leading-relaxed">{detail} {done && <b className="text-slate-900">{t('cert.mockTotal', { n: total, level: levelOf(total) ?? '—' })}</b>}</p>
      <div className="mt-4 flex flex-wrap gap-3">
        {next && <Link to={mockPath(next)} className="btn-paper">{t('cert.mockNext', { skill: SKILL_NAME[next] })}</Link>}
        <Link to={CERT} className={next ? 'inline-flex items-center rounded-xl border border-slate-400 px-5 py-3 text-sm font-bold text-slate-800 hover:bg-white/60' : 'btn-paper'}>{t('cert.toPlan')}</Link>
      </div>
    </section>
  )
}

function Sheets({ data, skill }: { data: Variant; skill: 'listening' | 'reading' }) {
  const { t } = useTranslation()
  const ids = PARTS.filter(p => p.skill === skill).map(p => p.id as ObjectiveId)
  const parts = useRef(ids.map(id => readyPart(data, id))).current
  const [answers, setAnswers] = useState<Record<number, string>>({}), [at, setAt] = useState(0), [heard, setHeard] = useState(-1), [live, setLive] = useState<number[] | undefined>()
  const [right, setRight] = useState<number | null>(null), sent = useRef(false), { playing, play, stop } = useExamAudio()
  const submit = () => {
    if (sent.current) return
    sent.current = true
    stop()
    const r = submitSheets(data.id, ids.map((id, i) => ({ id, part: parts[i], answers })))
    saveScore(skill, r.right, objectiveScore(r.right))
    setRight(r.right)
    setAt(0)
  }
  const left = useDeadline(MINUTES[skill], right === null, submit)

  // Listening: qismlar o'zi ketma-ket o'qiladi, orqaga qaytarib bo'lmaydi.
  const alive = useRef(true)
  useEffect(() => {
    alive.current = true
    if (skill === 'listening') void (async () => {
      for (let i = 0; i < parts.length; i++) {
        setAt(i)
        setHeard(i)
        setLive(undefined)
        await new Promise(r => window.setTimeout(r, READ_MS[ids[i]]))
        if (!alive.current || sent.current) return
        const audio = parts[i].audio!
        setLive([])
        if (!(await play(audio.map(a => a.lines), { gap: ids[i] === 'l1' ? 2500 : 4000 }))) return
      }
      setHeard(parts.length)
      setLive(undefined)
    })()
    return () => { alive.current = false }
  }, []) // eslint-disable-line react-hooks/exhaustive-deps

  const count = (i: number) => parts[i].items.filter(q => answers[q.n]?.trim()).length, all = parts.reduce((n, _, i) => n + count(i), 0), empty = 35 - all
  const [sure, setSure] = useState(false)
  return (
    <>
      {right !== null && <Score skill={skill} score={objectiveScore(right)} detail={t('cert.mockRight', { n: right })} />}
      <Tabs ids={ids} at={at} onPick={setAt} note={i => `${right === null ? count(i) : parts[i].items.filter(q => isRight(q, answers[q.n])).length}/${parts[i].items.length}`} left={right === null ? left : undefined} />
      <h2 className="mb-4 text-lg font-extrabold text-slate-900">{short(ids[at])}</h2>
      {right === null && skill === 'listening' && <p aria-live="polite" className="mb-4 font-semibold text-blue-800">{heard >= parts.length ? t('cert.audioOver') : live ? t('cert.audioNow', { n: heard + 1 }) : t('cert.audioSoon', { n: heard + 1, s: READ_MS[ids[Math.max(0, heard)]] / 1000 })}</p>}
      <ObjectiveView key={at} part={parts[at]} answers={answers} onAnswer={(n, v) => { setSure(false); setAnswers(a => ({ ...a, [n]: v })) }} checked={right !== null} live={live && playing !== null && at === heard ? parts[at].audio?.[playing]?.items : undefined} />
      {right !== null && parts[at].audio && <Script key={`s${at}`} segments={parts[at].audio!} play={(lines, from) => void play([lines], { from, times: 1, rate: 0.85 })} />}
      {right === null && (
        <div className="mt-6 flex flex-wrap items-center gap-3">
          {at + 1 < parts.length && <button type="button" className="btn-paper" onClick={() => setAt(at + 1)}>{t('cert.nextPart')}</button>}
          <button type="button" onClick={() => (empty && !sure ? setSure(true) : submit())} className={at + 1 < parts.length ? 'rounded-xl border border-slate-400 px-5 py-3 text-sm font-bold text-slate-800 hover:bg-white/60' : 'btn-paper'}>{t('cert.finish')}</button>
          {sure && empty > 0 && <p role="alert" className="text-sm font-semibold text-rose-700">{t('cert.emptyLeft', { n: empty })}</p>}
        </div>
      )}
    </>
  )
}

const WRITING: WritingId[] = ['w1', 'w2', 'w3']
function Writing({ data }: { data: Variant }) {
  const { t } = useTranslation()
  const [texts, setTexts] = useState<Record<WritingId, string>>({ w1: '', w2: '', w3: '' }), [at, setAt] = useState(0)
  const [state, setState] = useState<'write' | 'marking' | 'error' | 'done'>('write'), { work } = useCertState(), marks = useRef<Partial<Record<WritingId, number>>>({}), [limit, setLimit] = useState<DailyLimit | null>(null), [group] = useState(() => crypto.randomUUID())
  const mark = async () => {
    setState('marking')
    setLimit(null)
    try {
      for (const id of WRITING) {
        if (marks.current[id] !== undefined) continue
        saveWork(`${data.id}-${id}`, { text: texts[id] })
        // Bo'sh topshiriq — 0 ball, AI ga yuborilmaydi.
        if (countWords(texts[id]) < 10) { marks.current[id] = 0; continue }
        const m = await learning.markWriting(id, writingPrompt(data.writing.email, id, data.writing[id]), texts[id], group)
        submitMark(data.id, id, m, texts[id])
        marks.current[id] = m.mark
      }
      const raw = WRITING.reduce((n, id) => n + marks.current[id]!, 0)
      saveScore('writing', raw, writingScore(raw))
      setState('done')
    } catch (e) { if (e instanceof DailyLimit) setLimit(e); setState('error') }
  }
  const left = useDeadline(MINUTES.writing, state === 'write', () => void mark()), id = WRITING[at], raw = WRITING.reduce((n, x) => n + (marks.current[x] ?? 0), 0)
  if (state === 'done') return (
    <>
      <Score skill="writing" score={writingScore(raw)} detail={t('cert.mockMarks', { n: String(raw).replace('.', ','), max: 16 })} />
      <Tabs ids={WRITING} at={at} onPick={setAt} />
      {countWords(texts[id]) >= 10 ? <MarkCard key={id} id={id} mark={work[`${data.id}-${id}`]!.mark!} /> : <p className="text-slate-700">{t('cert.notWritten')}</p>}
      <details className="mt-4 rounded-xl border border-slate-300 bg-white/60 p-4"><summary className="cursor-pointer font-bold text-slate-900">{t('cert.model')}</summary><p lang="en" className="mt-3 whitespace-pre-line text-[15px] leading-relaxed text-slate-800">{data.writing[id].model}</p></details>
    </>
  )
  return (
    <>
      <Tabs ids={WRITING} at={at} onPick={setAt} note={i => String(countWords(texts[WRITING[i]]))} left={left} />
      <WritingBox key={id} id={id} email={data.writing.email} task={data.writing[id]} value={texts[id]} onChange={v => setTexts(s => ({ ...s, [id]: v }))} disabled={state === 'marking'} />
      <div className="mt-5 flex flex-wrap items-center gap-4">
        {at < 2 && state === 'write' ? <button type="button" className="btn-paper" onClick={() => setAt(at + 1)}>{t('cert.nextPart')}</button>
          : <button type="button" className="btn-paper" disabled={state === 'marking' || !WRITING.some(w => countWords(texts[w]) >= 10)} onClick={() => void mark()}>{t(state === 'marking' ? 'cert.marking' : state === 'error' ? 'cert.retry' : 'cert.finish')}</button>}
        {state === 'error' && (limit ? <AiLimit limit={limit} paper /> : <p role="alert" className="font-semibold text-rose-700">{t('cert.aiError')}</p>)}
      </div>
    </>
  )
}

const SPEAKING: SpeakingId[] = ['s1', 's2', 's3', 's4']
function Speaking({ data }: { data: Variant }) {
  const { t } = useTranslation()
  const [at, setAt] = useState(0), [state, setState] = useState<'talk' | 'marking' | 'error' | 'done'>('talk'), { work } = useCertState()
  const blobs = useRef<Partial<Record<SpeakingId, Blob | null>>>({}), marks = useRef<Partial<Record<SpeakingId, number>>>({}), [limit, setLimit] = useState<DailyLimit | null>(null), [group] = useState(() => crypto.randomUUID())
  const mark = async () => {
    setState('marking')
    setLimit(null)
    try {
      for (const id of SPEAKING) {
        if (marks.current[id] !== undefined) continue
        const blob = blobs.current[id]
        if (!blob) { marks.current[id] = 0; continue }
        const m = await learning.markSpeaking(id, speakingTarget(data.speaking, id), blob, group)
        submitMark(data.id, id, m)
        marks.current[id] = m.mark
      }
      const raw = SPEAKING.reduce((n, id) => n + marks.current[id]!, 0)
      saveScore('speaking', raw, speakingScore(raw))
      setAt(0)
      setState('done')
    } catch (e) { if (e instanceof DailyLimit) setLimit(e); setState('error') }
  }
  const id = SPEAKING[at], raw = SPEAKING.reduce((n, x) => n + (marks.current[x] ?? 0), 0)
  if (state === 'done') return (
    <>
      <Score skill="speaking" score={speakingScore(raw)} detail={`${t('cert.mockMarks', { n: String(raw).replace('.', ','), max: 21 })} ${t('cert.speakingEstimate')}`} />
      <Tabs ids={SPEAKING} at={at} onPick={setAt} />
      {blobs.current[id] ? <MarkCard key={id} id={id} mark={work[`${data.id}-${id}`]!.mark!} /> : <p className="text-slate-700">{t('cert.noAudio')}</p>}
    </>
  )
  return state === 'talk' ? (
    <>
      <h1 className="mb-4 text-xl font-extrabold text-slate-900">{at + 1} / 4. {short(id)}</h1>
      <SpeakingRun key={id} speaking={data.speaking} id={id} auto={at > 0} onDone={blob => { blobs.current[id] = blob; if (at < 3) setAt(at + 1); else void mark() }} />
    </>
  ) : <div className="py-8 text-center text-slate-800">{state === 'marking' ? <p role="status" className="font-semibold">{t('cert.marking')}</p> : limit ? <div className="mx-auto max-w-lg text-left"><AiLimit limit={limit} paper /></div> : <p role="alert" className="font-semibold text-rose-700">{t('cert.aiError')} <button type="button" className="underline" onClick={() => void mark()}>{t('cert.retry')}</button></p>}</div>
}
