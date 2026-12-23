// /milliy-sertifikat/mashq/:variant/:part — bitta qism: maslahat, mashq, tekshirish va ball qanchaga o'zgargani.
// ?only=9.12 — faqat xato qilingan savollar (takrorlash).
import { useEffect, useRef, useState } from 'react'
import { Link, Navigate, useParams, useSearchParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowLeft, ArrowRight, Play, Square } from 'lucide-react'
import { AppShell } from '@/components/layout/AppShell'
import { Cosmos } from '@/components/layout/Cosmos'
import { clock, MarkCard, SpeakingRun, speakingTarget, WritingBox } from '@/components/multilevel/Marking'
import { ObjectiveView } from '@/components/multilevel/ObjectiveView'
import { SKILL_NAME } from '@/components/multilevel/facts'
import { Script } from '@/components/multilevel/Script'
import { NewWords } from '@/components/path/textSkill'
import { GUIDE, loadVariant } from '@/data/multilevel'
import type { Variant } from '@/data/multilevel/types'
import { getLang } from '@/i18n'
import { DailyLimit, learning } from '@/lib/api'
import { AiLimit } from '@/components/ui/AiLimit'
import { canSpeak, useExamAudio } from '@/lib/examAudio'
import { isObjective, isPart, partDef, partGoal, readyPart, type ObjectiveId, type SpeakingId, type WritingId } from '@/lib/multilevel'
import { CERT, certificateNow, countWords, submitMark, submitSheets, taskPath, useCertificate, usePlan, writingPrompt } from '@/lib/multilevelHooks'
import { saveWork, useCertState } from '@/store/multilevel'
import { taskText } from './CertificateHub'

export function CertificatePart() {
  const { variant = '', part } = useParams()
  const { t } = useTranslation()
  const [params] = useSearchParams()
  const { data, isLoading } = useQuery({ queryKey: ['multilevel', variant], queryFn: () => loadVariant(variant), staleTime: Infinity })
  if (!isPart(part) || (!isLoading && !data)) return <Navigate to={CERT} replace />
  const only = params.get('only')?.split('.').map(Number).filter(Boolean), [title, tip] = GUIDE[part][getLang()], def = partDef(part)
  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="min-h-0 flex-1 overflow-auto pb-24 lg:pb-6" key={`${variant}${part}${only}`}>
          <div className="mx-auto w-full max-w-6xl">
            <Link to={CERT} className="mb-3 ml-14 inline-flex h-11 items-center gap-2 text-sm font-bold text-slate-200 hover:text-white lg:ml-0"><ArrowLeft aria-hidden className="h-4 w-4" />{t('cert.back')}</Link>
            <div className="paper-panel !p-4 sm:!p-6">
              <h1 className="text-2xl font-extrabold leading-tight text-slate-900 text-balance">{SKILL_NAME[def.skill]}: {title}</h1>
              <p className="mt-2 max-w-[75ch] text-[15px] leading-relaxed text-slate-700">{only ? t('cert.onlyHint', { n: only.length }) : tip}</p>
              <div className="mt-5">
                {!data ? <p role="status" className="py-10 text-center text-slate-600">{t('common.loading')}</p>
                  : isObjective(part) ? <Objective data={data} id={part} only={only} />
                  : def.skill === 'writing' ? <Writing data={data} id={part as WritingId} /> : <Speaking data={data} id={part as SpeakingId} />}
              </div>
            </div>
          </div>
        </div>
      </AppShell>
    </>
  )
}

/** Baho chiqqach, u ko'rinadigan joyga suriladi. */
function useShow(on: unknown) {
  const ref = useRef<HTMLDivElement>(null)
  useEffect(() => { if (on) ref.current?.scrollIntoView({ block: 'start' }) }, [on])
  return ref
}
/** Natijadan keyin: ehtimol qanchaga o'zgardi va rejadagi keyingi ish. */
function After({ before }: { before: number }) {
  const { t } = useTranslation()
  const cert = useCertificate(), { target } = useCertState(), plan = usePlan(cert), next = plan.tasks[0], now = Math.round(cert.chance[target] * 100)
  return (
    <div className="mt-5 flex flex-wrap items-center gap-x-5 gap-y-3 border-t border-slate-400/50 pt-5">
      <p className="min-w-0 flex-1 basis-64 text-[15px] leading-relaxed text-slate-800" data-testid="chance-change">{t(now === before ? 'cert.chanceSame' : 'cert.chanceMoved', { level: target, a: before, b: now })}</p>
      {next && <Link to={taskPath(next)} className="btn-paper max-w-full text-left">{t('cert.next')} {taskText(t, next)[0]} <ArrowRight aria-hidden className="h-4 w-4 shrink-0" /></Link>}
    </div>
  )
}

