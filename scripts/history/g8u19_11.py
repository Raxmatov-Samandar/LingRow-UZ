"""8-sinf «O'zbekiston tarixi» (2019) — 38–40-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: Sa'diy misralarining "BMT Tinchlik Kengashi binosi peshtoqida" yozilgani haqidagi da'vo aniq emas
(ular BMT binosidagi gilamda keltirilgani aytiladi) — "aytilishicha, BMT binosida" deb berildi; Mashrabning
tug'ilgan yili manbalarda 1640 yoki 1653 — darslikdagi 1640 qoldirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. XVIII–XIX asrning birinchi yarmida Qo'qon xonligi"

TEXT = {
    38: [
        "## Qo'qon adabiy muhiti",
        "Qo'qon, Marg'ilon, Andijon, Namangan, Toshkent savdo-hunarmandchilik bilan birga madaniyat markazlari ham edi: birgina Qo'qonda 120 maktabxona, 40 madrasa va masjid bo'lgan. Umarxon ilm, adabiyot va madrasa ta'limiga katta e'tibor berdi. U va uning rafiqasi shoira Nodiraning sa'y-harakati bilan XIX asr boshida Qo'qon adabiy muhiti shakllandi. Umarxon \"Amiriy\" taxallusi bilan she'rlar yozgan, atrofida 70 dan ortiq shoir to'plangan. 1821-yilda Fazliy Namangoniy uning topshirig'i bilan 63 shoir she'rlaridan iborat \"Majmuayi shoiron\" to'plamini tuzdi. Arab va fors kitoblari o'zbek tiliga tarjima qilindi, noyob qo'lyozmalar ko'chirildi.",
        "## Maxmur, Gulxaniy, Mashrab",
        "Maxmur (Mahmud, 1844-yilda vafot etgan) Madrasayi Mirda o'qib, keyin sipohi bo'lgan; uning hajviy devonida 69 asar bor. \"Hapalak\" she'rida bir qishloq misolida butun xonlikdagi qashshoqlikni ko'rsatib, o'zbek adabiyotida ijtimoiy hajvni yuksaltirgan. Gulxaniy (Muhammad Sharif, 1770-yilda tug'ilgan) Namanganda mardikorlik, Qo'qonda hammomda o't yoquvchi (go'laxlik) qilgan, taxallusi ham shundan. U o'zbek she'riyatiga masalni mustaqil janr sifatida kiritgan: \"Zarbulmasal\"dagi \"Maymun bilan Najjor\", \"Tuya bilan Bo'taloq\" masallari va qushlar obrazlari orqali jamiyat illatlarini fosh etgan. Undan oldinroq yashagan namanganlik Boborahim Mashrab (1640–1711) ko'p yurtlarni kezgan, zulm va soxta din peshvolarini tanqid qilgan va 1711-yilda dinga shak keltirganlikda ayblanib qatl etilgan.",
        "## Uvaysiy va Nodira",
        "Jahon otin Uvaysiy (1779–1845) ma'rifatli oilada o'sib, Navoiy, Lutfiy, Bobur, Fuzuliy ijodini o'rgangan. Umarxon Qo'qon taxtiga chiqqach, u saroyga taklif etilib, ko'plab yoshlarga murabbiylik qildi va Nodira bilan ijodiy hamkorlik qildi; undan to'rt devon va uchta doston meros qolgan. Andijon hokimi Rahmonqulibiyning qizi Mohlaroyim Nodira Umarxonga turmushga chiqqan; o'g'li Madalixon davrida davlat ishlarida faol qatnashib, madrasalar qurdirdi, olim, xattot va naqqoshlarni Qo'qonga to'pladi. U o'zbek va tojik tillarida \"Nodira\", \"Komila\", \"Maknuna\" taxalluslari bilan ijod qilib, 10 ming misraga yaqin meros qoldirgan.",
        "## Tarixnavislik va me'morchilik",
        "Fazliy Namangoniy 1822-yilda \"Umarnoma\"ni yozib tugatdi. Mirzo Qalandar Mushrif Isfarangiy \"Shohnomayi nusratpayom\"ni, Norbo'tabiyning nabirasi Muhammad Hakimxon to'ra (1802–1870) \"Muntaxab ut-tavorix\"ni yozgan; bu Buxoro va Qo'qon tarixi bo'yicha muhim manba. Toshkentlik Muhammad Solihning \"Tarixi jadidayi Toshkand\" asari XV–XIX asrlar Toshkent va Qo'qon tarixini yoritadi. Buxorodan usta binokorlar taklif etilib, ko'plab inshootlar qurildi: XVIII asr oxirida qurilgan Norbo'tabiy madrasasi (Madrasayi Mir), XIX asr boshidagi Daxmayi Shohon maqbarasi, Madalixon, Jome, Mingoyim madrasalari, Xudoyorxon o'rdasi. Toshkentda Baroqxon va Ko'kaldosh madrasalari ta'mirlanib, Shayx Xovandi Tohur majmuasi hozirgi qiyofasini oldi.",
    ],
    39: [
        "## Maktabxonalar",
        "Boshlang'ich ta'lim maktabxonada berilgan; xonlikda 350 ga yaqin maktabxona bo'lgan. Unda arab yozuvida savod chiqarish, hisob, odob-axloq va din asoslari o'rgatilgan. O'g'il bolalar maktablari masjid, madrasa qoshida yoki maktabdor uyida, qizlar maktablari esa otinlar yoki badavlat kishilar uyida ochilgan. Mashhur otinlardan biri shoira Dilshodi Barno bo'lib, u yarim asrdan ortiq maktabdorlik qilib, yuzlab qizlarni savodli qilganini yozib qoldirgan; uning iqtidorli shogirdi Anbar otin edi. Dilshod otinning \"Muhojirlar tarixi\" asarida xonlikdagi urushlarning xalq hayotiga ta'siri tasvirlangan.",
        "## Ta'lim tartibi va mazmuni",
        "Maktabxonalarda 10–60 o'quvchi bo'lgan; 5–12 yoshli bolalar qabul qilinib, o'qish 5–7 yil davom etgan. Darslar quyosh chiqqandan kechgacha bo'lib, juma va bayram kunlari, yozda va ramazonda ta'til berilgan. Avval arab alifbosi, harflarning shakllari va belgilar o'rganilgan; \"Duoyi salom\"ni yoza olgan bola \"xati chiqqan\" hisoblangan. Keyin \"Haftiyak\", \"Tajvid\", Qur'on, \"Farzi ayn\", \"Chor kitob\" o'qitilgan. So'ng So'fi Olloyorning \"Sabot ul-ojizin\" asari va uning forscha asli \"Maslak ul-muttaqin\", Sa'diyning \"Bo'ston\" va \"Guliston\"i, Hofiz devoni o'qilgan. Aytilishicha, \"Guliston\"dagi insonlar bir vujud a'zolaridek ekani haqidagi misralar BMT binosida keltirilgan. Navoiy she'rlari, husnixat va hisob ham o'rgatilgan.",
        "## Madrasa ta'limi",
        "1841-yilda Qo'qon madrasalarida 1000 ga yaqin talaba o'qigan, ularni mutavakkillar boshqargan. Madrasaga 13–15 yoshdan qabul qilinib, o'qish 15–20 yilgacha davom etgan. Kalom, qiroat, hadis, fiqh, arab grammatikasi, mantiq, notiqlik, xattotlik, shuningdek tarix, adabiyot, geografiya va matematika o'qitilgan; \"Kalila va Dimna\" va \"Qobusnoma\" ham o'rganilgan.",
    ],
    40: [
        "## Jahon taraqqiyoti",
        "G'arbiy Yevropada XVI asr o'rtalaridan qo'l mehnati taqsimotiga asoslangan korxonalar — manufakturalar paydo bo'ldi. XVIII asrning ikkinchi yarmida bug' mashinasi ixtiro qilinib, fabrika-zavodlar, parovoz, paroxod, temir yo'llar, domna pechlari vujudga keldi. Savdo va mustamlakalardan to'plangan boylik sanoatga sarmoya bo'ldi, mashinasozlik va og'ir sanoat rivojlandi. Bu jarayon notekis kechdi: o'zbek xonliklari undan chetda qolib, orqada qola boshladi. Xorazmiy, Ibn Sino, Beruniy, Ulug'bek, Navoiy kabi allomalarni bergan xalqning XVII–XIX asrlarda bunday ahvolga tushishi sabablarini o'rganish muhim.",
        "## Qoloqlik sabablari",
        "Bir iqtisodiy va madaniy makonda yashagan o'zbek xalqining uch davlatga bo'linishi va ular o'rtasidagi urushlar mamlakatni taraqqiyotdan uzib qo'ydi. Har bir davlatda taxt uchun kurash, fitna va nizolar to'xtamadi, asrlar davomida o'zgarmagan boshqaruv usuli taraqqiyotga to'siq bo'ldi. Urush va ko'chirishlar urug'chilik va guruhbozlikni kuchaytirib, xalqning jipslashuviga xalaqit berdi; yagona xalq, yagona Vatan g'oyasi ostida birlashtira oladigan yo'lboshchi topilmadi. Yerga egalik usuli o'zgarmadi: dehqon yer egasi bo'lmagani uchun uning unumdorligini oshirishdan manfaatdor emas edi. Og'ir soliq va majburiyatlar aholini qashshoqlashtirdi.",
        "## Iqtisodiy turg'unlik",
        "Dehqonchilik bir juft ho'kiz va omoch darajasida qoldi, sanoat rivojlanmadi. Rangli metallar, ko'mir, neft konlari bo'lsa ham, tog'-kon ishlariga e'tibor berilmadi; daryolar bo'lsa ham kemasozlik va baliqchilik sanoati yaratilmadi. Tovar-pul munosabatlari rivojlanmadi, O'rta Osiyo jahon bozoridan ajralib qolgani ustiga xonliklar o'rtasida yagona ichki bozor ham shakllanmadi.",
        "## Oqibatlari",
        "Iqtisodiy qoloqlik, harbiy zaiflik va siyosiy beqarorlik O'rta Osiyoni egallashga intilgan davlatlarga qo'l keldi. Abdulla Qodiriy \"O'tkan kunlar\" romanida Yusufbek hoji tilidan o'zaro nizolar davom etsa, yurtni podsho istibdodi egallashi haqida ogohlantirgan — va shunday bo'ldi: o'zbek davlatlari Rossiya imperiyasi mustamlakasiga aylandi. Bu qaramlik 1991-yil 31-avgustgacha davom etdi. Tarixdan xulosa chiqargan holda mustaqil O'zbekiston taraqqiyot va jahon hamjamiyatidan munosib o'rin egallash yo'lidan bormoqda.",
    ],
}

TOPICS = [
    topic(38, "Qo'qon xonligida madaniy hayot", TEXT[38], [
        tf("Umarxon \"Amiriy\" taxallusi bilan she'r yozgan.", "T", "Atrofida 70 dan ortiq shoir to'plangan."),
        tf("Gulxaniy o'zbek she'riyatiga masalni mustaqil janr sifatida kiritgan.", "T", "\"Zarbulmasal\" asari bilan."),
        tf("\"Majmuayi shoiron\"ni Nodira tuzgan.", "F", "Uni 1821-yilda Fazliy Namangoniy tuzgan."),
        tf("Mashrab Qo'qon xonining saroy shoiri bo'lib, umrini tinch o'tkazgan.", "F", "U ko'p yurtlarni kezgan va 1711-yilda qatl etilgan."),
        mcq("\"Hapalak\" she'ri muallifi kim?", ["Maxmur", "Gulxaniy", "Mashrab", "Fazliy"], "Ijtimoiy hajv namunasi."),
        mcq("Nodira qaysi taxalluslar bilan ijod qilgan?", ["Nodira, Komila, Maknuna", "Uvaysiy, Jahon", "Amiriy, Fazliy", "Zevar, Barno"], "O'zbek va tojik tillarida."),
        mcq("\"Muntaxab ut-tavorix\" muallifi kim?", ["Muhammad Hakimxon to'ra", "Fazliy Namangoniy", "Muhammad Solih", "Mushrif Isfarangiy"], "Norbo'tabiyning nabirasi."),
        mcq("Madrasayi Mir qaysi hukmdor nomi bilan bog'liq?", ["Norbo'tabiy", "Madalixon", "Xudoyorxon", "Olimxon"], "XVIII asr oxirida qurilgan."),
    ], terms=[
        ("Adabiy muhit", "bir markaz atrofida ijod qilgan shoirlar"),
        ("Masal", "hayvonlar orqali ibrat beruvchi qissa"),
        ("Hajv", "kulgi orqali tanqid"),
        ("Daxma", "maqbara"),
    ], dates=[
        ("1640–1711-yillar", "Mashrab"),
        ("1779–1845-yillar", "Uvaysiy"),
        ("1821-yil", "\"Majmuayi shoiron\""),
        ("1822-yil", "\"Umarnoma\""),
    ], people=[
        ("Nodira", "shoira, davlat arbobi"),
        ("Uvaysiy", "shoira"),
        ("Gulxaniy", "\"Zarbulmasal\" muallifi"),
        ("Maxmur", "hajvchi shoir"),
    ]),

    topic(39, "Qo'qon xonligida ta'lim", TEXT[39], [
        tf("Maktabxonalarda juma kuni dars bo'lmagan.", "T", "Bayram kunlari ham."),
        tf("\"Sabot ul-ojizin\" So'fi Olloyor asari.", "T", "\"Maslak ul-muttaqin\"ning turkiy talqini."),
        tf("Madrasaga 5 yoshdan qabul qilingan.", "F", "Madrasaga 13–15 yoshdan, maktabxonaga 5 yoshdan qabul qilingan."),
        tf("Qizlar maktablari faqat madrasalar qoshida bo'lgan.", "F", "Ular otinlar yoki badavlat kishilar uyida ochilgan."),
        mcq("Mashhur otin-shoira kim?", ["Dilshodi Barno", "Nodira", "Mohlaroyim", "Zebunniso"], "U yuzlab qizlarni o'qitgan."),
        mcq("Qaysi matnni yoza olgan bola \"xati chiqqan\" hisoblangan?", ["Duoyi salom", "Haftiyak", "Chor kitob", "Guliston"], "Duoyi salom."),
        mcq("Sa'diyning maktabda o'qitilgan asarlari qaysi?", ["\"Bo'ston\" va \"Guliston\"", "\"Xamsa\"", "\"Shohnoma\"", "\"Qobusnoma\""], "Hayotiy hikoyalar to'plami."),
        mcq("Madrasada o'qish qancha davom etgan?", ["15–20 yil", "2–3 yil", "5–7 yil", "1 yil"], "Maktabxonada 5–7 yil."),
    ], terms=[
        ("Maktabdor", "maktab o'qituvchisi"),
        ("Haftiyak", "Qur'onning yettidan bir qismi"),
        ("Otin", "qizlarni o'qituvchi ayol"),
        ("Fiqh", "islom huquqshunosligi"),
    ], dates=[
        ("1841-yil", "Qo'qon madrasalarida 1000 ga yaqin talaba"),
    ], people=[
        ("Dilshodi Barno", "shoira, otin"),
        ("So'fi Olloyor", "\"Sabot ul-ojizin\" muallifi"),
        ("Sa'diy Sheroziy", "\"Guliston\" muallifi"),
    ]),

    topic(40, "O'zbek davlatlarining taraqqiyotda orqada qolish sabablari va oqibatlari", TEXT[40], [
        tf("Bug' mashinasi XVIII asrning ikkinchi yarmida ixtiro qilingan.", "T", "Natijada fabrika-zavodlar paydo bo'lgan."),
        tf("O'zbek xalqining uch davlatga bo'linishi qoloqlik sabablaridan biri bo'lgan.", "T", "Ular o'zaro urushgan."),
        tf("Xonliklar o'rtasida yagona ichki bozor shakllangan.", "F", "Nizolar tufayli shakllanmagan."),
        tf("Xonliklarda tog'-kon sanoati keng rivojlangan.", "F", "Konlar bo'lsa ham, ularga e'tibor berilmagan."),
        mcq("Qo'l mehnati taqsimotiga asoslangan korxona qanday atalgan?", ["Manufaktura", "Fabrika", "Ustaxona", "Zavod"], "Lotincha manus — qo'l."),
        mcq("Qaramlik qaysi sanagacha davom etgan?", ["1991-yil 31-avgust", "1924-yil", "1917-yil", "1945-yil"], "Mustaqillik e'lon qilingan kun."),
        mcq("Yusufbek hoji obrazi qaysi asarda?", ["O'tkan kunlar", "Mehrobdan chayon", "Kecha va kunduz", "Shum bola"], "Abdulla Qodiriy romani."),
        mcq("Dehqon nega yer unumdorligini oshirishdan manfaatdor bo'lmagan?", ["Yer egasi bo'lmagani uchun", "Suv ko'p bo'lgani uchun", "Soliq yo'qligi uchun", "Yer ortiqcha bo'lgani uchun"], "U ijarachi edi."),
    ], terms=[
        ("Manufaktura", "qo'l mehnatiga asoslangan korxona"),
        ("Sanoat inqilobi", "mashinali ishlab chiqarishga o'tish"),
        ("Mustamlaka", "boshqa davlatga qaram hudud"),
    ], dates=[
        ("XVI asr o'rtalari", "Yevropada manufakturalar"),
        ("XVIII asr 2-yarmi", "bug' mashinasi"),
        ("1991-yil 31-avgust", "O'zbekiston mustaqilligi"),
    ], people=[
        ("Abdulla Qodiriy", "\"O'tkan kunlar\" muallifi"),
    ]),
]
