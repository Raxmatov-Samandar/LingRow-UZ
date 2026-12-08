# Blok bo'yicha Reading/Listening mashqlari -> src/data/blocks/practice.json (veb sayt).
# Mobil ilova bu mashqlarni ko'rsatmaydi: unga faqat qaysi bloklarda mashq borligi
# (../lingrow_flutter/assets/data/block_practice.json) yoziladi — blok yopilishi uchun
# saytda topshirilgan natija (block_progress jadvali) kerak bo'ladi.
#
# Ishga tushirish: LingRow-UZ-main papkasidan  python scripts/blocks/make_block_practice.py
# Har savolda to'g'ri javob options[0]; sayt variantlarni aralashtiradi.
# Listening: dialog satrlari brauzer ovozi (Web Speech API) bilan o'qiladi, A — en-US, B — en-GB.
import json
import os
import re

# Beginner bloklari shu faylning o'zida, qolganlari alohida fayllarda.
from blocks_advanced import BLOCKS as ADVANCED
from blocks_elementary import BLOCKS as ELEMENTARY
from blocks_intermediate_b1 import BLOCKS as INTERMEDIATE_B1
from blocks_intermediate_b2 import BLOCKS as INTERMEDIATE_B2

TF = ["True", "False"]

# block_id -> reading/listening
BLOCKS = {
 "beg-01": {
  "reading": {
   "title": "A new student",
   "text": (
    "Hello! My name is Aziz. I am from Uzbekistan. I am 15 years old. I am a new student at this school. "
    "My teacher is Ms Brown. She is from England. She is very kind. My new friend is Kemal. He is from Turkey. "
    "He is 16. We are in the same class. Our classroom is big and bright."
   ),
   "questions": [
    ("Where is Aziz from?", ["Uzbekistan", "England", "Turkey"], "\"I am from Uzbekistan.\""),
    ("Who is Ms Brown?", ["Aziz's teacher", "Aziz's friend", "Aziz's mother"], "\"My teacher is Ms Brown.\""),
    ("How old is Kemal?", ["16", "15", "13"], "\"He is 16.\" 15 yosh — Azizning yoshi."),
    ("Ms Brown is from Turkey.", TF[::-1], "Ms Brown — Angliyadan (\"She is from England\"). Turkiyadan — Kemal."),
    ("Aziz and Kemal are in the same class.", TF, "\"We are in the same class.\""),
   ],
  },
  "listening": {
   "title": "At the language school",
   "lines": [
    ("A", "Hi! I'm Sara. What's your name?"),
    ("B", "Hello, Sara. My name is Timur."),
    ("A", "Nice to meet you, Timur. Where are you from?"),
    ("B", "I'm from Samarkand. And you?"),
    ("A", "I'm from Canada, but I live in Tashkent now."),
    ("B", "Oh, great! How old are you?"),
    ("A", "I'm twenty. What about you?"),
    ("B", "I'm nineteen. Who is your teacher?"),
    ("A", "Mr Karimov. He is very good."),
   ],
   "questions": [
    ("What is the boy's name?", ["Timur", "Sara", "Karimov"], "\"My name is Timur.\""),
    ("Where is Sara from?", ["Canada", "Samarkand", "Tashkent"], "\"I'm from Canada, but I live in Tashkent now.\""),
    ("How old is Timur?", ["19", "20", "9"], "\"I'm nineteen.\""),
    ("Sara lives in Tashkent now.", TF, "\"...I live in Tashkent now.\""),
    ("Who is Sara's teacher?", ["Mr Karimov", "Mr Timur", "Ms Canada"], "\"Mr Karimov. He is very good.\""),
   ],
  },
 },
 "beg-02": {
  "reading": {
   "title": "My school bag",
   "text": (
    "This is my school bag. It is blue. In my bag there are three books and two notebooks. "
    "There is a pencil case. In the pencil case there are four pens, two pencils and an eraser. "
    "There is an apple for lunch, too. My phone number is 90 123 45 67. "
    "My name is Lola, and it is spelled L-O-L-A."
   ),
   "questions": [
    ("What colour is Lola's bag?", ["Blue", "Red", "Black"], "\"It is blue.\""),
    ("How many books are in the bag?", ["Three", "Two", "Four"], "\"...three books and two notebooks.\""),
    ("What is in the pencil case?", ["Pens, pencils and an eraser", "Books and notebooks", "An apple and a phone"], "\"...four pens, two pencils and an eraser.\""),
    ("There is a banana in the bag.", TF[::-1], "Sumkada olma bor: \"There is an apple for lunch\"."),
    ("There are two notebooks in the bag.", TF, "\"...three books and two notebooks.\""),
   ],
  },
  "listening": {
   "title": "At the library",
   "lines": [
    ("A", "Good morning. Can I have your name, please?"),
    ("B", "Yes. It's Dilshod Rakhimov."),
    ("A", "How do you spell your surname?"),
    ("B", "R-A-K-H-I-M-O-V."),
    ("A", "Thank you. And what's your phone number?"),
    ("B", "It's 93 456 78 12."),
    ("A", "OK. You can take two books today."),
    ("B", "Great. I'd like an English dictionary and a book about animals."),
   ],
   "questions": [
    ("Where are they?", ["At a library", "At a shop", "At a hospital"], "Kutubxonachi kitob haqida gapiradi: \"You can take two books today.\""),
    ("What is the man's surname?", ["Rakhimov", "Dilshod", "Rakhmonov"], "\"R-A-K-H-I-M-O-V.\""),
    ("What is his phone number?", ["93 456 78 12", "93 465 78 12", "90 456 78 21"], "\"It's 93 456 78 12.\""),
    ("How many books can he take today?", ["Two", "Three", "One"], "\"You can take two books today.\""),
    ("He wants a book about animals.", TF, "\"...and a book about animals.\""),
   ],
  },
 },
 "beg-03": {
  "reading": {
   "title": "My family",
   "text": (
    "Hi, I'm Nodira. There are five people in my family. My father's name is Bakhtiyor. He is a doctor. "
    "My mother is a teacher. Her name is Gulnora. I have got one brother and one sister. "
    "My brother's name is Sardor. He is 10. My sister, Madina, is a baby. She is only one year old. "
    "We have got a cat. Its name is Momo."
   ),
   "questions": [
    ("How many people are in Nodira's family?", ["Five", "Four", "Six"], "\"There are five people in my family.\""),
    ("What is her father's job?", ["Doctor", "Teacher", "Driver"], "\"He is a doctor.\""),
    ("Who is Gulnora?", ["Nodira's mother", "Nodira's sister", "Nodira's grandmother"], "\"My mother is a teacher. Her name is Gulnora.\""),
    ("Nodira has got two brothers.", TF[::-1], "\"I have got one brother and one sister.\""),
    ("Momo is the family's cat.", TF, "\"We have got a cat. Its name is Momo.\""),
   ],
  },
  "listening": {
   "title": "A family photo",
   "lines": [
    ("A", "Is this your family photo?"),
    ("B", "Yes, it is. This is my grandfather, and this is my grandmother."),
    ("A", "And who is this man?"),
    ("B", "That's my uncle, Rustam. He's my mother's brother."),
    ("A", "Has he got children?"),
    ("B", "Yes, he has. He's got two sons. They're my cousins."),
    ("A", "And is this your dog?"),
    ("B", "No, it isn't. It's my uncle's dog."),
   ],
   "questions": [
    ("Who is Rustam?", ["Her uncle", "Her father", "Her brother"], "\"That's my uncle, Rustam.\""),
    ("Rustam is her mother's brother.", TF, "\"He's my mother's brother.\""),
    ("How many children has Rustam got?", ["Two sons", "One son", "Two daughters"], "\"He's got two sons.\""),
    ("What are Rustam's children to her?", ["Her cousins", "Her brothers", "Her nephews"], "\"They're my cousins.\""),
    ("Whose dog is it?", ["Her uncle's", "Hers", "Her grandfather's"], "\"It's my uncle's dog.\""),
   ],
  },
 },
 "beg-04": {
  "reading": {
   "title": "My flat",
   "text": (
    "I live in a small flat in Tashkent. There are three rooms: a living room, a bedroom and a kitchen. "
    "There is also a bathroom. In the living room there is a sofa and a big TV. "
    "There are two pictures on the wall. My bed is next to the window in the bedroom. "
    "There isn't a garden, but there is a balcony with lots of flowers."
   ),
   "questions": [
    ("How many rooms are there in the flat (not counting the bathroom)?", ["Three", "Two", "Four"], "\"There are three rooms: a living room, a bedroom and a kitchen.\""),
    ("What is in the living room?", ["A sofa and a TV", "A bed and a desk", "A table and a fridge"], "\"In the living room there is a sofa and a big TV.\""),
    ("Where is the bed?", ["Next to the window", "Under the window", "In the living room"], "\"My bed is next to the window in the bedroom.\""),
    ("There is a garden.", TF[::-1], "\"There isn't a garden.\""),
    ("There are flowers on the balcony.", TF, "\"...a balcony with lots of flowers.\""),
   ],
  },
  "listening": {
   "title": "Where are my keys?",
   "lines": [
    ("A", "Mum, where are my keys?"),
    ("B", "Are they on the table in the kitchen?"),
    ("A", "No, they aren't. There's only a cup on the table."),
    ("B", "Look in your bag."),
    ("A", "They aren't in my bag."),
    ("B", "What about your jacket? Is it behind the door?"),
    ("A", "Yes, it is... Oh, here they are! They're in the pocket of my jacket."),
    ("B", "Good. Don't forget your phone. It's under the sofa."),
   ],
   "questions": [
    ("What is on the kitchen table?", ["A cup", "The keys", "A bag"], "\"There's only a cup on the table.\""),
    ("The keys are in the bag.", TF[::-1], "\"They aren't in my bag.\""),
    ("Where is the jacket?", ["Behind the door", "On the sofa", "In the kitchen"], "\"Is it behind the door?\" — \"Yes, it is.\""),
    ("Where are the keys?", ["In the jacket pocket", "Under the sofa", "On the table"], "\"They're in the pocket of my jacket.\""),
    ("Where is the phone?", ["Under the sofa", "On the sofa", "In the bag"], "\"It's under the sofa.\""),
   ],
  },
 },
 "beg-05": {
  "reading": {
   "title": "Jasur's day",
   "text": (
    "Jasur is a bus driver. He gets up at five o'clock every morning. He has breakfast with his wife at half past five. "
    "He starts work at six. He works from Monday to Friday. At one o'clock he has lunch in a small cafe. "
    "He finishes work at three. In the evening he plays with his children and watches TV. "
    "He goes to bed at ten. On Saturdays he visits his parents."
   ),
   "questions": [
    ("What is Jasur's job?", ["Bus driver", "Teacher", "Cook"], "\"Jasur is a bus driver.\""),
    ("When does he get up?", ["At five o'clock", "At six o'clock", "At half past five"], "\"He gets up at five o'clock.\""),
    ("Where does he have lunch?", ["In a small cafe", "At home", "On the bus"], "\"...he has lunch in a small cafe.\""),
    ("He works on Saturdays.", TF[::-1], "\"He works from Monday to Friday.\" Shanba kuni ota-onasini ko'radi."),
    ("He goes to bed at ten.", TF, "\"He goes to bed at ten.\""),
   ],
  },
  "listening": {
   "title": "What time is it?",
   "lines": [
    ("A", "Excuse me, what time is it?"),
    ("B", "It's quarter past eight."),
    ("A", "Oh no! My English class starts at half past eight."),
    ("B", "Where is your class?"),
    ("A", "At the language centre on Navoi Street."),
    ("B", "Take the number 12 bus. It comes every ten minutes."),
    ("A", "Thank you! Do you know when the class finishes?"),
    ("B", "Classes usually finish at ten o'clock."),
   ],
   "questions": [
    ("What time is it now?", ["8:15", "8:30", "8:45"], "\"It's quarter past eight\" — 8:15."),
    ("What time does the class start?", ["8:30", "8:15", "10:00"], "\"My English class starts at half past eight.\""),
    ("Where is the class?", ["On Navoi Street", "On Amir Temur Street", "At school"], "\"At the language centre on Navoi Street.\""),
    ("Which bus should she take?", ["Number 12", "Number 10", "Number 20"], "\"Take the number 12 bus.\""),
    ("The bus comes every twenty minutes.", TF[::-1], "\"It comes every ten minutes.\""),
   ],
  },
 },
 "beg-06": {
  "reading": {
   "title": "Shopping list",
   "text": (
    "Today is Sunday, and Malika wants to cook plov for her family. She looks in the kitchen. "
    "There is some rice, but there isn't any meat. There are some onions, but there aren't any carrots. "
    "There is some oil, too. So she writes a shopping list: one kilo of meat, two kilos of carrots and some bread. "
    "She doesn't need any rice. After that she goes to the market."
   ),
   "questions": [
    ("What does Malika want to cook?", ["Plov", "Soup", "Salad"], "\"Malika wants to cook plov\""),
    ("What is NOT in the kitchen?", ["Meat", "Rice", "Oil"], "\"...there isn't any meat.\""),
    ("How many kilos of carrots does she need?", ["Two", "One", "Three"], "\"...two kilos of carrots.\""),
    ("She needs to buy rice.", TF[::-1], "\"She doesn't need any rice.\""),
    ("She goes to the market.", TF, "\"After that she goes to the market.\""),
   ],
  },
  "listening": {
   "title": "At the cafe",
   "lines": [
    ("A", "Good afternoon. What would you like?"),
    ("B", "Can I have a chicken sandwich, please?"),
    ("A", "Sorry, we haven't got any chicken today. We've got cheese or egg sandwiches."),
    ("B", "OK, a cheese sandwich, please."),
    ("A", "Anything to drink?"),
    ("B", "Some green tea, please. No sugar."),
    ("A", "That's twenty-five thousand sum."),
    ("B", "Here you are. Thank you."),
   ],
   "questions": [
    ("What does the woman want first?", ["A chicken sandwich", "A cheese sandwich", "An egg sandwich"], "\"Can I have a chicken sandwich, please?\""),
    ("Why can't she have it?", ["There isn't any chicken", "It is too expensive", "The cafe is closed"], "\"...we haven't got any chicken today.\""),
    ("What does she order?", ["A cheese sandwich", "An egg sandwich", "A salad"], "\"OK, a cheese sandwich, please.\""),
    ("She wants sugar in her tea.", TF[::-1], "\"No sugar.\""),
    ("How much does she pay?", ["25,000 sum", "20,000 sum", "35,000 sum"], "\"That's twenty-five thousand sum.\""),
   ],
  },
 },
 "beg-07": {
  "reading": {
   "title": "New clothes",
   "text": (
    "Kamila is at a clothes shop with her mother. She needs new clothes for school. "
    "She likes a white shirt and a black skirt. The shirt is 120,000 sum, and the skirt is 150,000 sum. "
    "She also wants those red shoes, but they are very expensive. Her mother says, \"These black shoes are nice and cheap.\" "
    "Kamila tries them on. They are perfect!"
   ),
   "questions": [
    ("Who is Kamila with?", ["Her mother", "Her friend", "Her sister"], "\"...with her mother.\""),
    ("How much is the skirt?", ["150,000 sum", "120,000 sum", "100,000 sum"], "\"...the skirt is 150,000 sum.\""),
    ("Why doesn't she buy the red shoes?", ["They are expensive", "They are too small", "She doesn't like them"], "\"...but they are very expensive.\""),
    ("The shirt is white.", TF, "\"She likes a white shirt...\""),
    ("Kamila buys red shoes.", TF[::-1], "U qora tuflini kiyib ko'radi: \"These black shoes are nice and cheap.\""),
   ],
  },
  "listening": {
   "title": "How much is it?",
   "lines": [
    ("A", "Hello. Can I help you?"),
    ("B", "Yes, please. How much is this jacket?"),
    ("A", "This one is three hundred thousand sum."),
    ("B", "And that jacket over there?"),
    ("A", "That one is two hundred thousand."),
    ("B", "Have you got it in a large size?"),
    ("A", "Yes, we have. Here you are."),
    ("B", "Thanks. Can I pay by card?"),
    ("A", "Of course."),
   ],
   "questions": [
    ("How much is the first jacket?", ["300,000 sum", "200,000 sum", "100,000 sum"], "\"This one is three hundred thousand sum.\""),
    ("How much is the second jacket?", ["200,000 sum", "300,000 sum", "250,000 sum"], "\"That one is two hundred thousand.\""),
    ("What size does the man want?", ["Large", "Small", "Medium"], "\"Have you got it in a large size?\""),
    ("The shop hasn't got his size.", TF[::-1], "\"Yes, we have.\""),
    ("He wants to pay by card.", TF, "\"Can I pay by card?\" — \"Of course.\""),
   ],
  },
 },
 "beg-08": {
  "reading": {
   "title": "A note for a visitor",
   "text": (
    "Welcome to our city! Here is how to get to my house from the train station. Go out of the station and turn left. "
    "Walk along Mustaqillik Street. Go past the bank and the big park. Turn right at the post office. "
    "My house is the third house on the left. It has a green door. Don't take a taxi — it is only a ten-minute walk. See you soon!"
   ),
   "questions": [
    ("Where does the visitor start?", ["At the train station", "At the bank", "At the post office"], "\"...from the train station.\""),
    ("Which way does the visitor turn first?", ["Left", "Right", "Straight"], "\"Go out of the station and turn left.\""),
    ("Where does the visitor turn right?", ["At the post office", "At the bank", "At the park"], "\"Turn right at the post office.\""),
    ("The house has a green door.", TF, "\"It has a green door.\""),
    ("The writer says: take a taxi.", TF[::-1], "\"Don't take a taxi — it is only a ten-minute walk.\""),
   ],
  },
  "listening": {
   "title": "Excuse me, where is...?",
   "lines": [
    ("A", "Excuse me, where is the museum?"),
    ("B", "Go straight on to the traffic lights, then turn right."),
    ("A", "Straight on, then right at the traffic lights?"),
    ("B", "Yes. The museum is opposite the hotel."),
    ("A", "Is it far?"),
    ("B", "No, it's about five minutes on foot."),
    ("A", "Is there a cafe near the museum?"),
    ("B", "Yes, there's a nice cafe next to it."),
   ],
   "questions": [
    ("Where does the woman want to go?", ["The museum", "The hotel", "The cafe"], "\"Excuse me, where is the museum?\""),
    ("Where must she turn right?", ["At the traffic lights", "At the hotel", "At the cafe"], "\"...then turn right.\" (at the traffic lights)"),
    ("The museum is opposite the ___.", ["hotel", "cafe", "bank"], "\"The museum is opposite the hotel.\""),
    ("How long does it take to walk there?", ["About five minutes", "About fifteen minutes", "About an hour"], "\"...about five minutes on foot.\""),
    ("There is a cafe next to the museum.", TF, "\"...there's a nice cafe next to it.\""),
   ],
  },
 },
 "beg-09": {
  "reading": {
   "title": "Free time",
   "text": (
    "My name is Bekzod. In my free time I love playing football. I play with my friends every Saturday. "
    "I also like reading, but I don't like watching TV. My sister Zarina is different. "
    "She hates sport, but she loves drawing and music. She often goes to piano lessons after school. "
    "We never play computer games on weekdays — our parents don't let us!"
   ),
   "questions": [
    ("What does Bekzod love doing?", ["Playing football", "Watching TV", "Drawing"], "\"I love playing football.\""),
    ("When does he play with his friends?", ["Every Saturday", "Every day", "After school"], "\"...every Saturday.\""),
    ("Bekzod likes watching TV.", TF[::-1], "\"...I don't like watching TV.\""),
    ("What does Zarina hate?", ["Sport", "Music", "Drawing"], "\"She hates sport.\""),
    ("They never play computer games on weekdays.", TF, "\"We never play computer games on weekdays.\""),
   ],
  },
  "listening": {
   "title": "What do you do at the weekend?",
   "lines": [
    ("A", "What do you usually do at the weekend, Shahlo?"),
    ("B", "I always go swimming on Saturday morning."),
    ("A", "Do you like swimming?"),
    ("B", "Yes, I love it. And on Sundays I sometimes go to the cinema with my friends."),
    ("A", "Do you play tennis?"),
    ("B", "No, I don't. I'm not good at it. What about you, Anvar?"),
    ("A", "I often play chess with my grandfather. He always wins!"),
   ],
   "questions": [
    ("What does Shahlo always do on Saturday morning?", ["She goes swimming", "She plays tennis", "She goes to the cinema"], "\"I always go swimming on Saturday morning.\""),
    ("How often does she go to the cinema on Sundays?", ["Sometimes", "Always", "Never"], "\"...on Sundays I sometimes go to the cinema.\""),
    ("Shahlo plays tennis.", TF[::-1], "\"No, I don't. I'm not good at it.\""),
    ("Who does Anvar play chess with?", ["His grandfather", "His father", "Shahlo"], "\"I often play chess with my grandfather.\""),
    ("Who usually wins the chess games?", ["Anvar's grandfather", "Anvar", "Shahlo"], "\"He always wins!\""),
   ],
  },
 },
 "beg-10": {
  "reading": {
   "title": "Talent show",
   "text": (
    "Our school has a talent show every year. This year my friends and I are in it. "
    "Laylo can sing very well, so she sings an Uzbek song. Otabek can't sing, but he can dance! "
    "Diyor can play the guitar, and I can play the drums. We can't wait! "
    "Our teacher says, \"You can do it. I believe in you.\" My parents and my little brother can come and watch us."
   ),
   "questions": [
    ("How often does the school have a talent show?", ["Every year", "Every month", "Every week"], "\"Our school has a talent show every year.\""),
    ("What can Laylo do?", ["Sing", "Dance", "Play the drums"], "\"Laylo can sing very well.\""),
    ("Otabek can sing well.", TF[::-1], "\"Otabek can't sing, but he can dance!\""),
    ("Who can play the guitar?", ["Diyor", "Otabek", "The writer"], "\"Diyor can play the guitar.\""),
    ("The writer's family can come and watch.", TF, "\"My parents and my little brother can come and watch us.\""),
   ],
  },
  "listening": {
   "title": "A job interview",
   "lines": [
    ("A", "So, Nilufar, can you speak English?"),
    ("B", "Yes, I can. I can speak English and Russian."),
    ("A", "Very good. Can you drive?"),
    ("B", "No, I can't, but I can ride a bike."),
    ("A", "Can you use a computer?"),
    ("B", "Yes, of course. I can type very fast."),
    ("A", "Great. Can you work on Saturdays?"),
    ("B", "Yes, I can. Please call me any time."),
   ],
   "questions": [
    ("Which languages can Nilufar speak?", ["English and Russian", "English and German", "Only English"], "\"I can speak English and Russian.\""),
    ("Nilufar can drive.", TF[::-1], "\"No, I can't, but I can ride a bike.\""),
    ("What can she ride?", ["A bike", "A horse", "A motorbike"], "\"...I can ride a bike.\""),
    ("What can she do on a computer?", ["Type very fast", "Make games", "Draw pictures"], "\"I can type very fast.\""),
    ("She can work on Saturdays.", TF, "\"Can you work on Saturdays?\" — \"Yes, I can.\""),
   ],
  },
 },
 "beg-11": {
  "reading": {
   "title": "A message from the park",
   "text": (
    "Hi Mum! I'm at the park with my friends now. The weather is lovely and the sun is shining. "
    "Ali and Bobur are playing football. Gulya is sitting on a bench and reading a book. "
    "I'm eating an ice cream and writing this message. Some children are feeding the ducks near the lake. "
    "We're having a great time! I'm coming home at six. Love, Dilnoza."
   ),
   "questions": [
    ("Where is Dilnoza now?", ["At the park", "At home", "At school"], "\"I'm at the park with my friends now.\""),
    ("What are Ali and Bobur doing?", ["Playing football", "Reading a book", "Eating ice cream"], "\"Ali and Bobur are playing football.\""),
    ("What is Gulya doing?", ["Reading a book", "Feeding the ducks", "Writing a message"], "\"Gulya is sitting on a bench and reading a book.\""),
    ("It is raining.", TF[::-1], "\"...the sun is shining.\""),
    ("Dilnoza is coming home at six.", TF, "\"I'm coming home at six.\""),
   ],
  },
  "listening": {
   "title": "A phone call",
   "lines": [
    ("A", "Hi, Malik. What are you doing?"),
    ("B", "I'm doing my homework. It's very difficult!"),
    ("A", "Is your brother helping you?"),
    ("B", "No, he isn't. He's sleeping. He's very tired."),
    ("A", "What's your mum doing?"),
    ("B", "She's cooking dinner. It smells really good."),
    ("A", "OK. I'm going to the shop now. Do you need anything?"),
    ("B", "No, thanks. See you tomorrow!"),
   ],
   "questions": [
    ("What is Malik doing?", ["His homework", "Cooking dinner", "Sleeping"], "\"I'm doing my homework.\""),
    ("His homework is easy.", TF[::-1], "\"It's very difficult!\""),
    ("Why isn't his brother helping?", ["He's sleeping", "He's at the shop", "He's cooking"], "\"He's sleeping. He's very tired.\""),
    ("What is his mother doing?", ["Cooking dinner", "Watching TV", "Going to the shop"], "\"She's cooking dinner.\""),
    ("Where is the girl going now?", ["To the shop", "To Malik's house", "To school"], "\"I'm going to the shop now.\""),
   ],
  },
 },
 "beg-12": {
  "reading": {
   "title": "Last weekend",
   "text": (
    "Last weekend was great. On Saturday I visited my grandparents in their village. "
    "The weather was warm, so we walked in the fields and picked apples. In the evening my grandmother cooked plov for us. "
    "On Sunday I stayed at home. I watched a film and played chess with my brother. "
    "I was tired on Sunday evening, but I was very happy."
   ),
   "questions": [
    ("Who did the writer visit on Saturday?", ["Grandparents", "Friends", "A teacher"], "\"...I visited my grandparents in their village.\""),
    ("What was the weather like on Saturday?", ["Warm", "Cold", "Rainy"], "\"The weather was warm.\""),
    ("What did they pick?", ["Apples", "Flowers", "Grapes"], "\"...we walked in the fields and picked apples.\""),
    ("On Sunday the writer stayed at home.", TF, "\"On Sunday I stayed at home.\""),
    ("The writer was sad on Sunday evening.", TF[::-1], "\"I was tired on Sunday evening, but I was very happy.\""),
   ],
  },
  "listening": {
   "title": "How was your holiday?",
   "lines": [
    ("A", "Hi, Kamol! How was your holiday?"),
    ("B", "It was fantastic! I was in Khiva with my family."),
    ("A", "Really? How long were you there?"),
    ("B", "We were there for five days. We visited old mosques and museums."),
    ("A", "Was the weather good?"),
    ("B", "It was very hot! We walked a lot in the evenings."),
    ("A", "Did you like the food?"),
    ("B", "Yes, I loved it. My sister learned to cook a local dish called shivit oshi."),
   ],
   "questions": [
    ("Where was Kamol on holiday?", ["In Khiva", "In Bukhara", "In Samarkand"], "\"I was in Khiva with my family.\""),
    ("How long were they there?", ["Five days", "Two days", "A week"], "\"We were there for five days.\""),
    ("What did they visit?", ["Mosques and museums", "Mountains and lakes", "Shops and markets"], "\"We visited old mosques and museums.\""),
    ("The weather was cold.", TF[::-1], "\"It was very hot!\""),
    ("Who learned to cook a local dish?", ["His sister", "His mother", "Kamol"], "\"My sister learned to cook a local dish...\""),
   ],
  },
 },
}

