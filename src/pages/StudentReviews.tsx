import { useTranslation } from 'react-i18next';
import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { Quote, Star } from 'lucide-react';
import { getReview, type PublicReview } from '@/lib/reviews';

// Only explicitly featured public reviews belong on the landing page.
const ids = Array.from(new Set((String(import.meta.env.VITE_FEATURED_REVIEW_IDS ?? ''))
  .split(',').map(id => id.trim()).filter(id => /^[a-f0-9-]{36}$/i.test(id)))).slice(0, 12);

const headings = { uz: 'O‘quvchilarning fikri', en: 'What students say', ru: 'Отзывы учеников' };

export function StudentReviews() {
  const { i18n } = useTranslation();
  const heading = headings[i18n.language.split('-')[0] as keyof typeof headings] ?? headings.en;
  const { data: cards = [] } = useQuery({
    queryKey: ['featured-reviews', ids],
    enabled: ids.length > 0,
    queryFn: async () => (await Promise.all(ids.map(id => getReview(id).catch(() => null))))
      .filter((r): r is PublicReview => !!r),
  });
  // No real featured reviews yet: hide the whole section.
  if (!cards.length) return null;
  const row = Array.from({length: Math.ceil(6 / cards.length)}, () => cards).flat();
  return <section className="lr-feedback" aria-labelledby="lr-feedback-title">
    <div className="lr-feedback-head">
      <h2 id="lr-feedback-title">{heading}</h2>
    </div>
    <div className="lr-reel">
      <div className="lr-belt" style={{animationDuration: row.length * 9 + 's'}}>
        {[0,1].map(copy => <div className="lr-row" key={copy} aria-hidden={copy === 1}>
          {row.map(({name, body, rating, id}, index) => {
            const content = <>
              <Quote size={28} fill="currentColor" aria-hidden/>
              <p>{body}</p>
              <div>
                <i aria-hidden>{name.slice(0,1).toUpperCase()}</i>
                <b>{name}</b>
                {rating > 0 && <span><Star size={15} fill="currentColor"/>{rating}/5</span>}
              </div>
            </>;
            return <Link key={index} to={'/r/'+id} tabIndex={copy || index >= cards.length ? -1 : 0}
              aria-hidden={index >= cards.length}>{content}</Link>;
          })}
        </div>)}
      </div>
    </div>
  </section>;
}
