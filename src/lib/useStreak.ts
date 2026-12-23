// Ketma-ket kunlar: serverdagi faol kunlar (0027 — ilova va sayt) + shu qurilmadagi faollik.
import { useMemo } from 'react'
import { useQuery } from '@tanstack/react-query'
import { learningProgress } from '@/lib/api'
import { streakOf } from '@/lib/streak'
import { useActivity } from '@/store/activity'
import { useAuth } from '@/store/auth'

export function useStreak(): number {
  const userId = useAuth(s => s.user?.id)
  const events = useActivity(s => s.events)
  const { data } = useQuery({ queryKey: ['active-days', userId], queryFn: learningProgress.getActiveDays, enabled: !!userId, retry: false })
  return useMemo(() => {
    const days = new Set(events.map(e => new Date(e.ts).toDateString()))
    for (const day of data ?? []) {
      const [y, m, d] = day.split('-').map(Number)
      days.add(new Date(y, m - 1, d).toDateString())
    }
    return streakOf(days)
  }, [events, data])
}