for part in (ELEMENTARY, INTERMEDIATE_B1, INTERMEDIATE_B2, ADVANCED):
    assert not BLOCKS.keys() & part.keys()
    BLOCKS.update(part)

# Daraja -> (Reading so'zlari, Listening satrlari) chegaralari.
LIMITS = {"beginner": ((50, 95), (6, 10)), "elementary": ((105, 160), (9, 12)), "intermediate": ((190, 280), (11, 14)),
          "advanced": ((280, 400), (11, 14))}

PASS_MARK = 0.7  # o'quv dasturi bloki testi bilan bir xil (curriculum.json passMark)


def norm(s):
    return re.sub(r"\W+", " ", s.lower()).strip()


def qs(block, part, items, source):
    out = []
    for i, (p, opts, ex) in enumerate(items, 1):
        assert len(opts) >= 2 and len(set(opts)) == len(opts), (block, part, p)
        assert ex.strip(), (block, part, p)
        # Izohdagi iqtibos matnda aynan bo'lishi kerak ("..." — tushirib qoldirilgan joy).
        for quote in re.findall(r'"([^"]+)"', ex):
            for piece in quote.split("..."):
                assert norm(piece) in norm(source), (block, part, p, piece)
        out.append({"id": f"{block}-{part[0]}{i}", "prompt": p, "options": opts, "correctIndex": 0, "explanation": ex})
    return out


