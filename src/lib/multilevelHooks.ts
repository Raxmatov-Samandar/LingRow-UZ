// Milliy sertifikat: hozirgi holat, kunlik reja va javoblarni yozish (React tomoni).
import { useMemo } from 'react'
import type { WritingTask } from '@/data/multilevel/types'
import { historyNow, remember, saveMemory } from '@/lib/adaptive'
import type { MlMark } from '@/lib/api'
import {
  certificate, dailyPlan, dueMistakes, isRight, itemGuess, markRows, mistakeKey, mlItem, partDef, STEEP,
  type Certificate, type ObjectiveId, type ReadyPart, type SpeakingId, type Task, type WritingId,
} from '@/lib/multilevel'
import { dueWords, useHistory } from '@/lib/path/useLearner'
import { learnText } from '@/lib/textSkill'
import { useActivity } from '@/store/activity'
import { useAuth } from '@/store/auth'
import { addDone, certNow, countTags, saveWork, today, useCertState } from '@/store/multilevel'
import { useProgress } from '@/store/progress'
import { useSteps } from '@/store/steps'

export const CERT = '/milliy-sertifikat'
export const partPath = (variant: string, id: string, only?: number[]) => `${CERT}/mashq/${variant}/${id}${only ? `?only=${only.join('.')}` : ''}`
export const mockPath = (skill: string) => `${CERT}/sinov/${skill}`
export const stepId = (variant: string, id: string) => `ml:${variant}-${id}`
export const taskPath = (task: Task) => (task.kind === 'part' ? partPath(task.variant, task.id)
  : task.kind === 'mistakes' ? partPath(task.group.variant, task.group.id, task.group.ns)
  : task.kind === 'words' ? '/vocabulary/review' : `/${partDef(task.id).skill}?type=${task.like}`)

export const certificateNow = (): Certificate => certificate(historyNow(), certNow().target, useAuth.getState().onboarding.level)
export function useCertificate(): Certificate {
  const history = useHistory(), level = useAuth(s => s.onboarding.level), { target } = useCertState()
  return useMemo(() => certificate(history, target, level), [history, target, level])
}
/** Bugungi qolgan vaqtga reja; har ishdan keyin qayta hisoblanadi. */
export function usePlan(cert: Certificate): { tasks: Task[]; spent: number; minutes: number } {
  const history = useHistory(), results = useSteps(s => s.results), { minutes, day } = useCertState()
  return useMemo(() => {
    const now = day.date === today() ? day : { minutes: 0, done: [] as string[] }
    const rest = minutes - now.minutes
    // Bugun bajarilgani (masalan, yozma ish) bugun qayta taklif qilinmaydi.
    const fresh = { ...cert, parts: cert.parts.filter(p => !now.done.includes(p.id)) }
    const words = dueWords(history).length
    return { tasks: dailyPlan({ cert: fresh, done: s => !!results[s], mistakes: dueMistakes(history), words, minutes: rest >= 5 ? rest : 15 }), spent: now.minutes, minutes }
  }, [cert, history, results, minutes, day])
}

export interface Sheet { id: ObjectiveId; part: ReadyPart; answers: Record<number, string> }
/** Listening yoki Reading javoblari. Bilim faqat birinchi urinishdan o'lchanadi: keyin matn va javoblar tanish bo'ladi. */
export function submitSheets(variant: string, sheets: Sheet[], { only, minutes = 0 }: { only?: number[]; minutes?: number } = {}): { right: number; total: number } {
  const history = historyNow(), level = useAuth.getState().onboarding.level
  const rows = sheets.flatMap(s => s.part.items.filter(i => !only || only.includes(i.n)).map(i => ({ s, i, ok: isRight(i, s.answers[i.n]) })))
  const fresh = only ? [] : rows.filter(({ s, i }) => !history[mistakeKey(variant, s.id, i.n)])
  if (fresh.length) {
    learnText(partDef(fresh[0].s.id).skill as 'listening' | 'reading', fresh.map(({ s, i, ok }) => ({
      item: mlItem(variant, s.id, i.n), type: s.id, ok, guess: itemGuess(s.part, i), difficulty: partDef(s.id).b, steep: STEEP,
    })), { level })
    countTags(fresh.map(({ i, ok }) => ({ tag: i.tag, ok })))
    useProgress.getState().addXp(2 * fresh.filter(r => r.ok).length)
  }
  remember(Object.fromEntries(rows.map(({ s, i, ok }) => [mistakeKey(variant, s.id, i.n), ok])))
  for (const s of sheets) {
    const own = rows.filter(r => r.s === s)
    if (!only) useSteps.getState().save(stepId(variant, s.id), own.filter(r => r.ok).length, own.length)
    addDone(only ? `x:${s.id}:${only.join('.')}` : s.id, minutes || partDef(s.id).minutes)
  }
  const right = rows.filter(r => r.ok).length
  useActivity.getState().log('quiz_submitted', { lesson: `ml-${variant}-${sheets.map(s => s.id).join('')}`, score: Math.round((right / rows.length) * 100), correct: right, total: rows.length })
  return { right, total: rows.length }
}

/** Yozma yoki og'zaki ish bahosi. */
export function submitMark(variant: string, id: WritingId | SpeakingId, mark: MlMark, text?: string) {
  const { max, minutes, skill } = partDef(id)
  saveMemory(markRows(historyNow(), id, mark.mark, useAuth.getState().onboarding.level))
  saveWork(`${variant}-${id}`, { mark, ...(text === undefined ? {} : { text, marked: text }) })
  useSteps.getState().save(stepId(variant, id), Math.round(mark.mark * 2), max * 2)
  useProgress.getState().addXp(10)
  addDone(id, minutes)
  useActivity.getState().log(skill === 'writing' ? 'writing_submitted' : 'speaking_practiced', { task: `ml-${variant}-${id}`, mark: mark.mark, max })
}
/** AI ga beriladigan topshiriq matni. */
export const writingPrompt = (email: string, id: WritingId, task: WritingTask) => (id === 'w3' ? task.prompt : `${email}\n\n${task.prompt}`)
export const countWords = (s: string) => s.trim().split(/\s+/).filter(Boolean).length
/** Rasmiy talab va shundan kam yozilsa ball pasayadigan chegara. */
export const WORDS: Record<WritingId, [min: number, max: number]> = { w1: [40, 70], w2: [120, 150], w3: [180, 200] }
