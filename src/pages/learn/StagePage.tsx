// /learn/:stage — darslar, /tests/:stage — testlar. Bosqich ko'rsatilmasa — o'quvchining hozirgi bosqichi.
import { Link, Navigate, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { ArrowRight, Shuffle, Target } from 'lucide-react'
import { StageView, type Part } from '@/components/path/StageView'
import { stageName } from '@/components/path/parts'
import { IeltsForecast } from '@/components/path/textSkill'
import { DTM_STAGES } from '@/lib/path/dtm'
import { countSteps } from '@/lib/path/types'
import { useDtmPath, useLevelsPath } from '@/lib/path/usePath'
import { useAuth } from '@/store/auth'

const isDtmStage = (id?: string) => DTM_STAGES.some(s => s === id)

function StagePage({ part }: { part: Part }) {
  const { stage } = useParams()
  const isDtm = useAuth(s => s.user?.role === 'dtm')
  // Fan bosqichlari faqat DTM yo'lida; DTM o'quvchisi ingliz tili darajalariga ham kira oladi.
  if (isDtm ? !stage || isDtmStage(stage) : false) return <DtmStage part={part} id={stage} />
  return <LevelStage part={part} id={stage} />
}

function LevelStage({ part, id }: { part: Part; id?: string }) {
  const { stages, current, loading, error } = useLevelsPath()
  const stage = id ? stages.find(s => s.id === id) : current
  if (!stage) return <Navigate to={part === 'learn' ? '/learn' : '/tests'} replace />
  // IELTS'da hozircha faqat testlar bor: bo'sh "Darslar" o'rniga testlarini ochadi.
  if (part === 'learn' && !loading && !countSteps(stage, 'learn').total && countSteps(stage, 'test').total) return <Navigate to={`/tests/${stage.id}`} replace />
  return <StageView key={stage.id} part={part} stage={stage} stages={stages} loading={loading} error={error}
                    top={part === 'test' && stage.id === 'ielts' && stage.state !== 'locked' && <IeltsForecast />} />
}

function DtmStage({ part, id }: { part: Part; id?: string }) {
  const { t } = useTranslation()
  const { stages, current } = useDtmPath()
  const level = useAuth(s => s.onboarding.level) ?? 'beginner'
  const stage = stages.find(s => s.id === id) ?? current
  return (
    <StageView key={stage.id} part={part} stage={stage} stages={stages}
      top={part === 'test' && (
        <div className="grid shrink-0 gap-3 sm:grid-cols-2">
          <TestCard to="/dtm/mock" icon={<Target className="w-6 h-6" />} title={t('dtm.nav.mock')} text={t('path.mockHint')} />
          <TestCard to="/dtm/daily" icon={<Shuffle className="w-6 h-6" />} title={t('dtm.daily.title')} text={t('dtm.daily.subtitle')} />
        </div>
      )}
      bottom={stage.id === 'english' && part === 'learn' && (
        <TestCard to={`/learn/${level}`} icon={<ArrowRight className="w-6 h-6" />}
                  title={t('path.dtmEnglish', { stage: stageName(t, { id: level }) })} text={t('path.dtmEnglishHint')} />
      )} />
  )
}

function TestCard({ to, icon, title, text }: { to: string; icon: React.ReactNode; title: string; text: string }) {
  return (
    <Link to={to} className="glass-panel flex shrink-0 items-center gap-4 p-4 transition hover:-translate-y-0.5 active:scale-[0.99]">
      <span className="grid place-items-center w-11 h-11 shrink-0 rounded-xl bg-white/10 text-cosmic-mint">{icon}</span>
      <span className="min-w-0">
        <span className="block text-base font-bold text-white">{title}</span>
        <span className="mt-0.5 block text-sm text-slate-300">{text}</span>
      </span>
    </Link>
  )
}

export const LearnPage = () => <StagePage part="learn" />
export const TestsPage = () => <StagePage part="test" />