here = os.path.dirname(os.path.abspath(__file__))
root = os.path.normpath(os.path.join(here, "..", ".."))
curriculum = json.load(open(os.path.join(root, "..", "lingrow_flutter", "assets", "data", "curriculum.json"), encoding="utf-8"))
topics = {b["id"]: (l["id"], b["topic"]) for l in curriculum["levels"] for b in l["blocks"]}

out = {"passMark": PASS_MARK, "blocks": {}}
for bid, d in BLOCKS.items():
    assert bid in topics, bid
    r, l = d["reading"], d["listening"]
    assert len(r["questions"]) == 5 and len(l["questions"]) == 5, bid
    words = len(r["text"].split())
    (wmin, wmax), (lmin, lmax) = LIMITS[topics[bid][0]]
    assert wmin <= words <= wmax, (bid, "reading so'zlari", words)
    assert lmin <= len(l["lines"]) <= lmax and all(s in ("A", "B") for s, _ in l["lines"]), bid
    # To'g'ri/Noto'g'ri savollarda ikkalasi ham uchrasin (hammasi "True" bo'lib qolmasin).
    tf = [q[1][0] for q in r["questions"] + l["questions"] if "True" in q[1]]
    assert "True" in tf and "False" in tf, (bid, tf)
    out["blocks"][bid] = {
        "level": topics[bid][0],
        "topic": topics[bid][1],
        "reading": {"title": r["title"], "text": r["text"], "questions": qs(bid, "reading", r["questions"], r["text"])},
        "listening": {
            "title": l["title"],
            "lines": [{"speaker": s, "text": t} for s, t in l["lines"]],
            "questions": qs(bid, "listening", l["questions"], " ".join(t for _, t in l["lines"])),
        },
    }

os.makedirs(os.path.join(root, "src", "data", "blocks"), exist_ok=True)
json.dump(out, open(os.path.join(root, "src", "data", "blocks", "practice.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

# Mobil ilova uchun faqat ro'yxat (matn va savollarsiz).
manifest = {"passMark": PASS_MARK, "parts": ["reading", "listening"], "blocks": sorted(out["blocks"])}
json.dump(manifest, open(os.path.join(root, "..", "lingrow_flutter", "assets", "data", "block_practice.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(len(out["blocks"]), "blok:", ", ".join(sorted(out["blocks"])))
