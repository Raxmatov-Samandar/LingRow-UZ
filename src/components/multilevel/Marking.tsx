// Yozma va og'zaki ish: AI bahosi, yozish maydoni va gapirish jarayoni (rasmiy vaqtlar bilan).
import { useEffect, useRef, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Mic } from 'lucide-react'
import { SpeakingOrb } from '@/components/ui/SpeakingOrb'
import type { Variant, WritingTask } from '@/data/multilevel/types'
import type { MlMark } from '@/lib/api'
import { cn } from '@/lib/cn'
import { chime, Recorder } from '@/lib/examAudio'
import { partDef, partGoal, type SpeakingId, type WritingId } from '@/lib/multilevel'
import { countWords, WORDS } from '@/lib/multilevelHooks'
import { useCertState } from '@/store/multilevel'

export const clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.max(0, s) % 60).padStart(2, '0')}`
const num = (n: number) => String(n).replace('.', ',')

export function MarkCard({ id, mark }: { id: WritingId | SpeakingId; mark: MlMark }) {
  const { t } = useTranslation()
  const { target } = useCertState(), { max } = partDef(id), goal = partGoal(id, target)
  return (
    <section data-testid="mark" className="rounded-2xl border border-slate-300 bg-white/75 p-4 text-[14.5px] leading-relaxed text-slate-800 sm:p-5">
      <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1">
        <p className="text-4xl font-extrabold tabular-nums text-slate-900">{num(mark.mark)}<span className="text-xl text-slate-500"> / {max}</span></p>
        <p className={mark.mark >= goal ? 'font-bold text-emerald-800' : 'text-slate-600'}>{t(mark.mark >= goal ? 'cert.goalMet' : 'cert.goalNeed', { level: target, n: num(goal) })}</p>
      </div>
      <p lang="uz" className="mt-3">{mark.reason}</p>
      {mark.next && <p lang="uz" className="mt-3 rounded-xl bg-blue-600/10 p-3 text-slate-900"><b>{t('cert.nextMark')}</b> {mark.next}</p>}
      {mark.missing.length > 0 && <><h3 className="mt-4 font-bold text-slate-900">{t('cert.missing')}</h3><ul lang="uz" className="mt-1 list-disc pl-5">{mark.missing.map(m => <li key={m}>{m}</li>)}</ul></>}
      {mark.feedback.length > 0 && (
        <>
          <h3 className="mt-4 font-bold text-slate-900">{t('cert.fixes')}</h3>
          <ul className="mt-1.5 flex flex-col gap-2.5">
            {mark.feedback.map((f, i) => <li key={i}><span lang="en"><s className="text-rose-700">{f.wrong}</s> <b className="text-emerald-800">{f.right}</b></span><span lang="uz" className="block text-slate-600">{f.note}</span></li>)}
          </ul>
        </>
      )}
      {mark.transcript && <><h3 className="mt-4 font-bold text-slate-900">{t('cert.transcript')}</h3><p lang="en" className="mt-1 text-slate-700">{mark.transcript}</p></>}
      <p className="mt-4 text-[13px] text-slate-600">{t('cert.aiNote')}</p>
    </section>
  )
}

export function WritingBox({ id, email, task, value, onChange, disabled }: { id: WritingId; email: string; task: WritingTask; value: string; onChange: (v: string) => void; disabled?: boolean }) {
  const { t } = useTranslation()
  const [min, max] = WORDS[id], n = countWords(value), state = n < min ? 'short' : n > max * 1.15 ? 'long' : 'good'
  return (
    <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.15fr)]">
      <div lang="en" className="min-w-0 text-[15px] leading-relaxed text-slate-800">
        {id !== 'w3' && <p className="mb-3 whitespace-pre-line rounded-xl border border-slate-300 bg-white/60 p-4">{email}</p>}
        <p className="font-bold text-slate-900">{task.prompt}</p>
      </div>
      <div className="min-w-0">
        <textarea lang="en" value={value} onChange={e => onChange(e.target.value)} disabled={disabled} aria-label={t('cert.yourText')} placeholder={t('cert.writeHere')} spellCheck={false} maxLength={4000}
          className="block min-h-[320px] w-full resize-y rounded-xl border border-slate-400 bg-white p-4 text-[15.5px] leading-relaxed text-slate-900 outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/20" />
        <p className={cn('mt-2 text-sm tabular-nums', state === 'good' ? 'font-bold text-emerald-800' : 'text-slate-600')}>{t(`cert.words.${state}`, { n, a: min, b: max })}</p>
      </div>
    </div>
  )
}

type Speaking = Variant['speaking']
interface Turn { questions: string[]; prep: number; talk: number }
/** Rasmiy vaqt: 1.1 — 30 s; 1.2 — 45, 30, 30 s; 2 va 3-qism — 1 daqiqa tayyorgarlik, 2 daqiqa javob. */
export function speakingTurns(s: Speaking, id: SpeakingId): Turn[] {
  if (id === 's1') return s.s1.map(q => ({ questions: [q], prep: 0, talk: 30 }))
  if (id === 's2') return s.s2.questions.map((q, i) => ({ questions: [q], prep: 0, talk: i ? 30 : 45 }))
  return [{ questions: id === 's3' ? s.s3 : [s.s4.topic], prep: 60, talk: 120 }]
}
export const speakingTarget = (s: Speaking, id: SpeakingId) => (id === 's4' ? `${s.s4.topic}\nFor: ${s.s4.for.join('; ')}\nAgainst: ${s.s4.against.join('; ')}`
  : id === 's2' ? `Pictures: 1) ${s.s2.pictures[0][1]}; 2) ${s.s2.pictures[1][1]}\n${s.s2.questions.join('\n')}` : (id === 's1' ? s.s1 : s.s3).join('\n'))

type Phase = 'idle' | 'read' | 'prep' | 'talk' | 'end'
/** Savollar ketma-ket, bitta yozuv. Vaqt tugasa o'zi keyingisiga o'tadi. */
export function SpeakingRun({ speaking, id, onDone, auto }: { speaking: Speaking; id: SpeakingId; onDone: (audio: Blob | null) => void; auto?: boolean }) {
  const { t } = useTranslation()
  const turns = speakingTurns(speaking, id)
  const [turn, setTurn] = useState(0), [phase, setPhase] = useState<Phase>('idle'), [left, setLeft] = useState(0), [error, setError] = useState(false)
  const recorder = useRef<Recorder | null>(null), ends = useRef(0), alive = useRef(true), opening = useRef(false)
  const now = turns[turn]

  const enter = (p: Phase, seconds: number) => {
    if (p === 'talk') { chime(); recorder.current?.resume() } else recorder.current?.pause()
    ends.current = Date.now() + seconds * 1000
    setLeft(seconds)
    setPhase(p)
  }
  const begin = async () => {
    if (opening.current) return
    opening.current = true
    setError(false)
    const r = new Recorder()
    try { await r.open() } catch { setError(true); return } finally { opening.current = false }
    if (!alive.current) return void r.close()
    recorder.current = r
    // Savolni o'qib olish uchun qisqa vaqt: rasmiy testda uni ekzamenator o'qiydi.
    enter(now.prep ? 'prep' : 'read', now.prep || 5)
  }
  const next = async () => {
    if (phase === 'read' || phase === 'prep') return enter('talk', now.talk)
    if (turn + 1 < turns.length) { setTurn(turn + 1); return enter('read', 5) }
    setPhase('end')
    const r = recorder.current
    recorder.current = null
    onDone(await r!.close())
  }
  const step = useRef(next)
  step.current = next
  useEffect(() => {
    if (phase === 'idle' || phase === 'end') return
    const id = window.setInterval(() => {
      const s = Math.ceil((ends.current - Date.now()) / 1000)
      setLeft(Math.max(0, s))
      if (s <= 0) { window.clearInterval(id); void step.current() }
    }, 200)
    return () => window.clearInterval(id)
  }, [phase, turn])
  useEffect(() => { if (auto) void begin() }, []) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { alive.current = true; return () => { alive.current = false; void recorder.current?.close() } }, [])

  const s2 = id === 's2' && speaking.s2, s4 = id === 's4' && speaking.s4
  return (
    <div className="flex flex-col gap-4">
      {s2 && <div className="grid grid-cols-2 gap-3">{s2.pictures.map(([src, alt]) => <img key={src} src={src} alt={alt} className="aspect-[4/3] w-full rounded-xl border border-slate-300 object-cover" />)}</div>}
      <div lang="en" className="rounded-xl border border-slate-300 bg-white/70 p-4 sm:p-5">
        {phase === 'idle' && !now.prep && turns.length > 1
          ? <p lang={undefined} className="text-slate-700">{t('cert.speakIntro', { n: turns.length })}</p>
          : <ul className="flex flex-col gap-2 text-lg font-bold leading-snug text-slate-900 sm:text-xl">{now.questions.map(q => <li key={q}>{q}</li>)}</ul>}
        {s4 && (
          <div className="mt-4 grid gap-4 text-[14.5px] text-slate-800 sm:grid-cols-2">
            {([['For', s4.for], ['Against', s4.against]] as const).map(([h, xs]) => <div key={h}><b className="text-slate-900">{h}</b><ul className="mt-1 list-disc pl-5">{xs.map(x => <li key={x}>{x}</li>)}</ul></div>)}
          </div>
        )}
      </div>
      {error && <p role="alert" className="rounded-xl border border-rose-500/60 bg-rose-500/10 p-3 text-sm text-slate-800">{t('cert.noMic')}</p>}
      {phase === 'idle' ? <button type="button" onClick={() => void begin()} className="btn-paper w-fit"><Mic aria-hidden className="h-4 w-4" />{t(now.prep ? 'cert.startPrep' : 'cert.startTalk')}</button>
        : phase !== 'end' && (
          <div className="flex flex-wrap items-center gap-4 rounded-xl bg-slate-900 p-4 text-white">
            <div className="shrink-0 [&>picture]:mb-0 [&>picture]:w-16 sm:[&>picture]:w-20"><SpeakingOrb stream={phase === 'talk' ? recorder.current?.stream ?? null : null} /></div>
            <div className="min-w-0 flex-1">
              <p aria-live="polite" className="font-bold">{t(`cert.phase.${phase}`)}{turns.length > 1 && <span className="ml-2 font-normal text-slate-300">{turn + 1} / {turns.length}</span>}</p>
              <p className="text-3xl font-extrabold tabular-nums">{clock(left)}</p>
            </div>
            <button type="button" onClick={() => void next()} className="rounded-lg border border-white/30 px-3.5 py-2.5 text-sm font-bold transition hover:bg-white/10">{t(phase === 'talk' ? 'cert.finishTalk' : 'cert.talkNow')}</button>
          </div>
        )}
    </div>
  )
}
