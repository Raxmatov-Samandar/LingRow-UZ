// O'quv yo'lini ekranlarga beruvchi hook'lar. Hisob — levels.ts / dtm.ts da, bu yerda faqat ma'lumot yig'iladi.
import { useMemo } from 'react'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { blockPractice, learning } from '@/lib/api'
import { useAuth } from '@/store/auth'
import { useDtmPast } from '@/store/dtmPast'
import { useHistorySchool } from '@/store/historySchool'
import { useEnglishLessons, useMathLessons, useNativeLessons } from '@/store/mathLessons'
import { useSteps } from '@/store/steps'
import { buildDtm, DTM_STAGES, type DtmStageId } from './dtm'
import { buildLevels, currentLevelStage, wantsIelts } from './levels'
import { nextInStage, type NextStep, type Stage } from './types'

const BLOCKS_KEY = 'block-results'

/** Blok Reading/Listening topshirilgach yo'lni yangilaydi. */
export function useRefreshBlocks() {
  const client = useQueryClient()
  return () => { void client.invalidateQueries({ queryKey: [BLOCKS_KEY] }) }
}

export interface LevelsPath {
  stages: Stage[]
  current: Stage
  /** Hozirgi daraja va (IELTS o'quvchisida) IELTS bosqichidagi navbatdagi qadam. */
  next: NextStep | null
  nextIelts: NextStep | null
  loading: boolean
  error: boolean
}

export function useLevelsPath(): LevelsPath {
  const user = useAuth(s => s.user)
  const { goal, level } = useAuth(s => s.onboarding)
  const results = useSteps(s => s.results)
  const ielts = wantsIelts(user?.role, goal)
  // Natija boshqa sahifada yoki ilovada o'zgargan bo'lishi mumkin — har ochilganda yangilanadi.
  const blocks = useQuery({ queryKey: [BLOCKS_KEY, user?.id], queryFn: blockPractice.getResults, refetchOnMount: 'always' })
  const lessons = useQuery({ queryKey: ['lesson-list'], queryFn: learning.getLessonsList })
  const tests = useQuery({ queryKey: ['ielts-tests'], queryFn: learning.getIeltsTests, enabled: ielts })

  const stages = useMemo(
    () => buildLevels({ role: user?.role, goal, level, results, blocks: blocks.data ?? [], lessons: lessons.data ?? [], ielts: tests.data ?? [] }),
    [user?.role, goal, level, results, blocks.data, lessons.data, tests.data],
  )
  const current = currentLevelStage(stages)
  const ieltsStage = stages.find(s => s.id === 'ielts')
  return {
    stages, current,
    next: nextInStage(current),
    nextIelts: ieltsStage && !ieltsStage.early ? nextInStage(ieltsStage) : null,
    loading: blocks.isPending || lessons.isPending || (ielts && tests.isPending),
    error: blocks.isError || lessons.isError || tests.isError,
  }
}

export interface DtmPath { stages: Stage[]; current: Stage; next: NextStep | null }

export function useDtmPath(): DtmPath {
  const math = useMathLessons(s => s.results)
  const english = useEnglishLessons(s => s.results)
  const native = useNativeLessons(s => s.results)
  const history = useHistorySchool(s => s.results)
  const past = useDtmPast(s => s.best)
  return useMemo(() => {
    const results = { math, english, native, history }
    const stages = buildDtm({ results, past })
    // Oxirgi ishlangan fan — o'sha joydan davom etadi; hali boshlamagan bo'lsa birinchi fan.
    const last = (id: DtmStageId) => Object.values(results[id]).reduce((max, r) => (r.at > max ? r.at : max), '')
    const recent = [...DTM_STAGES].sort((a, b) => last(b).localeCompare(last(a)))
    const byId = (id: DtmStageId) => stages[DTM_STAGES.indexOf(id)]
    const current = byId(recent.find(id => nextInStage(byId(id))) ?? recent[0])
    return { stages, current, next: nextInStage(current) }
  }, [math, english, native, history, past])
}
