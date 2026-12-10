// Ochiq fikr sahifasi /r/:id — ilovadagi fikr posteridagi QR shu yerga olib keladi.
import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { ReviewPoster } from '@/components/review/ReviewPoster'
import { getReview, reviewUrl, type PublicReview } from '@/lib/reviews'

export function ReviewPage() {
  const { id = '' } = useParams()
  const { t } = useTranslation()
  const [review, setReview] = useState<PublicReview | null | undefined>(undefined)

  useEffect(() => {
    let alive = true
    getReview(id)
      .then(r => alive && setReview(r))
      .catch(() => alive && setReview(null))
    return () => { alive = false }
  }, [id])

  return (
    <>
      <Cosmos />
      <main className="mx-auto flex min-h-[100dvh] w-full max-w-[640px] flex-col items-center justify-center gap-6 px-4 py-8">
        {review === undefined && <p className="text-slate-300">{t('review.loading')}</p>}
        {review === null && (
          <div className="text-center">
            <p className="text-slate-300">{t('review.notFound')}</p>
            <Link to="/" className="btn-primary mt-6 inline-flex">{t('review.home')}</Link>
          </div>
        )}
        {review && (
          <>
            <div className="w-full overflow-hidden rounded-3xl shadow-2xl">
              <ReviewPoster review={review} url={reviewUrl(review.id)} reviewsLabel={t('review.count', { count: review.reviews })} />
            </div>
            <Link to="/app" className="btn-primary inline-flex">{t('review.cta')}</Link>
          </>
        )}
      </main>
    </>
  )
}
