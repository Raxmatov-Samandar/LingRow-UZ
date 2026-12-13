"""5-sinf «Tarixdan hikoyalar» — XI–XIII boblar (45–52-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_8 import TEXT

CH11 = "XI bob. O'zbekiston mustaqil taraqqiyot yo'lida"
CH12 = "XII bob. Dunyo xalqlari XXI asrda"
CH13 = "XIII bob. Yangi O'zbekiston"

CH11_TOPICS = [
    topic(45, "O'zbekiston davlat mustaqilligining qo'lga kiritilishi", TEXT[45], [
        tf("Prezidentlik lavozimi O'zbekistonda 1990-yil 24-martda ta'sis etilgan.", "T", "Shu kuni Islom Karimov Prezident etib saylangan."),
        tf("Mustaqillik kuni 31-avgust deb belgilangan.", "F", "31-avgustda qonun qabul qilingan; Mustaqillik kuni — 1-sentabr."),
        tf("Qoraqalpog'iston o'z Konstitutsiyasi va ramzlariga ega.", "T", "U O'zbekiston tarkibidagi respublika."),
        tf("Davlat madhiyasi matnini Islom Karimov yozgan.", "N", "Madhiya muallifi matnda aytilmagan."),
        mcq("\"Prezident\" so'zi nimani anglatadi?", ["Oldinda o'tiruvchi", "Xalq vakili", "Bosh qo'mondon", "Qonun chiqaruvchi"], "Lotincha: oldinda o'tiruvchi."),
        mcq("Davlat bayrog'i qachon tasdiqlangan?", ["1991-yil 18-noyabr", "1992-yil 2-iyul", "1992-yil 10-dekabr", "1991-yil 1-sentabr"], "Bayroq — 1991-yil 18-noyabr; gerb — 1992-yil 2-iyul; madhiya — 1992-yil 10-dekabr."),
        mcq("Islom Karimov mustaqil O'zbekiston Prezidenti etib qachon saylangan?", ["1991-yil 29-dekabr", "1990-yil 24-mart", "1989-yil 23-iyun", "1992-yil 2-iyul"], "1991-yil 29-dekabrda, muqobillik asosida."),
        mcq("\"Muqobillik\" nimani bildiradi?", ["Lavozimga kamida ikki nomzod bo'lishi", "Saylovsiz tayinlash", "Bir umrga saylash", "Faqat bitta nomzod"], "Nomzodlar ikkitadan kam bo'lmasligi."),
    ], terms=[
        ("Prezident", "ma'lum muddatga saylanadigan davlat boshlig'i"),
        ("Gerb", "davlat muhri, pul va hujjatlardagi farqli belgi"),
        ("Bayroq", "davlat mustaqilligining asosiy ramzi"),
        ("Muqobillik", "lavozimga nomzodlarning ikkitadan kam bo'lmasligi"),
    ], dates=[
        ("1990-yil 24-mart", "Islom Karimov Prezident etib saylandi"),
        ("1991-yil 31-avgust", "Davlat mustaqilligi to'g'risidagi qonun qabul qilindi"),
        ("1991-yil 1-sentabr", "Mustaqillik kuni"),
        ("1991-yil 18-noyabr", "Davlat bayrog'i tasdiqlandi"),
        ("1992-yil 2-iyul", "Davlat gerbi tasdiqlandi"),
        ("1992-yil 10-dekabr", "Davlat madhiyasi tasdiqlandi"),
    ], people=[
        ("Islom Karimov", "O'zbekistonning Birinchi Prezidenti (1938–2016)"),
    ]),

    topic(46, "O'zbekiston iqtisodiyotidagi yutuqlar", TEXT[46], [
        tf("O'zbekiston 2003-yilda g'alla mustaqilligiga erishgan.", "T", "Shu yili 5,1 mln tonna g'alla yetishtirilgan."),
        tf("G'alla mustaqilligi uchun paxta maydonlari kengaytirilgan.", "F", "Paxta maydonlari qisqartirilib, o'rniga g'alla ekilgan."),
        tf("Fermer xo'jaliklari 2007-yilda to'la qaror topgan.", "T", "Bu g'allani eksport qilishga imkon yaratgan."),
        tf("2019-yilda O'zbekiston paxta yetishtirishda dunyoda birinchi o'rinni olgan.", "N", "Matnda faqat \"yetakchi o'rinlarda\" deyilgan."),
        mcq("2003-yilda qancha g'alla yetishtirilgan?", ["5,1 million tonna", "8 million tonna", "3 million tonna", "620 ming tonna"], "5 mln 100 ming tonna."),
        mcq("Bir tonna paxtadan o'rtacha qancha tola olinadi?", ["320–350 kg", "620 kg", "110 kg", "3500 kg"], "320–350 kg tola, 620 kg chigit."),
        mcq("Ittifoq parchalangach, eng og'ir paytda g'alla zaxirasi qancha vaqtga yetardi?", ["Bir haftaga", "Bir oyga", "Bir yilga", "Bir kunga"], "Atigi bir haftalik zaxira qolgan."),
        mcq("Kimyo sanoati qishloq xo'jaligiga nima beradi?", ["Mineral o'g'it va zararkunandalarga qarshi vositalar", "Traktor va kombaynlar", "Elektr energiyasi", "Gazlama"], "O'g'itlar hosildorlikni oshiradi."),
    ], terms=[
        ("Iqtisodiyot", "aholini zarur narsalar bilan ta'minlovchi xo'jalik, ishlab chiqarish"),
        ("Eksport", "mahsulotni chet elga sotish"),
        ("Yarmarka", "mahsulotlar ko'rgazmasi va savdosi"),
        ("Chigit", "paxta urug'i"),
    ], dates=[
        ("2003-yil", "G'alla mustaqilligiga erishildi"),
        ("2007-yil", "Fermer xo'jaliklari to'la qaror topdi"),
        ("2019-yil", "8 mln tonnadan ortiq g'alla yetishtirildi"),
    ]),

    topic(47, "Ma'naviy-ma'rifiy yuksalish", TEXT[47], [
        tf("O'zbek tiliga davlat tili maqomi 1989-yil 21-oktabrda berilgan.", "T", "Birinchi Prezident tashabbusi bilan."),
        tf("Sovet davrida Navro'z davlat bayrami bo'lgan.", "F", "U \"eskilik sarqiti\" deb taqiqlangan, 1990-yilda tiklangan."),
        tf("O'zbekistonda 130 dan ortiq millat vakillari yashaydi.", "T", "130 dan ortiq millat va elat."),
        tf("Qadimda Navro'z kunlari bozorlar yopilgan.", "N", "Matnda urushlar to'xtatilgani aytilgan, bozorlar haqida emas."),
        mcq("\"O'zbek tili bayrami kuni\" qaysi sana?", ["21-oktabr", "21-mart", "1-sentabr", "8-dekabr"], "21-oktabr."),
        mcq("Maktablarda o'zbek tilidan tashqari yana nechta tilda ta'lim beriladi?", ["6 ta", "16 ta", "3 ta", "130 ta"], "Qoraqalpoq, rus, tojik, turkman, qozoq va qirg'iz tillarida."),
        mcq("O'zbekistonda nechta diniy konfessiya tashkilotlari faoliyat yuritadi?", ["16 ta", "6 ta", "130 ta", "7 ta"], "16 diniy e'tiqodga mansub tashkilotlar."),
        mcq("Navro'z qaysi yildan qayta tiklangan?", ["1990-yildan", "1991-yildan", "1989-yildan", "2019-yildan"], "1990-yildan, 21-mart dam olish kuni."),
    ], terms=[
        ("Qadriyat", "insonlar uchun qadrli, qimmatli bo'lgan narsalar"),
        ("Diniy bag'rikenglik", "turli e'tiqoddagilarning bir-birini hurmat qilishi"),
        ("Hadis ilmi", "Payg'ambar so'zlari va ko'rsatmalarini to'plash va saralash ilmi"),
    ], dates=[
        ("1989-yil 21-oktabr", "O'zbek tiliga davlat tili maqomi berildi"),
        ("1990-yil", "Navro'z qayta tiklandi"),
        ("2019-yil 21-oktabr", "\"O'zbek tili bayrami kuni\" belgilandi"),
    ]),

    topic(48, "O'zbekiston va jahon", TEXT[48], [
        tf("O'zbekiston 100 dan ortiq davlat bilan hamkorlik qiladi.", "T", "Rossiya, Xitoy, Koreya, Yaponiya, AQSh va boshqalar."),
        tf("Asakadagi avtomobil zavodi Yaponiya bilan hamkorlikda qurilgan.", "F", "U Janubiy Koreyaning \"DAEWOO\" kompaniyasi bilan qurilgan."),
        tf("Prezident Sh. Mirziyoyev Nagoya universitetining faxriy doktori bo'lgan.", "T", "2019-yilgi tashrif chog'ida."),
        tf("Asakada yiliga 1 million avtomobil ishlab chiqariladi.", "N", "Ishlab chiqarish hajmi matnda berilmagan."),
        mcq("Asakada birinchi avtomobil qachon ishlab chiqarilgan?", ["1996-yil 26-mart", "1991-yil 1-sentabr", "2019-yil 17-dekabr", "1992-yil 2-mart"], "1996-yil 26-mart."),
        mcq("O'zbekiston nechanchi avtomobil ishlab chiqaruvchi davlat bo'lgan?", ["28-davlat", "50-davlat", "6-davlat", "100-davlat"], "28-davlat."),
        mcq("O'zbekistonning eng yirik savdo hamkori qaysi davlat?", ["Rossiya", "Xitoy", "Yaponiya", "AQSh"], "Rossiya Federatsiyasi."),
        mcq("O'zbekiston qaysi yilgacha rivojlangan 50 davlat qatoriga kirishni maqsad qilgan?", ["2030-yilgacha", "2021-yilgacha", "2050-yilgacha", "2003-yilgacha"], "2030-yilgacha."),
    ], terms=[
        ("Korporatsiya", "yirik hissadorlik jamiyati"),
        ("Qo'shma korxona", "ikki yoki undan ortiq davlat sheriklari birga tuzgan korxona"),
        ("Nobel mukofoti", "Alfred Nobel vasiyati bilan ta'sis etilgan xalqaro mukofot"),
    ], dates=[
        ("1996-yil 26-mart", "Asakada birinchi avtomobil ishlab chiqarildi"),
        ("2018-yil", "Prezidentning AQShga tashrifi"),
        ("2019-yil 17–20-dekabr", "Prezidentning Yaponiyaga tashrifi"),
    ], people=[
        ("Alfred Nobel", "shvetsiyalik ixtirochi, dinamitni ixtiro qilgan"),
    ]),
]

CH12_TOPICS = [
    topic(49, "Dunyo xavfsizligiga tahdid", TEXT[49], [
        tf("Afg'oniston xalqi 40 yildan ortiq urush sharoitida yashagan.", "T", "Fuqarolar urushi tufayli."),
        tf("2001-yil 11-sentabr hujumi Londonda sodir bo'lgan.", "F", "Hujum AQShning Nyu-York shahrida bo'lgan."),
        tf("Orol dengizi bir paytlar dunyodagi to'rtinchi yirik ko'l bo'lgan.", "T", "Guterrish shunday deb ta'kidlagan."),
        tf("Orol dengizi 2030-yilgacha to'liq tiklanadi.", "F", "Matnda Orolni avvalgi holiga qaytarib bo'lmasligi aytilgan."),
        mcq("Islom Karimovga suiqasd qachon uyushtirilgan?", ["1999-yil 16-fevral", "2001-yil 11-sentabr", "2005-yil", "1997-yil"], "1999-yil 16-fevralda Toshkentda."),
        mcq("Orol fojiasining asosiy sababi nima?", ["Amudaryo va Sirdaryodan yetarli suv kelmagani", "Zilzila", "Dengizga neft to'kilgani", "Iqlimning sovushi"], "Daryolar suvi dengizga yetib bormagan."),
        mcq("Ekstremizm nima?", ["Maqsadga zo'ravonlik va terror bilan erishish yo'li", "Diniy bag'rikenglik", "Tinch namoyish", "Xalqaro savdo"], "Keskin choralar — zo'ravonlik, kuch ishlatish."),
        mcq("Orol bo'yiga kelgan BMT Bosh kotibi kim?", ["Antonio Guterrish", "Islom Karimov", "Sinzo Abe", "Si Szinpin"], "A. Guterrish."),
    ], terms=[
        ("Mintaqaviy mojaro", "biror hududdagi davlatlar nizosi yoki fuqarolar urushi"),
        ("Ekstremizm", "maqsadga zo'ravonlik bilan erishish yo'li"),
        ("Aqida", "muhokamasiz ishonilishi talab qilinadigan qoidalar"),
        ("Ekologiya", "atrof-muhit holati"),
    ], dates=[
        ("1999-yil 16-fevral", "Toshkentda Prezidentga suiqasd"),
        ("2001-yil 11-sentabr", "Nyu-Yorkdagi terror hujumi"),
        ("2018-yil", "BMT rahnamoligida Orol bo'yi jamg'armasi tuzildi"),
    ], people=[
        ("Antonio Guterrish", "BMT Bosh kotibi"),
    ]),
]

CH13_TOPICS = [
    topic(50, "Milliy tiklanishdan — milliy yuksalish sari", TEXT[50], [
        tf("Shavkat Mirziyoyev 13 yil Bosh vazir bo'lgan.", "T", "2016-yilgacha."),
        tf("Harakatlar strategiyasi uch yo'nalishdan iborat.", "F", "U besh yo'nalishdan iborat."),
        tf("Besh tashabbus Bo'ka tumanidan boshlab amalga oshirilgan.", "T", "Toshkent viloyatining Bo'ka tumanidan."),
        tf("Besh tashabbusning biri chet tillarini o'rganishga bag'ishlangan.", "F", "Beshtasi: san'at, sport, kompyuter, kitobxonlik va xotin-qizlar bandligi."),
        mcq("Sh. Mirziyoyev Prezident etib qachon saylangan?", ["2016-yil 4-dekabr", "2016-yil 2-sentabr", "2017-yil 1-yanvar", "2019-yil 22-dekabr"], "2016-yil 4-dekabr."),
        mcq("Harakatlar strategiyasi qachon e'lon qilingan?", ["2017-yilda", "2016-yilda", "2019-yilda", "2021-yilda"], "2017-yilda."),
        mcq("Qaysi biri besh tashabbusga kiradi?", ["Kitobxonlikni keng targ'ib qilish", "Paxta maydonlarini kengaytirish", "Yangi shahar qurish", "Armiyani qisqartirish"], "To'rtinchi tashabbus — kitobxonlik."),
        mcq("\"Milliy yuksalish\" nimani anglatadi?", ["Rivojlangan 50 davlat qatoriga kirish va turmushni yuksaltirish", "Mustaqillikni e'lon qilish", "Yangi davlat ramzlarini qabul qilish", "Paxta yakkahokimligi"], "10–15 yilda rivojlangan 50 davlat qatoriga kirish."),
    ], terms=[
        ("Strategiya", "uzoq muddatli harakat rejasi"),
        ("Qonun ustuvorligi", "hamma — tashkilotlar, amaldorlar va fuqarolar qonunga bo'ysunishi"),
        ("Tashabbus", "biror ishni boshlash taklifi"),
    ], dates=[
        ("2016-yil 4-dekabr", "Sh. Mirziyoyev Prezident etib saylandi"),
        ("2017-yil", "Harakatlar strategiyasi e'lon qilindi"),
        ("2019-yil", "Besh muhim tashabbus ilgari surildi"),
    ], people=[
        ("Shavkat Mirziyoyev", "O'zbekiston Prezidenti"),
    ]),

    topic(51, "Ta'lim-tarbiya — Prezident faoliyatining bosh maqsadi", TEXT[51], [
        tf("Yurtimiz ikki marta Uyg'onish davrini boshidan kechirgan.", "T", "X–XII va XIV–XV asrlarda."),
        tf("Prezident maktabiga 7-sinfni bitirganlar qabul qilinadi.", "F", "4-sinfni bitirganlar orasidan tanlov asosida qabul qilingan."),
        tf("Yoshlar mamlakat aholisining 60 foizini tashkil etadi.", "T", "Matnda shunday deyilgan."),
        tf("Prezident maktabi o'quvchilari haftada 6 kun o'qiydi.", "F", "Ular haftada 5 kun o'qiydi."),
        mcq("Prezident maktabiga birinchi qabulda nechta o'quvchi olingan?", ["144 nafar", "60 nafar", "30 nafar", "500 nafar"], "144 nafar."),
        mcq("Prezident maktab o'quvchilarini qanday atagan?", ["\"Oltin fond\"", "\"Kelajak yulduzlari\"", "\"Yosh olimlar\"", "\"Vatan qo'riqchilari\""], "O'zbekistonning \"oltin fondi\"."),
        mcq("Prezident maktabi o'quvchilari uchun asosiy o'lchov nima?", ["Dunyoning nufuzli universitetlariga kira olish", "Sport musobaqalarida g'alaba", "Eng ko'p kitob o'qish", "Olimpiada medali soni"], "Nufuzli universitetlarga kirish."),
        mcq("Ikkinchi Uyg'onish davri qaysi asrlarga to'g'ri keladi?", ["XIV–XV asrlar", "X–XII asrlar", "XVII–XVIII asrlar", "XX asr"], "XIV–XV asrlar (Temuriylar davri)."),
    ], terms=[
        ("Uyg'onish davri (Renessans)", "ilm-fan va madaniyat gullagan davr"),
        ("Iqtidorli", "alohida qobiliyatga ega"),
        ("O'zlikni anglash", "o'z xalqi va ajdodlarini bilish, qadrlash"),
    ], dates=[
        ("X–XII asrlar", "Birinchi Uyg'onish davri"),
        ("XIV–XV asrlar", "Ikkinchi Uyg'onish davri"),
        ("2019-yil 10-sentabr", "Prezident Prezident maktabiga tashrif buyurdi"),
    ]),

    topic(52, "XXI asr — ilm-fan va taraqqiyot asri", TEXT[52], [
        tf("\"Ilm\" va \"fan\" so'zlari bir ma'noni anglatadi.", "T", "Ikkalasi ham bilimlar tizimini bildiradi."),
        tf("Nanotexnologiya texnikani kattalashtirish demakdir.", "F", "Nanotexnologiya — texnologiyalarning ixchamlashuvi, mittilashuvi."),
        tf("Inson texnika rivoji tufayli Oyga qo'nishga muvaffaq bo'lgan.", "T", "Matnda shunday deyilgan."),
        tf("Birinchi fleshkani o'zbek olimi ixtiro qilgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Ilm-fan va texnikadagi ulkan yutuqlar tarixga qanday nom bilan kirgan?", ["Fan-texnika inqilobi", "Uyg'onish davri", "Sanoat yarmarkasi", "Harakatlar strategiyasi"], "Fan-texnika inqilobi."),
        mcq("\"Nano\" nimani anglatadi?", ["Milliarddan bir ulush", "Mingdan bir ulush", "Million baravar", "Juda katta"], "Milliardning bir bo'lagi."),
        mcq("\"Kuch — bilim va tafakkurda\" so'zlari kimga tegishli?", ["Islom Karimov", "Abu Ali ibn Sino", "Alfred Nobel", "Mirzo Ulug'bek"], "Birinchi Prezident Islom Karimov."),
        mcq("Qaysi biri texnikaga misol bo'lolmaydi?", ["Qadriyat", "Ekskavator", "Kompyuter", "Kombayn"], "Qadriyat — ma'naviy tushuncha."),
    ], terms=[
        ("Ilm (fan)", "dunyodagi bilimlar tizimi"),
        ("Texnika", "mehnatni yengillashtiruvchi mashina va asboblar majmui"),
        ("Nanotexnologiya", "o'ta mitti o'lchamdagi texnologiya"),
        ("Fan-texnika inqilobi", "ilm va texnikadagi ulkan yutuqlar davri"),
    ]),
]

CHAPTERS = [(CH11, CH11_TOPICS), (CH12, CH12_TOPICS), (CH13, CH13_TOPICS)]
