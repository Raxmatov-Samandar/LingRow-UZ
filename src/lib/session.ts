// The server can end a session without the learner asking: the refresh token was revoked or used
// twice. Requests then go out as a guest's and nothing is saved, so the site must not look signed in.
import { useEffect } from 'react'
import { isAuthRetryableFetchError } from '@supabase/supabase-js'
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'
import { useAuth } from '@/store/auth'

export function useSessionWatch() {
  useEffect(() => {
    if (!supabase || isMockMode) return
    const lose = (path: string) => useAuth.getState().loseSession(path)
    // A retryable error means no network: the session is still there and refreshes later.
    void supabase.auth.getSession().then(({ data, error }) => { if (!data.session && !isAuthRetryableFetchError(error)) lose('') }, () => {})
    const { data } = supabase.auth.onAuthStateChange(event => { if (event === 'SIGNED_OUT') lose(window.location.pathname) })
    return () => data.subscription.unsubscribe()
  }, [])
}
