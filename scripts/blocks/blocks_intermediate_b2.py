# Intermediate, B2 qismi (int-09…int-16): Reading va Listening. make_block_practice.py o'qiydi.
# Har savolda to'g'ri javob birinchi. Reading'da IELTS uslubi: True / False / Not given.
# Izohdagi qo'shtirnoq ichidagi inglizcha parcha matnda aynan bo'lishi shart (generator tekshiradi).
T = ["True", "False", "Not given"]
F = ["False", "True", "Not given"]
NG = ["Not given", "True", "False"]
# Listening'da oddiy True / False.
LT = ["True", "False"]
LF = ["False", "True"]

BLOCKS = {
 "int-09": {
  "reading": {
   "title": "The story that never happened",
   "text": (
    "Last spring a small news website reported that a famous singer was going to move to the town of Millbrook. "
    "The headline was exciting, and the article was shared forty thousand times in one day. There was only one problem: it wasn't true.\n\n"
    "Journalist Nina Holt decided to find out where the story had come from. She called the editor of the website, who told her "
    "that he had read it on social media. He admitted that he hadn't contacted the singer. \"Everyone was talking about it,\" he said, "
    "\"so we had to publish something.\"\n\n"
    "Nina then found the first person who had posted the rumour, a sixteen-year-old student. He explained that he had seen a woman "
    "who looked like the singer in a local cafe. He had written a joke about it for his friends and had never expected anyone to believe it. "
    "He said he was sorry and that he had deleted the post two hours later, but by then it was too late.\n\n"
    "The results were surprisingly serious. House prices in Millbrook rose for a few weeks, and fans slept in their cars outside the cafe. "
    "The owner told Nina that she had sold more coffee that month than in the whole of the previous year.\n\n"
    "Nina's advice to readers is simple. Before you share a story, ask who the source is and whether any other newspaper has reported it. "
    "If the only answer is \"everyone is saying so\", don't press the button."
   ),
   "questions": [
    ("Why did the editor publish the story?", ["Because everyone was talking about it", "Because the singer had confirmed it", "Because he had seen the singer", "Because Nina had sent it to him"], "\"Everyone was talking about it\" — u qo'shiqchi bilan bog'lanmagan ham."),
    ("What had the student written?", ["A joke for his friends", "An article for a newspaper", "A letter to the singer", "A review of the cafe"], "\"He had written a joke about it for his friends\""),
    ("The student deleted his post.", T, "\"he had deleted the post two hours later\""),
    ("The singer was angry about the story.", NG, "Matnda qo'shiqchining munosabati haqida hech narsa deyilmagan."),
    ("The cafe owner lost money because of the story.", F, "Aksincha: \"she had sold more coffee that month than in the whole of the previous year\"."),
   ],
  },
  "listening": {
   "title": "What did the editor say?",
   "lines": [
    ("A", "Hi, Olga. I missed the meeting this morning. What did the editor say?"),
    ("B", "Quite a lot! She said that the magazine was going to stop printing on paper."),
    ("A", "What? When?"),
    ("B", "In June. She told us that sales had fallen by a third, so from the summer we'll only be online."),
    ("A", "Did anybody ask about our jobs?"),
    ("B", "Of course. Peter asked if anyone would lose their job, and she promised that nobody would."),
    ("A", "Well, that's a relief. Did she mention the documentary?"),
    ("B", "Yes, she asked who wanted to work on it. I told her that you might be interested."),
    ("A", "Thank you! I've wanted to make a documentary for years. What do I have to do?"),
    ("B", "She asked everyone to send her their ideas by Thursday."),
    ("A", "Only two days! I'd better start now."),
    ("B", "Good luck. Oh, and she told me to remind you about your article. She's still waiting for it."),
   ],
   "questions": [
    ("What is going to happen to the magazine?", ["It will only be online", "It will close", "It will be sold", "It will be printed abroad"], "\"from the summer we'll only be online\""),
    ("Why is this happening?", ["Sales have fallen", "The editor is leaving", "Paper is too expensive", "The staff asked for it"], "\"sales had fallen by a third\""),
    ("The editor said that some people would lose their jobs.", LF, "\"she promised that nobody would\""),
    ("What did Olga tell the editor?", ["That her colleague might be interested in the documentary", "That her colleague was ill", "That she wanted to make a documentary", "That the article was ready"], "\"I told her that you might be interested.\""),
    ("What is the editor still waiting for?", ["An article", "A headline", "A contract", "A photo"], "\"she told me to remind you about your article. She's still waiting for it.\""),
   ],
  },
 },
 "int-10": {
  "reading": {
   "title": "The road that made traffic worse",
   "text": (
    "In 2010 the city council of Northfield had a problem that most growing cities share: traffic congestion. "
    "The average commute took fifty minutes, and drivers were angry. The council decided to spend its whole transport budget on a new six-lane road "
    "through the centre. To build it, two hundred old houses were destroyed, and the only tram line was closed.\n\n"
    "For a year, everything seemed perfect. Then the traffic came back. Because driving had become easier, more people had bought cars "
    "and moved to distant suburbs. By 2016 the average commute was longer than before, and the centre had become noisier and less safe for pedestrians.\n\n"
    "\"I wish we had listened to the experts,\" says former council member Ruth Dale. \"They warned us that new roads attract new cars. "
    "If we had spent half of that money on public transport, we would have solved the problem. If only we hadn't closed the tram line!\"\n\n"
    "Not everyone agrees. Local businessman Tom Ferris argues that the city would have lost hundreds of jobs if the road had not been built, "
    "because two large companies had threatened to leave.\n\n"
    "The present council has chosen a different direction. Two lanes of the road are now used only by buses and bicycles, "
    "and a new tram line will open next year. It will follow almost exactly the same route as the old one."
   ),
   "questions": [
    ("What happened after the new road was built?", ["The traffic improved and then got worse", "The traffic got worse immediately", "The traffic problem was solved", "Drivers stopped using the centre"], "\"For a year, everything seemed perfect. Then the traffic came back.\""),
    ("What does Ruth Dale regret?", ["Closing the tram line", "Building too few lanes", "Moving to the suburbs", "Spending money on public transport"], "\"If only we hadn't closed the tram line!\""),
    ("The people who lost their houses were given new flats.", NG, "200 ta uy buzilgani aytilgan, lekin egalariga nima berilgani haqida ma'lumot yo'q."),
    ("Tom Ferris believes the road saved jobs.", T, "\"the city would have lost hundreds of jobs if the road had not been built\""),
    ("The new tram line will follow a completely different route.", F, "\"almost exactly the same route as the old one\""),
   ],
  },
  "listening": {
   "title": "I wish I hadn't moved",
   "lines": [
    ("A", "So, Henry, how's life in the suburbs?"),
    ("B", "To be honest, I wish we'd stayed in the city centre."),
    ("A", "Really? But the house is beautiful, and you pay less rent."),
    ("B", "That's true. But I spend two and a half hours a day in the car. If I'd known about the traffic, I wouldn't have moved."),
    ("A", "Can't you take the train?"),
    ("B", "There's a shortage of parking at the station. If you arrive after seven, there isn't a single space."),
    ("A", "What about the neighbourhood? Is it safe?"),
    ("B", "Oh yes, there's hardly any crime, and it's wonderful for the children. My wife loves it."),
    ("A", "Then maybe the problem isn't the house. Could you work from home sometimes?"),
    ("B", "I asked my boss last week. She said I could do two days a week from next month."),
    ("A", "Well, that would save you five hours a week!"),
    ("B", "Exactly. If only I'd asked her a year ago!"),
   ],
   "questions": [
    ("What is Henry's main problem?", ["The time he spends travelling", "The high rent", "Crime in the neighbourhood", "The size of the house"], "\"I spend two and a half hours a day in the car\""),
    ("Why doesn't he take the train?", ["It is hard to park at the station", "The trains are always late", "The station is closed", "The tickets are too expensive"], "\"There's a shortage of parking at the station.\""),
    ("Henry's wife wants to move back to the city.", LF, "\"My wife loves it.\""),
    ("What has Henry's boss agreed to?", ["Two days a week at home", "A higher salary", "A shorter working day", "A parking space"], "\"She said I could do two days a week from next month.\""),
    ("What does Henry regret at the end?", ["Not asking his boss earlier", "Asking his boss", "Buying a car", "Changing his job"], "\"If only I'd asked her a year ago!\""),
   ],
  },
 },
 "int-11": {
  "reading": {
   "title": "The experiment in the school garden",
   "text": (
    "Do plants grow better with music? The question has been asked for more than a century, and last year it was investigated "
    "by a group of fifteen-year-olds in a school laboratory.\n\n"
    "Ninety bean plants were divided into three groups of thirty. The first group was placed in a room where classical music was played "
    "for three hours a day. The second group was given three hours of loud rock music, and the third was kept in silence. "
    "All the plants were given the same amount of water and light, and the temperature was measured every morning.\n\n"
    "After six weeks the height of each plant was recorded. The plants in the two music rooms were slightly taller than those in the silent room, "
    "and the students were delighted. Their teacher, however, asked them to look for another explanation before any conclusion was written.\n\n"
    "The answer was found on the electricity bill. The music equipment had been producing heat, and although the morning temperature was the same "
    "in all three rooms, the two music rooms had been almost two degrees warmer in the afternoon. The plants had probably been helped by the heat, "
    "not by the music.\n\n"
    "The experiment is now being repeated. This time the students have had special sensors installed, so the temperature is being measured "
    "every ten minutes. The results will be published in the school magazine in May. \"We didn't prove our theory,\" says one student, "
    "\"but we learned how science is done.\""
   ),
   "questions": [
    ("What was different for the three groups of plants?", ["The sound in the room", "The amount of water", "The amount of light", "The number of plants"], "\"All the plants were given the same amount of water and light\" — farq faqat musiqada edi."),
    ("What was the most likely reason for the taller plants?", ["The heat from the equipment", "The classical music", "The rock music", "The extra water"], "\"The plants had probably been helped by the heat, not by the music.\""),
    ("The plants with rock music grew taller than the plants with classical music.", NG, "Ikkala musiqali xona jim xona bilan solishtirilgan, bir-biri bilan emas."),
    ("In the first experiment the temperature was measured every ten minutes.", F, "Birinchi tajribada: \"the temperature was measured every morning\". Har o'n daqiqada — yangi tajribada."),
    ("The second experiment has not finished yet.", T, "\"The experiment is now being repeated.\" — present continuous passive."),
   ],
  },
  "listening": {
   "title": "Inside the laboratory",
   "lines": [
    ("A", "Welcome to Science Today. I'm with Doctor Amy Lee, who studies drinking water. Amy, what's being done in this laboratory?"),
    ("B", "Water samples from eighty villages are being tested here. They're collected once a month."),
    ("A", "And what are you looking for?"),
    ("B", "Mainly chemicals from farms. If too much is found, the village is told on the same day."),
    ("A", "How long does one test take?"),
    ("B", "The process used to take three days. But last year we had a new machine built, and now we get a result in four hours."),
    ("A", "That's a huge difference! Have any serious problems been discovered?"),
    ("B", "Yes, in two villages. The wells were closed, and clean water was brought in by lorry until the problem had been solved."),
    ("A", "What will happen to all this data?"),
    ("B", "It's going to be put online, so that everyone can check the water in their own area."),
    ("A", "And what's the most boring part of your job?"),
    ("B", "Washing the bottles! Every bottle has to be cleaned by hand, three times."),
   ],
   "questions": [
    ("How often are the water samples collected?", ["Once a month", "Every day", "Every three days", "Once a year"], "\"They're collected once a month.\""),
    ("How long does a test take now?", ["Four hours", "Three days", "Four days", "One month"], "\"now we get a result in four hours\" — uch kun avval edi."),
    ("What happened in the two villages with problems?", ["The wells were closed", "The farms were closed", "The people were moved", "New machines were installed"], "\"The wells were closed, and clean water was brought in by lorry\""),
    ("Ordinary people will be able to see the data.", LT, "\"It's going to be put online, so that everyone can check the water in their own area.\""),
    ("The bottles are washed by a machine.", LF, "\"Every bottle has to be cleaned by hand, three times.\""),
   ],
  },
 },
 "int-12": {
  "reading": {
   "title": "The museum in the desert",
   "text": (
    "Nukus, which is the capital of Karakalpakstan, is not a city that most tourists plan to visit. It is surrounded by desert, "
    "and the journey from Tashkent is long. Yet it is home to a museum that art lovers from all over the world dream of seeing.\n\n"
    "The museum was created by Igor Savitsky, an artist who first came to the region in 1950 to draw pictures for an archaeological expedition. "
    "Savitsky, who had grown up in Kyiv and Moscow, fell in love with the desert and its people. He began to collect carpets, jewellery and clothes "
    "which local families no longer wanted, and in 1966 he persuaded the authorities to open a museum.\n\n"
    "Then he started a more dangerous collection. At that time, artists whose work did not follow the official Soviet style could not show their paintings. "
    "Savitsky travelled to the homes of these artists and their widows, many of whom had hidden pictures under beds or in cellars. "
    "He often bought the paintings with money that he did not yet have, and promised to pay later.\n\n"
    "Nukus, where few officials from Moscow ever came, was the perfect place to keep them. By the time he died in 1984, "
    "Savitsky had collected tens of thousands of objects. Today his museum, which is often called \"the Louvre of the desert\", "
    "has one of the most important collections of Russian avant-garde art in the world."
   ),
   "questions": [
    ("Why did Savitsky first come to the region?", ["To draw for an expedition", "To open a museum", "To sell his paintings", "To hide from officials"], "\"an artist who first came to the region in 1950 to draw pictures for an archaeological expedition\""),
    ("Why was Nukus a good place for the paintings?", ["Few officials came there", "Many tourists visited it", "The air was dry", "It was close to Moscow"], "\"Nukus, where few officials from Moscow ever came, was the perfect place to keep them.\""),
    ("Some artists' families had hidden the paintings at home.", T, "\"many of whom had hidden pictures under beds or in cellars\""),
    ("Savitsky always paid for the paintings immediately.", F, "\"He often bought the paintings with money that he did not yet have, and promised to pay later.\""),
    ("Savitsky's own paintings are the most popular in the museum.", NG, "U rassom bo'lgani aytilgan, lekin o'z asarlarining mashhurligi haqida gap yo'q."),
   ],
  },
  "listening": {
   "title": "After the film",
   "lines": [
    ("A", "So, what did you think of the film?"),
    ("B", "I enjoyed it, but I preferred the novel, which I read last year."),
    ("A", "I haven't read it. What's different?"),
    ("B", "In the book, the sister, who is hardly in the film at all, is the most interesting character."),
    ("A", "That's a pity. I thought the actor who played the father was brilliant."),
    ("B", "Yes, he was. The scene where he says goodbye at the station made me cry."),
    ("A", "Me too! But the ending confused me. Was the letter real?"),
    ("B", "The director, who also wrote the script, says everyone should decide for themselves."),
    ("A", "I hate that! I like stories that have a clear ending."),
    ("B", "Then don't read the novel. It ends in the middle of a conversation!"),
    ("A", "Is there anything you'd recommend? Something which is a bit more cheerful?"),
    ("B", "There's a comedy at the theatre whose main actress went to school with me. I can get tickets for Friday."),
   ],
   "questions": [
    ("Which does the second speaker prefer?", ["The novel", "The film", "Both are the same", "Neither of them"], "\"I preferred the novel, which I read last year\""),
    ("Who is more important in the book than in the film?", ["The sister", "The father", "The director", "The mother"], "\"the sister, who is hardly in the film at all, is the most interesting character\""),
    ("What did the first speaker dislike about the film?", ["The ending", "The acting", "The music", "The length"], "\"But the ending confused me.\""),
    ("The director explained what the letter meant.", LF, "\"says everyone should decide for themselves\""),
    ("What might they do on Friday?", ["See a comedy at the theatre", "Watch another film", "Go to a book club", "Visit an old school"], "\"There's a comedy at the theatre\" — \"I can get tickets for Friday.\""),
   ],
  },
 },
 "int-13": {
  "reading": {
   "title": "Feeding ten billion people",
   "text": (
    "By the second half of this century, the population of the world will probably have passed ten billion. "
    "Will there be enough food for everyone? The answer depends less on how much we grow than on what we do with it.\n\n"
    "Even today, farmers produce enough food for the whole planet. Hunger is mainly caused by poverty, conflict and waste. "
    "In rich countries, people throw away food that they have bought but not eaten. In poorer countries, much of the harvest is lost "
    "before it reaches the market, because there are not enough good roads or cold stores.\n\n"
    "Climate change will make the situation more difficult. In thirty years, many farmers will be working in much hotter conditions, "
    "and some regions will have become too dry for traditional crops. If nothing changes, millions of people will be leaving their homes "
    "to look for work and water.\n\n"
    "Nevertheless, some experts are optimistic. Agricultural scientist Maria Santos believes that by 2050 we will have developed plants "
    "that need half as much water. \"We won't be eating the same things as today,\" she says. \"My grandchildren will be eating less meat "
    "and more beans, and they won't think it is strange.\"\n\n"
    "Others warn that technology alone will not be enough. Unless governments reduce inequality, the new plants will only be bought by rich farmers. "
    "As one charity worker puts it, \"Nobody is hungry because the world is empty. People are hungry because their pockets are.\""
   ),
   "questions": [
    ("What is the main cause of hunger today, according to the text?", ["Poverty, conflict and waste", "A lack of farmers", "A lack of farmland", "The size of the population"], "\"Hunger is mainly caused by poverty, conflict and waste.\""),
    ("Why is food lost in poorer countries?", ["Roads and cold stores are poor", "People buy too much", "The food is sold abroad", "The harvests are too small"], "\"there are not enough good roads or cold stores\""),
    ("Maria Santos thinks people will be eating less meat in the future.", T, "\"My grandchildren will be eating less meat and more beans\""),
    ("Maria Santos has already developed a plant that needs less water.", NG, "U 2050-yilgacha shunday o'simlik bo'lishiga ishonadi; o'zi yaratgani haqida ma'lumot yo'q."),
    ("All experts agree that technology will solve the problem.", F, "\"Others warn that technology alone will not be enough.\""),
   ],
  },
  "listening": {
   "title": "A year as a volunteer",
   "lines": [
    ("A", "Is it true that you're leaving next month, Sofia?"),
    ("B", "Yes! This time next month I'll be living in Kenya. I'm going to volunteer for a charity."),
    ("A", "How exciting! What will you be doing there?"),
    ("B", "I'll be teaching English in the mornings and helping to build a shelter in the afternoons."),
    ("A", "Have you raised enough money for the trip?"),
    ("B", "Nearly. I need three thousand dollars, and I'll have collected all of it by the end of this week."),
    ("A", "Well done. How long are you staying?"),
    ("B", "A whole year. By the time I come back, you'll have finished university!"),
    ("A", "I hope so! Aren't you nervous?"),
    ("B", "A little. I'm not worried about the work, but I'll miss my family."),
    ("A", "You can call them every week, can't you?"),
    ("B", "There's no internet in the village. I'll be writing real letters, on paper!"),
   ],
   "questions": [
    ("What will Sofia be doing in the mornings?", ["Teaching English", "Building a shelter", "Collecting money", "Studying"], "\"I'll be teaching English in the mornings\" — qurilish tushdan keyin."),
    ("When will she have all the money?", ["By the end of this week", "By next month", "By the end of the year", "She has it already"], "\"I'll have collected all of it by the end of this week\""),
    ("How long will she stay in Kenya?", ["A year", "A month", "Three months", "Two years"], "\"A whole year.\""),
    ("What is Sofia worried about?", ["Missing her family", "The hard work", "The language", "Her university exams"], "\"I'm not worried about the work, but I'll miss my family.\""),
    ("Sofia will call her family every week.", LF, "\"There's no internet in the village. I'll be writing real letters\""),
   ],
  },
 },
 "int-14": {
  "reading": {
   "title": "Why do we remember things that didn't happen?",
   "text": (
    "Two brothers, Alan and Joe, were looking at family photographs when they started to argue. Both of them clearly remembered "
    "being bitten by the same dog on the same beach in the same summer. Their mother laughed. \"Only one of you was bitten,\" she said, "
    "\"and I'm not going to tell you which!\"\n\n"
    "One of the brothers must have heard the story so many times that it became his own memory. Psychologists say that this is very common. "
    "We like to think that memory works like a camera, but it is more like a storyteller. Every time we remember an event, "
    "we build it again, and we may add details that can't have been there.\n\n"
    "In a well-known type of experiment, adults are told four stories about their childhood. Three are true and have been provided by their families. "
    "The fourth, about getting lost in a shopping centre, is invented. After a few interviews, about a quarter of the people say "
    "that they remember it. Some even describe the clothes of the person who helped them.\n\n"
    "Emotions make the problem worse. People who felt frightened or embarrassed are often very confident about their memories, "
    "but confidence is not the same as accuracy. This matters in court, where a witness who is sincere might still be wrong.\n\n"
    "So the next time you argue with someone about the past, remember that neither of you may be lying. You might both be mistaken."
   ),
   "questions": [
    ("What does the writer think happened to one of the brothers?", ["He turned a story into his own memory", "He lied to his mother", "He was bitten twice", "He forgot the whole summer"], "\"One of the brothers must have heard the story so many times that it became his own memory.\""),
    ("What does the writer compare memory to?", ["A storyteller", "A camera", "A photograph", "A witness"], "\"it is more like a storyteller\" — kamera degan fikr esa rad etiladi."),
    ("In the experiment, the story about the shopping centre was true.", F, "\"The fourth, about getting lost in a shopping centre, is invented.\""),
    ("Alan was the brother who was bitten by the dog.", NG, "Onasi qaysi biri ekanini aytmagan: \"I'm not going to tell you which\"."),
    ("A confident person can still have a wrong memory.", T, "\"confidence is not the same as accuracy\""),
   ],
  },
  "listening": {
   "title": "Where is Emily?",
   "lines": [
    ("A", "It's half past eight. Emily should be here by now."),
    ("B", "She might have missed the bus."),
    ("A", "She can't have missed it. I saw her at the bus stop at seven."),
    ("B", "Then she must have got stuck in traffic. Have you called her?"),
    ("A", "Three times. She isn't answering."),
    ("B", "She may have left her phone at home. She's always forgetting it."),
    ("A", "I'm getting anxious. She was really upset yesterday after her exam."),
    ("B", "Was she? She seemed quite cheerful when I spoke to her."),
    ("A", "She must have been pretending. She told me she was disappointed with herself."),
    ("B", "Wait, I've got a message from her sister. Oh! Emily's sitting in the restaurant on Green Street."),
    ("A", "Green Street? But we're on Park Street! I must have sent her the wrong address."),
    ("B", "Well, at least she's safe. Come on, it's only five minutes away."),
   ],
   "questions": [
    ("Why can't Emily have missed the bus?", ["She was seen at the bus stop", "She has a car", "She lives nearby", "The buses aren't running"], "\"I saw her at the bus stop at seven.\""),
    ("How did Emily feel after her exam?", ["Disappointed", "Proud", "Relieved", "Confused"], "\"She told me she was disappointed with herself.\""),
    ("Who sent the message?", ["Emily's sister", "Emily", "The restaurant", "Emily's teacher"], "\"I've got a message from her sister\""),
    ("What was the real problem?", ["Emily was given the wrong address", "Emily was stuck in traffic", "Emily forgot about the dinner", "Emily was ill"], "\"I must have sent her the wrong address.\""),
    ("The two restaurants are far from each other.", LF, "\"it's only five minutes away\""),
   ],
  },
 },
 "int-15": {
  "reading": {
   "title": "Two bakeries, two strategies",
   "text": (
    "In 2015 two friends, Olim and Victor, finished the same business course and opened bakeries in the same city. "
    "Although they started with similar investments, their companies could not be more different today.\n\n"
    "Olim wanted to grow fast. He borrowed money from a bank and opened six shops in three years. His prices were lower than those of his competitors, "
    "and revenue rose quickly. Victor, on the other hand, kept a single shop. He used expensive local flour, trained his staff for months "
    "and charged almost twice as much for a loaf.\n\n"
    "For a while Olim seemed to be the winner. However, in 2021 the price of flour increased sharply. Despite his high sales, "
    "Olim was making very little profit on each loaf, so the rise hit him hard. He had to close four shops in order to pay his debts. "
    "Victor's costs went up too, whereas his customers, who were used to paying more, hardly noticed the new prices.\n\n"
    "Does this mean that small is always better? Not according to Olim. \"I made mistakes, but I don't regret growing,\" he says. "
    "\"In spite of everything, I still employ more people than Victor, and I have learned how to survive a crisis.\" "
    "Victor admits that his own strategy has a weakness. \"If I get ill, the business stops,\" he says.\n\n"
    "The two men are still friends. They are now discussing a plan to sell Victor's bread in Olim's shops."
   ),
   "questions": [
    ("How did Olim attract customers?", ["With low prices", "With expensive flour", "With well-trained staff", "With advertising"], "\"His prices were lower than those of his competitors\""),
    ("Why did the rise in flour prices hurt Olim so much?", ["He made little profit on each loaf", "He had very low sales", "He had no customers", "He used local flour"], "\"Olim was making very little profit on each loaf\""),
    ("Victor had more money than Olim at the beginning.", F, "\"they started with similar investments\""),
    ("Olim still has more employees than Victor.", T, "\"I still employ more people than Victor\""),
    ("Victor is planning to open a second shop.", NG, "Reja — nonini Olimning do'konlarida sotish; ikkinchi do'kon haqida gap yo'q."),
   ],
  },
  "listening": {
   "title": "Should we sell online?",
   "lines": [
    ("A", "Thanks for coming, Diana. We need to decide about the online shop."),
    ("B", "Well, I think we should do it. Our competitors started selling online two years ago, whereas we still depend on one shop."),
    ("A", "I agree that demand is growing. However, the website will cost ten thousand dollars."),
    ("B", "That's true, but despite the cost, we'd have the money back within a year."),
    ("A", "Are you sure? What about delivery?"),
    ("B", "I've spoken to a delivery firm. They charge four dollars for each order."),
    ("A", "Although that sounds cheap, it would take most of our profit on small orders."),
    ("B", "Then let's only offer free delivery for orders over fifty dollars."),
    ("A", "That makes sense. And who would pack the boxes? Everyone's busy already."),
    ("B", "We could hire a student for three afternoons a week."),
    ("A", "All right. Let's try it for six months, and look at the sales figures in July."),
    ("B", "Great. I'll contact the web designer tomorrow."),
   ],
   "questions": [
    ("Why does Diana want to sell online?", ["Competitors are already doing it", "The shop is closing", "The rent is too high", "The staff prefer it"], "\"Our competitors started selling online two years ago\""),
    ("How much will the website cost?", ["$10,000", "$4,000", "$5,000", "$50,000"], "\"the website will cost ten thousand dollars\""),
    ("Which orders will have free delivery?", ["Orders over $50", "All orders", "Orders under $50", "Orders over $15"], "\"let's only offer free delivery for orders over fifty dollars\""),
    ("The present staff will pack the boxes.", LF, "\"Everyone's busy already.\" — \"We could hire a student\"."),
    ("What do they decide in the end?", ["To try it for six months", "To wait for a year", "To forget the idea", "To open a second shop"], "\"Let's try it for six months\""),
   ],
  },
 },
 "int-16": {
  "reading": {
   "title": "How students spend their study time",
   "text": (
    "A language school recently analysed how its students prepare for exams. Three hundred people were asked about their study habits, "
    "and their answers were compared with their final scores.\n\n"
    "The first result was not surprising: students who studied more generally had higher scores. However, the trend was not as strong as teachers had expected. "
    "Above fifteen hours a week, extra time made almost no difference. What mattered was how the time was used.\n\n"
    "The most successful group spent about forty per cent of their time on practice tests and, more importantly, on studying their mistakes. "
    "They kept a list of errors, divided it into types, such as articles, tenses or spelling, and checked the list before each new test. "
    "In contrast, the least successful group spent most of their time watching videos about exam tips. "
    "Only one in ten of them ever looked at a test again after they had seen the score.\n\n"
    "The report also looked at what happens during the exam itself. Many students lost marks because they did not read the instructions. "
    "A typical example was writing three words when the task allowed only two. Others spent too long on one difficult question "
    "and left the final section empty, although there is no penalty for a wrong answer.\n\n"
    "The school has drawn a clear conclusion. From this autumn, every practice test will be followed by a lesson in which no new material is taught. "
    "Students will simply find out why they were wrong."
   ),
   "questions": [
    ("What was surprising for the teachers?", ["Extra study time helped less than expected", "Students studied very little", "Videos were very useful", "Scores fell after practice tests"], "\"the trend was not as strong as teachers had expected\""),
    ("What did the most successful students do?", ["They analysed their mistakes", "They watched videos with tips", "They studied over thirty hours a week", "They avoided practice tests"], "\"They kept a list of errors, divided it into types\""),
    ("Students lose marks in this exam for wrong answers.", F, "\"there is no penalty for a wrong answer\" — shuning uchun hech bir savolni bo'sh qoldirmang."),
    ("Women had higher scores than men.", NG, "Matnda ayollar va erkaklar natijalari solishtirilmagan."),
    ("New material will not be taught in the lesson after a practice test.", T, "\"a lesson in which no new material is taught\""),
   ],
  },
  "listening": {
   "title": "One week before the exam",
   "lines": [
    ("A", "Hi, Farid. Your exam's next Saturday, isn't it? How are you feeling?"),
    ("B", "Nervous. I did a practice test yesterday and got six. I need six and a half."),
    ("A", "That's close. Which section was the weakest?"),
    ("B", "Writing. My ideas are fine, but I make a lot of mistakes with articles."),
    ("A", "Have you analysed them?"),
    ("B", "Yes. Out of twenty errors, twelve were articles and five were verb tenses."),
    ("A", "That's useful. So leave five minutes at the end and check only those two things."),
    ("B", "Good idea. I usually run out of time, though. I spend too long on Task One."),
    ("A", "Remember that Task Two is worth twice as much. Spend twenty minutes on Task One and no more."),
    ("B", "Should I do a practice test every day this week?"),
    ("A", "No, two are enough. Do one on Monday and one on Wednesday, and rest on Friday."),
    ("B", "Rest? The day before the exam?"),
    ("A", "Absolutely. A tired brain makes more mistakes."),
   ],
   "questions": [
    ("What score does Farid need?", ["6.5", "6", "7", "5.5"], "\"I need six and a half.\""),
    ("What is his most common mistake?", ["Articles", "Verb tenses", "Spelling", "Word order"], "\"Out of twenty errors, twelve were articles and five were verb tenses.\""),
    ("How long should he spend on Task One?", ["20 minutes", "5 minutes", "40 minutes", "12 minutes"], "\"Spend twenty minutes on Task One and no more.\""),
    ("Task One is worth more than Task Two.", LF, "\"Task Two is worth twice as much\""),
    ("What should Farid do on Friday?", ["Rest", "Take a practice test", "Check his articles", "Write an essay"], "\"rest on Friday\""),
   ],
  },
 },
}
