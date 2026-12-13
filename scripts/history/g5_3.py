"""5-sinf «Tarixdan hikoyalar» — V bob (17–22-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_3 import TEXT

CHAPTER = "V bob. Savdo va aloqa"

TOPICS = [
    topic(17, "Tangalar — tarix guvohi", TEXT[17], [
        tf("Ilk tangalar Lidiya davlatida zarb etilgan.", "T", "Mil. avv. VIII–VII asrlarda Lidiyada."),
        tf("\"Darik\" tangasi kumushdan yasalgan.", "F", "Darik — 8,4 gramm sof oltindan."),
        tf("So'm 1994-yil 1-iyuldan muomalaga kiritilgan.", "T", "O'zbekiston milliy valyutasi shu kuni joriy etilgan."),
        tf("Lidiya tangalari Samarqand atrofida ham ko'plab topilgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("\"Tanga\" so'zi qaysi so'zdan olingan?", ["Turkiy \"tamg'a\" so'zidan", "Arabcha \"dinor\" so'zidan", "Forscha \"darik\" so'zidan", "Yunoncha \"starter\" so'zidan"], "Tanga — turkiy \"tamg'a\"dan."),
        mcq("Lidiya tangasida qaysi hayvon tasvirlangan?", ["Tulki", "Sher", "Burgut", "Ot"], "Tulki — bosh xudo Bassareyning ramzi."),
        mcq("Tanga topilgan joyiga qarab nimani aniqlash mumkin?", ["Davlatning savdo aloqalarini", "Hukmdorning bo'yini", "Xalq tilini", "Ob-havoni"], "Tanga qaysi mamlakatlarda topilsa, shular bilan savdo bo'lgan."),
        mcq("2009-yilda chiqarilgan 100 so'mlik tanga nimaga bag'ishlangan?", ["Toshkentning 2200 yilligiga", "Amir Temurning 660 yilligiga", "Mustaqillikning 18 yilligiga", "Samarqandning 2750 yilligiga"], "2009-yil — Toshkentning 2200 yilligi."),
    ], terms=[
        ("Tanga", "ramzlar tushirilgan, ma'lum og'irlik va qiymatdagi metall pul"),
        ("Starter", "Lidiyaning oltin tangasi"),
        ("Darik", "Doro I davridagi oltin tanga"),
        ("Yubiley", "voqea yoki shaxsning yoshini tantanali nishonlash"),
    ], dates=[
        ("Mil. avv. VIII–VII asrlar", "Lidiyada ilk tangalar"),
        ("1994-yil 1-iyul", "So'm muomalaga kiritildi"),
    ], people=[
        ("Doro I", "Eron podshosi, \"darik\" tangasini joriy etgan"),
    ]),

    topic(18, "Savdo yo'llari", TEXT[18], [
        tf("La'l yo'li Pomirdan boshlangan.", "T", "Pomirdan Eron, Mesopotamiya, Misrgacha."),
        tf("Buyuk Ipak yo'li miloddan keyingi II asrda ochilgan.", "F", "U miloddan avvalgi II asrda ochilgan."),
        tf("Buyuk Ipak yo'li faqat savdo uchun xizmat qilgan.", "F", "U madaniy va davlatlararo aloqalar yo'li ham bo'lgan."),
        tf("Buyuk Ipak yo'lida eng ko'p ot va tuyalar sotilgan.", "N", "Matnda asosiy mahsulot sifatida ipak aytilgan, ot-tuya savdosi haqida gap yo'q."),
        mcq("Buyuk Ipak yo'lining uzunligi qancha bo'lgan?", ["12 000 km", "1 200 km", "120 000 km", "5 000 km"], "12 000 km."),
        mcq("\"Shoh yo'li\"ga kim asos solgan?", ["Eron shohi Doro I", "Makedoniyalik Aleksandr", "Sin Shi Xuandi", "Navuxodonosor II"], "Doro I."),
        mcq("Buyuk Ipak yo'li qaysi shahardan boshlangan?", ["Sian", "Samarqand", "Bobil", "Memfis"], "Xitoydagi Sian shahridan."),
        mcq("Buyuk Ipak yo'li necha asr xizmat qilgan?", ["17 asr", "7 asr", "27 asr", "3 asr"], "O'n yetti asr davomida."),
    ], terms=[
        ("La'l (lojuvard)", "qimmatbaho ko'k tosh"),
        ("Karvonsaroy", "savdo yo'li bo'yidagi mehmonxona va omborxona"),
        ("Boj", "savdogarlardan olinadigan yig'im"),
    ], dates=[
        ("Mil. avv. 3–2-ming yilliklar", "La'l yo'li ochildi"),
        ("Mil. avv. II asr", "Buyuk Ipak yo'li ochildi"),
    ], people=[
        ("Doro I", "Eron shohi, \"Shoh yo'li\" asoschisi"),
    ]),

    topic(19, "Yangi dengiz savdo yo'llarining ochilishi", TEXT[19], [
        tf("Kolumb Ispaniya qirolligi xizmatida bo'lgan.", "T", "Ochilgan yerlar Ispaniya mulkiga aylangan."),
        tf("Kolumb o'zi kashf etgan yerni Amerika ekanini darhol bilgan.", "F", "U Hindistonga yetib keldim deb o'ylagan."),
        tf("O'rtayer dengizi yo'llari Usmonlilar nazoratida bo'lgan.", "T", "Shu sabab bu yo'llar yevropaliklar uchun xatarli edi."),
        tf("Kolumbning kemalarida 300 dan ortiq dengizchi bo'lgan.", "N", "Dengizchilar soni matnda aytilmagan."),
        mcq("Amerika qachon kashf etilgan?", ["1492-yil 12-oktabr", "1498-yil 20-may", "1453-yil 29-may", "1519-yil 20-sentabr"], "1492-yil 12-oktabr."),
        mcq("Hindistonga dengiz yo'lini kim ochgan?", ["Vasko da Gama", "Xristofor Kolumb", "Martin Bexaym", "Jak Iv Kusto"], "1498-yilda portugal sayyohi Vasko da Gama."),
        mcq("Kolumb ekspeditsiyasida nechta kema bo'lgan?", ["3 ta", "5 ta", "1 ta", "12 ta"], "Uchta kema."),
        mcq("Geografik kashfiyotlardan keyin jahon savdosida qaysi davlat yetakchilikka erishgan?", ["Angliya", "Usmonlilar davlati", "Xitoy", "Misr"], "Muhim dengiz yo'llari ustidagi Angliya."),
    ], terms=[
        ("Geografik kashfiyot", "avval noma'lum bo'lgan yerlarni izlab topish"),
        ("Admiral", "harbiy dengiz floti qo'mondonining oliy unvoni"),
        ("Astrolyabiya", "joy, vaqt va yulduzlar holatini aniqlash asbobi"),
        ("Kompas", "mili doim shimolni ko'rsatadigan asbob"),
        ("Port", "kema to'xtaydigan, yuk ortiladigan jihozlangan qirg'oq"),
    ], dates=[
        ("1492-yil 12-oktabr", "Amerika kashf etildi"),
        ("1498-yil", "Vasko da Gama Hindistonga dengiz yo'lini ochdi"),
    ], people=[
        ("Xristofor Kolumb", "admiral, Amerikani kashf etgan"),
        ("Vasko da Gama", "portugal sayyohi"),
    ]),

    topic(20, "Ishlab chiqarish texnikasining paydo bo'lishi", TEXT[20], [
        tf("Sanoatda texnika birinchi bo'lib Angliyada keng qo'llanilgan.", "T", "XVIII asrda Angliyada."),
        tf("\"Jenni\" mexanik urchug'ini Jeyms Uatt ixtiro qilgan.", "F", "\"Jenni\"ni Jeyms Xargrivs yaratgan; Uatt — bug' mashinasini."),
        tf("Ixtirolar dastlab to'qimachilik sohasida boshlangan.", "T", "Sifatli matoga talab oshgani sabab."),
        tf("Jon Key o'z ixtirosi uchun qirol mukofotini olgan.", "N", "Mukofot haqida matnda gap yo'q."),
        mcq("Edmund Kartrayt ixtirosi unumdorlikni necha baravar oshirgan?", ["40 baravar", "2 baravar", "15 baravar", "100 baravar"], "Mexanik to'quv texnikasi — 40 baravar."),
        mcq("Jon Key qaysi yili to'quv dastgohini ixtiro qilgan?", ["1733-yilda", "1807-yilda", "1876-yilda", "1492-yilda"], "1733-yilda."),
        mcq("Jeyms Uatt yaratgan dvigatel nima bilan harakatlangan?", ["Bug' bilan", "Benzin bilan", "Gaz bilan", "Elektr bilan"], "Benzin va gaz hali ishlatilmagani uchun — bug' bilan."),
        mcq("Xargrivs o'z ixtirosini kimning nomi bilan atagan?", ["Qizining", "Onasining", "Qirolichaning", "Shahrining"], "Qizining nomi bilan — \"Jenni\"."),
    ], terms=[
        ("Ishlab chiqarish texnikasi", "mehnatni yengillashtiradigan va unumdorlikni oshiradigan mashina"),
        ("Sanoat", "texnika yordamida xomashyodan tayyor mahsulot chiqaradigan soha"),
        ("Fabrika", "uskunalar bilan mahsulot ishlab chiqaradigan korxona"),
        ("Bug'", "suvning gaz holati"),
    ], dates=[
        ("XVIII asr", "Angliyada sanoat texnikasi joriy etildi"),
        ("1733-yil", "Jon Key to'quv dastgohini yaratdi"),
    ], people=[
        ("Jon Key", "to'quv dastgohi ixtirochisi"),
        ("Jeyms Xargrivs", "\"Jenni\" mexanik urchug'i muallifi"),
        ("Edmund Kartrayt", "mexanik to'quv texnikasi ixtirochisi"),
        ("Jeyms Uatt", "bug' mashinasini yaratgan ixtirochi"),
    ]),

    topic(21, "Transport vositalarining ixtiro etilishi", TEXT[21], [
        tf("Birinchi paroxodni Robert Fulton qurgan.", "T", "1807-yilda amerikalik mexanik R. Fulton."),
        tf("Paroxod Atlantika okeanini Kolumbdan sekinroq kesib o'tgan.", "F", "Paroxod — 26 kunda, Kolumb — 70 kunda."),
        tf("Raytlarning birinchi parvozi 12 soniya davom etgan.", "T", "3 metr balandlikda, 30 metr masofa."),
        tf("Stefenson parovozi Toshkentga ham olib kelingan.", "N", "Bu haqda matnda ma'lumot yo'q."),
        mcq("Birinchi parovozni kim yaratgan?", ["Jorj Stefenson", "Robert Fulton", "Jeyms Uatt", "Igor Sikorskiy"], "1814-yilda Jorj Stefenson."),
        mcq("Manchester va Liverpul orasidagi temiryo'l qaysi davlatda?", ["Angliyada", "AQShda", "Fransiyada", "Rossiyada"], "Ikkala shahar ham Angliyada."),
        mcq("Aka-uka Raytlar birinchi parvozni qachon amalga oshirgan?", ["1903-yilda", "1885-yilda", "1913-yilda", "1807-yilda"], "1903-yilda."),
        mcq("Fulton paroxodi soatiga qancha tezlikda suzgan?", ["8 km", "80 km", "10 km", "60 km"], "Dastlab soatiga 8 km."),
    ], terms=[
        ("Paroxod", "bug' dvigatelli kema"),
        ("Parovoz", "bug' dvigatelli, vagon tortadigan mashina"),
        ("Vagon", "temiryo'lda yuk va yo'lovchi tashiydigan g'ildirakli qurilma"),
        ("Konstruktor", "mashina va inshoot loyihasini tuzuvchi mutaxassis"),
    ], dates=[
        ("1807-yil", "R. Fulton birinchi paroxodni qurdi"),
        ("1814-yil", "J. Stefenson birinchi parovozni yaratdi"),
        ("1903-yil", "Raytlarning birinchi parvozi"),
    ], people=[
        ("Robert Fulton", "amerikalik mexanik, paroxod yaratuvchisi"),
        ("Jorj Stefenson", "ingliz ixtirochisi, parovoz va temiryo'l quruvchisi"),
        ("Uilber va Orvill Raytlar", "amerikalik aka-uka, samolyot yaratuvchilari"),
    ]),

    topic(22, "Aloqa vositalarining ixtiro etilishi", TEXT[22], [
        tf("Morze alifbosida harflar nuqta va tire bilan ifodalanadi.", "T", "Harflar o'rniga nuqta va tire."),
        tf("Telefonni 1837-yilda Semyuel Morze ixtiro qilgan.", "F", "Morze 1837-yilda telegrafni yaratgan; telefonni 1876-yilda Aleksandr Bell yaratgan."),
        tf("Radioto'lqinlar soniyasiga 300 ming km tezlikda tarqaladi.", "T", "Matnda shunday deyilgan."),
        tf("Birinchi faks apparati Yaponiyada yaratilgan.", "N", "Faks qayerda yaratilgani matnda aytilmagan."),
        mcq("SOS signali Morze alifbosida qanday beriladi?", ["Uch nuqta, uch tire, uch nuqta", "Uch tire, uch nuqta, uch tire", "Bitta nuqta va bitta tire", "Olti nuqta"], "··· — — — ···"),
        mcq("Halokat xabarini eshitish uchun \"radiosukunat\" qancha vaqtda bir belgilangan?", ["Har 5 daqiqada", "Har soatda", "Har 30 soniyada", "Kuniga bir marta"], "Har 5 daqiqada."),
        mcq("Popov radiosini qaysi shaharda namoyish qilgan?", ["Peterburgda", "Moskvada", "Londonda", "Nyu-Yorkda"], "1895-yil 7-mayda Peterburgda."),
        mcq("Aleksandr Bell qaysi qurilmani yaratgan?", ["Telefonni", "Telegrafni", "Radioni", "Faksni"], "1876-yilda simli telefonni."),
    ], terms=[
        ("Telegraf", "xabarni yozuv shaklida uzoqqa tez uzatuvchi qurilma"),
        ("Faks", "matn va rasm tasvirini telefon tarmog'i orqali uzatish"),
        ("Radio", "xabarni radioto'lqinlar orqali simsiz uzatuvchi qurilma"),
        ("SOS", "dengizdagi halokat signali"),
    ], dates=[
        ("1837-yil", "S. Morze telegraf va maxsus alifbo yaratdi"),
        ("1876-yil", "A. Bell telefonni yaratdi"),
        ("1895-yil 7-may", "A. Popov radioni namoyish etdi"),
    ], people=[
        ("Semyuel Morze", "amerikalik olim, telegraf va Morze alifbosi muallifi"),
        ("Aleksandr Bell", "telefon ixtirochisi"),
        ("Aleksandr Popov", "rus olimi, radio ixtirochisi"),
    ]),
]
