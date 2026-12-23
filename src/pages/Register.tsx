import { useTranslation } from 'react-i18next'
import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '@/store/auth';
import { levelName, useLevelTest } from '@/lib/levelTest';
import { PasswordField } from '@/components/login/PasswordField';
import type { UserRole } from '@/types';

const ROLES: { id: UserRole; labelKey: string }[] = [
  { id: 'student', labelKey: 'ui.auth.roleStudent' },
  { id: 'adult', labelKey: 'ui.auth.roleAdult' },
  { id: 'dtm', labelKey: 'role.dtm' },
  { id: 'parent', labelKey: 'ui.auth.roleParent' },
];

export function Register() {
  const { t } = useTranslation()
  const [name, setName] = useState('');
  const [age, setAge] = useState<number | ''>('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState<UserRole>('student');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [confirmEmailSent, setConfirmEmailSent] = useState(false);
  const { signUp, setRole: storeSetRole } = useAuth();
  const navigate = useNavigate();
  const tested = useLevelTest(s => (s.result && !s.result.owner ? s.result : null));

  async function submit(e: React.FormEvent) {
    e.preventDefault(); setError(null); setLoading(true);
    try {
      const user = await signUp({ name, email, password, role, age: role !== 'parent' && typeof age === 'number' ? age : undefined });
      storeSetRole(user.role);
      navigate('/onboarding');
    } catch (err: unknown) {
      if (err instanceof Error && err.message === 'EMAIL_CONFIRMATION_REQUIRED') setConfirmEmailSent(true);
      else setError(err instanceof Error ? err.message : t('ui.auth.tryAgain'));
    } finally { setLoading(false); }
  }

  if (confirmEmailSent) return (
    <div className="valley-card valley-confirm">
      <h1>{t('ui.auth.confirmTitle')}</h1>
      <p role="status"><strong>{email}</strong> {t('ui.auth.confirmBody')}</p>
      <Link to="/login" className="valley-register">{t('ui.auth.signIn')}</Link>
    </div>
  );

  return (
    <div className="valley-card valley-register-card">
      <h1 className={tested ? '!mb-3' : undefined}>{t('ui.auth.register')}</h1>
      {tested && role !== 'parent' && <p className="mb-6 text-[15px] leading-snug">{t('levelTest.register', { level: levelName(tested.passed) })}</p>}
      <form onSubmit={submit}>
        <div className="valley-roles" role="group" aria-label={t('ui.auth.accountType')}>
          {ROLES.map(item => <button key={item.id} type="button" aria-pressed={role === item.id} onClick={() => setRole(item.id)}>{t(item.labelKey)}</button>)}
        </div>
        <label className="valley-field"><span className="sr-only">{t('ui.auth.fullName')}</span><input placeholder={t('ui.auth.fullName')} autoComplete="name" value={name} onChange={e => setName(e.target.value)} required /></label>
        {role !== 'parent' && <label className="valley-field"><span className="sr-only">{t('ui.auth.age')}</span><input type="number" placeholder={t('ui.auth.age')} min={6} max={99} value={age} onChange={e => setAge(e.target.value ? Number(e.target.value) : '')} required /></label>}
        <label className="valley-field"><span className="sr-only">Email</span><input type="email" placeholder="Email" autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} required /></label>
        <PasswordField placeholder={t('ui.auth.passwordMin')} autoComplete="new-password" value={password} onChange={e => setPassword(e.target.value)} minLength={6} required />
        {error && <p className="valley-message" role="alert">{error}</p>}
        <button className="valley-submit" disabled={loading}>{loading ? t('ui.auth.creating') : t('ui.auth.register')}</button>
      </form>
      <div className="valley-divider"><span />{t('ui.auth.or')}<span /></div>
      <Link to="/login" className="valley-register">{t('ui.auth.signIn')}</Link>
    </div>
  );
}
