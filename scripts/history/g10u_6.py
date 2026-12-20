"""10-sinf «O'zbekiston tarixi» (2022) — 29–32-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- To'rtinchi besh yillik 1946–1950-yillarda bo'lgan (darslikda 1948–1952).
- 1966-yilgi Toshkent zilzilasi Rixter bo'yicha 5,2 magnitudali, yer yuzasida 8 ball kuchga ega edi (darslikda
  «Rixter shkalasi bo'yicha 8–9 ball»).
- Sh. Rashidovning tug'ilgan kuni manbalarda 6-noyabr; faqat oy va yil berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VI bob. O'zbekiston urushdan keyin va mustaqillik ostonasida"

TEXT = {
    29: [
        "## Tiklanish va paxta",
        "Urushda aholisining katta qismini yo'qotgan O'zbekiston oldiga Moskva paxta yetishtirish bo'yicha og'ir reja qo'ydi. Ekin maydoni kolxozchilarning tomorqalari hisobiga ham kengaytirildi. 1950-yildan mayda kolxozlar yiriklashtirildi. Neft, ko'mir va o'g'it ishlab chiqarish o'sdi, biroq iqtisodiyot asosan xomashyo berardi.",
        "## Yangi qatag'onlar",
        "1940–1950-yillar chegarasida Oybek, Maqsud Shayxzoda, Shukrullo va boshqa ijodkorlar \"o'tmishni ideallashtirish\"da ayblandi, ayrimlari qamaldi. Hatto \"Alpomish\" dostoni ham zararli deb e'lon qilindi. Ular Stalin vafotidan so'ng, 1950-yillar o'rtasida oqlana boshladi.",
        "## Sharof Rashidov davri",
        "1959-yildan 1983-yilgacha respublikaga Sharof Rashidov rahbarlik qildi. Toshkent zilziladan keyin qayta qurildi, Mirzacho'l va Qarshi cho'li o'zlashtirildi, 1977-yilda metro ishga tushdi.",
        "## Sanoat va ruslashtirish",
        "1956-yilda Gazli gaz koni topildi, 1958-yilda Navoiy shahriga asos solindi, Muruntov koni oltin bera boshladi. Navoiy, Zarafshon va Uchquduq \"yopiq shahar\" bo'lib, Markazga bo'ysunardi, foydaning juda oz qismi respublikada qolardi. Rus tilining mavqeyi kuchaytirildi. Respublikada 127 millat vakili yashardi.",
        "## Orol fojiasi",
        "Paxta uchun Amudaryo va Sirdaryo suvi ko'plab olingani sabab 1960-yillardan Orol dengizi quriy boshladi. Baliqchilik yo'qoldi, tuzli chang atrofga tarqaldi.",
        "## Siyosiy tizim",
        "1978-yilda respublika yangi Konstitutsiya qabul qildi, ammo barcha muhim lavozimga odamlar partiya ruxsati bilan tayinlanardi.",
    ],
    30: [
        "## Inqiroz",
        "1980-yillarga kelib sovet iqtisodiyoti turg'unlikka tushdi. Afg'onistondagi urush katta mablag' yedi, unda 1500 dan ortiq o'zbekistonlik halok bo'ldi. Yuriy Andropov muammolar uchun aybdorlarni qidira boshladi.",
        "## \"Paxta ishi\"",
        "Hosilni qo'shib yozish butun mamlakatda uchrasa ham, asosiy zarba O'zbekistonga berildi. 1983-yilda Gdlyan va Ivanov boshchiligidagi tergov guruhi keldi. 40 mingga yaqin kishi tergov qilindi, 5 mingdan ortig'i jinoiy javobgarlikka tortildi. Ko'plari aybsiz edi, guvohlikni olish uchun qiynoq va oilaga bosim ishlatildi. Butun bir xalqni qoralashga urinish bo'ldi. 1980-yillar oxiridan ayrim ishlar qayta ko'rilib, aybsizlar oqlandi.",
        "## Ijtimoiy hayot",
        "Maktablar yetishmasdi: 1987-yilda ularning 72 foizi ikki smenada ishladi. Rus tiliga o'zbek tilidan ancha ko'p soat ajratildi. Din ta'qib qilindi, janozada qatnashgan rahbarlar jazolandi, Navro'z bayrami taqiqlandi.",
        "## Qayta qurish",
        "1985-yilda Mixail Gorbachyov qayta qurish siyosatini e'lon qildi. Oshkoralik muammolar haqida ochiq gapirishga imkon berdi, ammo iqtisodiy islohotlar muvaffaqiyatsiz tugadi.",
        "## Farg'ona fojiasi",
        "1989-yil may oyi oxirida Quvasoydagi janjal iyunda mahalliy yoshlar va mesxeti turklari to'qnashuviga aylandi. Rasmiy ma'lumotga ko'ra, 103 kishi halok bo'ldi, 1011 kishi yaralandi, 757 xonadon yondirildi. Qo'qonda askarlar namoyishchilarga o'q uzdi.",
    ],
    31: [
        "## Yoshligi",
        "Sharof Rashidov 1917-yil noyabrda Jizzaxda tug'ilgan. Samarqandda o'qib, muallim va jurnalist bo'lib ishladi, she'r va hikoyalar yozdi.",
        "## Urush yillari",
        "1941-yilda u Frunze shahridagi piyodalar bilim yurtini jadal dastur bo'yicha tugatib, kichik siyosiy rahbar sifatida Kalinin frontiga jo'natildi. Janglarda yaralangach, xizmatdan bo'shatildi. Yaqinlarining aytishicha, u urush haqida gapirishni yoqtirmagan.",
        "## Davlat ishida",
        "1950–1959-yillarda Oliy Sovet Prezidiumi raisi, 1959-yildan umrining oxirigacha O'zbekiston Kompartiyasining birinchi kotibi bo'ldi. Uning davrida yangi shaharlar, zavodlar, kanallar va teatrlar qurildi. Shu bilan birga, u sovet tizimining paxta talabini ham bajarishga majbur edi.",
        "## 1966-yilgi zilzila",
        "26-aprel tongida Toshkentda kuchli yer qimirladi. Zarba vertikal bo'lgani uchun qurbonlar kam — 8 kishi halok bo'ldi, lekin 78 ming oila boshpanasiz qoldi. Ertasi kuni Brejnev va Kosigin yetib keldi. Rashidov vaziyat haqida hisobot berdi, shaharni barcha respublikalar yordami bilan qayta tiklash qaror qilindi. Bir necha yilda yangi mavzelar barpo etildi.",
        "## So'nggi kunlari",
        "\"Paxta ishi\" boshlanib, Moskva bosimi kuchaygan paytda, 1983-yil 31-oktabrda Rashidov yurak xurujidan vafot etdi. Keyin nomi qoralandi, mustaqillik yillarida esa yaxshi nomi tiklandi. 2017-yilda uning 100 yilligi keng nishonlandi.",
    ],
    32: [
        "## Yangi rahbariyat",
        "Farg'ona fojiasidan keyingi og'ir paytda, 1989-yil 23-iyunda respublika rahbarligiga Islom Karimov keldi. U paxta rejalarini kamaytirish, dehqonlarga tomorqa berish va \"paxta ishi\"dagi aybsizlarni oqlash yo'lini tutdi.",
        "## Davlat tili",
        "1989-yil 21-oktabrda Oliy Sovet \"Davlat tili haqida\"gi qonunni qabul qildi va o'zbek tili davlat tili maqomini oldi. Bu milliy uyg'onish yo'lidagi muhim g'alaba edi.",
        "## Prezidentlik va Deklaratsiya",
        "1990-yil 24-martda Islom Karimov O'zbekiston SSR Prezidenti etib saylandi. Ittifoqdosh respublikalar orasida bu lavozim birinchilardan bo'lib shu yerda joriy etildi. 20-iyunda Mustaqillik Deklaratsiyasi qabul qilinib, respublika qonunlarining ustunligi e'lon qilindi. Bu hujjat mustaqillik sari huquqiy zamin yaratdi.",
        "## Avgust voqealari",
        "1991-yil 19-avgustda Moskvada imperiyani saqlab qolmoqchi bo'lgan kuchlar davlat to'ntarishiga urindi. Uch kundan so'ng u barbod bo'ldi. 25-avgustda O'zbekistondagi ichki ishlar va xavfsizlik idoralari respublika Prezidentiga bo'ysundirildi.",
        "## Mustaqillik",
        "1991-yil 31-avgustda Oliy Kengash sessiyasi O'zbekiston Respublikasining davlat mustaqilligi haqidagi bayonotni va Mustaqillik asoslari to'g'risidagi qonunni qabul qildi. 1-sentabr Mustaqillik kuni deb belgilandi. 29-dekabrda o'tgan referendumda saylovchilarning 98 foizdan ortig'i mustaqillikni yoqladi. Shu tariqa bir asrdan ortiq davom etgan qaramlik tugadi. 1992-yil 2-martda O'zbekiston Birlashgan Millatlar Tashkilotiga a'zo bo'ldi.",
    ],
}

TOPICS = [
    topic(29, "O'zbekiston xalq xo'jaligining urushdan keyingi yillardagi rivojlanishi", TEXT[29], [
        tf("Urushdan keyin ham paxta rejalari oshirilgan.", "T", "Tomorqalar hisobiga ham."),
        tf("Orol dengizi tabiiy sovuq sabab quriy boshlagan.", "F", "Daryo suvi sug'orishga olingani sabab."),
        tf("Toshkent metrosi 1977-yilda ochilgan.", "T", "Birinchi navbatida 9 bekat bo'lgan."),
        tf("Navoiy va Uchquduq mahalliy hokimiyatga to'liq bo'ysungan.", "F", "Ular \"yopiq shahar\" edi."),
        mcq("Gazli qaysi boylik koni?", ["Gaz", "Oltin", "Ko'mir", "Uran"], "1956-yilda topilgan."),
        mcq("Muruntov nima koni?", ["Oltin", "Gaz", "Neft", "Tuz"], "Dunyodagi eng yiriklardan."),
        mcq("Respublikaga 1959-yildan kim rahbarlik qildi?", ["Sharof Rashidov", "Usmon Yusupov", "Islom Karimov", "Akmal Ikromov"], "1983-yilgacha."),
        mcq("Qaysi doston 1950-yillar boshida qoralangan?", ["Alpomish", "Qirq qiz", "Go'ro'g'li", "Kuntug'mish"], "Xalq og'zaki ijodi durdonasi."),
    ], terms=[
        ("Yopiq shahar", "maxfiy korxonalari bor, Markazga bo'ysungan shahar"),
        ("Nomenklatura", "partiya tasdiqlaydigan rahbar lavozimlar"),
        ("Ekologiya", "tabiat va muhit muvozanati"),
    ], dates=[
        ("1956-yil", "Gazli koni topildi"),
        ("1958-yil", "Navoiy shahriga asos solindi"),
        ("1977-yil", "Toshkent metrosi"),
    ], people=[
        ("Sharof Rashidov", "respublika rahbari"),
        ("Maqsud Shayxzoda", "qatag'on qilingan shoir"),
    ]),

    topic(30, "1980–1990-yillarda O'zbekiston", TEXT[30], [
        tf("\"Paxta ishi\"da ko'p begunohlar jazolangan.", "T", "Qiynoq va bosim qo'llangan."),
        tf("Qayta qurish siyosatini Andropov e'lon qilgan.", "F", "Gorbachyov, 1985-yilda."),
        tf("1980-yillarda Navro'z taqiqlangan.", "T", "Diniy bayram deb qoralangan."),
        tf("Farg'ona fojiasi 1986-yilda bo'lgan.", "F", "1989-yilda."),
        mcq("\"Paxta ishi\" tergoviga kimlar rahbarlik qildi?", ["Gdlyan va Ivanov", "Brejnev va Kosigin", "Ikromov va Xo'jayev", "Frunze va Kobozev"], "1983-yildan."),
        mcq("\"Qayta qurish\" qachon boshlandi?", ["1985-yil", "1979-yil", "1989-yil", "1991-yil"], "Aprel plenumi."),
        mcq("Farg'ona voqealari qaysi shahardagi janjaldan boshlandi?", ["Quvasoy", "Jizzax", "Navoiy", "Buxoro"], "May oyi oxirida."),
        mcq("Afg'on urushida qancha o'zbekistonlik halok bo'ldi?", ["1500 dan ortiq", "100 ga yaqin", "20 mingdan ortiq", "50 ga yaqin"], "1515 nafar."),
    ], terms=[
        ("Qayta qurish", "Gorbachyov e'lon qilgan islohotlar siyosati"),
        ("Oshkoralik", "muammolarni ochiq muhokama qilish"),
        ("Qo'shib yozish", "hisobotda natijani soxta oshirish"),
    ], dates=[
        ("1983-yil", "tergov guruhi keldi"),
        ("1985-yil", "qayta qurish"),
        ("1989-yil iyun", "Farg'ona fojiasi"),
    ], people=[
        ("Mixail Gorbachyov", "SSSRning so'nggi rahbari"),
        ("Yuriy Andropov", "SSSR rahbari, 1982–1984"),
        ("T. Gdlyan", "\"paxta ishi\" tergovchisi"),
    ]),

    topic(31, "Sharof Rashidov", TEXT[31], [
        tf("Sharof Rashidov yozuvchi ham bo'lgan.", "T", "She'r, hikoya va romanlar yozgan."),
        tf("U urushda qatnashmagan.", "F", "Kalinin frontida jang qilgan."),
        tf("Toshkent zilzilasidan so'ng 78 ming oila uysiz qolgan.", "T", "300 mingga yaqin kishi."),
        tf("Rashidov 1991-yilda vafot etgan.", "F", "1983-yil 31-oktabrda."),
        mcq("Toshkent zilzilasi qachon bo'lgan?", ["1966-yil 26-aprel", "1959-yil 15-mart", "1977-yil 7-noyabr", "1948-yil 6-oktabr"], "Tong soat 5 dan 23 daqiqa o'tganda."),
        mcq("Sharof Rashidov qayerda tug'ilgan?", ["Jizzaxda", "Buxoroda", "Xivada", "Andijonda"], "1917-yilda."),
        mcq("Zilzilada qurbonlar nega kam bo'lgan?", ["Silkinish vertikal bo'lgani uchun", "Odamlar oldindan ko'chirilgani uchun", "Shahar bo'sh bo'lgani uchun", "Kuchsiz bo'lgani uchun"], "8 kishi halok bo'lgan."),
        mcq("Zilziladan so'ng Toshkentga kim keldi?", ["Brejnev va Kosigin", "Stalin", "Gorbachyov", "Andropov"], "SSSR rahbarlari."),
    ], terms=[
        ("Politruk", "qo'shindagi siyosiy rahbar"),
        ("Birinchi kotib", "respublika partiya tashkilotining rahbari"),
    ], dates=[
        ("1959-yil", "birinchi kotib etib saylandi"),
        ("1966-yil 26-aprel", "Toshkent zilzilasi"),
        ("1983-yil 31-oktabr", "Rashidov vafot etdi"),
    ], people=[("Sharof Rashidov", "davlat arbobi va yozuvchi, 1917–1983")]),

    topic(32, "O'zbekistonda ijtimoiy-siyosiy faollik va mustaqillik sari intilishning kuchayishi", TEXT[32], [
        tf("O'zbek tili 1989-yilda davlat tili bo'ldi.", "T", "21-oktabrda."),
        tf("Mustaqillik Deklaratsiyasi 1991-yil avgustda qabul qilingan.", "F", "1990-yil 20-iyunda."),
        tf("1991-yilgi Moskva to'ntarishi muvaffaqiyatsiz tugagan.", "T", "Uch kun ichida."),
        tf("Mustaqillik kuni 31-avgust deb belgilangan.", "F", "1-sentabr."),
        mcq("O'zbekiston mustaqilligi qachon e'lon qilindi?", ["1991-yil 31-avgust", "1990-yil 20-iyun", "1989-yil 21-oktabr", "1991-yil 29-dekabr"], "Oliy Kengash sessiyasida."),
        mcq("O'zbekistonda prezidentlik qachon joriy etildi?", ["1990-yil 24-mart", "1991-yil 1-sentabr", "1989-yil 23-iyun", "1992-yil 8-dekabr"], "Oliy Sovet sessiyasida."),
        mcq("Mustaqillik referendumi qachon o'tdi?", ["1991-yil 29-dekabr", "1991-yil 19-avgust", "1990-yil 24-mart", "1992-yil 2-mart"], "98 foizdan ortiq ovoz."),
        mcq("1989-yil 23-iyunda respublika rahbari kim bo'ldi?", ["Islom Karimov", "Sharof Rashidov", "Usmon Yusupov", "Mixail Gorbachyov"], "Keyin birinchi Prezident."),
    ], terms=[
        ("Deklaratsiya", "davlatning rasmiy bayonoti"),
        ("Referendum", "umumxalq ovoz berishi"),
        ("Suverenitet", "davlatning mustaqilligi"),
    ], dates=[
        ("1989-yil 21-oktabr", "Davlat tili qonuni"),
        ("1990-yil 20-iyun", "Mustaqillik Deklaratsiyasi"),
        ("1991-yil 31-avgust", "mustaqillik e'lon qilindi"),
    ], people=[("Islom Karimov", "O'zbekistonning birinchi Prezidenti")]),
]
