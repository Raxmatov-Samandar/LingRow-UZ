import { TopicLesson, type LessonSubject } from '@/components/dtm/TopicLesson'
import { ENGLISH_TOPICS } from '@/data/dtm/englishLessons'
import { useEnglishLessons } from '@/store/mathLessons'

const SUBJECT: LessonSubject = { key: 'english', topics: ENGLISH_TOPICS, store: useEnglishLessons, lang: 'en' }

export function DtmEnglishLesson() {
  return <TopicLesson subject={SUBJECT} />
}
