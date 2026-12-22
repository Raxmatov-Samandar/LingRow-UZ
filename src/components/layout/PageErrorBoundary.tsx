// =============================================================================
// Shows a message with a reload button when a page cannot load or crashes.
// Without it React removes the whole app and leaves a blank screen.
// =============================================================================
import { Component, type ReactNode } from 'react'
import { useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'

export function PageErrorBoundary({ children }: { children: ReactNode }) {
  const { pathname } = useLocation()
  return <Boundary pathname={pathname}>{children}</Boundary>
}

interface Props { pathname: string; children: ReactNode }

class Boundary extends Component<Props, { failed: boolean }> {
  state = { failed: false }

  static getDerivedStateFromError() { return { failed: true } }

  // Leaving the broken page (browser back) shows the app again.
  componentDidUpdate(prev: Props) {
    if (this.state.failed && prev.pathname !== this.props.pathname) this.setState({ failed: false })
  }

  render() { return this.state.failed ? <PageError /> : this.props.children }
}

function PageError() {
  const { t } = useTranslation()
  return (
    <>
      <Cosmos />
      <div className="h-[100dvh] grid place-items-center text-center px-6" role="alert">
        <div className="max-w-sm">
          <h1 className="text-2xl font-extrabold text-white">{t('pageError.title')}</h1>
          <p className="mt-3 text-slate-300 leading-relaxed">{t('pageError.text')}</p>
          <button onClick={() => window.location.reload()} className="btn-primary mt-6 inline-flex">{t('pageError.reload')}</button>
          <p className="mt-4"><a href="/" className="text-sm font-bold text-cosmic-mint hover:underline">{t('pageError.home')}</a></p>
        </div>
      </div>
    </>
  )
}
