# Elementary (A2) bloklari: Reading va Listening. make_block_practice.py shu fayldan o'qiydi.
# Har savolda to'g'ri javob birinchi. T — to'g'ri gap, F — noto'g'ri gap (variantlar True/False).
# Izohdagi qo'shtirnoq ichidagi inglizcha parcha matnda aynan bo'lishi shart (generator tekshiradi).
T = ["True", "False"]
F = ["False", "True"]

BLOCKS = {
 "ele-01": {
  "reading": {
   "title": "My two best friends",
   "text": (
    "I have two best friends, Kamila and Jamshid. They are very different. Kamila is tall and slim, and she has long, curly hair. "
    "She is friendly and funny, and she talks to everybody. She usually wears jeans, but today she is wearing a beautiful blue dress "
    "because it is her sister's wedding.\n\n"
    "Jamshid is short and has straight black hair. He is quite shy, so he doesn't talk much, but he is very clever. "
    "He always helps me with my maths homework. He lives in Bukhara, but this month he is staying with his uncle in Tashkent.\n\n"
    "Right now we are all sitting at the same table. Kamila is telling a funny story, and Jamshid is smiling. I love my friends!"
   ),
   "questions": [
    ("What is Kamila's hair like?", ["Long and curly", "Long and straight", "Short and black"], "\"she has long, curly hair\""),
    ("Why is Kamila wearing a dress today?", ["It is her sister's wedding", "It is her birthday", "She wears dresses every day"], "Odatda jinsi kiyadi, bugun esa \"it is her sister's wedding\"."),
    ("What does Jamshid help the writer with?", ["Maths homework", "English homework", "Cooking"], "\"He always helps me with my maths homework.\""),
    ("Jamshid talks to everybody.", F, "Hammaga gapiradigan — Kamila. Jamshid uyatchan: \"he doesn't talk much\"."),
    ("Jamshid is staying in Tashkent this month.", T, "\"this month he is staying with his uncle in Tashkent\" — vaqtinchalik holat, shuning uchun present continuous."),
   ],
  },
  "listening": {
   "title": "Who is that man?",
   "lines": [
    ("A", "This is a great party! Who is that man near the window?"),
    ("B", "The tall man with the beard? That's Farrukh, my cousin."),
    ("A", "No, not him. The man in the white shirt. He's talking to your mother."),
    ("B", "Oh, that's Mr Aliev. He's our new neighbour."),
    ("A", "He looks very serious."),
    ("B", "He isn't really. He's very kind and he tells great jokes."),
    ("A", "What does he do?"),
    ("B", "He usually works in a bank, but this month he isn't working. He's writing a book."),
    ("A", "That's interesting! What is it about?"),
    ("B", "It's about the history of our city. Come on, let's talk to him."),
   ],
   "questions": [
    ("Who is Farrukh?", ["Her cousin", "Her neighbour", "Her brother"], "\"That's Farrukh, my cousin.\""),
    ("What is Mr Aliev wearing?", ["A white shirt", "A black jacket", "A blue shirt"], "\"The man in the white shirt.\""),
    ("What is Mr Aliev like?", ["Kind and funny", "Serious and quiet", "Shy and lazy"], "\"He's very kind and he tells great jokes.\" Jiddiy — faqat ko'rinishi."),
    ("Mr Aliev is working in the bank this month.", F, "\"this month he isn't working. He's writing a book.\""),
    ("What is the book about?", ["The history of the city", "Banks and money", "Great jokes"], "\"It's about the history of our city.\""),
   ],
  },
 },
 "ele-02": {
  "reading": {
   "title": "A holiday by the sea",
   "text": (
    "Last July my family and I went to Turkey. We flew from Tashkent to Antalya. The flight took about five hours, and I slept on the plane. "
    "When we got to the airport, we had a problem: my father's suitcase wasn't there! We waited for an hour, but it didn't come, "
    "so we took a taxi to the hotel.\n\n"
    "The hotel was small, but it was very near the beach. Every morning we swam in the sea and ate fresh fruit for breakfast. "
    "On the third day the hotel receptionist phoned our room. She had good news: my father's suitcase was at reception!\n\n"
    "We also went sightseeing in the old town with a guide, and I bought some presents for my friends. "
    "We came home after ten days. It was a wonderful holiday."
   ),
   "questions": [
    ("How did the family travel to Turkey?", ["By plane", "By train", "By ferry"], "\"We flew from Tashkent to Antalya.\" — flew = fly fe'lining o'tgan zamoni."),
    ("What was the problem at the airport?", ["A suitcase wasn't there", "The flight was late", "There weren't any taxis"], "\"my father's suitcase wasn't there\""),
    ("When did they get the suitcase back?", ["On the third day", "After an hour", "After ten days"], "\"On the third day the hotel receptionist phoned our room.\""),
    ("The hotel was far from the beach.", F, "\"it was very near the beach\""),
    ("The writer bought presents for friends.", T, "\"I bought some presents for my friends\" — bought = buy."),
   ],
  },
  "listening": {
   "title": "At the hotel reception",
   "lines": [
    ("A", "Good evening. Welcome to the Silk Road Hotel."),
    ("B", "Good evening. I have a reservation. My name is David Clark."),
    ("A", "Thank you, Mr Clark. Yes, a single room for three nights. Did you have a good journey?"),
    ("B", "Not really. I missed the morning train, so I came by bus."),
    ("A", "Oh dear. How long did it take?"),
    ("B", "Six hours! And the bus was full of passengers."),
    ("A", "I'm sorry to hear that. Can I see your passport, please?"),
    ("B", "Of course. Here you are. What time is breakfast?"),
    ("A", "From seven to ten, on the first floor. Your room is number 214."),
    ("B", "Thank you. Good night."),
   ],
   "questions": [
    ("How many nights is Mr Clark staying?", ["Three", "Six", "Two"], "\"a single room for three nights\""),
    ("How did he travel?", ["By bus", "By train", "By taxi"], "\"I missed the morning train, so I came by bus.\""),
    ("How long was the journey?", ["Six hours", "Seven hours", "Three hours"], "\"Six hours!\""),
    ("Breakfast starts at seven.", T, "\"From seven to ten, on the first floor.\""),
    ("Mr Clark had a good journey.", F, "\"Not really.\" — poyezdga kechikkan, avtobus esa to'la edi."),
   ],
  },
 },
 "ele-03": {
  "reading": {
   "title": "My grandmother's life",
   "text": (
    "My grandmother, Zulfiya, was born in a small village near Fergana in 1950. She had four brothers and no sisters. "
    "When she was a child, she walked three kilometres to school every day.\n\n"
    "In 1968 she moved to Tashkent and studied at university. She wanted to be a doctor, and she graduated six years later. "
    "She met my grandfather at the hospital. He wasn't a doctor — he was her patient! They got married in 1976 and had three children.\n\n"
    "My grandmother worked at the same hospital for more than thirty years. She retired a long time ago, "
    "but people in our street still ask her for help. Two months ago we had a big party for my grandparents' wedding anniversary. "
    "My grandmother told us stories about her childhood, and everybody listened."
   ),
   "questions": [
    ("Where was Zulfiya born?", ["In a village near Fergana", "In Tashkent", "In a hospital in Fergana"], "\"was born in a small village near Fergana\""),
    ("When did she graduate from university?", ["In 1974", "In 1968", "In 1976"], "1968-yilda boshladi va \"she graduated six years later\": 1968 + 6 = 1974."),
    ("Who was her husband when they met?", ["A patient", "A doctor", "A student"], "\"he was her patient\""),
    ("Zulfiya had three sisters.", F, "\"She had four brothers and no sisters.\" Uchta — farzandlari."),
    ("The family had a party two months ago.", T, "\"Two months ago we had a big party\""),
   ],
  },
  "listening": {
   "title": "An interview with a chef",
   "lines": [
    ("A", "Today we are talking to the chef Oliver Reed. Oliver, where were you born?"),
    ("B", "I was born in London, but I grew up in Scotland."),
    ("A", "When did you move there?"),
    ("B", "We moved when I was five. My father got a new job there."),
    ("A", "Did you go to university?"),
    ("B", "Yes, I did, but I didn't finish. I studied law for one year and I hated it."),
    ("A", "So what did you do?"),
    ("B", "I got a job in a small restaurant. I washed the dishes!"),
    ("A", "And when did you open your own restaurant?"),
    ("B", "Eight years ago. My wife and I opened it together."),
   ],
   "questions": [
    ("Where did Oliver grow up?", ["In Scotland", "In London", "In Ireland"], "\"I was born in London, but I grew up in Scotland.\""),
    ("Why did the family move?", ["His father got a new job", "Oliver started university", "They opened a restaurant"], "\"My father got a new job there.\""),
    ("What did Oliver study at university?", ["Law", "Cooking", "History"], "\"I studied law for one year and I hated it.\""),
    ("Oliver finished university.", F, "\"Yes, I did, but I didn't finish.\""),
    ("When did he open his restaurant?", ["Eight years ago", "Five years ago", "One year ago"], "\"Eight years ago.\""),
   ],
  },
 },
 "ele-04": {
  "reading": {
   "title": "Easy apple pancakes",
   "text": (
    "These pancakes are quick and easy, and you don't need many ingredients. For four people you need two eggs, a glass of milk, "
    "a cup of flour, one big apple, a little sugar and a little butter. You don't need much time: about twenty minutes.\n\n"
    "First, mix the eggs, milk and sugar in a bowl. Add the flour slowly and stir well. Next, chop the apple and put it in the bowl. "
    "Then put a little butter in a hot pan and pour in some of the mixture. Fry each pancake for two minutes on one side "
    "and one minute on the other side.\n\n"
    "Eat the pancakes hot with a few nuts or some honey. Don't use a lot of sugar, because the apple is sweet. "
    "My children love them for breakfast on Sundays!"
   ),
   "questions": [
    ("How many eggs do you need?", ["Two", "Four", "One"], "\"two eggs\" — to'rt raqami odamlar soni: \"For four people\"."),
    ("What do you do after you add the flour and stir?", ["Chop the apple", "Mix the eggs and milk", "Eat the pancakes"], "\"Next, chop the apple and put it in the bowl.\""),
    ("How long do you fry one pancake?", ["Three minutes", "Two minutes", "Twenty minutes"], "Bir tomoni \"two minutes\", ikkinchi tomoni \"one minute\" — jami uch daqiqa."),
    ("You need a lot of sugar for this recipe.", F, "\"Don't use a lot of sugar, because the apple is sweet.\""),
    ("You can eat the pancakes with honey.", T, "\"with a few nuts or some honey\""),
   ],
  },
  "listening": {
   "title": "Making soup together",
   "lines": [
    ("A", "I'm hungry. Let's make some vegetable soup."),
    ("B", "Good idea. How many potatoes have we got?"),
    ("A", "Only a few. Three, I think. But we've got a lot of carrots."),
    ("B", "That's fine. How much water do we need?"),
    ("A", "Two litres. Can you boil it in the big pan, please?"),
    ("B", "OK. And can I chop the onion?"),
    ("A", "No, I can do that. You can slice the carrots."),
    ("B", "Sure. Do we need any salt?"),
    ("A", "Yes, but only a little. And there isn't much pepper, so we need to buy some."),
    ("B", "I can go to the shop after lunch."),
   ],
   "questions": [
    ("How many potatoes have they got?", ["Three", "Two", "A lot"], "\"Only a few. Three, I think.\""),
    ("How much water do they need?", ["Two litres", "Three litres", "One litre"], "\"Two litres.\""),
    ("What does the second speaker do with the carrots?", ["Slices them", "Boils them", "Buys them"], "\"You can slice the carrots.\""),
    ("They need a lot of salt.", F, "\"Yes, but only a little.\""),
    ("What do they need to buy?", ["Pepper", "Carrots", "Salt"], "\"there isn't much pepper, so we need to buy some\""),
   ],
  },
 },
 "ele-05": {
  "reading": {
   "title": "City or village?",
   "text": (
    "Two years ago Sevara and her family moved from Tashkent to a village near the mountains. Her life is very different now.\n\n"
    "\"Our house here is bigger than our old flat, and it was cheaper,\" she says. \"The air is cleaner, and the nights are quieter. "
    "In the city I woke up at five because of the traffic. Here I wake up because of the birds!\"\n\n"
    "But not everything is better. The village school is smaller, and the hospital is farther away. The buses are slower too, "
    "so the family needed a car. Sevara's son Aziz is fifteen. He thinks the city is more interesting than the village. "
    "\"There are more things to do in Tashkent,\" he says. \"But people here are friendlier. In the city I didn't know my neighbours. "
    "Here I know everybody.\""
   ),
   "questions": [
    ("What does Sevara say about the house in the village?", ["It is bigger than the flat", "It is smaller than the flat", "It was more expensive than the flat"], "\"Our house here is bigger than our old flat, and it was cheaper\""),
    ("Why did Sevara wake up early in the city?", ["Because of the traffic", "Because of the birds", "Because of her job"], "\"In the city I woke up at five because of the traffic.\" Qushlar — qishloqda."),
    ("Why did the family need a car?", ["The buses were slow", "The school was small", "The city was noisy"], "\"The buses are slower too, so the family needed a car.\""),
    ("Aziz thinks the village is more interesting than the city.", F, "\"He thinks the city is more interesting than the village.\""),
    ("Aziz says people in the village are friendlier.", T, "\"But people here are friendlier.\""),
   ],
  },
  "listening": {
   "title": "Choosing a place for the weekend",
   "lines": [
    ("A", "Let's go away this weekend. The lake or the mountains?"),
    ("B", "I like the lake. It's closer than the mountains."),
    ("A", "Yes, but it's more crowded. Last summer there were hundreds of people."),
    ("B", "That's true. Are the mountains more expensive?"),
    ("A", "No, the hotel there is cheaper. It's thirty dollars a night. The lake hotel is fifty."),
    ("B", "Really? And what about the weather?"),
    ("A", "It's colder in the mountains, so take a warm jacket."),
    ("B", "How long is the drive?"),
    ("A", "About two hours. The lake is only one hour away."),
    ("B", "OK, let's go to the mountains. I want a quieter place."),
   ],
   "questions": [
    ("What is the problem with the lake?", ["It is crowded", "It is cold", "It is far"], "\"Yes, but it's more crowded.\""),
    ("How much is the hotel in the mountains?", ["$30 a night", "$50 a night", "$13 a night"], "\"It's thirty dollars a night. The lake hotel is fifty.\""),
    ("The mountains are closer than the lake.", F, "Ko'l yaqinroq: \"It's closer than the mountains.\""),
    ("How long is the drive to the mountains?", ["Two hours", "One hour", "Three hours"], "\"About two hours. The lake is only one hour away.\""),
    ("Why do they choose the mountains?", ["They want a quieter place", "They want warmer weather", "They want a shorter drive"], "\"I want a quieter place.\""),
   ],
  },
 },
 "ele-06": {
  "reading": {
   "title": "Amazing places on Earth",
   "text": (
    "Our planet is full of records. The highest mountain in the world is Mount Everest. It is about 8,849 metres high, "
    "and it is on the border between Nepal and China. The largest ocean is the Pacific. It is bigger than all the continents together!\n\n"
    "The biggest hot desert is the Sahara in North Africa. Many people think it is the driest place on Earth, but that is not true. "
    "Parts of Antarctica are drier, and Antarctica is also the coldest and the windiest continent.\n\n"
    "The smallest country in the world is Vatican City. It is inside Rome, the capital of Italy, and fewer than a thousand people live there. "
    "The deepest lake is Lake Baikal in Russia. It is more than 1,600 metres deep, and it is one of the oldest lakes in the world too."
   ),
   "questions": [
    ("Where is Mount Everest?", ["On the border of Nepal and China", "In the north of Africa", "On an island in the Pacific"], "\"it is on the border between Nepal and China\""),
    ("What is the largest ocean?", ["The Pacific", "The Atlantic", "The Indian Ocean"], "\"The largest ocean is the Pacific.\""),
    ("Which continent is the windiest?", ["Antarctica", "Africa", "Asia"], "\"Antarctica is also the coldest and the windiest continent\""),
    ("The Sahara is the driest place on Earth.", F, "\"that is not true\" — \"Parts of Antarctica are drier\"."),
    ("Lake Baikal is the deepest lake in the world.", T, "\"The deepest lake is Lake Baikal in Russia.\""),
   ],
  },
  "listening": {
   "title": "A geography quiz",
   "lines": [
    ("A", "Are you ready for the quiz? Question one. What is the largest country in the world?"),
    ("B", "That's easy. It's Russia."),
    ("A", "Correct! Question two. What is the biggest island in the world?"),
    ("B", "Is it Australia?"),
    ("A", "No, sorry. Australia is a continent. The answer is Greenland."),
    ("B", "Oh no! OK, next question, please."),
    ("A", "Question three. What is the tallest animal in the world?"),
    ("B", "The giraffe! I saw one at the zoo last week."),
    ("A", "Well done! Last question. Which planet is the nearest to the Sun?"),
    ("B", "Mercury. That was the easiest question!"),
   ],
   "questions": [
    ("What is the largest country?", ["Russia", "Australia", "China"], "\"It's Russia.\" — \"Correct!\""),
    ("What is the biggest island?", ["Greenland", "Australia", "Madagascar"], "\"The answer is Greenland.\""),
    ("Which question did the second speaker get wrong?", ["Question two", "Question one", "Question three"], "Ikkinchi savolga Australia deb javob berdi: \"No, sorry.\""),
    ("The second speaker saw a giraffe last week.", T, "\"I saw one at the zoo last week.\""),
    ("The second speaker thinks the last question was difficult.", F, "\"That was the easiest question!\""),
   ],
  },
 },
 "ele-07": {
  "reading": {
   "title": "Plans for Navruz",
   "text": (
    "Hi Emma,\n\n"
    "How are you? I'm writing because I want to invite you to our Navruz celebration! Navruz is a traditional spring festival, "
    "and it is on the 21st of March.\n\n"
    "We are going to have a big party in our garden. My aunts are coming on the 20th, and they are going to cook sumalak all night. "
    "It is a sweet dish, and it takes about twenty-four hours to make! My brother is going to play the guitar, "
    "and my little sisters are going to dance in national costumes. I'm not going to dance, because I'm terrible at it!\n\n"
    "In the afternoon we are going to a concert in the park. It's free, so you don't need a ticket. "
    "Are you doing anything on that day? My father can meet you at the station.\n\n"
    "Please don't bring a present. Just bring your camera!\n\n"
    "Love,\nShahnoza"
   ),
   "questions": [
    ("Why is Shahnoza writing to Emma?", ["To invite her to a celebration", "To thank her for a present", "To ask for a ticket"], "\"I want to invite you to our Navruz celebration\""),
    ("Who is going to cook sumalak?", ["Shahnoza's aunts", "Shahnoza's sisters", "Shahnoza and Emma"], "\"My aunts are coming on the 20th, and they are going to cook sumalak all night.\""),
    ("What is Shahnoza's brother going to do?", ["Play the guitar", "Dance in a costume", "Meet Emma at the station"], "\"My brother is going to play the guitar\""),
    ("Shahnoza is going to dance at the party.", F, "\"I'm not going to dance, because I'm terrible at it!\""),
    ("The concert in the park is free.", T, "\"It's free, so you don't need a ticket.\""),
   ],
  },
  "listening": {
   "title": "Are you free on Saturday?",
   "lines": [
    ("A", "Hi, Rustam. What are you doing on Saturday?"),
    ("B", "In the morning I'm playing football. Why?"),
    ("A", "It's Lena's birthday. We're going to have a surprise party for her."),
    ("B", "Great! What time does it start?"),
    ("A", "At six o'clock, at my flat. Lena is coming at half past six, so don't be late!"),
    ("B", "OK. Are you going to make a cake?"),
    ("A", "No, I'm going to buy one. But can you bring some drinks?"),
    ("B", "Sure. And what about a present?"),
    ("A", "We're all going to give her one big present. It's a new bike."),
    ("B", "Wow! She's going to love it."),
   ],
   "questions": [
    ("What is Rustam doing on Saturday morning?", ["Playing football", "Buying a cake", "Riding a bike"], "\"In the morning I'm playing football.\""),
    ("What time is Lena coming?", ["At 6:30", "At 6:00", "At 7:30"], "\"Lena is coming at half past six\" — mehmonlar esa soat 6 da."),
    ("What is Rustam going to bring?", ["Drinks", "A cake", "A bike"], "\"can you bring some drinks?\" — \"Sure.\""),
    ("The first speaker is going to make a cake.", F, "\"No, I'm going to buy one.\""),
    ("Lena knows about the party.", F, "Bu kutilmagan bazm: \"a surprise party for her\"."),
   ],
  },
 },
 "ele-08": {
  "reading": {
   "title": "Life in 2050",
   "text": (
    "What will life be like in 2050? We asked three students.\n\n"
    "Malika, 14: \"I think robots will do all the boring jobs at home. They will clean, cook and wash the dishes. "
    "But they won't be our friends, because machines don't have feelings.\"\n\n"
    "Sardor, 15: \"All cars will be electric, and they will drive without people. The air in our cities will be cleaner, "
    "and there will probably be fewer accidents. I don't think people will live on other planets. It will be too expensive.\"\n\n"
    "Diana, 13: \"Students won't carry heavy books. Everybody will have a small smart device. But I don't think computers will take "
    "the place of teachers. A good teacher understands you, and a computer doesn't. And I will definitely still read paper books. "
    "I promise!\""
   ),
   "questions": [
    ("What does Malika think robots will do?", ["Clean and cook", "Be our friends", "Teach students"], "\"They will clean, cook and wash the dishes.\""),
    ("What does Sardor say about cities?", ["The air will be cleaner", "There will be more accidents", "There won't be any cars"], "\"The air in our cities will be cleaner\""),
    ("Why won't people live on other planets, in Sardor's opinion?", ["It will be too expensive", "It will be too dangerous", "It will be too far"], "\"It will be too expensive.\""),
    ("Diana thinks computers will take the place of teachers.", F, "\"I don't think computers will take the place of teachers.\""),
    ("Diana will still read paper books in the future.", T, "\"I will definitely still read paper books\""),
   ],
  },
  "listening": {
   "title": "A problem with a laptop",
   "lines": [
    ("A", "Hello, Computer Centre. How can I help you?"),
    ("B", "Hi. My laptop is very slow, and the internet doesn't work."),
    ("A", "How old is it?"),
    ("B", "It's about four years old."),
    ("A", "OK. Bring it here and I'll look at it today."),
    ("B", "Great. Will it be expensive?"),
    ("A", "No, it won't. It'll probably be about twenty dollars."),
    ("B", "And when will it be ready? I have an online exam on Friday."),
    ("A", "Don't worry. It'll be ready on Thursday afternoon. I promise."),
    ("B", "Thank you! I'll be there in half an hour."),
   ],
   "questions": [
    ("What is the problem?", ["The laptop is slow", "The laptop is lost", "The phone doesn't work"], "\"My laptop is very slow, and the internet doesn't work.\""),
    ("How old is the laptop?", ["About four years old", "About two years old", "About twenty years old"], "\"It's about four years old.\""),
    ("The repair will be expensive.", F, "\"No, it won't. It'll probably be about twenty dollars.\""),
    ("When will the laptop be ready?", ["On Thursday", "On Friday", "Today"], "\"It'll be ready on Thursday afternoon.\" Juma kuni — imtihon."),
    ("The customer has an exam on Friday.", T, "\"I have an online exam on Friday.\""),
   ],
  },
 },
 "ele-09": {
  "reading": {
   "title": "Ask Doctor Karim",
   "text": (
    "Dear Doctor Karim,\n"
    "I am a student and I work on my computer for eight hours a day. In the evening I always have a headache, "
    "and my neck and back hurt. I also sleep badly. What should I do?\n"
    "Bobur, 19\n\n"
    "Dear Bobur,\n"
    "You should take a break every hour. Stand up, walk around the room and move your shoulders. You shouldn't look at a screen "
    "before bed, because it is bad for your sleep. Read a book instead. You should also drink more water: many headaches start "
    "because people don't drink enough.\n\n"
    "You don't have to go to the gym, but you should walk for thirty minutes every day. "
    "Don't take medicine for your headache every day. If you still have pain after two weeks, you have to see a doctor. "
    "Perhaps you need glasses!\n"
    "Doctor Karim"
   ),
   "questions": [
    ("What is Bobur's problem?", ["His head, neck and back hurt", "He has a fever and a cough", "His knee and foot hurt"], "\"I always have a headache, and my neck and back hurt\""),
    ("What should Bobur do every hour?", ["Take a break", "Take some medicine", "Read a book"], "\"You should take a break every hour.\""),
    ("What shouldn't he do before bed?", ["Look at a screen", "Drink water", "Read a book"], "\"You shouldn't look at a screen before bed\""),
    ("Bobur has to go to the gym.", F, "\"You don't have to go to the gym\" — don't have to = shart emas."),
    ("He has to see a doctor if he still has pain after two weeks.", T, "\"If you still have pain after two weeks, you have to see a doctor.\""),
   ],
  },
  "listening": {
   "title": "At the doctor's",
   "lines": [
    ("A", "Good morning. What's the matter?"),
    ("B", "I feel terrible, doctor. I have a cough and a fever."),
    ("A", "When did it start?"),
    ("B", "On Monday. At first I only had a headache."),
    ("A", "Does your stomach hurt?"),
    ("B", "No, it doesn't. But I'm very tired."),
    ("A", "I see. You have a bad cold. You should stay in bed and drink hot tea."),
    ("B", "Do I have to take any medicine?"),
    ("A", "Yes. Take this medicine twice a day, after meals. And you shouldn't go to work for three days."),
    ("B", "All right. Thank you, doctor."),
   ],
   "questions": [
    ("What is wrong with the patient?", ["A bad cold", "A stomach problem", "A broken arm"], "\"You have a bad cold.\""),
    ("When did the problem start?", ["On Monday", "Three days ago", "This morning"], "\"On Monday. At first I only had a headache.\""),
    ("The patient's stomach hurts.", F, "\"Does your stomach hurt?\" — \"No, it doesn't.\""),
    ("How often should the patient take the medicine?", ["Twice a day", "Once a day", "Three times a day"], "\"Take this medicine twice a day, after meals.\""),
    ("The patient should stay at home for three days.", T, "\"you shouldn't go to work for three days\""),
   ],
  },
 },
 "ele-10": {
  "reading": {
   "title": "The woman who loves adventure",
   "text": (
    "Nargiza Yusupova is only twenty-eight, but she has already had a very exciting life. She has visited thirty-two countries, "
    "and she has climbed mountains on four continents. She has slept in a tent in the jungle, and she has swum with sharks!\n\n"
    "\"People ask me, 'Have you ever been afraid?'\" she says. \"Of course I have! Two years ago I was in a cave in Mexico, "
    "and my light stopped working. I sat in the dark for three hours before my friends found me. I was very scared, but I survived.\"\n\n"
    "There are some things Nargiza has never done. \"I've never been to Australia,\" she says, \"and I've never learned to drive! "
    "My mother thinks I'm crazy. She has never left Uzbekistan, but she has read all my travel stories.\""
   ),
   "questions": [
    ("How many countries has Nargiza visited?", ["Thirty-two", "Twenty-eight", "Four"], "\"She has visited thirty-two countries\" — 28 uning yoshi."),
    ("What happened in the cave in Mexico?", ["Her light stopped working", "She saw a shark", "She lost her tent"], "\"my light stopped working\""),
    ("What has Nargiza never done?", ["Learned to drive", "Slept in the jungle", "Climbed a mountain"], "\"I've never learned to drive\""),
    ("Nargiza has been to Australia.", F, "\"I've never been to Australia\""),
    ("Her mother has read all her travel stories.", T, "\"she has read all my travel stories\""),
   ],
  },
  "listening": {
   "title": "Have you ever...?",
   "lines": [
    ("A", "Have you ever slept in a tent, Tom?"),
    ("B", "Yes, I have. Many times. I love camping. Have you?"),
    ("A", "No, never. I'm afraid of wild animals."),
    ("B", "I've camped in the mountains ten times, and I've never seen a dangerous animal!"),
    ("A", "Really? What's the most exciting thing you've ever done?"),
    ("B", "I climbed a volcano in Italy last year. It was amazing."),
    ("A", "Wow! Was it difficult?"),
    ("B", "Yes, it took seven hours. Listen, we're going hiking on Sunday. Do you want to come?"),
    ("A", "Do I have to sleep in a tent?"),
    ("B", "No, don't worry. We're coming home in the evening."),
   ],
   "questions": [
    ("Why has the first speaker never slept in a tent?", ["She is afraid of wild animals", "She doesn't have a tent", "She doesn't like mountains"], "\"No, never. I'm afraid of wild animals.\""),
    ("Tom has seen dangerous animals in the mountains.", F, "\"I've never seen a dangerous animal\""),
    ("What did Tom do in Italy?", ["He climbed a volcano", "He camped in a forest", "He explored a cave"], "\"I climbed a volcano in Italy last year.\""),
    ("How long did it take?", ["Seven hours", "Ten hours", "Two days"], "\"Yes, it took seven hours.\""),
    ("They are coming home on Sunday evening.", T, "Yakshanba kungi sayr: \"We're coming home in the evening.\""),
   ],
  },
 },
 "ele-11": {
  "reading": {
   "title": "From bank to kitchen",
   "text": (
    "Timur Saidov is the chef at a popular restaurant in Samarkand, but he hasn't always worked in a kitchen. "
    "After university he got a job as an accountant in a bank. The salary was good and his colleagues were nice, "
    "but he didn't enjoy sitting at a desk all day.\n\n"
    "\"I wanted to do something with my hands,\" he says. \"I've always loved cooking. So in 2019 I left the bank "
    "and started work as a waiter. My parents weren't happy!\"\n\n"
    "Timur learned quickly, and after two years he became a chef. He has worked at the same restaurant since then. "
    "\"I earn less money than before, and I have to work at weekends,\" he says, \"but I've never wanted to go back. "
    "Now I'd like to open my own cafe. I've already found the perfect place.\""
   ),
   "questions": [
    ("What was Timur's first job after university?", ["Accountant", "Waiter", "Chef"], "\"he got a job as an accountant in a bank\""),
    ("Why did he leave the bank?", ["He didn't enjoy sitting at a desk", "His salary was too low", "His colleagues weren't nice"], "\"he didn't enjoy sitting at a desk all day\" — maosh va hamkasblar yaxshi edi."),
    ("What does Timur want to do now?", ["Open his own cafe", "Go back to the bank", "Study at university"], "\"Now I'd like to open my own cafe.\""),
    ("Timur earns more money now than at the bank.", F, "\"I earn less money than before\""),
    ("Timur has to work at weekends.", T, "\"I have to work at weekends\""),
   ],
  },
  "listening": {
   "title": "A job at a hotel",
   "lines": [
    ("A", "Good morning, Ms Karimova. Why do you want to work at our hotel?"),
    ("B", "I like meeting people, and I want to use my English."),
    ("A", "Have you ever worked as a receptionist?"),
    ("B", "Yes, I have. I worked at a small hotel in Khiva last summer."),
    ("A", "Did you like it?"),
    ("B", "Yes, very much. But I didn't like working at night."),
    ("A", "Don't worry. Here the shift is from eight to four. Do you speak any other languages?"),
    ("B", "I speak Russian, and I've started learning French."),
    ("A", "Excellent. Our staff have to wear a uniform. Is that all right?"),
    ("B", "Yes, of course. When can I start?"),
   ],
   "questions": [
    ("What job does Ms Karimova want?", ["Receptionist", "Waiter", "Teacher"], "\"Have you ever worked as a receptionist?\" — suhbat mehmonxona qabulxonasidagi ish haqida."),
    ("When did she work in Khiva?", ["Last summer", "Last winter", "Two years ago"], "\"I worked at a small hotel in Khiva last summer.\""),
    ("What didn't she like?", ["Working at night", "Meeting people", "Wearing a uniform"], "\"I didn't like working at night\""),
    ("The shift at this hotel finishes at four.", T, "\"Here the shift is from eight to four.\""),
    ("The staff at this hotel can wear any clothes.", F, "\"Our staff have to wear a uniform.\""),
   ],
  },
 },
 "ele-12": {
  "reading": {
   "title": "An email to a teacher",
   "text": (
    "To: Ms Wilson\nSubject: Saturday's class\n\n"
    "Dear Ms Wilson,\n\n"
    "I am sorry, but I can't come to class this Saturday. My sister is getting married, and I have to help her and my parents.\n\n"
    "I would like to do the homework before Monday. Could you send it to me by email, please? I have finished my essay about my city, "
    "and I have attached it to this message. My friend Laylo read it and helped me with the spelling, but I would like to know your opinion too.\n\n"
    "I would also like to ask you about the speaking exam. Is it on the 15th or the 16th? My classmates and I aren't sure. "
    "You can reply to this email or call me on my mobile after five o'clock.\n\n"
    "Thank you for your help.\n\n"
    "Yours sincerely,\nMadina Tosheva"
   ),
   "questions": [
    ("Why can't Madina come to class?", ["Her sister is getting married", "She is ill", "She has an exam"], "\"My sister is getting married\""),
    ("What has Madina attached to the email?", ["Her essay", "Her homework for Monday", "A photo of her city"], "\"I have finished my essay about my city, and I have attached it to this message.\""),
    ("Who helped Madina with the spelling?", ["Laylo", "Ms Wilson", "Her sister"], "\"My friend Laylo read it and helped me with the spelling\""),
    ("Madina knows the date of the speaking exam.", F, "\"Is it on the 15th or the 16th? My classmates and I aren't sure.\""),
    ("Ms Wilson can call Madina after five o'clock.", T, "\"call me on my mobile after five o'clock\""),
   ],
  },
  "listening": {
   "title": "Can I leave a message?",
   "lines": [
    ("A", "Good afternoon, Star Travel. How can I help you?"),
    ("B", "Hello. I'd like to speak to Mr Brown, please."),
    ("A", "I'm sorry, he's in a meeting. Would you like to leave a message?"),
    ("B", "Yes, please. This is Anna Petrova. He sent me an email yesterday, but I can't open the attachment."),
    ("A", "OK, I'll tell him. Would you like him to call you?"),
    ("B", "No, thank you. I'd like him to send me the tickets again. It's urgent."),
    ("A", "Of course. Can you give me your email address?"),
    ("B", "He has it, but my phone number is new. It's 555 0182."),
    ("A", "555 0182. Thank you. I'll give him your message at three o'clock."),
    ("B", "Thank you very much. Goodbye."),
   ],
   "questions": [
    ("Why can't Mr Brown answer the phone?", ["He is in a meeting", "He is on holiday", "He is at lunch"], "\"I'm sorry, he's in a meeting.\""),
    ("What is Anna's problem?", ["She can't open the attachment", "She didn't receive an email", "She lost her phone"], "\"I can't open the attachment\""),
    ("What would Anna like Mr Brown to do?", ["Send the tickets again", "Call her back", "Change the meeting"], "\"I'd like him to send me the tickets again.\" Qo'ng'iroq kerak emas: \"No, thank you.\""),
    ("Anna has a new phone number.", T, "\"my phone number is new\""),
    ("Mr Brown will get the message at five o'clock.", F, "\"I'll give him your message at three o'clock.\""),
   ],
  },
 },
}
