import { TopicLesson, type LessonSubject } from '@/components/dtm/TopicLesson'
import { NATIVE_TOPICS } from '@/data/dtm/nativeLessons'
import { useNativeLessons } from '@/store/mathLessons'

const SUBJECT: LessonSubject = { key: 'native', topics: NATIVE_TOPICS, store: useNativeLessons, lang: 'uz' }

export function DtmNativeLesson() {
  return <TopicLesson subject={SUBJECT} />
}
