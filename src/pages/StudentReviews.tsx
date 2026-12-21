import { useTranslation } from 'react-i18next';
import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { Quote, Star } from 'lucide-react';
import { getReview, type PublicReview } from '@/lib/reviews';

// Only explicitly featured public reviews belong on the landing page.
const ids = Array.from(new Set((String(import.meta.env.VITE_FEATURED_REVIEW_IDS ?? ''))
  .split(',').map(id => id.trim()).filter(id => /^[a-f0-9-]{36}$/i.test(id)))).slice(0, 12);

const topics = {
  uz: ['Mini test', 'Lug‘at', 'Darslar', 'Speaking'],
  en: ['Mini quiz', 'Vocabulary', 'Lessons', 'Speaking'],
  ru: ['Мини-тест', 'Словарь', 'Уроки', 'Разговорная речь'],
};
const mascots = ['cheer', 'reading', 'card', 'cheer'];

const labels = {
  uz: ['O‘quvchilarning fikri', 'Namuna',
    'Mini testni ishlagach, qaysi mavzuni takrorlash kerakligini bilib oldim.',
    'Matn o‘qiyotganda yangi so‘zni bosib, lug‘atimga saqlab qo‘yaman.',
    'Darslar qisqa bo‘lgani uchun tanaffusda ham mashq qilishga ulguraman.',
    'Gapirish mashqlarida bir savolga bir necha marta javob berib ko‘rish menga yoqdi.'],
  en: ['What students say', 'Sample',
    'The mini quiz helped me see which topic I needed to review.',
    'I can save new words to my vocabulary list while reading.',
    'The lessons are short enough to fit into a study break.',
    'I like being able to try answering a speaking question several times.'],
  ru: ['Отзывы учеников', 'Пример',
    'Мини-тест помог мне понять, какую тему стоит повторить.',
    'Во время чтения я могу сразу сохранять новые слова в словарь.',
    'Уроки короткие, успеваю позаниматься даже на перемене.',
    'Мне нравится, что можно несколько раз ответить на один вопрос вслух.'],
};

export function StudentReviews() {
  const { i18n } = useTranslation();
  const lang = i18n.language.split("-")[0] as keyof typeof labels;
  const [heading, sample, ...examples] =
    labels[lang] ?? labels.en;
  const { data = [] } = useQuery({
    queryKey: ['featured-reviews', ids],
    enabled: ids.length > 0,
    queryFn: async () => (await Promise.all(ids.map(id => getReview(id).catch(() => null))))
      .filter((r): r is PublicReview => !!r),
  });
  const cards = data.length ? data : examples.map((body, index) => ({
    body, id: '', name: (topics[lang] ?? topics.en)[index], rating: 0,
  }));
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
                <i aria-hidden>{id ? name.slice(0,1).toUpperCase() :
                  <img alt="" src={'/mascot-' + mascots[index % mascots.length] + '.png'}/>}</i>
                <b>{name}</b>
                {!id && <small>{sample}</small>}
                {rating > 0 && <span><Star size={15} fill="currentColor"/>{rating}/5</span>}
              </div>
            </>;
            return id ? <Link key={index} to={'/r/'+id} tabIndex={copy || index >= cards.length ? -1 : 0}
              aria-hidden={index >= cards.length}>{content}</Link> :
              <article key={index} aria-hidden={index >= cards.length}>{content}</article>;
          })}
        </div>)}
      </div>
    </div>
  </section>;
}
