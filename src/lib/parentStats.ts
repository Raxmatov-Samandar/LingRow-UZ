// Ota-ona sahifalari uchun hisoblar: kunlik hisobotlar va farzandning o'zlashtirishi (child_learning, migratsiya 0044).
import titles from '@/data/path/titles.json'
import { topicInfo } from '@/lib/dtmModel'
import { lessonTitle } from '@/lib/path/useLearner'
import { skillNow, WEAK } from '@/lib/skills'
import { cefrOf } from '@/lib/textSkill'
import type { ChildLearning, DailyReport } from '@/types'

export function childStats(childId: string, reports: DailyReport[]) {
  const own = reports.filter(r => r.childId === childId).sort((a, b) => b.date.localeCompare(a.date))
  let streak = 0
  for (const r of own) {
    if (!r.streakMaintained) break
    streak++
  }
  const today = own.find(r => r.date === new Date().toISOString().slice(0, 10))
  return { streak, totalXp: own.reduce((sum, r) => sum + r.xpEarned, 0), minutesToday: today?.minutesSpent ?? 0, lessonsToday: today?.lessonsDone ?? 0 }
}

/** `title` — tayyor nom, `titleKey` — tarjima kaliti (DTM bo'limlari). */
export interface ChildTopic { id: string; title?: string; titleKey?: string; known: number; days: number; n: number }
const APP_TITLES: Record<string, string | undefined> = titles
/** Bitta-ikkita javob hali xulosa emas: ota-onaga kamida shuncha javobli mavzu ko'rsatiladi. */
const ENOUGH = 3, STRONG = 0.8

export function childTopics({ skills }: ChildLearning, now = Date.now()) {
  const all = Object.entries(skills).flatMap(([id, [p, last, n]]): ChildTopic[] => {
    if (n < ENOUGH) return []
    const name = id.startsWith('dtm-') ? topicInfo(id.slice(4)) : { title: lessonTitle(id) ?? APP_TITLES[id] }
    if (!name?.title && !(name && 'titleKey' in name && name.titleKey)) return []
    return [{ id, title: name.title, titleKey: 'titleKey' in name ? name.titleKey : undefined, n, known: skillNow([p, 5, last, n, 0], now), days: Math.max(0, Math.floor((now - last) / 86_400_000)) }]
  })
  return {
    weak: all.filter(x => x.known < WEAK).sort((a, b) => a.known - b.known),
    strong: all.filter(x => x.known >= STRONG && x.n >= 5).sort((a, b) => b.known - a.known),
  }
}

/** Reading/Listening darajasi; javob kam bo'lsa null. */
export const childText = ({ texts }: ChildLearning, part: 'reading' | 'listening') => (texts[part]?.[3] >= 10 ? cefrOf(texts[part][0] / 100 - 10) : null)
