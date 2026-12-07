// =============================================================================
// Online heartbeat — bumps profiles.last_seen_at (rpc ping_online, migration
// 0024) every minute while a signed-in user has the tab visible. The Dev Panel
// pilot tab counts someone "online" if they were seen in the last 2 minutes;
// 0026 also keeps a per-day history (presence_days).
// Best-effort: errors (e.g. migration not applied yet) are swallowed.
// =============================================================================
import { useEffect } from 'react'
import { supabase } from '@/lib/supabase'

const PING_MS = 60_000

export function useOnlineHeartbeat(userId: string | undefined) {
  useEffect(() => {
    if (!supabase || !userId) return
    let last = 0
    const ping = () => {
      if (document.visibilityState !== 'visible') return
      if (Date.now() - last < PING_MS / 2) return
      last = Date.now()
      // 0026: platform label for the daily history; fall back to the 0024 signature
      supabase!.rpc('ping_online', { p_platform: 'web' }).then(
        ({ error }) => { if (error) supabase!.rpc('ping_online').then(() => {}, () => {}) },
        () => {},
      )
    }
    ping()
    const id = window.setInterval(ping, PING_MS)
    document.addEventListener('visibilitychange', ping)
    return () => {
      window.clearInterval(id)
      document.removeEventListener('visibilitychange', ping)
    }
  }, [userId])
}
