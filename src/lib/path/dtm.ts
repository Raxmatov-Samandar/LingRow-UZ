// DTM yo'li: to'rt fan parallel ochiq, har fan ichida bo'limlar tartibda; oxirida o'tgan yillar varianti.
import data from '@/data/path/dtm.json'
import { makeStage, unitDone, type Result, type Stage, type Step, type Unit } from './types'

export type DtmStageId = 'math' | 'native' | 'history' | 'english'
export const DTM_STAGES: DtmStageId[] = ['math', 'native', 'history', 'english']

type Topic = [n: number, id: string, title: string]
const INDEX = data as unknown as {
  math: { section: number; topics: Topic[] }[]
  english: string[]
  native: string[]
  history: { id: string; grade: number; subject: string; topics: Topic[] }[]
  past: [id: string, subject: DtmStageId, block: 'core' | 'major'][]
}

const PASS = 0.75
const passed = (r?: Result) => !!r && r.correct >= Math.ceil(PASS * r.total)

export interface DtmInput {
  results: Record<DtmStageId, Record<string, Result>>
  past: Record<string, Result>
}

export function buildDtm({ results, past }: DtmInput): Stage[] {
  const topic = (subject: DtmStageId, id: string, to: string, name: Pick<Step, 'title' | 'titleKey'>): Step => {
    const result = results[subject][id]
    return { id: `${subject}:${id}`, kind: 'topic', part: 'learn', to, ...name, done: passed(result), result }
  }
  const unit = (u: Omit<Unit, 'done'>): Unit => ({ ...u, done: unitDone(u.steps) })

  const units: Record<DtmStageId, Unit[]> = {
    math: INDEX.math.map(s => unit({
      id: `math-${s.section}`, titleKey: 'dtm.math.section', titleN: s.section,
      steps: s.topics.map(([n, id, title]) => topic('math', id, `/dtm/math/${n}`, { title: `${n}. ${title}` })),
    })),
    native: [unit({ id: 'native-topics', titleKey: 'dtm.shell.topics',
      steps: INDEX.native.map(id => topic('native', id, `/dtm/native/${id}`, { titleKey: `dtm.native.t.${id}` })) })],
    english: [unit({ id: 'english-topics', titleKey: 'dtm.shell.topics',
      steps: INDEX.english.map(id => topic('english', id, `/dtm/english/${id}`, { titleKey: `dtm.english.t.${id}` })) })],
    history: INDEX.history.map(b => unit({
      id: `history-${b.id}`, title: b.subject, titleKey: 'dtm.textbooks.grade', titleN: b.grade,
      // Eski nashrlar — qo'shimcha: bitta sinf ikki marta talab qilinmaydi.
      extra: /nashri\)$/.test(b.subject),
      steps: b.topics.map(([n, id, title]) => topic('history', id, `/dtm/history/school/${b.id}/${n}`, { title })),
    })),
  }

  return DTM_STAGES.map(id => {
    const tests = INDEX.past.filter(([, subject]) => subject === id).map(([pid, , block]): Step => ({
      id: `past:${pid}`, kind: 'past', part: 'test', to: `/dtm/past-papers/${pid}`, titleKey: `path.past.${block}`,
      done: !!past[pid], result: past[pid],
    }))
    const all = tests.length ? [...units[id], unit({ id: `past-${id}`, titleKey: 'dtm.nav.pastPapers', steps: tests })] : units[id]
    const stage = makeStage({ id, units: all, state: 'open' })
    return stage.doneUnits === stage.totalUnits ? { ...stage, state: 'done' as const } : stage
  })
}
