// /forgot-password — emails a link that opens /reset-password.
import { useState, type FormEvent } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { auth } from '@/lib/api'

export function ForgotPassword() {
  const { t } = useTranslation()
  const { state } = useLocation()
  const [email, setEmail] = useState<string>(state?.email ?? '')
  const [loading, setLoading] = useState(false)
  const [sent, setSent] = useState(false)
  const [error, setError] = useState('')

  async function submit(e: FormEvent) {
    e.preventDefault(); setError(''); setLoading(true)
    try {
      await auth.resetPassword(email.trim())
      setSent(true)
    } catch (err: unknown) {
      const status = (err as { status?: number }).status
      setError(t(status === 429 ? 'ui.auth.tooMany' : 'ui.auth.tryAgain'))
    } finally { setLoading(false) }
  }

  return (
    <div className="valley-card valley-confirm">
      <h1>{t('ui.auth.forgotTitle')}</h1>
      {sent
        ? <p role="status"><strong>{email}</strong> {t('ui.auth.resetSent')}</p>
        : <form onSubmit={submit}>
            <p>{t('ui.auth.forgotHint')}</p>
            <label className="valley-field"><span className="sr-only">Email</span><input type="email" placeholder="Email" autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} required /></label>
            {error && <p className="valley-message" role="alert">{error}</p>}
            <button className="valley-submit" disabled={loading}>{t(loading ? 'ui.auth.sending' : 'ui.auth.sendLink')}</button>
          </form>}
      <Link className="valley-register" to="/login">{t('ui.auth.backToLogin')}</Link>
    </div>
  )
}
