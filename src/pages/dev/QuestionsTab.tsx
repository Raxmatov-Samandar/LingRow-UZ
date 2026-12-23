// Dev Panel → Savollar: o'quvchilar kutilganidan ancha yomon javob bergan savollar (migratsiya 0044). Odatda bu
// noto'g'ri kalit, ikkita to'g'ri variant yoki tushunarsiz shart belgisi. Savol matni sayt ma'lumotidan topiladi.
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { dnaKey, exerciseKey, itemKey } from '@/lib/adaptive'
import { calibrationApi } from '@/lib/api'
import type { LessonData } from '@/lib/path/exercise'

interface Text { prompt: string; answer: string }
async function questionTexts(): Promise<Map<string, Text>> {
  const out = new Map<string, Text>()
  const lessons = import.meta.glob<{ default: Record<string, LessonData> }>('/src/data/path/lessons/*.json')
  const [files, exams, placement, blocks, dna] = await Promise.all([
    Promise.all(Object.values(lessons).map(f => f())), import('@/data/path/exams.json'), import('@/data/path/placement.json'), import('@/data/blocks/practice.json'), import('@/data/errorDna'),
  ])
  for (const f of files) for (const [id, l] of Object.entries(f.default)) for (const e of l.exercises) {
    out.set(exerciseKey(id, e.q), { prompt: e.q, answer: e.type === 'choice' ? e.options[e.answer] : e.answers[0] })
  }
  type Q = { id: string; prompt: string; options: string[]; correctIndex: number }
  const add = (kind: 'exam' | 'place' | 'rl', q: Q) => out.set(itemKey(kind, q.id), { prompt: q.prompt, answer: q.options[q.correctIndex] })
  for (const lv of Object.values(exams.default.levels)) for (const s of lv.sections) for (const q of s.questions as Q[]) add('exam', q)
  for (const s of placement.default.stages) for (const q of s.questions as Q[]) add('place', q)
  for (const b of Object.values(blocks.default.blocks)) for (const q of [...b.reading.questions, ...b.listening.questions] as Q[]) add('rl', q)
  for (const q of dna.DIAGNOSTIC_QUESTIONS) out.set(dnaKey(q), { prompt: q.prompt, answer: q.options[q.correctIndex] })
  return out
}

export function QuestionsTab() {
  const { t } = useTranslation()
  const report = useQuery({ queryKey: ['dev.questions'], queryFn: calibrationApi.report, retry: false })
  const texts = useQuery({ queryKey: ['dev.questions.texts'], queryFn: questionTexts, staleTime: Infinity })
  const r = report.data
  return (
    <div className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('dev.questions.title')}</h3>
      <p className="mt-1 max-w-[80ch] text-xs leading-relaxed text-slate-400">{t('dev.questions.sub')}</p>
      {report.isError && <p className="mt-3 break-all rounded-lg border border-amber-500/30 bg-amber-500/10 p-2.5 text-xs text-amber-300">{(report.error as { message?: string }).message ?? String(report.error)}</p>}
      {r && (
        <>
          <p className="mt-4 text-sm text-white">{t('dev.questions.counts', { a: r.answers, u: r.learners, q: r.items, m: r.measured })}</p>
          {!r.rows.length ? <p className="mt-3 text-sm text-slate-300">{t('dev.questions.none')}</p> : (
            <ul className="mt-4 flex flex-col gap-2">
              {r.rows.map(x => {
                const q = texts.data?.get(x.item)
                return (
                  <li key={x.item} className="rounded-xl border border-white/10 bg-white/[0.03] p-3.5 text-sm">
                    <p lang="en" className="font-semibold text-white">{q?.prompt ?? x.item}</p>
                    {q && <p className="mt-1 text-xs text-slate-300">{t('dev.questions.answer')} <b lang="en" className="text-cosmic-mint">{q.answer}</b> · <code className="text-slate-400">{x.item}</code></p>}
                    <p className="mt-1.5 text-xs tabular-nums text-amber-300">{t('dev.questions.row', { ok: x.ok, n: x.n, e: x.expected, z: Math.abs(x.z) })}</p>
                  </li>
                )
              })}
            </ul>
          )}
        </>
      )}
    </div>
  )
}
