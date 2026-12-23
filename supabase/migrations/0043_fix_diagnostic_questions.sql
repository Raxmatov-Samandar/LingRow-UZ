-- Error DNA savollarini tuzatish: 17 savolda ikkinchi to'g'ri javob bor edi (masalan, "He gave a book to me."
-- yoki "The weather is very hot today."). Ilovadagi error_dna.json va saytdagi errorDna.ts bilan bir xil.
-- Yana 4 ta yozuv (e5, e26, e28, e30) — xatolar katalogidagi namunalar. Qayta ishga tushirsa ham zarari yo'q.
begin;

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['I saw beautiful sunset.', 'I saw a beautiful sunset.', 'I saw an beautiful sunset.', 'I saw beautiful the sunset.'], correct_index = 1,
  explanation = 'O''zbekchada article yo''q, shuning uchun biz ''a'' ni tushirib qoldiramiz. Ingliz tilida sanaladigan ot oldida ''a'' kerak: a beautiful sunset.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'I saw a beautiful sunset.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['He is an university student.', 'He is a university student.', 'He is university student.', 'He is university a student.'], correct_index = 1,
  explanation = '''University'' harfi ''u'' bo''lsa ham, tovushi ''yu'' (undosh) bo''lib eshitiladi, shuning uchun ''a'' ishlatiladi, ''an'' emas. Tovushga qaraymiz, harfga emas.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'He is a university student.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['I want to be doctor.', 'I want to be a doctor.', 'I want to be an doctor.', 'I want to be doctors.'], correct_index = 1,
  explanation = 'Kasb aytilganda ''a'' kerak: a doctor, a teacher, an engineer. O''zbekchada ''shifokor bo''laman'' — article yo''q, shuning uchun tushirib qoldiramiz.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'I want to be a doctor.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['I found it on the internet.', 'I found it on internet.', 'I found it on an internet.', 'I found it in internet.'], correct_index = 0,
  explanation = '''Internet'' oldida doim ''the'' keladi, predlogi esa ''on'': on the internet. O''zbekchada ''internetda'' deymiz — artikl yo''q, shuning uchun ''the'' tushib qoladi.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'She plays the piano very well.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['I go to school by bus.', 'I go to an school by bus.', 'I go to school by a bus.', 'I go to school by the bus.'], correct_index = 0,
  explanation = '''Go to school'', ''go to work'', ''by bus'' — bu turg''un iboralarda article ishlatilmaydi. Yodlab olish kerak.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'I go to school by bus.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['She is good in English.', 'She is good at English.', 'She is good on English.', 'She is good to English.'], correct_index = 1,
  explanation = '''Good AT something'' — biror narsani yaxshi bilish/uddalash. O''zbekcha ''ingliz tilida yaxshi'' tuzilishi ''in'' ishlatishga undaydi, lekin to''g''risi ''at''.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'She is good at English.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['Listen me carefully.', 'Listen to me carefully.', 'Listen at me carefully.', 'Listen on me carefully.'], correct_index = 1,
  explanation = '''Listen TO someone'' — ''to'' kerak. O''zbekcha ''meni tingla'' to''g''ridan-to''g''ri, shuning uchun ''to'' tushirib qoldiriladi.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'Listen to me carefully.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['If I will have time, I will help you.', 'If I have time, I will help you.', 'If I had time, I will help you.', 'If I would have time, I will help you.'], correct_index = 1,
  explanation = 'First Conditional: ''if'' qismida Present Simple (have), asosiy qismda ''will''. ''If'' dan keyin ''will'' ishlatilmaydi.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'If I have time, I will help you.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['Always I drink tea in the morning.', 'I always drink tea in the morning.', 'I drink always tea in the morning.', 'I drink tea in always the morning.'], correct_index = 1,
  explanation = 'Chastota ravishlari (always, usually, often) asosiy fe''ldan OLDIN keladi: I always drink. O''zbekchada ''doim'' gap boshiga qo''yiladi, shuning uchun bu xato ko''p.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'I always drink tea in the morning.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['I like very much this song.', 'I like this song very much.', 'I very like this song.', 'I this song like very much.'], correct_index = 1,
  explanation = '''Very much'' gap oxiriga keladi: I like this song very much. O''zbekcha ''bu qo''shiqni juda yaxshi ko''raman'' tuzilishi chalkashtiradi.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'I like this song very much.';

update diagnostic_questions set prompt = 'Choose the correct sentence:',
  options = array['He gave to me a book.', 'He gave me a book.', 'He gave a book me.', 'He me gave a book.'], correct_index = 1,
  explanation = '''Give someone something'' — ''to'' kerak emas: gave me a book. ''To'' bilan tartib boshqacha: gave a book to me. ''Gave to me a book'' va ''gave a book me'' — xato.'
where prompt = 'Choose the correct sentence:' and options[correct_index + 1] = 'He gave me a book.';

update diagnostic_questions set prompt = 'Choose the correct word. I bought a new phone from the ___.',
  options = array['magazine', 'shop', 'library', 'kitchen'], correct_index = 1,
  explanation = '''Magazin'' o''zbekchada do''kon, lekin inglizcha ''magazine'' — jurnal! Do''kon = shop/store. Bu klassik ''yolg''on do''st'' (false friend).'
