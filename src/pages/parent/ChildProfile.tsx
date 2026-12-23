import { UserRound, ArrowLeft, Flame, CircleMinus } from 'lucide-react';
import { Link, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useQuery } from '@tanstack/react-query';
import { Learning } from '@/components/parent/Learning';
import { parentApi } from '@/lib/api';
import { childStats } from '@/lib/parentStats';
import { BarChart, Bar, XAxis, YAxis, ResponsiveContainer } from 'recharts';

export function ChildProfile() {
  const { t } = useTranslation();
  const { id = 'c1' } = useParams();
  const { data: children } = useQuery({ queryKey: ['parent.children'], queryFn: () => parentApi.getChildren('p1') });
  const { data: reports }  = useQuery({ queryKey: ['parent.reports', id], queryFn: () => parentApi.getReports(id) });
  const child = children?.find(c => c.childId === id);
  const stats = childStats(id, reports ?? []);

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={<UserRound size="1em" className="text-cosmic-mint" aria-hidden />} bannerTitle={child?.name ?? t('ui.par.childName')} bannerSubtitle={t('ui.par.ageLinked', { age: child?.age ?? '—', date: child ? new Date(child.linkedAt).toLocaleDateString() : '—' })} />

        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5">
          <Link to="/parent" className="text-xs text-slate-400 hover:text-white"><ArrowLeft size="1em" className="inline-block align-[-0.13em] shrink-0" aria-hidden /> {t('ui.par.back')}</Link>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-5">
            <Stat label={t('parent.child.todayMin')} value={t('ui.par.minN', { n: stats.minutesToday })} />
            <Stat label={t('parent.child.lessons')} value={String(stats.lessonsToday)} />
            <Stat label={t('parent.child.xpEarned')} value={String(stats.totalXp)} />
            <Stat label={t('parent.child.streakLabel')} value={t('ui.par.days', { n: stats.streak })} />
          </div>

          <Learning childId={id} name={child?.name ?? t('ui.par.childName')} />

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
            <div className="glass-panel p-5">
              <h3 className="text-lg font-bold text-white mb-3">{t('parent.child.dailyActivity')}</h3>
              <div className="h-[220px]">
                <ResponsiveContainer>
                  <BarChart data={reports ?? []}>
                    <XAxis dataKey="date" stroke="rgba(255,255,255,0.5)" fontSize={11} tickFormatter={d => d.slice(5)} />
                    <YAxis stroke="rgba(255,255,255,0.5)" fontSize={11} />
                    <Bar dataKey="minutesSpent" fill="#7ef7d3" radius={[6,6,0,0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="glass-panel p-5">
              <h3 className="text-lg font-bold text-white mb-3">{t('parent.child.lastSessions')}</h3>
              <ul className="flex flex-col gap-2 text-sm">
                {reports?.slice().reverse().slice(0, 5).map(r => (
                  <li key={r.id} className="flex items-center justify-between px-3 py-2 rounded-lg bg-white/[0.04] border border-white/10">
                    <span className="text-slate-300">{r.date}</span>
                    <span className="text-white font-semibold">{t('ui.par.session', { m: r.minutesSpent, l: r.lessonsDone, x: r.xpEarned })}</span>
                    <span className={r.streakMaintained ? 'text-cosmic-mint' : 'text-rose-300'}>
                      {r.streakMaintained ? <><Flame size="1em" className="inline-block align-[-0.13em] shrink-0" aria-hidden /> {t('ui.par.streak')}</> : <><CircleMinus size="1em" className="inline-block align-[-0.13em] shrink-0" aria-hidden /> {t('ui.par.missed')}</>}
                    </span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>
      </AppShell>
    </>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="glass-panel p-5 text-center">
      <p className="text-xs text-slate-400">{label}</p>
      <p className="text-2xl font-extrabold text-white mt-1">{value}</p>
    </div>
  );
}
