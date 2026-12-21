import { useTranslation } from 'react-i18next';
import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { Quote, Star } from 'lucide-react';
import { getReview, type PublicReview } from '@/lib/reviews';

// Only explicitly featured public reviews belong on the landing page. Ids come from /r/:id links;
// a review hidden or deleted in Dev Panel → Fikrlar drops out of the reel by itself.
const ids = [
  'c5f3e80f-1081-4d25-94ce-814ee2ea1ac3',
  'e1202a38-d9d1-48bd-aa0c-a41a34a5d8fe',
  'eb3772e4-cf53-4fc1-b15c-2f9a0c823a71',
  '432ad291-bc16-4c84-ad21-89a3e617e0de',
];

const headings = { uz: 'O‘quvchilarning fikri', en: 'What students say', ru: 'Отзывы учеников' };

export function StudentReviews() {
  const { i18n } = useTranslation();
  const heading = headings[i18n.language.split('-')[0] as keyof typeof headings] ?? headings.en;
  const { data: cards = [] } = useQuery({
    queryKey: ['featured-reviews', ids],
    queryFn: async () => (await Promise.all(ids.map(id => getReview(id).catch(() => null))))
      .filter((r): r is PublicReview => !!r),
  });
  // Nothing loaded (or all hidden): no section at all.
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
