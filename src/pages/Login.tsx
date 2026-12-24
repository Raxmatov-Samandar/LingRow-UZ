import { useTranslation } from 'react-i18next'
import { useEffect, useState } from 'react';
import { Link, useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import { useAuth } from '@/store/auth';
import { PasswordField } from '@/components/login/PasswordField';

export function Login() {
  const { t } = useTranslation()
  // The session ended by itself: say why the login page is here and keep the email.
  const [ended] = useState(() => { const s = useAuth.getState(); return s.sessionEndedAt === null ? null : s.user?.email ?? '' });
  useEffect(() => { if (ended !== null) useAuth.setState({ user: null, sessionEndedAt: null }) }, [ended]);
  const [email, setEmail] = useState(ended ?? '');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const { state } = useLocation();
  const [message, setMessage] = useState(state?.passwordChanged ? t('ui.auth.passwordChanged') : ended !== null ? t('ui.auth.sessionEnded') : '');
  const { signIn, setRole } = useAuth();
  const navigate = useNavigate();
  // ?next=/r/<id> — fikr sahifasidan izoh yozish uchun kelganlar o'sha sahifaga qaytadi.
  const [params] = useSearchParams();
  const next = params.get('next');
  const safeNext = next && /^\/r\/[0-9a-z-]+$/i.test(next) ? next : null;

  async function submit(e: React.FormEvent) {
    e.preventDefault(); setMessage(''); setLoading(true);
    try {
      const user = await signIn(email, password);
      setRole(user.role);
      navigate(safeNext ?? (user.role === 'parent' ? '/parent' : user.role === 'dtm' ? '/dtm/home' : '/home'));
    } catch (error: unknown) {
      const code = (error as { code?: string }).code;
      setMessage(code === 'invalid_credentials' ? t('ui.auth.badLogin')
        : code === 'email_not_confirmed' ? t('ui.auth.notConfirmed')
        : error instanceof Error ? error.message : t('ui.auth.tryAgain'));
    } finally { setLoading(false); }
  }

  return (
        <div className="valley-card">
          <h1>{t('ui.auth.signInTitle')}</h1>
          <form onSubmit={submit}>
            <label className="valley-field"><span className="sr-only">Email</span><input id="valley-email" type="email" placeholder="Email" autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} required /></label>
            <PasswordField placeholder={t('ui.auth.password')} autoComplete="current-password" value={password} onChange={e => setPassword(e.target.value)} required />
            {message && <p className="valley-message" role="status">{message}</p>}
            <Link className="valley-forgot" to="/forgot-password" state={{ email }}>{t('ui.auth.forgot')}</Link>
            <button className="valley-submit" disabled={loading}>{loading ? t('ui.auth.signingIn') : t('ui.auth.signIn')}</button>
          </form>
          <div className="valley-divider"><span />{t('ui.auth.or')}<span /></div>
          <Link className="valley-register" to="/register">{t('ui.auth.register')}</Link>
        </div>
  );
}
