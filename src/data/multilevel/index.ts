import type { Variant } from './types'
import type { Lang } from '@/i18n'
import type { PartId } from '@/lib/multilevel'

/** v1 — qismlab mashq qilish uchun, v2 — vaqtga to'liq sinov imtihoni uchun. */
export const PRACTICE = 'v1', MOCK = 'v2'
export const loadVariant = async (id: string): Promise<Variant | null> =>
  id === 'v1' ? (await import('./variant1')).VARIANT1 : id === 'v2' ? (await import('./variant2')).VARIANT2 : null

/** 2027-yil birinchi yarmi jadvali (BMBA e'loni, 2026-yil dekabr). Yangi jadval chiqsa, shu yerga qo'shing. */
export interface Session { id: string; register: [from: string, to: string]; exam: [from: string, to: string] }
export const SESSIONS: Session[] = [
  { id: '2027-01', register: ['2026-12-16', '2026-12-28'], exam: ['2027-01-09', '2027-01-22'] },
  { id: '2027-02', register: ['2026-12-22', '2027-01-09'], exam: ['2027-02-06', '2027-02-19'] },
  { id: '2027-04', register: ['2026-12-22', '2027-03-24'], exam: ['2027-04-10', '2027-04-30'] },
]
export const FEE = '594 000'

