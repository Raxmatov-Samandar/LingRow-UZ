import { InlineIcon } from '../components/ui/InlineIcon'
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useAuth } from '@/store/auth';
import { useUi } from '@/store/ui';
import { isDevUser } from '@/lib/dev';
import { EMAIL_SUPPORT, mailto } from '@/lib/contacts';
import { parentApi } from '@/lib/api';
import { Link, useNavigate } from 'react-router-dom';
import { FarewellOverlay } from '@/components/FarewellOverlay';
import { ReviewFormCard } from '@/components/review/ReviewFormCard';

export function Profile() {
  const { t } = useTranslation();
  const { user, onboarding, signOut } = useAuth();
  const dash = (v: string | number | undefined): string => (v == null || v === '' ? t('profile.fields.none') : String(v));
  const isDev = isDevUser(user);
  const navigate = useNavigate();
  const [farewell, setFarewell] = useState(false);
  const tutorHidden = useUi(s => s.tutorHidden);
  const setTutorHidden = useUi(s => s.setTutorHidden);

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="search" />

        <section className="flex-1 min-h-0 overflow-auto grid lg:grid-cols-[260px_1fr] grid-cols-1 gap-5">
          <aside className="glass-panel p-6 text-center">
            <div className="w-24 h-24 rounded-full mx-auto bg-gradient-to-br from-blue-400 to-violet-400 grid place-items-center text-3xl font-bold text-white border-2 border-white/30">
              {user?.name?.[0]?.toUpperCase() ?? 'U'}
            </div>
            <h3 className="mt-3 text-xl font-bold text-white flex items-center justify-center gap-2">
              {user?.name}
              {isDev && (
                <span className="px-1.5 py-0.5 rounded text-[9px] font-bold bg-cosmic-mint text-slate-900 tracking-wider">
                  {t('dev.badge')}
                </span>
              )}
            </h3>
            <p className="text-xs text-slate-400">{user?.email}</p>
            <p className="mt-3 px-3 py-1 inline-block text-xs rounded-full bg-cosmic-mint/15 border border-cosmic-mint/40 text-cosmic-mint">
              {user?.role ? t(`role.${user.role}`) : ''} · {user?.plan ?? t('profile.free')}
            </p>
            <button className="mt-5 btn-ghost w-full" onClick={signOut}>{t('common.signOut')}</button>
            {tutorHidden && (
              <button className="mt-2 btn-ghost w-full text-xs" onClick={() => setTutorHidden(false)}>
                {t('floatingTutor.show')}
              </button>
            )}

            {/* Help & legal links */}
            <div className="mt-5 pt-4 border-t border-white/8 flex flex-col gap-2 text-[12px]">
              <a href={mailto(EMAIL_SUPPORT, 'Support request from LingRow profile')}
                 className="text-slate-300 hover:text-white"><InlineIcon>📨</InlineIcon> {t('profile.help')}</a>
              <Link to="/legal/privacy" className="text-slate-400 hover:text-white">{t('footer.privacy')}</Link>
              <Link to="/legal/terms"   className="text-slate-400 hover:text-white">{t('footer.terms')}</Link>
              {/* Points at the page rather than straight at a mail client: the
                  page says what actually gets deleted and how long it takes, and
                  it is the URL Play's data-deletion declaration refers to. */}
              <button type="button" onClick={() => setFarewell(true)}
                      className="text-slate-500 hover:text-rose-300 text-[11px] mt-1">
                {t('profile.deleteAccount')}
              </button>
            </div>
          </aside>

          <div className="flex flex-col gap-5">
            <div className="grid grid-cols-2 gap-5 content-start">
              <Card title={t('profile.fields.goal')} value={dash(onboarding.goal && t(`onboarding.goal.${onboarding.goal}`))} />
              <Card title={t('profile.fields.level')} value={dash(onboarding.level && t(`onboarding.level.${onboarding.level}`))} />
              <Card title={t('profile.fields.dailyTarget')} value={onboarding.dailyMinutes ? `${onboarding.dailyMinutes} ${t('profile.fields.perDay')}` : t('profile.fields.none')} />
              <Card title={t('profile.fields.bandTarget')} value={dash(onboarding.bandTarget?.toString())} />
              <Card title={t('profile.fields.examDate')} value={dash(onboarding.examDate)} />
              <Card title={t('profile.fields.memberSince')} value={user?.createdAt ? new Date(user.createdAt).toLocaleDateString() : t('profile.fields.none')} />
            </div>

            {user?.role !== 'parent' && <ParentLinkCard />}
            <ReviewFormCard />
          </div>
          {farewell && (
            <FarewellOverlay onStay={() => setFarewell(false)} onLeave={() => navigate('/legal/delete-account')} />
          )}
        </section>
      </AppShell>
    </>
  );
}

function Card({ title, value }: { title: string; value: string }) {
  return (
    <div className="glass-panel p-5">
      <p className="text-xs text-slate-400">{title}</p>
      <p className="mt-1 text-lg font-bold text-white">{value}</p>
    </div>
  );
}

function ParentLinkCard() {
  const { t } = useTranslation();
  const [code, setCode] = useState('');
  const [status, setStatus] = useState<'idle' | 'linking' | 'success' | 'error'>('idle');

  async function link() {
    if (!/^\d{6}$/.test(code)) { setStatus('error'); return; }
    setStatus('linking');
    try {
      const res = await parentApi.redeemLinkCode(code);
      setStatus(res.ok ? 'success' : 'error');
    } catch {
      setStatus('error');
    }
  }

  if (status === 'success') {
    return (
      <div className="glass-panel p-5 border border-cosmic-mint/30">
        <p className="text-sm font-semibold text-cosmic-mint">✓ {t('profile.parentLink.success')}</p>
      </div>
    );
  }

  return (
    <div className="glass-panel p-5">
      <p className="text-sm font-bold text-white mb-1">{t('profile.parentLink.title')}</p>
      <p className="text-xs text-slate-400 mb-3">{t('profile.parentLink.description')}</p>
      <div className="flex gap-2">
        <input
          value={code}
          onChange={e => { setCode(e.target.value.replace(/\D/g, '').slice(0, 6)); setStatus('idle'); }}
          placeholder={t('profile.parentLink.placeholder')}
          maxLength={6}
          inputMode="numeric"
          className="input-glass flex-1 tracking-widest text-center"
        />
        <button
          onClick={link}
          disabled={status === 'linking' || code.length !== 6}
          className="btn-ghost px-4 disabled:opacity-40"
        >
          {status === 'linking' ? t('profile.parentLink.linking') : t('profile.parentLink.button')}
        </button>
      </div>
      {status === 'error' && (
        <p className="mt-2 text-xs text-rose-300">{t('profile.parentLink.error')}</p>
      )}
    </div>
  );
}