function Objective({ data, id, only }: { data: Variant; id: ObjectiveId; only?: number[] }) {
  const { t } = useTranslation()
  const { target } = useCertState(), def = partDef(id), part = useRef(readyPart(data, id)).current
  const [answers, setAnswers] = useState<Record<number, string>>({}), [seconds, setSeconds] = useState(0)
  const [result, setResult] = useState<{ right: number; total: number; before: number } | null>(null)
  const top = useRef<HTMLDivElement>(null), { playing, play, stop } = useExamAudio()
  const segments = part.audio?.filter(a => !only || a.items.some(n => only.includes(n))) ?? []
  useEffect(() => {
    if (result) return
    const at = Date.now(), timer = window.setInterval(() => setSeconds(Math.round((Date.now() - at) / 1000)), 1000)
    return () => window.clearInterval(timer)
  }, [result])

  const total = only?.length ?? part.items.length, filled = Object.values(answers).filter(a => a.trim()).length
  const submit = () => {
    stop()
    const before = Math.round(certificateNow().chance[target] * 100)
    setResult({ ...submitSheets(data.id, [{ id, part, answers }], { only }), before })
    top.current?.scrollIntoView({ block: 'start' })
  }
  const goal = partGoal(id, target)
  return (
    <div ref={top} className="scroll-mt-4">
      {result && (
        <div className="mb-5 flex flex-wrap items-baseline gap-x-5 gap-y-1" data-testid="part-result">
          <p className="text-4xl font-extrabold tabular-nums text-slate-900">{result.right}<span className="text-xl text-slate-500"> / {result.total}</span></p>
          {!only && <p className={result.right >= goal ? 'font-bold text-emerald-800' : 'text-slate-700'}>{t(result.right >= goal ? 'cert.goalMet' : 'cert.goalNeed', { level: target, n: goal })}</p>}
        </div>
      )}
      {part.audio && (
        <div className="mb-5">
          {!canSpeak() ? <p className="text-[15px] text-slate-700">{t('cert.noVoice')}</p> : (
            <div className="flex flex-wrap items-center gap-x-4 gap-y-2">
              {playing === null
                ? <button type="button" className="btn-paper" onClick={() => void play(segments.map(s => s.lines))}><Play aria-hidden className="h-4 w-4" fill="currentColor" />{t('cert.listen')}</button>
                : <button type="button" className="btn-paper" onClick={stop}><Square aria-hidden className="h-4 w-4" fill="currentColor" />{t('cert.stop')}</button>}
              <p className="min-w-0 flex-1 basis-56 text-sm leading-relaxed text-slate-600">{t('cert.listenHow')}</p>
            </div>
          )}
        </div>
      )}
      <ObjectiveView part={part} answers={answers} onAnswer={(n, v) => setAnswers(a => ({ ...a, [n]: v }))} checked={!!result} only={only} live={playing === null ? undefined : segments[playing]?.items} />
      {!result ? (
        <div className="mt-5 flex flex-wrap items-center gap-x-5 gap-y-3">
          <button type="button" className="btn-paper" onClick={submit} disabled={!filled}>{t('cert.check')}</button>
          <p className="text-sm tabular-nums text-slate-600">{t('cert.answered', { a: filled, b: total })} {!only && t('cert.pace', { a: clock(seconds), b: def.minutes })}</p>
        </div>
      ) : (
        <>
          {part.audio && <Script segments={segments} open={result.right < result.total} play={(lines, from) => void play([lines], { from, times: 1, rate: 0.85 })} />}
          {!only && <div className="mt-5"><NewWords id={`ml-${data.id}-${id}`} title={t('practice.text.missedWords')} tone="paper" max={12} text={[...(part.text?.map(p => p.t) ?? []), ...segments.flatMap(s => s.lines.map(l => l.t)), part.notes?.replace(/\{\d+\}/g, '') ?? ''].join(' ')} /></div>}
          <After before={result.before} />
        </>
      )}
    </div>
  )
}

