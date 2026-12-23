import { InlineIcon } from '../components/ui/InlineIcon'
import { useState } from 'react';
import { Navigate, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher';
import { useAuth } from '@/store/auth';
import { parentApi } from '@/lib/api';
import { PlacementTest } from '@/components/path/PlacementTest';
import { lessonLevel, levelName, useLevelTest } from '@/lib/levelTest';

export function Onboarding() {
  const { t } = useTranslation();
  const { user, finishOnboarding } = useAuth();
  const navigate = useNavigate();
  // Read once per visit: finishing must not swap the page out mid-render.
  const [allowed] = useState(() => useAuth.getState().needsOnboarding);

  if (!user) { navigate('/login'); return null; }
  if (user.role === 'parent') return <ParentOnboarding />;
  // Already-registered users never see the questions again (back button, old link).
  if (!allowed) return <Navigate to={user.role === 'dtm' ? '/dtm/home' : '/home'} replace />;

  const isAdult = user.role === 'adult';
  const isDtm   = user.role === 'dtm';
  const [step, setStep] = useState(0);
  const [goal, setGoal] = useState<'travel' | 'school' | 'ielts' | 'dtm' | 'work'>('school');
  // Ro'yxatdan o'tishdan oldin ochiq daraja testini ishlagan bo'lsa, shu natija tanlab qo'yiladi.
  const tested = useLevelTest(s => (s.result?.owner === user.id ? s.result : null));
  const [level, setLevel] = useState<'beginner' | 'elementary' | 'intermediate' | 'advanced'>(() => { const r = useLevelTest.getState().result; return r && (!r.owner || r.owner === user.id) ? lessonLevel(r.passed) : 'beginner'; });
  const [testing, setTesting] = useState(false);
  const [bandTarget, setBandTarget] = useState(6.5);
  const [examDate, setExamDate] = useState('');
  const [dailyMinutes, setDailyMinutes] = useState(30);

  function finish() {
    finishOnboarding({ goal, level, bandTarget: isAdult ? bandTarget : undefined,
                       examDate: examDate || undefined, dailyMinutes });
    navigate(isDtm ? '/dtm/home' : '/home');
  }

  const totalSteps = isAdult ? 4 : 3;

  // The placement test takes the whole screen; its result fills the level step.
  if (testing) return (
    <>
      <Cosmos />
      <div className="h-[100dvh] overflow-y-auto px-3 py-6 sm:px-6">
        <div className="glass-panel mx-auto w-full max-w-3xl p-4 sm:p-8">
          <div className="mb-5 flex items-start justify-between gap-3">
            <div>
              <h2 className="text-2xl font-bold text-white">{t('path.placementTitle')}</h2>
              <p className="mt-1 text-sm text-slate-300">{t('path.placementSub')}</p>
            </div>
            <button className="btn-ghost shrink-0" onClick={() => setTesting(false)}>{t('common.back')}</button>
          </div>
          <PlacementTest onDone={result => { setLevel(result); setTesting(false); setStep(2); }} />
        </div>
      </div>
    </>
  );

  return (
    <>
      <Cosmos />
      <div className="absolute top-4 right-4 z-20"><LanguageSwitcher /></div>
      <div className="h-screen flex items-center justify-center px-6">
        <div className="glass-panel w-full max-w-lg p-8">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-2xl font-bold text-white">{t('onboarding.personalize')}</h2>
            <span className="text-xs text-slate-400">{t('onboarding.step')} {step + 1}{t('onboarding.of')}{totalSteps}</span>
          </div>

          {step === 0 && (
            <Section title={t('onboarding.goal.title')}>
              {([
                ['travel','✈️', t('onboarding.goal.travel')],
                ['school','🎒', t('onboarding.goal.school')],
                ['ielts','📜', t('onboarding.goal.ielts')],
                ['dtm','🎓', t('onboarding.goal.dtm')],
                ['work','💼', t('onboarding.goal.work')],
              ] as const).map(([id, e, label]) => (
                <Choice key={id} active={goal === id} onClick={() => setGoal(id as typeof goal)} emoji={e} text={label} />
              ))}
            </Section>
          )}

          {step === 1 && (
            <Section title={t('onboarding.level.title')}>
              {tested && <p className="-mt-1 mb-1 text-sm text-cosmic-mint">{t('levelTest.onboarding', { level: levelName(tested.passed) })}</p>}
              {(['beginner','elementary','intermediate','advanced'] as const).map(l => (
                <Choice key={l} active={level === l} onClick={() => setLevel(l)}
                        emoji={l === 'beginner' ? '🌱' : l === 'elementary' ? '🌿' : l === 'intermediate' ? '🌳' : '🏆'}
                        text={t(`onboarding.level.${l}`)} />
              ))}
              <Choice active={false} onClick={() => setTesting(true)} emoji="🧭" text={t('path.placementUnknown')} />
            </Section>
          )}

          {step === 2 && isAdult && (
            <Section title={t('onboarding.ielts.title')}>
              <label className="text-xs text-slate-300">{t('onboarding.ielts.target')}</label>
              <input type="range" min={4.5} max={9} step={0.5} value={bandTarget}
                     onChange={e => setBandTarget(Number(e.target.value))}
                     className="w-full accent-cosmic-mint" />
              <p className="text-3xl font-extrabold text-white mb-3">{bandTarget.toFixed(1)}</p>

              <label className="text-xs text-slate-300">{t('onboarding.ielts.examDate')}</label>
              <input type="date" className="input-glass" value={examDate}
                     onChange={e => setExamDate(e.target.value)} />
            </Section>
          )}

          {(step === (isAdult ? 3 : 2)) && (
            <Section title={t('onboarding.daily.title')}>
              {[15, 30, 45, 60].map(m => (
                <Choice key={m} active={dailyMinutes === m} onClick={() => setDailyMinutes(m)}
                        emoji={m <= 15 ? '⚡' : m <= 30 ? '🔥' : m <= 45 ? '💪' : '🏆'}
                        text={`${m} ${t('onboarding.daily.perDay')}`} />
              ))}
            </Section>
          )}

          <div className="flex justify-between mt-6">
            <button className="btn-ghost" onClick={() => setStep(s => Math.max(0, s - 1))}
                    disabled={step === 0}>{t('common.back')}</button>
            {step < totalSteps - 1 ? (
              <button className="btn-mint" onClick={() => setStep(s => s + 1)}>{t('common.next')} →</button>
            ) : (
              <button className="btn-mint" onClick={finish}>{t('onboarding.startLearning')}</button>
            )}
          </div>
        </div>
      </div>
    </>
  );
}

// ---------------- Parent onboarding (link a child via SMS code) ----------------

function ParentOnboarding() {
  const { t } = useTranslation();
  const [step, setStep] = useState(0);
  const [childName, setChildName] = useState('');
  const [code, setCode] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  const user = useAuth(s => s.user)!;

  async function generateCode() {
    setLoading(true);
    try {
      const { code } = await parentApi.createLinkCode(user.id, childName);
      setCode(code);
      setStep(1);
    } finally { setLoading(false); }
  }

  return (
    <>
      <Cosmos />
      <div className="absolute top-4 right-4 z-20"><LanguageSwitcher /></div>
      <div className="h-screen flex items-center justify-center px-6">
        <div className="glass-panel w-full max-w-md p-8">
          <h2 className="text-2xl font-bold text-white mb-2">{t('onboarding.parent.title')}</h2>
          <p className="text-sm text-slate-400 mb-6">
            {t('onboarding.parent.desc')}
          </p>

          {step === 0 ? (
            <div className="flex flex-col gap-3">
              <input className="input-glass" placeholder={t('onboarding.parent.childName')} value={childName}
                     onChange={e => setChildName(e.target.value)} />
              <button className="btn-mint" onClick={generateCode} disabled={!childName || loading}>
                {loading ? t('onboarding.parent.generating') : t('onboarding.parent.generate')}
              </button>
              <button className="btn-ghost" onClick={() => navigate('/parent')}>{t('onboarding.parent.skipForNow')}</button>
            </div>
          ) : (
            <div className="text-center">
              <p className="text-xs text-slate-300 mb-3">{t('onboarding.parent.shareCode')}</p>
              <div className="text-5xl font-extrabold tracking-[0.4em] text-white py-6 mb-4
                              bg-white/5 rounded-2xl border border-white/10">{code}</div>
              <p className="text-xs text-slate-400 mb-5">{t('onboarding.parent.expiresIn')}</p>
              <button className="btn-mint w-full" onClick={() => navigate('/parent')}>{t('onboarding.parent.doneGo')}</button>
            </div>
          )}
        </div>
      </div>
    </>
  );
}

// ---------------- Helpers ----------------

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className="flex flex-col gap-2.5">
      <p className="text-base font-bold text-white mb-1">{title}</p>
      {children}
    </div>
  );
}
function Choice({ active, onClick, emoji, text }: { active: boolean; onClick(): void; emoji: string; text: string }) {
  return (
    <button onClick={onClick}
            className={`crystal-card w-full text-left px-4 py-3 transition
                        ${active ? 'ring-2 ring-cosmic-mint/50 bg-white/[0.03]' : 'hover:bg-white/5'}`}>
      <span className="text-xl mr-3"><InlineIcon>{emoji}</InlineIcon></span>
      <span className="text-sm text-white font-medium">{text}</span>
    </button>
  );
}
