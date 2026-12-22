// /reset-password — opened from the reset email. The link signs the person in
// (lib/supabase.ts reads the token from the URL); here they set a new password.
import { useEffect, useState, type FormEvent } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { auth } from '@/lib/api'
import { PasswordField } from '@/components/login/PasswordField'

export function ResetPassword() {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const [ready, setReady] = useState<boolean | null>(null)
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    let alive = true
    auth.hasSession().catch(() => false).then(ok => { if (alive) setReady(ok) })
    return () => { alive = false }
  }, [])

  async function submit(e: FormEvent) {
    e.preventDefault(); setError(''); setLoading(true)
    try {
      await auth.setPassword(password)
      navigate('/login', { replace: true, state: { passwordChanged: true } })
    } catch (err: unknown) {
      const code = (err as { code?: string }).code
      setError(t(code === 'same_password' ? 'ui.auth.samePassword' : code === 'weak_password' ? 'ui.auth.weakPassword' : 'ui.auth.tryAgain'))
      setLoading(false)
    }
  }

  return (
    <div className="valley-card valley-confirm">
      <h1>{t('ui.auth.newPasswordTitle')}</h1>
      {ready === null && <p role="status">{t('common.loading')}</p>}
      {ready === false && <>
        <p role="alert">{t('ui.auth.linkExpired')}</p>
        <Link className="valley-register" to="/forgot-password">{t('ui.auth.newLink')}</Link>
      </>}
      {ready && <form onSubmit={submit}>
        <PasswordField placeholder={t('ui.auth.passwordMin')} autoComplete="new-password" value={password} onChange={e => setPassword(e.target.value)} minLength={6} required />
        {error && <p className="valley-message" role="alert">{error}</p>}
        <button className="valley-submit" disabled={loading}>{t(loading ? 'ui.auth.saving' : 'common.save')}</button>
      </form>}
    </div>
  )
}
