// =============================================================================
// LingRow Daily Read — second batch (2026-12): 2 × A1, 3 × B1–B2, 5 × C1–C2.
// Original texts written for LingRow.
// =============================================================================

import type { Article } from './daily-articles';

export const MORE_ARTICLES: Article[] = [
  // ---------------------------------------------------------------- A1 -------
  {
    id: 'b1-my-day',
    title: 'My Day',
    subtitle: 'Aziz is a student. This is his normal day.',
    cefr: 'A1',
    readingMin: 2,
    topics: ['culture', 'education'],
    publishedAt: '2026-12-03',
    body:
`My name is Aziz. I am sixteen years old. I live in Tashkent with my mother, my father and my little sister. Her name is Malika. She is ten.

I get up at seven o'clock every day. I wash my face and I eat breakfast with my family. We eat bread, eggs and cheese, and we drink green tea.

I go to school by bus. My school is big and my teachers are friendly. My favourite subject is English. I also like maths, but it is difficult.

After school, I play football with my friends in the park. Then I go home and do my homework. In the evening, we have dinner together. My mother cooks plov on Fridays. It is my favourite food.

I go to bed at ten o'clock. Before bed, I read a short story in English. It is a good day.`,
    glossary: [
      { word: 'get up',      defEn: 'to leave your bed in the morning',     defUz: "o'rindan turmoq" },
      { word: 'breakfast',   defEn: 'the first meal of the day',            defUz: 'nonushta' },
      { word: 'friendly',    defEn: 'kind and nice to other people',        defUz: "do'stona, mehribon" },
      { word: 'favourite',   defEn: 'the one you like the most',            defUz: "eng yoqtirgan, sevimli" },
      { word: 'difficult',   defEn: 'not easy',                             defUz: 'qiyin' },
      { word: 'homework',    defEn: 'school work you do at home',           defUz: 'uy vazifasi' },
    ],
    questions: [
      { prompt: 'How does Aziz go to school?',
        options: ['On foot', 'By bus', 'By car', 'By bike'],
        correct: 1 },
      { prompt: 'What is his favourite subject?',
        options: ['Maths', 'History', 'English', 'Sport'],
        correct: 2 },
      { prompt: 'When does his mother cook plov?',
        options: ['On Mondays', 'Every day', 'On Fridays', 'On Sundays'],
        correct: 2 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b2-at-the-bazaar',
    title: 'At the Bazaar',
    subtitle: 'Fruit, bread and a lot of friendly people.',
    cefr: 'A1',
    readingMin: 2,
    topics: ['food', 'culture'],
    publishedAt: '2026-12-02',
    body:
`On Saturday morning, Dilnoza goes to the bazaar with her grandmother. The bazaar is very big and very busy. There are a lot of people there.

First, they buy bread. The bread is round and hot. It smells very good. Then they go to the fruit section. There are apples, grapes, pomegranates and melons. Dilnoza loves melons. They are sweet and yellow.

"How much is this melon?" asks her grandmother. "Twenty thousand sum," says the man. "That is expensive!" she says. They talk and smile. In the end, the price is fifteen thousand. Her grandmother is happy.

Next, they buy tomatoes, cucumbers, onions and carrots for dinner. Dilnoza carries the small bag and her grandmother carries the big bag.

At home, they drink tea and eat the fresh bread. "I like Saturdays," says Dilnoza.`,
    glossary: [
      { word: 'bazaar',       defEn: 'a market with many small shops',       defUz: 'bozor' },
      { word: 'busy',         defEn: 'full of people and activity',          defUz: 'gavjum, odam ko\'p' },
      { word: 'smells',       defEn: 'has a smell you notice',                defUz: 'hidi keladi' },
      { word: 'sweet',        defEn: 'tasting like sugar',                    defUz: 'shirin' },
      { word: 'expensive',    defEn: 'costing a lot of money',                defUz: 'qimmat' },
      { word: 'carries',      defEn: 'holds something and takes it with you', defUz: "ko'tarib boradi" },
    ],
    questions: [
      { prompt: 'Who goes to the bazaar with Dilnoza?',
        options: ['Her mother', 'Her friend', 'Her grandmother', 'Her brother'],
        correct: 2 },
      { prompt: 'What is the final price of the melon?',
        options: ['Ten thousand sum', 'Fifteen thousand sum', 'Twenty thousand sum', 'Twenty-five thousand sum'],
        correct: 1 },
      { prompt: 'What do they do at home?',
        options: ['Watch TV', 'Drink tea and eat bread', 'Cook plov', 'Go to sleep'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  // ------------------------------------------------------------- B1–B2 -------
  {
    id: 'b3-phone-language',
    title: 'Can Your Phone Teach You a Language?',
    subtitle: 'Apps make practice easy. Speaking is still the hard part.',
    cefr: 'B1',
    readingMin: 3,
    topics: ['education', 'technology'],
    publishedAt: '2026-12-01',
    body:
`Millions of people now study a foreign language on their phones. They learn new words on the bus, repeat sentences while cooking and keep a "streak" of practice for months. But can a phone really make you fluent?

The good news is that short, regular practice works. Our memory keeps information better when we see it many times over several days, rather than all at once. Apps are very good at this: they remind you, repeat difficult words and show your progress, which keeps you motivated.

The bad news is that most apps focus on reading and choosing the right answer. Real conversation is different. You have to understand people who speak fast, think of words quickly and deal with mistakes without stopping. These skills come mainly from speaking with other people.

Teachers suggest a simple plan. Use an app every day for vocabulary and grammar, but also find one or two chances a week to speak — with a tutor, a friend or a language partner online. Listen to podcasts and watch videos with subtitles in English, not in your own language.

In short, a phone is an excellent assistant, but a poor replacement for real communication. Use it to prepare for conversations, not to avoid them.`,
    glossary: [
      { word: 'fluent',      defEn: 'able to speak a language easily and well',  defUz: 'ravon (gapiradigan)' },
      { word: 'regular',     defEn: 'happening often, at the same times',        defUz: 'muntazam' },
      { word: 'motivated',   defEn: 'wanting to do something',                    defUz: 'ishtiyoqli, rag\'batlangan' },
      { word: 'deal with',   defEn: 'to handle a problem or situation',           defUz: 'uddalamoq, hal qilmoq' },
      { word: 'replacement', defEn: 'something that takes the place of another',  defUz: "o'rnini bosuvchi narsa" },
      { word: 'avoid',       defEn: 'to stay away from something',                defUz: 'qochmoq, chetlab o\'tmoq' },
    ],
    questions: [
      { prompt: 'Why are apps good for learning vocabulary?',
        options: ['They are free', 'They repeat words over several days', 'They teach grammar rules only', 'They replace teachers'],
        correct: 1 },
      { prompt: 'What skill do apps usually NOT train well?',
        options: ['Reading', 'Choosing answers', 'Real conversation', 'Spelling'],
        correct: 2 },
      { prompt: 'What does the writer recommend?',
        options: ['Stop using apps', 'Use apps and also speak with people', 'Only watch videos', 'Study once a month'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b4-aral-sea',
    title: 'The Aral Sea: A Lesson Written in Sand',
    subtitle: 'How one of the world’s largest lakes almost disappeared — and what is being done now.',
    cefr: 'B2',
    readingMin: 4,
    topics: ['environment', 'history'],
    publishedAt: '2026-11-30',
    body:
`Sixty years ago, the Aral Sea was one of the four largest lakes on Earth. Fishing towns stood on its shores, and boats carried thousands of tonnes of fish every year. Today, in the town of Moynaq in Karakalpakstan, rusting ships sit in the sand, many kilometres from the nearest water.

The cause was not a natural disaster but a human decision. From the 1960s, the two great rivers that fed the sea, the Amu Darya and the Syr Darya, were diverted to irrigate huge cotton fields. Less and less water reached the sea, and it began to shrink. As the water level fell, the remaining water became saltier, and most of the fish died.

The consequences went far beyond fishing. The dry seabed, covered in salt and chemicals from farming, became a new desert. Strong winds now carry this dust across the region, and doctors have linked it to breathing problems and other illnesses. The local climate has also changed, with hotter summers and colder winters.

There is some good news. In the north, a dam built in Kazakhstan in 2005 has allowed part of the sea to recover, and fish have returned. In the south, Uzbekistan has planted large areas of drought-resistant plants on the old seabed to hold the sand in place.

The Aral Sea will probably never return to its former size. But its story is now taught around the world as a warning: water is not unlimited, and decisions about it affect generations.`,
    glossary: [
      { word: 'shore',          defEn: 'the land along the edge of a sea or lake',     defUz: 'qirg\'oq' },
      { word: 'diverted',       defEn: 'sent in a different direction',                defUz: 'boshqa tomonga burilgan' },
      { word: 'irrigate',       defEn: 'to supply land with water for crops',          defUz: "sug'ormoq" },
      { word: 'shrink',         defEn: 'to become smaller',                            defUz: 'kichraymoq, qisqarmoq' },
      { word: 'consequences',   defEn: 'results of an action, often bad ones',         defUz: 'oqibatlar' },
      { word: 'drought-resistant', defEn: 'able to survive with very little water',    defUz: "qurg'oqchilikka chidamli" },
      { word: 'generations',    defEn: 'all the people born around the same time',    defUz: 'avlodlar' },
    ],
    questions: [
      { prompt: 'What was the main cause of the Aral Sea shrinking?',
        options: ['An earthquake', 'River water used for cotton fields', 'Very hot summers', 'Too much fishing'],
        correct: 1 },
      { prompt: 'Which problem is linked to dust from the dry seabed?',
        options: ['Floods', 'Breathing problems', 'Earthquakes', 'Cheaper cotton'],
        correct: 1 },
      { prompt: 'What has helped the northern part of the sea recover?',
        options: ['A dam', 'New fishing boats', 'Rain', 'Moving towns'],
        correct: 0 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b5-walking',
    title: 'The Most Underrated Exercise',
    subtitle: 'No gym, no equipment, no fee — and the benefits are bigger than most people think.',
    cefr: 'B2',
    readingMin: 3,
    topics: ['health'],
    publishedAt: '2026-11-29',
    body:
`When people decide to get fit, they usually think of running, gyms or expensive classes. Walking rarely makes the list. It seems too easy to count as real exercise. Yet a growing body of research suggests that a daily walk may be one of the most effective habits a person can adopt.

Regular brisk walking strengthens the heart, helps control blood pressure and lowers the risk of type 2 diabetes. Because it puts little stress on the joints, it suits almost every age and fitness level, and people are far more likely to stick with it than with intense training they dislike.

The benefits are not only physical. Walking, especially outdoors, is consistently associated with lower stress and better mood. Many writers and scientists have described their best ideas arriving during a walk, and some studies have found that people produce more creative answers while walking than while sitting.

There is no magic number of steps. The popular target of 10,000 a day began partly as a marketing slogan, and research shows that health benefits start well below it and keep growing as activity increases. What matters most is consistency.

The practical advice is simple: walk instead of taking short taxi rides, use the stairs, take a call on foot, or walk after dinner with your family. Exercise does not have to be dramatic to be powerful.`,
    glossary: [
      { word: 'underrated',     defEn: 'not valued as highly as it should be',        defUz: 'yetarlicha baholanmagan' },
      { word: 'adopt',          defEn: 'to start using a habit or method',            defUz: 'odat qilib olmoq, qabul qilmoq' },
      { word: 'brisk',          defEn: 'quick and energetic',                         defUz: 'tez, shiddatli (yurish)' },
      { word: 'stick with',     defEn: 'to continue doing something',                 defUz: 'davom ettirmoq, tashlab qo\'ymaslik' },
      { word: 'consistently',   defEn: 'in the same way every time',                  defUz: 'doimiy ravishda' },
      { word: 'consistency',    defEn: 'doing something regularly over time',         defUz: 'izchillik, muntazamlik' },
    ],
    questions: [
      { prompt: 'Why is walking suitable for most people?',
        options: ['It is very intense', 'It puts little stress on the joints', 'It needs special shoes', 'It is only for older people'],
        correct: 1 },
      { prompt: 'What does the article say about 10,000 steps?',
        options: ['It is the minimum for any benefit', 'It started partly as a marketing slogan', 'It is dangerous', 'It is a medical law'],
        correct: 1 },
      { prompt: 'According to the writer, what matters most?',
        options: ['Speed', 'Expensive shoes', 'Consistency', 'Walking alone'],
        correct: 2 },
    ],
    source: 'LingRow Daily',
  },

  // ------------------------------------------------------------- C1–C2 -------
  {
    id: 'b6-silk-road',
    title: 'The Silk Road Was Never a Road',
    subtitle: 'A nineteenth-century label hides a far richer story of exchange — one in which Samarkand and Bukhara were central, not peripheral.',
    cefr: 'C1',
    readingMin: 5,
    topics: ['history', 'culture'],
    publishedAt: '2026-11-28',
    body:
`The phrase "Silk Road" conjures a single caravan route stretching from China to the Mediterranean, along which camels plodded laden with bales of silk. The image is evocative, but it is largely a modern invention. The term was popularised in 1877 by the German geographer Ferdinand von Richthofen, centuries after the trade it describes had reached its peak.

In reality, there was no single road. There was a shifting web of routes, branching across deserts and mountain passes, and very few merchants ever travelled its entire length. Goods moved in relays, changing hands many times in oasis cities where traders from different regions met, bargained and moved on. Silk was only one commodity among many: horses, paper, spices, glass, precious metals and ceramics all circulated through the network.

It was in these hubs that the network's real significance lay. Cities such as Samarkand and Bukhara were not mere stopping points but engines of exchange in their own right, where languages, religions, technologies and scientific ideas met and mixed. Papermaking, for example, spread westward from China through Central Asia, with Samarkand becoming renowned for its paper production long before the technique reached Europe.

Recognising this changes the shape of the story. Rather than a corridor connecting two "important" ends — China and Europe — the Silk Road appears as a living system in which the middle was often the most dynamic part. The scholars of Central Asia, including figures such as al-Khwarizmi and Ibn Sina, were products of precisely this environment of contact and translation.

The lesson is not merely historical. Labels shape how we see the past, and a convenient phrase can quietly relocate the centre of a story. To understand the Silk Road properly is to accept that the places once described as being "on the way" were, for many centuries, where the world actually met.`,
    glossary: [
      { word: 'conjure',       defEn: 'to make an image appear in the mind',                  defUz: "ko'z oldiga keltirmoq" },
      { word: 'laden',         defEn: 'heavily loaded with something',                         defUz: 'yuklangan, ortilgan' },
      { word: 'evocative',     defEn: 'bringing strong images or feelings to mind',           defUz: "ta'sirli, xayolni uyg'otuvchi" },
      { word: 'relays',        defEn: 'stages in which something is passed from one to another', defUz: "navbatma-navbat uzatish" },
      { word: 'commodity',     defEn: 'a product that is bought and sold',                     defUz: 'tovar, mahsulot' },
      { word: 'hub',           defEn: 'a central place of activity',                           defUz: 'markaz, tugun' },
      { word: 'renowned',      defEn: 'famous and respected',                                  defUz: 'mashhur, taniqli' },
      { word: 'peripheral',    defEn: 'at the edge; not central',                              defUz: 'chetdagi, ikkinchi darajali' },
    ],
    questions: [
      { prompt: 'What does the writer say about the term "Silk Road"?',
        options: ['It was used by ancient merchants', 'It was popularised in the 19th century', 'It was invented in Samarkand', 'It refers to one road'],
        correct: 1 },
      { prompt: 'How did most goods travel along the network?',
        options: ['One merchant carried them all the way', 'In relays, changing hands many times', 'Only by sea', 'Only in winter'],
        correct: 1 },
      { prompt: 'What is the main argument of the article?',
        options: ['Silk was the only important product', 'Central Asian cities were central to the exchange', 'Trade began in Europe', 'The routes were unimportant'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b7-attention-economy',
    title: 'Who Owns Your Attention?',
    subtitle: 'When a product is free, the thing being sold is often the user’s time.',
    cefr: 'C1',
    readingMin: 5,
    topics: ['technology', 'psychology'],
    publishedAt: '2026-11-27',
    body:
`Most of the apps on a typical phone cost nothing to download. This is not generosity. Many digital services earn their revenue from advertising, and advertisers pay for one thing above all: attention. The longer a user stays, the more adverts can be shown, and the more detailed the data that can be gathered. Economists call this the "attention economy".

The design consequences are subtle but pervasive. Infinite scrolling removes the natural stopping points that a page or a chapter once provided. Notifications arrive at unpredictable intervals, a pattern psychologists associate with especially persistent habits. Recommendation algorithms learn, with remarkable precision, which content keeps a particular person watching — and serve more of it.

None of this requires malicious intent. Engineers are typically optimising for measurable targets such as "time spent" or "daily active users". The difficulty is that these metrics do not distinguish between time that a user values and time that they later regret. A system can become extraordinarily effective at capturing attention while being indifferent to whether that attention was well spent.

Critics argue that the costs are borne by individuals and by society: fragmented concentration, disrupted sleep, and public debate that rewards outrage because outrage holds attention. Defenders reply that users choose these services freely and that the same tools connect families, spread knowledge and support small businesses.

Both positions contain truth, which is precisely why the question matters. Practical defences exist — turning off non-essential notifications, setting app limits, keeping the phone out of the bedroom — but they place the burden on the user. A more ambitious response would be to change what platforms are rewarded for, so that "engagement" is measured not by how long we stay, but by whether we leave better off.`,
    glossary: [
      { word: 'revenue',       defEn: 'income received by a business',                         defUz: 'daromad, tushum' },
      { word: 'pervasive',     defEn: 'spreading widely through everything',                   defUz: 'hamma joyga singib ketgan' },
      { word: 'persistent',    defEn: 'continuing for a long time; hard to stop',              defUz: 'qat\'iy, sobit; tark etilishi qiyin' },
      { word: 'malicious',     defEn: 'intending to cause harm',                               defUz: 'yovuz niyatli, zararli' },
      { word: 'indifferent',   defEn: 'not caring about something',                            defUz: 'befarq' },
      { word: 'fragmented',    defEn: 'broken into small separate parts',                      defUz: "parchalangan, bo'lingan" },
      { word: 'outrage',       defEn: 'a strong feeling of anger and shock',                   defUz: "g'azab, nafrat" },
      { word: 'burden',        defEn: 'a heavy responsibility',                                defUz: 'yuk, mas\'uliyat' },
    ],
    questions: [
      { prompt: 'According to the article, what do advertisers mainly pay for?',
        options: ['Downloads', 'Attention', 'Phone hardware', 'Reviews'],
        correct: 1 },
      { prompt: 'What is the problem with metrics like "time spent"?',
        options: ['They are illegal', 'They cannot tell valued time from regretted time', 'They are too expensive', 'They only work on computers'],
        correct: 1 },
      { prompt: 'What "more ambitious response" does the writer propose?',
        options: ['Banning phones', 'Changing what platforms are rewarded for', 'Paying users to scroll', 'Removing all adverts'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b8-cooling-cities',
    title: 'Can Trees Cool a Burning City?',
    subtitle: 'As summers grow hotter, urban planners are rediscovering an ancient technology: shade.',
    cefr: 'C1',
    readingMin: 5,
    topics: ['environment', 'science'],
    publishedAt: '2026-11-26',
    body:
`On a summer afternoon, the centre of a large city can be several degrees hotter than the countryside around it. This phenomenon, known as the urban heat island effect, arises because asphalt, concrete and dark roofs absorb sunlight during the day and release it slowly at night, while engines and air conditioners add waste heat of their own. As heatwaves become more frequent, the effect is no longer merely uncomfortable; it is a public-health concern, particularly for elderly people and outdoor workers.

Among the many proposed remedies, one of the oldest is proving among the most effective: trees. A mature tree cools its surroundings in two ways. Its canopy blocks direct sunlight from reaching pavements and walls, and its leaves release water vapour, a process that draws heat from the air. Measurements consistently show that shaded surfaces can be far cooler than exposed ones on the same street.

Traditional Central Asian cities understood this intuitively. Narrow streets, courtyards, flowing irrigation channels and rows of plane trees created microclimates that made scorching summers tolerable long before electricity existed. Modern planners increasingly study such designs rather than dismiss them as old-fashioned.

Trees are not a complete solution. They take years to mature, need water — a scarce resource in arid regions — and must be chosen carefully so that they suit the local climate. Poorly planned planting can simply fail. Cities therefore combine greenery with other measures: reflective roofing, lighter-coloured paving and building layouts that encourage airflow.

What makes trees compelling is that their benefits are cumulative. Beyond cooling, they absorb rainwater, improve air quality and make streets more pleasant to walk along. In an era of expensive technological fixes, the most persuasive argument for urban forests may be that they do several jobs at once, and improve with age.`,
    glossary: [
      { word: 'phenomenon',    defEn: 'something that happens and can be observed',            defUz: 'hodisa' },
      { word: 'remedy',        defEn: 'a way of solving a problem',                            defUz: 'chora, davo' },
      { word: 'canopy',        defEn: 'the top layer of branches and leaves',                   defUz: "daraxt soyabon qismi (shox-barglar)" },
      { word: 'intuitively',   defEn: 'without needing conscious reasoning',                    defUz: 'ichki sezgi bilan' },
      { word: 'scorching',     defEn: 'extremely hot',                                          defUz: 'jazirama, kuydiruvchi' },
      { word: 'arid',          defEn: 'very dry, with little rain',                             defUz: 'qurg\'oqchil' },
      { word: 'compelling',    defEn: 'very convincing',                                        defUz: 'ishonarli, kuchli' },
      { word: 'cumulative',    defEn: 'increasing by successive additions',                    defUz: "jamlanib boruvchi" },
    ],
    questions: [
      { prompt: 'Why are city centres often hotter than the countryside?',
        options: ['They are closer to the sun', 'Hard surfaces store heat and machines add waste heat', 'There is more rain', 'Trees produce heat'],
        correct: 1 },
      { prompt: 'In which two ways do trees cool their surroundings?',
        options: ['Wind and rain', 'Shade and releasing water vapour', 'Reflecting light and producing oxygen', 'Absorbing noise and dust'],
        correct: 1 },
      { prompt: 'Which limitation of trees is mentioned?',
        options: ['They make streets darker at night', 'They need water and time to mature', 'They increase traffic', 'They are illegal in cities'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b9-paradox-choice',
    title: 'Too Many Choices — or Too Simple a Story?',
    subtitle: 'A famous experiment about jam became a law of modern life. The evidence is more complicated.',
    cefr: 'C2',
    readingMin: 6,
    topics: ['psychology', 'business'],
    publishedAt: '2026-11-25',
    body:
`In 2000, the psychologists Sheena Iyengar and Mark Lepper published a study that would become one of the most frequently cited findings in behavioural science. In a supermarket, shoppers who encountered a tasting table offering twenty-four varieties of jam were more likely to stop and look, but considerably less likely to buy, than those who were offered a choice of only six. The conclusion seemed irresistible: beyond a certain point, choice is not liberating but paralysing.

The idea was popularised by Barry Schwartz's 2004 book The Paradox of Choice, and it struck a chord with readers overwhelmed by endless options in shops, careers and relationships. Consultants advised companies to prune their product ranges; designers simplified menus; the "jam study" became shorthand for a supposedly universal truth.

Yet the subsequent research has proved stubbornly inconclusive. When later investigators pooled the results of dozens of experiments on so-called choice overload, they found that the average effect was close to zero. In some studies, more options did reduce satisfaction or purchases; in others, they had no effect or even the opposite one. The phenomenon, it appears, is real but conditional rather than general.

What determines whether choice helps or hinders? The evidence points to circumstances: whether people already know what they want, whether options are easy to compare, how much time they have, and whether the decision feels consequential. An expert choosing a camera may welcome a wide range; a tired shopper facing indistinguishable products may simply walk away.

The episode offers a broader caution about how scientific findings travel. A vivid, counterintuitive result is easily transformed into a slogan, and slogans are rarely revised when the evidence becomes more nuanced. The more defensible conclusion is less quotable but more useful: choice is neither inherently burdensome nor inherently empowering. Its effect depends on how it is structured — which is, after all, a design question rather than a law of nature.`,
    glossary: [
      { word: 'irresistible',    defEn: 'too strong or attractive to refuse',                 defUz: "qarshilik qilib bo'lmaydigan" },
      { word: 'paralysing',      defEn: 'making someone unable to act',                        defUz: 'falaj qiluvchi, harakatsiz qoldiruvchi' },
      { word: 'strike a chord',  defEn: 'to cause a feeling of agreement or sympathy',         defUz: "ko'pchilikka yoqmoq, hamohang bo'lmoq" },
      { word: 'inconclusive',    defEn: 'not leading to a firm result',                        defUz: 'aniq xulosaga olib kelmaydigan' },
      { word: 'conditional',     defEn: 'depending on certain circumstances',                  defUz: "shartli, sharoitga bog'liq" },
      { word: 'consequential',   defEn: 'having important results',                            defUz: 'muhim oqibatli' },
      { word: 'counterintuitive',defEn: 'opposite to what one would expect',                   defUz: 'kutilganiga zid' },
      { word: 'nuanced',         defEn: 'showing subtle differences',                          defUz: 'nozik farqlarni hisobga olgan' },
    ],
    questions: [
      { prompt: 'What did the original jam study find?',
        options: ['More choice led to more purchases', 'More choice attracted attention but reduced buying', 'Choice had no effect', 'Shoppers preferred no choice at all'],
        correct: 1 },
      { prompt: 'What did later combined research show about choice overload?',
        options: ['It is a universal law', 'The average effect was close to zero', 'It only affects experts', 'It was a fraud'],
        correct: 1 },
      { prompt: 'What broader point does the writer make?',
        options: ['Science is useless', 'Vivid findings become slogans that are rarely revised', 'Companies should offer more jam', 'Experts should avoid choosing'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },

  {
    id: 'b10-translation',
    title: 'What Translation Loses — and What It Finds',
    subtitle: 'Every translator must betray something. The best ones choose carefully what.',
    cefr: 'C2',
    readingMin: 6,
    topics: ['literature', 'culture'],
    publishedAt: '2026-11-24',
    body:
`There is an old Italian pun, "traduttore, traditore" — translator, traitor. Its neatness is itself a demonstration of the problem it describes: rendered into English, the rhyme evaporates and the joke becomes an explanation. Translation, on this view, is an exercise in managed loss, in which something of the original is inevitably sacrificed.

The losses are real and frequently subtle. Languages carve up experience differently. Uzbek distinguishes between a formal "siz" and an intimate "sen", a distinction modern English has largely abandoned; a translator rendering a tense conversation must decide whether to signal the shift in register through word choice, punctuation or nothing at all. Poetry compounds the difficulty, since sound, rhythm and meaning are fused in ways that no second language can reproduce simultaneously.

Yet to describe translation solely as loss is to overlook what it creates. A good translation is not a degraded copy but a new piece of writing that must succeed on its own terms. The translator is compelled to read with exceptional attentiveness, interrogating every word for ambiguities that a native reader might pass over without noticing. In this sense, translators are often the most rigorous readers a text will ever have.

Translation has also been a powerful engine of cultural change. Much of the scientific and philosophical heritage of antiquity survived because scholars in Baghdad and elsewhere translated it into Arabic, and those translations were later rendered into Latin. Ideas did not merely pass through this chain unchanged; they were commented upon, corrected and extended at each stage.

Machine translation now handles routine texts with remarkable fluency, and for many practical purposes it is entirely adequate. But the decisions that matter most in literary translation — what to preserve, what to sacrifice, and how to compensate — are judgements about meaning and effect rather than equivalence. The translator may indeed be a traitor; the art lies in betraying the letter of a text in order to remain faithful to its spirit.`,
    glossary: [
      { word: 'pun',             defEn: 'a joke using a word with two meanings or similar sounds', defUz: "so'z o'yini" },
      { word: 'evaporates',      defEn: 'disappears completely',                               defUz: "yo'qolib ketadi, bug'lanadi" },
      { word: 'inevitably',      defEn: 'in a way that cannot be avoided',                     defUz: 'muqarrar ravishda' },
      { word: 'register',        defEn: 'the level of formality in language',                  defUz: 'nutq uslubi (rasmiy/norasmiy)' },
      { word: 'compounds',       defEn: 'makes a problem worse',                                defUz: "og'irlashtiradi, kuchaytiradi" },
      { word: 'interrogating',   defEn: 'examining closely by asking questions',                defUz: "sinchiklab tekshirish" },
      { word: 'rigorous',        defEn: 'extremely thorough and careful',                       defUz: "qat'iy, sinchkov" },
      { word: 'compensate',      defEn: 'to make up for something lost',                       defUz: "o'rnini to'ldirmoq" },
    ],
    questions: [
      { prompt: 'Why does the writer mention the Italian pun?',
        options: ['To show translation is easy', 'Because it loses its effect when translated', 'Because it is about Uzbek', 'To criticise Italian'],
        correct: 1 },
      { prompt: 'What example of a difference between languages is given?',
        options: ['Uzbek "siz" and "sen"', 'English spelling', 'Arabic script', 'Latin grammar'],
        correct: 0 },
      { prompt: 'What does the writer believe about literary translation?',
        options: ['Machines already do it perfectly', 'It requires judgements about meaning and effect', 'It should translate word for word', 'It is no longer needed'],
        correct: 1 },
    ],
    source: 'LingRow Daily',
  },
];
