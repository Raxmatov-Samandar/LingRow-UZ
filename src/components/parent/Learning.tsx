// Ota-ona sahifasi: farzand nimani yaxshi biladi, qayerda qiynalyapti va bugun eng foydali ish nima.
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Lightbulb } from 'lucide-react'
import { WeakRow } from '@/components/path/learner'
import { parentApi } from '@/lib/api'
import { childText, childTopics, type ChildTopic } from '@/lib/parentStats'

const useChildLearning = (childId: string) =>
  useQuery({ queryKey: ['parent.learning', childId], queryFn: () => parentApi.getLearning(childId), staleTime: 60_000, retry: false })

export function Learning({ childId, name }: { childId: string; name: string }) {
  const { t } = useTranslation()
  const { data } = useChildLearning(childId)
  if (!data) return null // funksiya hali yo'q yoki internet uzilgan: sahifaning qolgan qismi ishlayveradi
  const { weak, strong } = childTopics(data), { words } = data
  const label = (x: ChildTopic) => x.title ?? t(x.titleKey!)
  const reading = childText(data, 'reading'), listening = childText(data, 'listening')
  const empty = !weak.length && !strong.length && !words.total
  const facts = [
    [t('parent.learning.words'), t('parent.learning.wordsValue', { n: words.total, w: words.week })],
    [t('parent.learning.due'), String(words.due)],
    [t('parent.learning.mistakes'), String(data.mistakes)],
    ...(reading ? [['Reading', reading]] : []), ...(listening ? [['Listening', listening]] : []),
  ]
  return (
    <div className="glass-panel shrink-0 p-5" data-testid="child-learning">
      <h3 className="text-lg font-bold text-white">{t('parent.learning.title')}</h3>
      {empty ? <p className="mt-2 text-sm text-slate-300">{t('parent.learning.empty', { name })}</p> : (
        <>
          <p className="mt-3 flex items-start gap-2.5 rounded-xl border border-cosmic-mint/30 bg-cosmic-mint/10 p-3.5 text-sm leading-relaxed text-slate-100">
            <Lightbulb aria-hidden className="mt-0.5 h-4 w-4 shrink-0 text-cosmic-mint" />
            <span>{words.due >= 15 ? t('parent.learning.adviceWords', { n: words.due }) : weak.length ? t('parent.learning.advicePractice', { topic: label(weak[0]) }) : t('parent.learning.adviceFine')}</span>
          </p>
          <dl className="mt-4 grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-5">
            {facts.map(([k, v]) => (
              <div key={k} className="rounded-xl border border-white/10 bg-white/[0.03] px-3.5 py-3">
                <dt className="text-xs text-slate-400">{k}</dt>
                <dd className="mt-0.5 text-base font-bold tabular-nums text-white">{v}</dd>
              </div>
            ))}
          </dl>
          <div className="mt-5 grid gap-5 lg:grid-cols-2">
            <section>
              <h4 className="text-sm font-bold text-white">{t('parent.learning.weak')}</h4>
              {weak.length ? (
                <ul className="mt-2.5 flex flex-col gap-2">
                  {weak.slice(0, 4).map(x => (
                    <WeakRow key={x.id} title={label(x)} known={x.known}>
                      <span className="text-xs text-slate-400">{x.days ? t('parent.learning.ago', { n: x.days }) : t('parent.learning.today')}</span>
                    </WeakRow>
                  ))}
                </ul>
              ) : <p className="mt-2 text-sm text-slate-300">{t('parent.learning.noWeak')}</p>}
            </section>
            <section>
              <h4 className="text-sm font-bold text-white">{t('parent.learning.strong')}</h4>
              {strong.length ? (
                <ul className="mt-2.5 flex flex-wrap gap-2">
                  {strong.slice(0, 8).map(x => <li key={x.id} lang="uz" className="rounded-lg border border-cosmic-mint/30 bg-cosmic-mint/10 px-2.5 py-1.5 text-[13px] text-slate-100">{label(x)}</li>)}
                  {strong.length > 8 && <li className="px-1 py-1.5 text-[13px] text-slate-400">+{strong.length - 8}</li>}
                </ul>
              ) : <p className="mt-2 text-sm text-slate-300">{t('parent.learning.noStrong')}</p>}
              <p className="mt-4 text-xs leading-relaxed text-slate-400">{t('parent.learning.how')}</p>
            </section>
          </div>
        </>
      )}
    </div>
  )
}