where prompt = 'Choose the correct word. I bought a new phone from the ___.' and options[correct_index + 1] = 'shop';

update diagnostic_questions set prompt = 'Choose the correct word. My mother makes the best plov. She is a great ___.',
  options = array['cooker', 'cook', 'kitchen', 'recipe'], correct_index = 1,
  explanation = '''Cook'' — oshpaz, ovqat pishiradigan odam. ''Cooker'' — gaz plita, odam emas! ''Kitchen'' — oshxona, ''recipe'' — retsept.'
where prompt = 'Choose the correct word. My father works as a ___ in a company.' and options[correct_index + 1] = 'manager';

update diagnostic_questions set prompt = 'Choose the correct word. I need to ___ my English before the exam.',
  options = array['repeat', 'improve', 'translate', 'grow'], correct_index = 1,
  explanation = '''Improve'' — yaxshilash. O''zbek o''quvchilar ko''pincha ''repeat'' (takrorlash) ishlatadi, lekin bu yerda ''improve'' to''g''ri.'
where prompt = 'Choose the correct word. I need to ___ my English before the exam.' and options[correct_index + 1] = 'improve';

update diagnostic_questions set prompt = 'Choose the correct word. She is very ___ and always helps others.',
  options = array['selfish', 'kind', 'comfortable', 'actual'], correct_index = 1,
  explanation = '''Kind'' — mehribon. ''Selfish'' — xudbin, ma''nosi teskari. ''Comfortable'' — qulay, odamning fe''li haqida ishlatilmaydi. ''Actual'' — haqiqiy, ''aktual'' emas.'
where prompt = 'Choose the correct word. She is very ___ and always helps others.' and options[correct_index + 1] = 'kind';

update diagnostic_questions set prompt = 'Choose the correct word. It is 40 degrees today. The weather is very ___.',
  options = array['heat', 'hot', 'cold', 'temperature'], correct_index = 1,
  explanation = '''Hot'' — issiq (sifat). ''Heat'' — issiqlik, ''temperature'' — harorat: ikkalasi ot, ''very'' dan keyin esa sifat keladi. 40 daraja — ''cold'' (sovuq) emas.'
where prompt = 'Choose the correct word. The weather is very ___ today.' and options[correct_index + 1] = 'warm';

update diagnostic_questions set prompt = 'Choose the correct word. This exam was very ___, I couldn''t answer half.',
  options = array['difficult', 'hardly', 'heavy', 'strong'], correct_index = 0,
  explanation = '''Difficult'' — qiyin (''hard'' ham shu ma''noda). ''Hardly'' esa ''deyarli … emas'' degani. ''Heavy'' — og''ir (vazn), ''strong'' — kuchli: imtihon haqida ishlatilmaydi.'
where prompt = 'Choose the correct word. This exam was very ___, I couldn''t answer half.' and options[correct_index + 1] = 'difficult';

update error_catalog set wrong_example = 'London is capital of England.', correct_example = 'London is the capital of England.',
  uzbek_root_cause = 'O''zbekchada "Angliya poytaxti" deymiz — ot oldida hech narsa turmaydi, artikl unutiladi.', explanation = '"… of …" bilan aniqlangan ot oldidan "the" keladi: the capital of England, the end of the film.'
where wrong_example = 'He plays guitar every day.';

update error_catalog set wrong_example = 'He has a sympathetic new car.', correct_example = 'He has a lovely new car.',
  uzbek_root_cause = '"Sympathetic" — "hamdard", "chiroyli, yoqimli" emas (false friend).', explanation = 'Yoqimli yoki chiroyli narsa haqida: nice, lovely. "Sympathetic" — birovning dardini tushunadigan odam.'
where wrong_example = 'He is very sympathetic, everyone likes him.';

update error_catalog set wrong_example = 'Climate change is a very actual problem.', correct_example = 'Climate change is a very important problem.',
  uzbek_root_cause = '"Actual" — "haqiqiy", "dolzarb" emas (false friend).', explanation = '"Dolzarb" — important yoki topical. "Actual" — haqiqiy: the actual price.'
where wrong_example = 'Actually, I work as a teacher every day.';

update error_catalog set wrong_example = 'My uncle works in a shoe fabric.', correct_example = 'My uncle works in a shoe factory.',
  uzbek_root_cause = '"Fabric" — "mato", "fabrika" emas (false friend).', explanation = '"Fabrika" — factory. "Fabric" — mato, gazlama.'
where wrong_example = 'My friend is very nervous, she gets angry quickly.';

commit;

-- Tekshiruv: 17 va 4 chiqishi kerak.
select (select count(*) from diagnostic_questions where options && array['I saw an beautiful sunset.', 'He is university a student.', 'I want to be an doctor.', 'I found it on internet.', 'I go to an school by bus.', 'She is good to English.', 'Listen on me carefully.', 'If I would have time, I will help you.', 'I drink tea in always the morning.', 'I very like this song.', 'He gave a book me.', 'library', 'cooker', 'grow', 'selfish', 'heat', 'hardly']) as savollar,
       (select count(*) from error_catalog where wrong_example in ('London is capital of England.', 'He has a sympathetic new car.', 'Climate change is a very actual problem.', 'My uncle works in a shoe fabric.')) as katalog;