function Writing({ data, id }: { data: Variant; id: WritingId }) {
  const { t } = useTranslation()
  const key = `${data.id}-${id}`, task = data.writing[id], { work, target } = useCertState(), own = work[key]
  const [text, setText] = useState(own?.text ?? ''), [busy, setBusy] = useState(false), [error, setError] = useState<true | DailyLimit | null>(null), [before, setBefore] = useState<number | null>(null)
  // Yozilgani yo'qolmasin: sahifa yopilsa ham qoralama qoladi.
  const latest = useRef(text)
  latest.current = text
  useEffect(() => { const timer = window.setTimeout(() => { if (text !== (own?.text ?? '')) saveWork(key, { text }) }, 600); return () => window.clearTimeout(timer) }, [text]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => { saveWork(key, { text: latest.current }) }, [key])

  const shown = useShow(before === null ? null : own?.mark), same = own?.marked !== undefined && own.marked === text
  const submit = async () => {
    setBusy(true)
    setError(null)
    try {
      const mark = await learning.markWriting(id, writingPrompt(data.writing.email, id, task), text)
      setBefore(Math.round(certificateNow().chance[target] * 100))
      submitMark(data.id, id, mark, text)
    } catch (e) { setError(e instanceof DailyLimit ? e : true) }
    setBusy(false)
  }
  return (
    <div>
      <WritingBox id={id} email={data.writing.email} task={task} value={text} onChange={setText} disabled={busy} />
      <div className="mt-4 flex flex-wrap items-center gap-x-5 gap-y-3">
        <button type="button" className="btn-paper" onClick={() => void submit()} disabled={busy || same || countWords(text) < 10}>{t(busy ? 'cert.marking' : own?.mark ? 'cert.markAgain' : 'cert.mark')}</button>
        {same && <p className="text-sm text-slate-600">{t('cert.improve')}</p>}
        {error && (error === true ? <p role="alert" className="text-sm font-semibold text-rose-700">{t('cert.aiError')}</p> : <AiLimit limit={error} paper />)}
      </div>
      <details className="mt-5 rounded-xl border border-slate-300 bg-white/60 p-4">
        <summary className="cursor-pointer font-bold text-slate-900">{t('cert.phrases')}</summary>
        <ul lang="en" className="mt-2 flex flex-col gap-1 text-[15px] text-slate-800">{task.phrases.map(p => <li key={p}>{p}</li>)}</ul>
      </details>
      {own?.mark && <div ref={shown} className="mt-5 scroll-mt-4"><MarkCard id={id} mark={own.mark} /></div>}
      {/* Namuna faqat o'zi yozgandan keyin ochiladi (AI ishlamay qolsa ham solishtirish mumkin). */}
      {(own?.mark || error) && (
        <details className="mt-4 rounded-xl border border-slate-300 bg-white/60 p-4">
          <summary className="cursor-pointer font-bold text-slate-900">{t('cert.model')}</summary>
          <p lang="en" className="mt-3 whitespace-pre-line text-[15px] leading-relaxed text-slate-800">{task.model}</p>
        </details>
      )}
      {own?.mark && before !== null && <After before={before} />}
    </div>
  )
}

function Speaking({ data, id }: { data: Variant; id: SpeakingId }) {
  const { t } = useTranslation()
  const key = `${data.id}-${id}`, { work, target } = useCertState(), own = work[key]
  const [state, setState] = useState<'ready' | 'marking' | 'error' | 'empty'>('ready'), [before, setBefore] = useState<number | null>(null), [round, setRound] = useState(0), [limit, setLimit] = useState<DailyLimit | null>(null)
  const audio = useRef<Blob | null>(null), shown = useShow(before === null || state !== 'ready' ? null : own?.mark)
  const send = async (blob: Blob | null) => {
    audio.current = blob
    if (!blob) return setState('empty')
    setState('marking')
    setLimit(null)
    try {
      const mark = await learning.markSpeaking(id, speakingTarget(data.speaking, id), blob)
      setBefore(Math.round(certificateNow().chance[target] * 100))
      submitMark(data.id, id, mark)
      setState('ready')
      setRound(r => r + 1)
    } catch (e) { if (e instanceof DailyLimit) setLimit(e); setState('error') }
  }
  return (
    <div>
      <SpeakingRun key={round} speaking={data.speaking} id={id} onDone={blob => void send(blob)} />
      {state === 'marking' && <p role="status" className="mt-4 text-[15px] font-semibold text-slate-800">{t('cert.marking')}</p>}
      {state === 'empty' && <p role="alert" className="mt-4 text-[15px] font-semibold text-rose-700">{t('cert.noAudio')} <button type="button" className="underline" onClick={() => { setState('ready'); setRound(r => r + 1) }}>{t('cert.retry')}</button></p>}
      {state === 'error' && limit && <div className="mt-4"><AiLimit limit={limit} paper /></div>}
      {state === 'error' && !limit && <p role="alert" className="mt-4 text-[15px] font-semibold text-rose-700">{t('cert.aiError')} <button type="button" className="underline" onClick={() => void send(audio.current)}>{t('cert.retry')}</button></p>}
      {own?.mark && state === 'ready' && <><div ref={shown} className="mt-5 scroll-mt-4"><MarkCard id={id} mark={own.mark} /></div>{before !== null && <After before={before} />}</>}
    </div>
  )
}
