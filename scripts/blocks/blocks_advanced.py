# Advanced (C1) bloklari: Reading va Listening. make_block_practice.py o'qiydi.
# Har savolda to'g'ri javob birinchi. Reading'da True / False / Not given, Listening'da True / False.
# Izohdagi qo'shtirnoq ichidagi inglizcha parcha matnda aynan bo'lishi shart (generator tekshiradi).
# To'g'ri variant doim eng uzuni bo'lib qolmasin.
T = ["True", "False", "Not given"]
F = ["False", "True", "Not given"]
NG = ["Not given", "True", "False"]
LT = ["True", "False"]
LF = ["False", "True"]

BLOCKS = {
 "adv-01": {
  "reading": {
   "title": "In defence of changing your mind",
   "text": (
    "Rarely do we admire people who change their minds. A politician who revises a policy is accused of weakness, and a columnist who admits an error "
    "is mocked for years. Yet if we value evidence at all, we ought to regard a change of opinion as an achievement rather than an embarrassment.\n\n"
    "Critics of this view contend that consistency is the basis of trust. Were leaders to alter their position every week, they argue, "
    "nobody would know what they stood for. This objection deserves to be taken seriously, and I concede that there is something unattractive "
    "about a person whose opinions follow the latest poll. But the argument confuses two very different things. "
    "To change your mind because the crowd has moved is cowardice; to change it because the facts have is simply honesty.\n\n"
    "Not only does stubbornness lead to bad decisions, but it also damages the quality of public debate. When nobody can afford to be wrong, "
    "nobody asks a real question. Discussions turn into performances in which each side repeats its claims more loudly. "
    "Only when someone says \"I hadn't thought of that\" does a conversation actually begin.\n\n"
    "Some schools have started to respond to this problem. In one programme, pupils must defend a position for ten minutes "
    "and then, without warning, argue the opposite. Teachers report that hardly had the exercise been introduced when the tone of ordinary lessons began to change: "
    "pupils interrupted less and quoted each other more accurately.\n\n"
    "Such evidence is, admittedly, limited. A pleasant classroom is not a parliament, and no one has yet shown that the effect survives into adult life. "
    "Nevertheless, the principle seems to me sound. Under no circumstances should we demand that people never be wrong. "
    "What we should demand is that they notice."
   ),
   "questions": [
    ("What is the writer's main claim?", ["Changing your mind for good reasons is admirable", "Consistent leaders are always more honest than others", "Public opinion should guide the decisions of politicians", "Schools ought to teach pupils to win every argument"], "\"we ought to regard a change of opinion as an achievement rather than an embarrassment\""),
    ("How does the writer respond to the critics' argument about trust?", ["By accepting part of it and then drawing a distinction", "By showing that the facts behind it are completely false", "By ignoring it and moving on to a different subject", "By agreeing with it fully and changing position"], "Avval qisman tan oladi (\"I concede that there is something unattractive\"), keyin farqlaydi: \"the argument confuses two very different things\"."),
    ("The writer thinks following the crowd is a form of honesty.", F, "\"To change your mind because the crowd has moved is cowardice\""),
    ("Pupils in the programme got better exam results.", NG, "Faqat dars muhiti haqida aytilgan: kamroq gap bo'lishgan, aniqroq iqtibos keltirishgan. Imtihon natijalari yo'q."),
    ("The writer admits that the evidence from schools is limited.", T, "\"Such evidence is, admittedly, limited.\""),
   ],
  },
  "listening": {
   "title": "Feedback on an essay",
   "lines": [
    ("A", "Thanks for seeing me, Doctor Hughes. I was a bit surprised by my mark."),
    ("B", "I thought you might be. Let me say first that seldom do I read an essay with such careful research."),
    ("A", "Thank you. So what went wrong?"),
    ("B", "I couldn't tell what you thought. You summarised eleven authors, but your own position only appeared in the last sentence."),
    ("A", "I was trying to be objective. I didn't want to sound arrogant."),
    ("B", "Being objective doesn't mean being absent. You can assert something and still acknowledge the other side."),
    ("A", "So should I have put my claim in the introduction?"),
    ("B", "Yes, and then used each paragraph to support it. You also left out the strongest objection, the question of cost."),
    ("A", "I left it out because I couldn't answer it."),
    ("B", "Then say so! An examiner will respect a limitation that you admit far more than one that you hide."),
    ("A", "I see. Would it be possible to rewrite it?"),
    ("B", "I can't change this mark, I'm afraid, but bring me a new plan on Monday and we'll use it for your final paper."),
   ],
   "questions": [
    ("What did the tutor like about the essay?", ["The research", "The introduction", "The conclusion", "The objectivity"], "\"seldom do I read an essay with such careful research\""),
    ("What was the main weakness?", ["The student's own position was unclear", "Too few authors had been mentioned in it", "The essay was much longer than allowed", "The sources were old and unreliable"], "\"I couldn't tell what you thought.\""),
    ("Why did the student leave out the question of cost?", ["She had no answer to it", "She thought it was irrelevant", "She ran out of time", "Her tutor had told her to"], "\"I left it out because I couldn't answer it.\""),
    ("The tutor believes writers should hide the limits of their argument.", LF, "\"An examiner will respect a limitation that you admit far more than one that you hide.\""),
    ("The student's mark for this essay will stay the same.", LT, "\"I can't change this mark, I'm afraid\""),
   ],
  },
 },
 "adv-02": {
  "reading": {
   "title": "The doctor who drank his experiment",
   "text": (
    "For most of the twentieth century, stomach ulcers were believed to be caused by stress and spicy food. Patients were told to rest, "
    "were given drugs to reduce acid and, in serious cases, were operated on. Since the stomach was thought to be far too acidic for bacteria, "
    "the possibility of an infection was hardly considered.\n\n"
    "In 1979 the Australian pathologist Robin Warren noticed curved bacteria in samples taken from patients' stomachs. Few of his colleagues were interested. "
    "He was joined two years later by Barry Marshall, a young doctor, and together they found that the bacterium, later named Helicobacter pylori, "
    "was present in almost all patients with a certain type of ulcer.\n\n"
    "The discovery was met with scepticism. The presence of bacteria, it was pointed out, did not prove that they were the cause; "
    "they might simply have been attracted by damaged tissue. What was needed was a demonstration that a healthy person could be made ill, "
    "and attempts to infect laboratory animals had failed.\n\n"
    "In 1984 Marshall took matters into his own hands. Having had his own stomach examined and found healthy, he drank a liquid containing the bacteria. "
    "Within days he was suffering from nausea, and further examination revealed severe inflammation. He had not developed an ulcer, "
    "but the link between the infection and the disease of the stomach lining had been established.\n\n"
    "Acceptance was still slow. It was not until the 1990s that the treatment of ulcers with antibiotics came to be widely recommended. "
    "In 2005 the two men were awarded the Nobel Prize.\n\n"
    "The story is often presented as the victory of a lone genius over a foolish establishment. That interpretation is tempting but misleading. "
    "The doubts of other scientists were reasonable, and it was the replication of the results by independent teams, "
    "rather than one dramatic gesture, that finally settled the question."
   ),
   "questions": [
    ("Why was infection not considered as a cause of ulcers?", ["The stomach was thought too acidic for bacteria", "Antibiotics had already been tried without any success", "Nobody had ever taken samples from patients' stomachs", "Doctors were afraid of infecting healthy patients"], "\"the stomach was thought to be far too acidic for bacteria\""),
    ("What objection did other scientists raise?", ["The bacteria might be a result, not a cause", "The bacteria had been seen by only one person", "The samples had been mixed up in the laboratory", "The patients had all eaten the same spicy food"], "\"they might simply have been attracted by damaged tissue\""),
    ("Marshall developed an ulcer after drinking the bacteria.", F, "\"He had not developed an ulcer\" — yallig'lanish bo'lgan, yara emas."),
    ("Warren advised Marshall not to drink the liquid.", NG, "Warrenning bu tajribaga munosabati matnda aytilmagan."),
    ("The writer thinks the scientists' doubts were reasonable.", T, "\"The doubts of other scientists were reasonable\""),
   ],
  },
  "listening": {
   "title": "A result nobody can repeat",
   "lines": [
    ("A", "With me is Professor Nadia Osman, who leads a project on replication. Professor, what does that word mean?"),
    ("B", "It's the repetition of an experiment by a different team. If the result is genuine, it should be found again."),
    ("A", "And is it?"),
    ("B", "Less often than we'd like. We've repeated forty published studies, and the original result was confirmed in only twenty-two."),
    ("A", "So the other eighteen teams were cheating?"),
    ("B", "Not at all. In most cases the samples had simply been too small. Chance can look very much like a discovery."),
    ("A", "Why isn't this noticed before publication?"),
    ("B", "Articles are checked by peer reviewers, but reviewers are unpaid and are rarely given the raw data."),
    ("A", "What's the solution?"),
    ("B", "I'd like to see every hypothesis registered in advance, so that it can't be adjusted once the results are known."),
    ("A", "Wouldn't that slow science down?"),
    ("B", "Slightly. But a great deal more time is being wasted on ideas that were never true in the first place."),
   ],
   "questions": [
    ("How many of the forty results were confirmed?", ["22", "18", "40", "12"], "\"the original result was confirmed in only twenty-two\" — 18 tasi tasdiqlanmagan."),
    ("According to the professor, why did most of the other studies fail?", ["The samples were too small", "The scientists were dishonest", "The equipment was out of date", "The reviewers were too strict"], "\"the samples had simply been too small\""),
    ("What are reviewers rarely given?", ["The raw data", "Enough time", "The final article", "The authors' names"], "\"are rarely given the raw data\""),
    ("What does the professor want scientists to do?", ["Register each hypothesis in advance", "Publish their results more quickly", "Pay reviewers for every article", "Repeat all their own experiments"], "\"I'd like to see every hypothesis registered in advance\""),
    ("She believes her proposal would waste more time than it saves.", LF, "\"Slightly. But a great deal more time is being wasted on ideas that were never true\""),
   ],
  },
 },
 "adv-03": {
  "reading": {
   "title": "The same coffee everywhere?",
   "text": (
    "Walk through the centre of almost any large city and you will pass the same clothing stores, the same fast food and the same coffee. "
    "It is this sameness that critics of globalisation find most depressing. Local identity, they warn, is being replaced by a single commercial culture.\n\n"
    "What they tend to overlook is what people actually do with the things they import. When American hamburger chains expanded into Asia, "
    "it was not the menu alone that changed. Anthropologists who studied customers in several East Asian cities in the 1990s found that pupils were using the restaurants "
    "as places to do their homework, sitting for hours over a single drink. A business built on speed had been turned into something closer to a youth club.\n\n"
    "Nor is the traffic all in one direction. It was Korean television dramas, not Hollywood, that sent a generation of viewers to language classes. "
    "Yoga, sushi and Brazilian martial arts have all travelled the world without the support of an army or an empire.\n\n"
    "None of this means that globalisation is harmless. What should worry us is not the coffee but the contract behind it. "
    "Multinational corporations can move production wherever wages are lowest, and governments which compete for investment are often reluctant to protect their workers. "
    "The farmer who grows the beans usually receives only a small part of the price that is paid in the cafe.\n\n"
    "All too often, then, the debate is about the wrong subject. Cultures have always borrowed from one another, and the traditions we defend as pure "
    "are frequently the result of earlier exchanges: there were no tomatoes in Italy before the sixteenth century. "
    "What matters is not where a custom comes from, but who profits from it, and on what terms."
   ),
   "questions": [
    ("What point does the hamburger example support?", ["People adapt what they import to their own needs", "Foreign restaurants always destroy local businesses", "Asian pupils prefer American food to local dishes", "Fast food chains were designed as meeting places"], "\"A business built on speed had been turned into something closer to a youth club.\""),
    ("What worries the writer most about globalisation?", ["Its economic conditions", "The loss of local dishes", "The power of television", "The spread of English"], "\"What should worry us is not the coffee but the contract behind it.\""),
    ("Korean dramas encouraged people to study a language.", T, "\"sent a generation of viewers to language classes\""),
    ("Coffee farmers earn less today than they did in the 1990s.", NG, "Fermerning ulushi kichikligi aytilgan, lekin vaqt bo'yicha solishtirish yo'q."),
    ("The writer believes that most traditions have a single pure origin.", F, "\"the traditions we defend as pure are frequently the result of earlier exchanges\""),
   ],
  },
  "listening": {
   "title": "Should we sell the franchise?",
   "lines": [
    ("A", "Have you read the offer, Kamola? They want to open forty of our tea houses abroad."),
    ("B", "I have, and it's not the money that bothers me. It's a generous offer."),
    ("A", "Then what is it?"),
    ("B", "What worries me is clause nine. It's the international partner who would choose the menu and the design."),
    ("A", "They know their markets better than we do, though."),
    ("B", "Perhaps. But the reason people come to us is that everything's made by hand. All they'd be buying is our name."),
    ("A", "So you want to refuse?"),
    ("B", "No, what I'd suggest is a smaller start. Five tea houses, with managers who have been trained here in Bukhara."),
    ("A", "They won't like it. It was speed that attracted them in the first place."),
    ("B", "Then let's give them something in return. We could accept a lower fee for the first two years."),
    ("A", "That might work. The person we need to convince is their director, and she's flying in on Thursday."),
    ("B", "Good. The first thing I'll do is take her to the workshop, before anyone mentions a contract."),
   ],
   "questions": [
    ("What concerns Kamola about the offer?", ["Who would control the menu and design", "The amount of money they would receive", "The distance between the two countries", "The number of staff they would need"], "\"What worries me is clause nine.\" — menyu va dizaynni hamkor tanlaydi."),
    ("What does she propose?", ["Starting with five tea houses", "Refusing the offer completely", "Opening forty tea houses at once", "Selling the workshop in Bukhara"], "\"Five tea houses, with managers who have been trained here in Bukhara.\""),
    ("What attracted the foreign partner?", ["Speed", "The low fee", "The workshop", "The design"], "\"It was speed that attracted them in the first place.\""),
    ("What could they offer in return?", ["A lower fee for two years", "A free training course", "A longer contract", "A new name"], "\"We could accept a lower fee for the first two years.\""),
    ("Kamola wants to discuss the contract with the director before anything else.", LF, "Avval ustaxonaga olib boradi: \"before anyone mentions a contract\"."),
   ],
  },
 },
 "adv-04": {
  "reading": {
   "title": "Who is responsible when the machine is wrong?",
   "text": (
    "Imagine that a hospital uses an algorithm to decide which patients should be seen first. One night it places a young woman at the end of the queue, "
    "and her condition becomes critical. Had a nurse made the same decision, we would know whom to question. But who is accountable now: "
    "the programmers, the hospital, or the doctor who trusted the screen?\n\n"
    "Those who support automated decisions point out that human beings are hardly a perfect standard. Doctors get tired, judges have prejudices, "
    "and employers prefer candidates who resemble themselves. A machine, at least, does not need sleep. If hospitals had relied only on human judgement, "
    "they argue, many patients who are healthy today would not have been diagnosed in time.\n\n"
    "The difficulty is that algorithms learn from the past. If an employer had not favoured men for thirty years, a system trained on that employer's records "
    "would not now be recommending them. Bias of this kind is hard to detect, because it arrives looking like mathematics. "
    "Moreover, a prejudiced manager affects one office; a prejudiced program can affect a million applications in an afternoon.\n\n"
    "Transparency is often proposed as the answer, and it is certainly necessary. People should be told when a decision about them has been made by a machine, "
    "and they should be able to ask why. Yet transparency by itself is not enough. A page of code explains nothing to a patient, "
    "and some modern systems cannot be fully explained even by those who built them.\n\n"
    "A more practical principle might be this: whoever benefits from the decision should answer for it. If a bank were legally responsible for every unfair refusal "
    "its software makes, it would have tested that software far more carefully. Responsibility cannot be handed over to a machine, "
    "for the simple reason that a machine has nothing to lose."
   ),
   "questions": [
    ("What argument is given in favour of automated decisions?", ["Humans are unreliable too", "Machines are cheaper to run", "Algorithms explain themselves", "Patients prefer computers"], "\"human beings are hardly a perfect standard\""),
    ("Why might a recruitment system favour men?", ["It was trained on biased records", "Its programmers intended it to", "Men send more applications", "The law allows it to do so"], "\"algorithms learn from the past\" — eski, tarafkash ma'lumotdan o'rgangan."),
    ("The writer thinks transparency alone will solve the problem.", F, "\"transparency by itself is not enough\""),
    ("Some systems cannot be completely explained by their creators.", T, "\"cannot be fully explained even by those who built them\""),
    ("Banks are already legally responsible for their software's mistakes in most countries.", NG, "Muallif faqat faraz qiladi (\"If a bank were legally responsible\"); amaldagi qonunlar haqida ma'lumot yo'q."),
   ],
  },
  "listening": {
   "title": "Cameras in the classroom",
   "lines": [
    ("A", "So the school wants to install cameras that measure whether pupils are paying attention. What do you make of it, Daniel?"),
    ("B", "I'm uneasy. If they'd asked the parents first, I wouldn't be so angry now."),
    ("A", "To be fair, they did send a letter in September."),
    ("B", "One line on page four! That's hardly consent."),
    ("A", "True. But suppose it works. If my maths teacher had known that I was lost, I might be an engineer today."),
    ("B", "A good teacher notices that without software. And a child who's looking out of the window may be thinking hard."),
    ("A", "That's a fair point. What happens to the data?"),
    ("B", "That's my biggest worry. It's kept for seven years by a private company."),
    ("A", "Seven years? I didn't realise that. Is it anonymous, at least?"),
    ("B", "No. Every recording is linked to a name."),
    ("A", "In that case I'd support a trial only if the data were deleted at the end of each week."),
    ("B", "I could live with that. Shall we write to the head teacher together?"),
   ],
   "questions": [
    ("Why is Daniel angry?", ["Parents were not properly asked", "His child's marks have dropped", "The cameras are very expensive", "The teachers are against the plan"], "\"If they'd asked the parents first, I wouldn't be so angry now.\""),
    ("What does the first speaker suggest about her own past?", ["She needed more help with maths", "She became a successful engineer", "She disliked all of her teachers", "She was watched too closely"], "\"If my maths teacher had known that I was lost, I might be an engineer today.\" — demak, muhandis bo'lmagan."),
    ("What is Daniel's biggest worry?", ["What happens to the data", "The price of the software", "The position of the cameras", "The reaction of the pupils"], "\"That's my biggest worry. It's kept for seven years by a private company.\""),
    ("The recordings are anonymous.", LF, "\"Every recording is linked to a name.\""),
    ("They agree on a condition for a trial.", LT, "\"only if the data were deleted at the end of each week\" — \"I could live with that.\""),
   ],
  },
 },
 "adv-05": {
  "reading": {
   "title": "Does speaking two languages change the brain?",
   "text": (
    "For much of the last century, parents were advised not to raise their children with two languages, since this was believed to cause confusion. "
    "More recently the opposite claim has become popular: bilingual children, we are told, are more intelligent, more creative and better at concentrating. "
    "The truth appears to be rather less dramatic than either version.\n\n"
    "The fear of confusion seems to have been largely unfounded. Bilingual children do tend to know slightly fewer words in each language "
    "than children who speak only one, but when both vocabularies are added together, the difference usually disappears. "
    "Mixing two languages in one sentence, which worries many parents, is generally regarded by linguists as a sign of skill rather than of failure.\n\n"
    "The supposed advantages are harder to assess. Several early studies suggested that people who constantly switch between languages "
    "are better at ignoring irrelevant information. However, a number of larger studies have since failed to find this effect, "
    "and it could be argued that the early results were influenced by other factors, such as education or family income. "
    "It is also possible that positive findings were simply more likely to be published.\n\n"
    "One result that seems somewhat more promising concerns old age. In some hospitals, bilingual patients have been found to develop the symptoms of dementia "
    "several years later, on average, than other patients. This would appear to indicate that using two languages helps the brain to cope with damage, "
    "although not all researchers are convinced.\n\n"
    "Perhaps the question itself is slightly odd. Few people ask whether music makes children better at mathematics before allowing them to sing. "
    "A second language gives access to another set of friends, jokes and stories. That would arguably be a sufficient reason to learn one, "
    "even if it did nothing whatsoever for the brain."
   ),
   "questions": [
    ("What does the writer say about bilingual children's vocabulary?", ["Its total size is usually similar to other children's", "It is always larger in both of the languages", "It is too small for them to succeed at school", "It stops growing when they mix languages"], "\"when both vocabularies are added together, the difference usually disappears\""),
    ("What is the writer's attitude to the claimed advantages?", ["Cautious", "Enthusiastic", "Hostile", "Indifferent"], "Ehtiyotkor: \"The supposed advantages are harder to assess\" va hedging iboralari (seems, could be argued)."),
    ("Linguists see mixing languages as evidence of failure.", F, "\"a sign of skill rather than of failure\""),
    ("Learning a language after the age of sixty prevents dementia.", NG, "Keksalikda til o'rganish haqida gap yo'q; matn ikki tilli bemorlar haqida."),
    ("The writer believes a second language is worth learning even without benefits for the brain.", T, "\"even if it did nothing whatsoever for the brain\""),
   ],
  },
  "listening": {
   "title": "Losing an accent",
   "lines": [
    ("A", "I've been thinking of taking a course to lose my accent. You're a linguist, Paula. Is it worth it?"),
    ("B", "It depends. Do people have trouble understanding you?"),
    ("A", "Not really. But in meetings I tend to feel that I'm taken less seriously."),
    ("B", "You may well be right. There's some evidence that listeners trust an unfamiliar accent slightly less."),
    ("A", "So I should take the course?"),
    ("B", "I wouldn't go that far. Adults rarely lose an accent completely, and those courses can be rather expensive."),
    ("A", "What would you recommend, then?"),
    ("B", "Working on stress and rhythm. They seem to affect understanding more than individual sounds do."),
    ("A", "Interesting. I've spent months on the \"th\" sound!"),
    ("B", "Most people would probably never notice it. Try recording yourself and marking the words you stress."),
    ("A", "And the meetings?"),
    ("B", "It could be argued that the problem there is the listeners, not you. The effect seems to fade once people get used to a voice, so speak early and speak often."),
   ],
   "questions": [
    ("Why does the man want to lose his accent?", ["He feels he is taken less seriously", "People cannot understand what he says", "His manager has asked him to do it", "He wants to become a language teacher"], "\"I tend to feel that I'm taken less seriously\""),
    ("What does Paula say about adults?", ["They rarely lose an accent completely", "They learn sounds faster than children", "They should never take any courses", "They don't notice other people's accents"], "\"Adults rarely lose an accent completely\""),
    ("What should he work on?", ["Stress and rhythm", "The \"th\" sound", "Grammar", "Vocabulary"], "\"Working on stress and rhythm.\""),
    ("Paula thinks most people notice a wrong \"th\" sound.", LF, "\"Most people would probably never notice it.\""),
    ("What is her advice for meetings?", ["To speak early and often", "To speak more slowly", "To prepare written notes", "To let others speak first"], "\"so speak early and speak often\""),
   ],
  },
 },
 "adv-06": {
  "reading": {
   "title": "The promise of the four-day week",
   "text": (
    "Founded in 1998, the software firm Delmar & Cole had always been proud of its long hours. Four years ago, having lost a third of its staff "
    "in a single winter, it tried something radical. Employees would work four days instead of five, receiving the same salary, "
    "on condition that productivity did not fall.\n\n"
    "The first month was chaotic. Meetings continued to fill the calendar, leaving people with even less time for their real work. "
    "Realising that the old habits could not survive, managers limited every meeting to twenty minutes and banned internal email before noon. "
    "By the end of the year, sales had risen slightly, and the number of people resigning had fallen by more than half.\n\n"
    "Encouraged by stories like this, campaigners in several countries are calling for a shorter week for everyone. "
    "Seen from an office, the case looks convincing. Seen from a hospital or a bus depot, it is far less clear. "
    "A nurse cannot look after five days' patients in four by holding shorter meetings. Covering the missing day means recruiting more staff, "
    "and in sectors already suffering from a shortage of labour, there may be nobody to recruit.\n\n"
    "There is also the question of intensity. Interviewed anonymously, a quarter of the firm's employees admitted that the four days had become exhausting. "
    "Having no time to chat, some felt that they hardly knew their colleagues any more. Others, freed from commuting on Fridays, "
    "had simply taken on freelance work, thereby turning a day of rest into a second job.\n\n"
    "Taken together, the evidence suggests that the four-day week is neither a miracle nor a fantasy. Where time is being wasted, "
    "cutting hours can force an organisation to notice. Where it is not, somebody will have to pay the bill."
   ),
   "questions": [
    ("Why did the firm change its working week?", ["Many employees had left", "Sales had fallen sharply", "The government required it", "Salaries had become too high"], "\"having lost a third of its staff in a single winter\""),
    ("Why was the first month difficult?", ["There were still too many meetings", "Employees were paid less than before", "Managers refused to support the plan", "Customers complained about the service"], "\"Meetings continued to fill the calendar, leaving people with even less time\""),
    ("The writer thinks the system would suit hospitals as easily as offices.", F, "\"A nurse cannot look after five days' patients in four by holding shorter meetings.\""),
    ("Some employees used the free day to do other paid work.", T, "\"had simply taken on freelance work\""),
    ("The firm is planning to return to a five-day week.", NG, "Firmaning kelajakdagi rejalari haqida matnda hech narsa deyilmagan."),
   ],
  },
  "listening": {
   "title": "Going freelance",
   "lines": [
    ("A", "I hear you've handed in your notice, Marcus. Are you really going freelance?"),
    ("B", "Yes. Having spent twelve years in the same office, I felt it was now or never."),
    ("A", "Aren't you worried about losing a regular income?"),
    ("B", "A little. But having saved six months' salary, I can survive a slow start."),
    ("A", "And your pension? The company won't be paying into it any more."),
    ("B", "That's the part I hadn't considered until my sister, being an accountant, explained it to me."),
    ("A", "So what are you going to do about it?"),
    ("B", "I'll put aside fifteen per cent of whatever I earn. Not knowing how much that'll be is the strange part."),
    ("A", "Do you have any clients yet?"),
    ("B", "Two. One of them is my present employer, believe it or not! They've offered me a contract for two days a week."),
    ("A", "So you'll be doing the same job, only without paid holidays?"),
    ("B", "Put like that, it sounds foolish! But I'll be choosing my own projects, and that's worth a lot to me."),
   ],
   "questions": [
    ("How will Marcus survive a slow start?", ["He has saved some money", "His sister will support him", "He will work in the evenings", "He has taken out a bank loan"], "\"having saved six months' salary, I can survive a slow start\""),
    ("Who told him about the pension problem?", ["His sister", "His employer", "His client", "His friend"], "\"until my sister, being an accountant, explained it to me\""),
    ("How much does he plan to put aside?", ["15 per cent", "50 per cent", "12 per cent", "6 per cent"], "\"I'll put aside fifteen per cent of whatever I earn.\""),
    ("His present employer wants to keep working with him.", LT, "\"They've offered me a contract for two days a week.\""),
    ("What does Marcus value most about the change?", ["Choosing his own projects", "Earning a higher income", "Having paid holidays", "Working fewer hours"], "\"I'll be choosing my own projects, and that's worth a lot to me\""),
   ],
  },
 },
 "adv-07": {
  "reading": {
   "title": "The cheapest medicine",
   "text": (
    "When politicians talk about healthcare, they would rather talk about hospitals. A new hospital can be photographed and opened with a pair of scissors. "
    "Prevention, by contrast, is invisible: nobody ever thanks a minister for the heart attack they did not have.\n\n"
    "This helps to explain why, in many countries, only a small share of the health budget is spent on preventing disease. "
    "Yet chronic conditions such as diabetes and heart disease account for most of the cost of modern medicine, and a large proportion of cases "
    "need never have developed. A patient who loses a foot to diabetes should have been offered advice, tests and cheap tablets ten years earlier. "
    "By the time the surgeon is called, the system has already failed.\n\n"
    "The town of Eastbrook decided to act on this idea. Instead of building a second clinic, the council hired forty health workers, "
    "most of them local people without medical degrees, to visit elderly residents at home. They checked blood pressure, "
    "made sure that prescriptions were being taken, and often just listened. After three years, emergency admissions among the over-seventies had dropped by a fifth.\n\n"
    "It would be wrong to conclude that prevention always saves money. Some screening programmes cost more than the illnesses they discover, "
    "and people who live longer will eventually need care for something else. Critics of the Eastbrook scheme also note that the winters in question were unusually mild, "
    "so the fall in admissions might have happened anyway.\n\n"
    "But to judge prevention by savings alone may be to miss the point. We do not ask a surgeon to prove that an operation is profitable. "
    "The purpose of a health system is health, and if an extra ten years of good life can be bought at a reasonable price, "
    "we ought to have bought it long ago."
   ),
   "questions": [
    ("Why do politicians prefer to talk about hospitals?", ["Their results can be seen", "They are cheaper to run", "They prevent more disease", "Doctors demand more of them"], "\"A new hospital can be photographed\" — profilaktika esa \"is invisible\"."),
    ("Who were most of the Eastbrook health workers?", ["Local people without medical degrees", "Retired doctors from other towns", "Nurses from the existing clinic", "Medical students in their final year"], "\"most of them local people without medical degrees\""),
    ("Prevention is always cheaper than treatment, according to the writer.", F, "\"It would be wrong to conclude that prevention always saves money.\""),
    ("The weather may have affected the results in Eastbrook.", T, "\"the winters in question were unusually mild, so the fall in admissions might have happened anyway\""),
    ("Eastbrook has now decided to build a second clinic.", NG, "Klinika o'rniga xodimlar yollangan; keyingi qarorlar haqida ma'lumot yo'q."),
   ],
  },
  "listening": {
   "title": "A complaint at the clinic",
   "lines": [
    ("A", "Good morning, Mrs Grant. I understand you'd like to make a complaint."),
    ("B", "I'd rather call it a suggestion. My father waited four hours here on Tuesday, and he needn't have come at all."),
    ("A", "I'm sorry to hear that. What happened?"),
    ("B", "His test results weren't ready. Somebody could have phoned him. He's eighty-three, and he'd taken two buses."),
    ("A", "You're quite right. He ought to have been sent a message the evening before."),
    ("B", "He doesn't use a mobile phone. That's written in his file."),
    ("A", "Then we should have called his home number. Was the doctor helpful, at least?"),
    ("B", "She was excellent. She needn't have apologised, because it wasn't her fault, but she did."),
    ("A", "I'm glad. Would you like us to arrange a home visit for the results?"),
    ("B", "He'd rather come in, actually. He enjoys the trip when there's a point to it."),
    ("A", "In that case I'll ring him myself as soon as the results arrive. It should be Friday."),
    ("B", "Thank you. And perhaps you might put a note at reception, so that it doesn't happen to somebody else."),
   ],
   "questions": [
    ("Why was the father's visit unnecessary?", ["His results weren't ready", "The doctor was on holiday", "He had come on the wrong day", "The clinic had already closed"], "\"he needn't have come at all\" — \"His test results weren't ready.\""),
    ("Why wouldn't a text message have reached him?", ["He doesn't use a mobile phone", "His number had been changed", "He can't read small letters", "The system wasn't working"], "\"He doesn't use a mobile phone.\""),
    ("Mrs Grant blames the doctor.", LF, "\"it wasn't her fault\""),
    ("How would the father prefer to get the results?", ["By coming to the clinic", "By a home visit", "By telephone", "By post"], "\"He'd rather come in, actually.\""),
    ("What does Mrs Grant ask for at the end?", ["A note at reception", "A letter of apology", "A different doctor", "A refund for the bus"], "\"perhaps you might put a note at reception\""),
   ],
  },
 },
 "adv-08": {
  "reading": {
   "title": "Review: \"Rooms Without Doors\"",
   "text": (
    "It is easy to be put off by the publicity surrounding Leyla Moran's new exhibition. We have been told that it is groundbreaking, "
    "that it pushes the boundaries of the genre and that tickets are selling like hot cakes. I arrived, I confess, hoping to dislike it.\n\n"
    "The first gallery did little to change my mood. Six huge canvases, each painted a slightly different grey, are said to explore the theme of memory. "
    "They may well do so, but they leave the viewer to do all the work. Moran has a keen eye for colour, as her early landscapes proved, "
    "and it is a pity to see such a gift kept under lock and key.\n\n"
    "Then you turn a corner, and the exhibition comes to life. The installation that gives the show its title consists of nine full-size rooms "
    "built from old wooden doors. Every door was collected from a house that was about to be demolished, and each still bears its traces: "
    "a child's height marked in pencil, a lock that has been changed too often. You can walk through the rooms, but you can never close anything behind you. "
    "The effect is deeply moving, and it caught me completely off guard.\n\n"
    "What makes the piece a masterpiece, if I may use a word I normally avoid, is its restraint. There is no music and no explanatory text. "
    "A lesser artist would have added both. Moran trusts her material, and the material speaks volumes.\n\n"
    "The final gallery, a collection of small portraits, is something of a mixed bag. Two or three are outstanding; the rest feel unfinished. "
    "But by then it hardly matters. Go for the doors, and give yourself at least an hour. "
    "I went back the following morning, and this time I paid for my own ticket."
   ),
   "questions": [
    ("What was the critic's attitude before seeing the exhibition?", ["Sceptical", "Excited", "Neutral", "Nostalgic"], "\"I arrived, I confess, hoping to dislike it.\""),
    ("What does the critic think of the grey paintings?", ["They demand too much of the viewer", "They are the best part of the show", "They are too similar to her landscapes", "They contain too many bright colours"], "\"they leave the viewer to do all the work\""),
    ("What does the critic admire most about the installation?", ["Its restraint", "Its music", "Its size", "Its colours"], "\"What makes the piece a masterpiece, if I may use a word I normally avoid, is its restraint.\""),
    ("The critic was impressed by only a few of the portraits.", T, "\"something of a mixed bag\" — faqat ikki-uchtasi zo'r."),
    ("The doors were collected from several different countries.", NG, "Eshiklar buziladigan uylardan olingan, lekin qaysi mamlakatdan ekani aytilmagan."),
   ],
  },
  "listening": {
   "title": "Two opinions of a sculpture",
   "lines": [
    ("A", "Well, the new sculpture in the square has certainly caused a stir. What do you make of it, Irina?"),
    ("B", "It grew on me. The first time I saw it, I thought it was an eyesore."),
    ("A", "I still do! It sticks out like a sore thumb next to the old library."),
    ("B", "I think that's the point. It's meant to draw attention to how the square has changed."),
    ("A", "Then it should've been explained. I had to look it up online."),
    ("B", "Fair enough. But look at the technique. The whole thing was made from the old tram rails."),
    ("A", "Really? I had no idea. That does shed new light on it."),
    ("B", "And children love it. They've been climbing on it since day one."),
    ("A", "Is that allowed?"),
    ("B", "The artist insisted on it. She said that art nobody touches is only half finished."),
    ("A", "I'll give her credit for that. It still cost an arm and a leg, though."),
    ("B", "Actually, the council didn't pay a penny. It was a gift from the tram workers' union."),
   ],
   "questions": [
    ("How has Irina's opinion changed?", ["She likes it more than at first", "She likes it less than at first", "It has not changed at all", "She has no opinion any more"], "\"It grew on me.\" — vaqt o'tib yoqib qoldi; avval \"an eyesore\" deb o'ylagan."),
    ("What does the man mean by \"It sticks out like a sore thumb\"?", ["It doesn't fit its surroundings", "It is dangerous for children", "It is painful to look at", "It is too small to notice"], "\"It sticks out like a sore thumb next to the old library.\" — atrofiga mos emas, ko'zga tashlanadi."),
    ("What is the sculpture made of?", ["Old tram rails", "Library shelves", "Local stone", "Wooden doors"], "\"The whole thing was made from the old tram rails.\""),
    ("The artist doesn't want people to touch the sculpture.", LF, "\"art nobody touches is only half finished\""),
    ("Who paid for the sculpture?", ["A union", "The council", "The library", "The artist"], "\"It was a gift from the tram workers' union.\""),
   ],
  },
 },
 "adv-09": {
  "reading": {
   "title": "Report: voter turnout in local elections",
   "text": (
    "Introduction\n"
    "The purpose of this report is to examine the decline in voter turnout in the district of Harwell and to recommend measures to reverse it. "
    "It is based on official records, a survey of 1,200 citizens and interviews with candidates from all four parties.\n\n"
    "Findings\n"
    "Turnout in local elections has fallen from 61 per cent to 38 per cent over the past twenty years. The decline has been steepest among people under thirty, "
    "of whom fewer than one in five voted in the most recent election. Contrary to expectations, this group did not express a lack of interest in politics. "
    "On the contrary, they were more likely than older residents to have signed a petition or attended a protest. "
    "What they doubted was whether the local council had any real power.\n\n"
    "Practical obstacles also played a part. Two thirds of polling stations close at six o'clock, with the result that many people who work in the city "
    "are unable to reach them in time. Furthermore, one in ten respondents did not know that an election was taking place.\n\n"
    "Recommendations\n"
    "In view of these findings, it is recommended, firstly, that polling stations remain open until nine o'clock. "
    "Secondly, the council should publish a short annual statement, in plain language, listing the decisions it has taken and their cost. "
    "Thirdly, a youth assembly should be established and given control over a small but genuine budget.\n\n"
    "The introduction of compulsory voting was also considered. Although such a law would undoubtedly increase turnout, it falls outside the authority of the council. "
    "Moreover, it would conceal the problem rather than solve it.\n\n"
    "Conclusion\n"
    "Citizens have not turned away from democracy; they have turned away from an institution whose work they cannot see. "
    "Provided that the above measures are implemented before the next election, a modest recovery may reasonably be expected."
   ),
   "questions": [
    ("What was surprising about people under thirty?", ["They were politically active in other ways", "They voted more often than older residents", "They had no interest at all in politics", "They trusted the council more than others"], "\"they were more likely than older residents to have signed a petition or attended a protest\""),
    ("Why does the report reject compulsory voting?", ["It would hide the problem", "It would reduce turnout", "It would cost too much", "It is opposed by all parties"], "\"it would conceal the problem rather than solve it\" — bundan tashqari, kengash vakolatida emas."),
    ("Some residents did not know about the election.", T, "\"one in ten respondents did not know that an election was taking place\""),
    ("Most polling stations are open until nine o'clock.", F, "\"Two thirds of polling stations close at six o'clock\" — 21:00 faqat tavsiya."),
    ("A youth assembly has been successful in a neighbouring district.", NG, "Yoshlar assambleyasi tavsiya qilingan, boshqa tuman tajribasi aytilmagan."),
   ],
  },
  "listening": {
   "title": "An interview with a candidate",
   "lines": [
    ("A", "Ms Adler, you're standing for parliament for the first time. Why now?"),
    ("B", "As a lawyer, I've spent fifteen years watching good laws fail because nobody had funded them. I'd like to change that."),
    ("A", "Your opponents maintain that you have no political experience."),
    ("B", "That's accurate. On the other hand, they have a great deal of it, and the hospital is still closed."),
    ("A", "Let's turn to corruption. What precisely would you do?"),
    ("B", "I'd require every public contract above ten thousand dollars to be published online within a week."),
    ("A", "The present minister made a similar promise four years ago."),
    ("B", "He did, and the legislation was passed. Unfortunately, it contained no penalties. Mine would."),
    ("A", "Would you support a rise in taxes?"),
    ("B", "Not in the first two years. After that, it would depend on the state of the economy, and I won't pretend otherwise."),
    ("A", "And if you lose on Sunday?"),
    ("B", "Then I'll go back to my law firm on Monday, and I'll stand again next time."),
   ],
   "questions": [
    ("What was Ms Adler's job before?", ["Lawyer", "Minister", "Doctor", "Journalist"], "\"As a lawyer, I've spent fifteen years watching good laws fail\""),
    ("How does she respond to the criticism about experience?", ["She admits it and criticises her opponents", "She denies it and becomes rather angry", "She changes the subject to the economy", "She promises to take a training course"], "\"That's accurate. On the other hand, they have a great deal of it, and the hospital is still closed.\""),
    ("What was wrong with the minister's law?", ["It contained no penalties", "It was never passed", "It cost too much", "It was kept secret"], "\"Unfortunately, it contained no penalties.\""),
    ("She promises never to raise taxes.", LF, "\"Not in the first two years. After that, it would depend on the state of the economy\""),
    ("If she loses, she will give up politics.", LF, "\"I'll stand again next time\""),
   ],
  },
 },
 "adv-10": {
  "reading": {
   "title": "Paying for the trees we don't cut",
   "text": (
    "Most environmental policies tell people to stop doing something. Costa Rica tried paying them to. In the 1980s the country had one of the highest rates "
    "of deforestation in the world; today more than half of it is covered by forest. Few other tropical countries have achieved as much, "
    "and many would like to know how it was done.\n\n"
    "Part of the answer lies in a law passed in 1996. It banned landowners from clearing natural forest, but it also recognised that a living forest provides services: "
    "it stores carbon, protects water, supports biodiversity and attracts visitors. Owners who look after these services can apply to be paid for doing so. "
    "Much of the money comes from a tax on fossil fuels. Drivers, in effect, pay for trees.\n\n"
    "Economists disagree about how much the payments themselves have achieved. Some believe they were decisive; others do not. "
    "The price of beef had already fallen before the scheme began, making cattle farming less attractive, and tourism was growing quickly. "
    "Certain owners were probably paid to protect forests that they would not have cut down anyway. If so, the money bought less than it seems to have.\n\n"
    "Can the model be copied? Several governments have tried to, with mixed results. The scheme requires clear records of who owns the land, "
    "and in many regions there are none. It also needs an administration that pays on time. Where it does, farmers tend to trust the programme; where it doesn't, they return to the chainsaw.\n\n"
    "There is a moral objection, too. Should people be rewarded for not causing harm? Perhaps not in an ideal world. "
    "But a poor farmer with a valuable tree is being asked to give up income for the benefit of everybody else. "
    "Those who breathe the air might reasonably be expected to share the cost, and in Costa Rica they do."
   ),
   "questions": [
    ("Where does much of the money for the scheme come from?", ["A tax on fossil fuels", "Entrance fees to parks", "The sale of beef", "Foreign charities"], "\"Much of the money comes from a tax on fossil fuels.\""),
    ("Why do some economists doubt the effect of the payments?", ["Other factors were also reducing deforestation", "The payments were too small to be noticed", "The law of 1996 was never actually applied", "The forest has continued to disappear"], "\"The price of beef had already fallen before the scheme began\" va turizm o'sayotgan edi."),
    ("More than half of Costa Rica is covered by forest today.", T, "\"today more than half of it is covered by forest\""),
    ("The model has worked perfectly in every country that has copied it.", F, "\"Several governments have tried to, with mixed results.\""),
    ("Most Costa Rican drivers are in favour of the fuel tax.", NG, "Haydovchilar soliq to'lashi aytilgan, ularning fikri haqida ma'lumot yo'q."),
   ],
  },
  "listening": {
   "title": "Is carbon offsetting a trick?",
   "lines": [
    ("A", "I've just booked my flight, and for nine dollars I can offset the carbon. Should I?"),
    ("B", "You can if you want to. I used to, but I don't any more."),
    ("A", "Why not? They plant trees, don't they?"),
    ("B", "Some companies do. Others just promise not to cut down trees that nobody was going to touch."),
    ("A", "So it's all a trick?"),
    ("B", "I wouldn't say so. There are good projects and bad ones, and the cheap ones are usually the latter."),
    ("A", "How can I tell the difference?"),
    ("B", "Look for an independent check. If there isn't one, I'd be suspicious."),
    ("A", "And what do you do instead?"),
    ("B", "I fly less. I took four flights last year and only one this year. For the conference in Istanbul I'm going to take the train part of the way."),
    ("A", "I wish I could, but I've only got three days off."),
    ("B", "Then go, and enjoy it. Just don't let nine dollars persuade you that the flight never happened."),
   ],
   "questions": [
    ("What does the woman do about offsetting now?", ["She has stopped doing it", "She does it on every flight", "She has never tried it", "She pays extra for it"], "\"I used to, but I don't any more.\""),
    ("What does she say about cheap projects?", ["They are usually bad", "They are usually good", "They plant more trees", "They are checked more often"], "\"There are good projects and bad ones, and the cheap ones are usually the latter.\" — the latter = bad ones."),
    ("How many flights has she taken this year?", ["One", "Four", "Three", "None"], "\"I took four flights last year and only one this year.\""),
    ("The man will probably take the train.", LF, "\"I wish I could, but I've only got three days off.\""),
    ("What is the woman's final message?", ["Offsetting doesn't cancel a flight", "Nobody should ever travel by plane", "Nine dollars is too much to pay", "The conference isn't worth visiting"], "\"don't let nine dollars persuade you that the flight never happened\""),
   ],
  },
 },
 "adv-11": {
  "reading": {
   "title": "Where does borrowing end and stealing begin?",
   "text": (
    "Plagiarism is usually presented to students as a crime. They are warned about it in their first week, their essays are checked by software, "
    "and the penalties are considerable. Despite this, the problem remains widespread. One explanation is that students are dishonest. "
    "A more convincing one is that many of them have never been shown what the alternative looks like.\n\n"
    "Consider a student who is asked to summarise an article in her own words. She replaces \"significant\" with \"important\" and \"decline\" with \"decrease\", "
    "keeps the order of the sentences and feels that she has completed the task. In fact, this approach, known as patchwriting, "
    "is regarded by most universities as a form of plagiarism, even when the source is named. "
    "The words have changed, but the thinking still belongs to somebody else.\n\n"
    "Genuine paraphrase works differently. The writer reads the passage, puts it away and asks what it was trying to establish. "
    "Only then does she write, and she subsequently compares the two versions to make sure that the meaning has survived. "
    "The result is often shorter than the original and almost always has a different structure. It also requires real understanding, "
    "which is precisely why weaker students avoid it.\n\n"
    "Some teachers have therefore begun to treat patchwriting as a stage of learning rather than an offence. Research on student writing suggests "
    "that nearly everyone passes through it, particularly those working in a second language. Likewise, a child learning to draw begins by tracing.\n\n"
    "This does not mean that universities should eliminate their rules. Buying an essay is fraud, and no comparison with tracing can excuse it. "
    "But a strategy based only on fear teaches students to hide their sources better, not to use them better. "
    "A single lesson in which a teacher paraphrases a difficult paragraph aloud, hesitating and correcting herself, may achieve more than any warning."
   ),
   "questions": [
    ("What is \"patchwriting\"?", ["Changing words but keeping the original structure", "Buying a finished essay from another person", "Copying a passage word for word without a source", "Writing a summary from memory and checking it"], "\"She replaces\" so'zlarni, lekin \"keeps the order of the sentences\" — fikr baribir boshqaniki."),
    ("What should a writer do first when paraphrasing, according to the text?", ["Work out the point of the passage", "Find a synonym for every key word", "Change the order of the sentences", "Compare two different versions"], "\"reads the passage, puts it away and asks what it was trying to establish\""),
    ("Naming the source makes patchwriting acceptable at most universities.", F, "\"is regarded by most universities as a form of plagiarism, even when the source is named\""),
    ("Software detects patchwriting more easily than buying essays.", NG, "Insholar dasturda tekshirilishi aytilgan, lekin nimani osonroq topishi solishtirilmagan."),
    ("The writer thinks buying an essay is never excusable.", T, "\"Buying an essay is fraud, and no comparison with tracing can excuse it.\""),
   ],
  },
  "listening": {
   "title": "Cutting two hundred words",
   "lines": [
    ("A", "My essay's two hundred words over the limit, and it's due tomorrow. Can you help, Ravi?"),
    ("B", "Sure. Let's see. \"Due to the fact that\" appears four times. Just write \"because\"."),
    ("A", "Doesn't that sound too simple for academic writing?"),
    ("B", "Not at all. Clarity is what gets the marks. What's this second paragraph doing?"),
    ("A", "It gives the history of the problem."),
    ("B", "Is it relevant to your argument?"),
    ("A", "Not directly. I put it in because I'd spent three days reading about it."),
    ("B", "We've all done that! Take it out, and you'll lose a hundred and twenty words at once."),
    ("A", "That hurts, but you're right. Will the third paragraph still make sense?"),
    ("B", "You'll need a new link. It begins with \"This decline\", and the reader won't know which decline you mean."),
    ("A", "Good point. I'll name it. And the conclusion?"),
    ("B", "Leave it. It's the best part. It answers the question without repeating the introduction."),
   ],
   "questions": [
    ("What does Ravi say about \"due to the fact that\"?", ["It should be replaced with \"because\"", "It makes the essay sound more academic", "It should be used only in the introduction", "It is a serious grammatical mistake"], "Ravi uni oddiy because bilan almashtirishni maslahat beradi: \"Clarity is what gets the marks.\""),
    ("Why did the student include the second paragraph?", ["She had spent days reading about it", "It was necessary for her argument", "Her teacher had asked her to add it", "She needed to reach the word limit"], "\"I put it in because I'd spent three days reading about it.\""),
    ("How many words will she save by removing it?", ["120", "200", "100", "220"], "\"you'll lose a hundred and twenty words at once\""),
    ("The beginning of the third paragraph will have to change.", LT, "\"You'll need a new link.\""),
    ("Ravi thinks the conclusion should be shorter.", LF, "\"Leave it. It's the best part.\""),
   ],
  },
 },
 "adv-12": {
  "reading": {
   "title": "The limits of the test",
   "text": (
    "Every year millions of people take an English examination on which their future depends. A difference of half a band may decide "
    "whether a nurse can work abroad or a student can accept a place. It is therefore crucial to ask what such a score actually tells us.\n\n"
    "Supporters of standardised tests emphasise their fairness. Whereas school grades vary considerably from one teacher to another, "
    "a candidate in Tashkent faces the same tasks, and is judged by the same criteria, as one in Toronto. Moreover, the results are broadly useful: "
    "students with very low scores do, on the whole, struggle with their courses.\n\n"
    "Nevertheless, the relationship between test scores and later success is weaker than is generally assumed. Above a certain level, "
    "motivation, subject knowledge and the support of teachers appear to matter at least as much as language. "
    "A student with a band of 7 will not inevitably do better than one with 6.5; the gap between them may be no greater "
    "than the margin of error of the test itself.\n\n"
    "A further concern is the effect on teaching. Where the exam becomes the sole aim, lessons shrink to fit it. "
    "Candidates memorise impressive phrases, albeit without always knowing when to use them, and examiners report reading the same introduction hundreds of times. "
    "Ironically, memorised language is easily recognised and tends to lower the mark that it was intended to raise.\n\n"
    "What, then, should a serious candidate do? Familiarity with the format is undoubtedly beneficial, but its benefits are exhausted quickly; "
    "after a handful of practice tests, the score ceases to rise unless the language does. Consequently, the most efficient preparation "
    "looks surprisingly like ordinary learning: reading widely, writing regularly and, above all, finding out why one was wrong. "
    "The test is a thermometer. Shaking it may change the number for a moment, but it has no influence whatsoever on the weather."
   ),
   "questions": [
    ("What is the main advantage of standardised tests, according to their supporters?", ["They treat all candidates in the same way", "They predict success better than anything else", "They are cheaper than ordinary school exams", "They encourage teachers to be more creative"], "\"a candidate in Tashkent faces the same tasks, and is judged by the same criteria, as one in Toronto\""),
    ("What does the comparison with a thermometer suggest?", ["Exam tricks don't improve real ability", "Tests should be taken in warm rooms", "Scores change according to the season", "The test is harmful to weak students"], "\"it has no influence whatsoever on the weather\" — raqamni o'zgartirish til darajasini o'zgartirmaydi."),
    ("A student with band 7 will always do better than one with 6.5.", F, "\"will not inevitably do better than one with 6.5\""),
    ("Memorised phrases can lower a candidate's mark.", T, "\"tends to lower the mark that it was intended to raise\""),
    ("Examiners are trained for several months before they start work.", NG, "Imtihon oluvchilarning tayyorgarligi haqida matnda ma'lumot yo'q."),
   ],
  },
  "listening": {
   "title": "From 6.5 to 7.5",
   "lines": [
    ("A", "Congratulations, Zarina! Seven and a half! What did you do differently this time?"),
    ("B", "Honestly, less. The first time, I did thirty practice tests in two months and stayed on six and a half."),
    ("A", "Thirty? That must have been exhausting."),
    ("B", "It was, and it was largely pointless, because I never looked at my mistakes. This time I did eight."),
    ("A", "Only eight? So how did you spend the rest of the time?"),
    ("B", "I kept an error log. It turned out that nearly half of my lost marks in Reading came from \"Not given\" questions."),
    ("A", "Those are the worst. How did you deal with them?"),
    ("B", "I'd been using my general knowledge. I trained myself to point to the exact line, and if I couldn't find one, the answer was \"Not given\"."),
    ("A", "And Speaking? That was your weakest part, wasn't it?"),
    ("B", "It was Writing, actually. Speaking had always been my strongest. For Writing, I rewrote each essay after getting feedback."),
    ("A", "Rewriting sounds boring."),
    ("B", "It is, but nothing helped me more. I'd rather write one essay three times than three essays once."),
   ],
   "questions": [
    ("How many practice tests did Zarina do the second time?", ["8", "30", "18", "2"], "\"This time I did eight.\" — 30 ta birinchi urinishda."),
    ("Why had she been getting \"Not given\" questions wrong?", ["She relied on general knowledge", "She read the text too slowly", "She left the questions empty", "She misunderstood the instructions"], "\"I'd been using my general knowledge.\""),
    ("Which part was her weakest?", ["Writing", "Speaking", "Reading", "Listening"], "\"It was Writing, actually. Speaking had always been my strongest.\""),
    ("What helped her most with Writing?", ["Rewriting essays after feedback", "Writing a new essay every day", "Memorising useful introductions", "Reading other students' essays"], "\"I rewrote each essay after getting feedback\" — \"nothing helped me more\"."),
    ("She thinks rewriting is an enjoyable activity.", LF, "\"Rewriting sounds boring.\" — \"It is, but nothing helped me more.\""),
   ],
  },
 },
}