/** Har qism: nima so'raladi va ball qayerda yo'qoladi. */
export const GUIDE: Record<PartId, Record<Lang, [title: string, tip: string]>> = {
  l1: {
    uz: ['Gapga mos javob', "Bitta gap eshitasiz va unga mos javobni tanlaysiz. Audiodagi so'z variantda aynan takrorlansa, ko'pincha tuzoq. Avval gap savolmi, taklifmi yoki iltimosmi — shuni aniqlang."],
    ru: ['Подходящий ответ', 'Вы слышите одну фразу и выбираете ответ. Если слово из аудио повторяется в варианте, часто это ловушка. Сначала поймите, что это: вопрос, предложение или просьба.'],
    en: ['Choosing the reply', 'You hear one sentence and choose the reply. An option that repeats a word from the audio is often a trap. First decide what it is: a question, an offer or a request.'],
  },
  l2: {
    uz: ["Konspektni to'ldirish (monolog)", "Har bo'sh joyga bitta so'z yoki raqam. Audiodan oldin qaysi so'z turi kerakligini belgilang. Ma'lumot ko'pincha o'zgartiriladi: \"Monday… now Wednesday\". Oxirgi aytilganini yozing, imloni tekshiring."],
    ru: ['Заполнение заметок (монолог)', 'В каждый пропуск одно слово или число. До аудио решите, какая часть речи нужна. Данные часто меняют: «Monday… now Wednesday». Пишите последнее и проверяйте написание.'],
    en: ['Completing notes (monologue)', 'One word or number per gap. Before the audio, work out what kind of word is needed. Details often change: “Monday… now Wednesday”. Write the final one and check the spelling.'],
  },
  l3: {
    uz: ["So'zlovchi va fikrni moslash", "To'rt kishi, olti variant, ikkitasi ortiqcha. So'zlovchi noto'g'ri variantni ham tilga oladi, keyin rad etadi. \"But\", \"the truth is\" dan keyingisini kuting."],
    ru: ['Кто что сказал', 'Четыре человека, шесть вариантов, два лишних. Говорящий упоминает и неверный вариант, а потом отвергает его. Ждите то, что идёт после «but», «the truth is».'],
    en: ['Matching speakers', 'Four speakers, six options, two extra. Speakers also mention a wrong option and then reject it. Wait for what follows “but” or “the truth is”.'],
  },
  l4: {
    uz: ['Xarita', "Audio boshlanguncha kirish joyi va yo'llarni toping, barmog'ingizni o'sha yerga qo'ying. O'ng va chap — yurayotgan odamga nisbatan. \"Used to be\", \"has moved\" — eski joy, tuzoq."],
    ru: ['Карта', 'До начала аудио найдите вход и дороги, поставьте туда палец. Право и лево — относительно идущего. «Used to be», «has moved» — старое место, ловушка.'],
    en: ['Map', 'Before the audio starts, find the entrance and the roads and keep a finger there. Left and right are from the walker’s point of view. “Used to be” and “has moved” mark the old place.'],
  },
  l5: {
    uz: ['Dialoglar', "Uchta suhbat, har biriga ikki savol. Savolning asosiy so'zini belgilang: \"main problem\", \"finally decide\". Uchala variant ham suhbatda tilga olinadi, faqat bittasi savolga javob."],
    ru: ['Диалоги', 'Три разговора по два вопроса. Выделите ключевое слово вопроса: «main problem», «finally decide». Все три варианта прозвучат, но на вопрос отвечает один.'],
    en: ['Conversations', 'Three conversations, two questions each. Underline the key words: “main problem”, “finally decide”. All three options are mentioned, but only one answers the question.'],
  },
  l6: {
    uz: ["Ma'ruza bo'yicha konspekt", "Eng qiyin tinglash qismi. Konspekt ma'ruza tartibida boradi, lekin boshqa so'zlar bilan: \"lack of space\" → \"not enough ___\". Bitta javobni o'tkazib yuborsangiz, keyingisiga o'ting."],
    ru: ['Заметки по лекции', 'Самая трудная часть аудирования. Заметки идут по порядку лекции, но другими словами: «lack of space» → «not enough ___». Пропустили ответ — переходите к следующему.'],
    en: ['Notes from a lecture', 'The hardest listening part. The notes follow the lecture but in other words: “lack of space” → “not enough ___”. If you miss one answer, move on to the next.'],
  },
  r1: {
    uz: ["Matnni to'ldirish", "Har bo'sh joyga bitta so'z, u matnning o'zida bor. Oldingi va keyingi gapni o'qing, kerakli so'z o'sha yerda. Birlik va ko'plikka qarang."],
    ru: ['Пропуски в тексте', 'В каждый пропуск одно слово, и оно уже есть в тексте. Прочитайте соседние предложения: нужное слово там. Следите за числом.'],
    en: ['Gaps in a text', 'One word per gap, and the word is already in the text. Read the sentences around it: the word is there. Watch singular and plural.'],
  },
  r2: {
    uz: ["E'lonlar", "Sakkizta e'lon, o'nta jumla. Avval jumlalarni o'qing, keyin e'londan shu ma'noni boshqa so'z bilan qidiring: \"Paid daily\" = \"money at the end of each working day\"."],
    ru: ['Объявления', 'Восемь объявлений, десять утверждений. Сначала прочитайте утверждения, потом ищите тот же смысл другими словами: «Paid daily» = «money at the end of each working day».'],
    en: ['Short notices', 'Eight notices, ten statements. Read the statements first, then look for the same meaning in other words: “Paid daily” = “money at the end of each working day”.'],
  },
  r3: {
    uz: ['Sarlavha tanlash', "Sarlavha butun xatboshini qamrashi kerak, bitta misolni emas. Birinchi va oxirgi gapni o'qib, o'zingiz sarlavha o'ylang, keyin ro'yxatdan qidiring."],
    ru: ['Заголовки', 'Заголовок должен охватывать весь абзац, а не один пример. Прочитайте первое и последнее предложение, придумайте свой заголовок и найдите похожий.'],
    en: ['Matching headings', 'A heading must cover the whole paragraph, not one example. Read the first and last sentence, think of your own heading, then find the closest one.'],
  },
  r4: {
    uz: ['Maqola: test va True / False / Not Given', "False — matn teskarisini aytadi. Not Given — matn bu haqda jim. O'zingiz bilgan narsaga emas, faqat matnga suyaning. Savollar matn tartibida keladi."],
    ru: ['Статья: тест и True / False / Not Given', 'False — текст говорит обратное. Not Given — текст об этом молчит. Опирайтесь только на текст. Вопросы идут по порядку текста.'],
    en: ['Article: multiple choice and True / False / Not Given', 'False means the text says the opposite. Not Given means the text is silent. Rely on the text only. Questions follow the order of the text.'],
  },
  r5: {
    uz: ['Ilmiy-ommabop matn', "Avval xulosani o'qing va bo'sh joyga qanday so'z kerakligini belgilang, keyin matndan qidiring. So'zni matndagi shaklida yozing. Oxirgi ikki savol muallif maqsadi haqida."],
    ru: ['Научно-популярный текст', 'Сначала прочитайте резюме и решите, какое слово нужно, потом ищите в тексте. Пишите слово в той же форме. Последние два вопроса — о цели автора.'],
    en: ['Popular science text', 'Read the summary first and decide what kind of word fits, then search the text. Copy the word in the same form. The last two questions ask about the writer’s purpose.'],
  },
  w1: {
    uz: ["Do'stga xat, 50 so'z", "Erkin uslub: Hi, I'm, can't, savol bilan tugating. Ikki narsa shart: hissingiz va rejangiz. 70 so'zdan oshirmang, vaqt keyingi xatga kerak."],
    ru: ['Письмо другу, 50 слов', 'Свободный стиль: Hi, I’m, can’t, закончите вопросом. Обязательны две вещи: чувства и план. Не больше 70 слов: время нужно на второе письмо.'],
    en: ['Email to a friend, 50 words', 'Relaxed style: Hi, I’m, can’t, and end with a question. Two things are required: how you feel and what you will do. Keep it under 70 words.'],
  },
  w2: {
    uz: ["Rahbarga xat, 120–150 so'z", "Rasmiy uslub: qisqartma yo'q (I am, cannot). Xatdagi uch so'rovning har biriga alohida xatboshi. Bittasi tushib qolsa, 4 ball olib bo'lmaydi. Oxirida Yours sincerely."],
    ru: ['Письмо руководителю, 120–150 слов', 'Официальный стиль: без сокращений (I am, cannot). На каждый из трёх запросов отдельный абзац. Без одного из них 4 балла не получить. В конце Yours sincerely.'],
    en: ['Email to a manager, 120–150 words', 'Formal style: no contractions (I am, cannot). Give each of the three requests its own paragraph. Miss one and you can’t get 4. End with Yours sincerely.'],
  },
  w3: {
    uz: ["Blog yoki maqola, 180–200 so'z", "Eng ko'p ball shu yerda (6). Sarlavha, savol bilan kirish, bir foyda va bir zarar misol bilan, o'z fikringiz. Umumiy gapdan ko'ra bitta aniq misol qimmatroq."],
    ru: ['Блог или статья, 180–200 слов', 'Здесь больше всего баллов (6). Заголовок, вступление с вопросом, плюс и минус с примером, своё мнение. Один конкретный пример ценнее общих слов.'],
    en: ['Blog post or article, 180–200 words', 'The most marks are here (6). A title, an opening question, one benefit and one drawback with examples, then your opinion. One concrete example beats general statements.'],
  },
  s1: {
    uz: ["O'zingiz haqingizda, 3 savol", "Har savolga 30 soniya. Bitta gap yetmaydi: javob + sabab + misol. Jim qolmang, 25 soniya gapirishni maqsad qiling."],
    ru: ['О себе, 3 вопроса', 'На каждый вопрос 30 секунд. Одного предложения мало: ответ + причина + пример. Не молчите, старайтесь говорить 25 секунд.'],
    en: ['About you, 3 questions', '30 seconds each. One sentence is not enough: answer + reason + example. Don’t stop early; aim for 25 seconds.'],
  },
  s2: {
    uz: ['Ikki rasmni solishtirish', "Birinchi savolga 45 soniya: sanab chiqmang, solishtiring: \"Both pictures show…, but in the first one…\". Keyingi ikkitasiga 30 soniyadan: fikr + sabab."],
    ru: ['Сравнение двух картинок', 'На первый вопрос 45 секунд: не перечисляйте, а сравнивайте: «Both pictures show…, but in the first one…». На следующие два по 30 секунд: мнение + причина.'],
    en: ['Comparing two pictures', '45 seconds for the first question: compare, don’t list: “Both pictures show…, but in the first one…”. 30 seconds for each of the next two: opinion + reason.'],
  },
  s3: {
    uz: ['Uch bosqichli javob', "1 daqiqa tayyorlanish, 2 daqiqa gapirish. Uchala savolga ham javob bering, har biriga 35–40 soniya. Tayyorlanishda gap emas, har savolga uchta kalit so'z yozing."],
    ru: ['Ответ на три вопроса', '1 минута на подготовку, 2 минуты на речь. Ответьте на все три вопроса, по 35–40 секунд. При подготовке пишите не фразы, а по три ключевых слова.'],
    en: ['A three-part answer', '1 minute to prepare, 2 minutes to speak. Answer all three questions, 35–40 seconds each. In the preparation time write three key words per question, not sentences.'],
  },
  s4: {
    uz: ['Ikki tomonlama fikr', "\"For\" va \"against\" dan ikkitadan band tanlang. Bandni o'qib bermang, har birini sabab yoki misol bilan kengaytiring. Oxirida o'z xulosangizni ayting."],
    ru: ['Аргументы за и против', 'Выберите по два пункта «за» и «против». Не зачитывайте их, а раскройте причиной или примером. В конце сделайте вывод.'],
    en: ['Both sides of an argument', 'Choose two points for and two against. Don’t read them out; develop each with a reason or example. Finish with your own conclusion.'],
  },
}
