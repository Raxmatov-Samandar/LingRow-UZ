// /placement — darajani aniqlash testi (yopiq bosqichdan yoki bosh sahifadan ochiladi).
import { useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { PlacementTest } from '@/components/path/PlacementTest'
import { useAuth } from '@/store/auth'

export function Placement() {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const setLevel = useAuth(s => s.setLevel)
  const current = useAuth(s => s.onboarding.level)
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🧭" bannerTitle={t('path.placementTitle')} bannerSubtitle={t('path.placementSub')} />
        <div className="flex-1 min-h-0 overflow-auto">
          <section className="glass-panel mx-auto w-full max-w-3xl p-4 sm:p-6">
            <PlacementTest current={current} onDone={level => { setLevel(level); navigate(`/learn/${level}`) }} />
          </section>
        </div>
      </AppShell>
    </>
  )
}
