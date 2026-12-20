"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 26–28-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1990-yil bahorida Boltiqbo'yi respublikalari mustaqillikni tiklash haqida e'lon qilgan; SSSR buni 1991-yil sentabrda tan olgan (darslikda «chiqib ketishi»).
- KPSS faoliyati 1991-yil 29-avgustda Oliy Sovet qarori bilan to'xtatilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "6-bob. Sovet hokimiyatining inqirozi va mustaqillik uchun harakatlar (1984–1991)"

TEXT = {
    26: [
        "## Rahbarlar almashuvi",
        "1982-yil noyabrda SSSRni o'n sakkiz yil boshqargan Brejnev vafot etdi. O'rniga Andropov, keyin Chernenko keldi. 1985-yil martda hokimiyat tepasiga Mixail Gorbachyov chiqdi. O'zbekistonda 1983-yil oktabrda Sharof Rashidov vafot etdi, respublikaga Inomjon Usmonxo'jayev rahbar bo'ldi.",
        "## \"Paxta ishi\"ning boshlanishi",
        "Moskva paxta hisobotlaridagi qo'shib yozishlarni tekshirish uchun tergovchilar yubordi. Asosiy guruhni Gdlyan va Ivanov boshqardi. 1984-yil iyunda partiyaning XVI plenumi kampaniyani rasman boshlab berdi. Rejani oshirishni talab qilgan Markazning o'zi esa javobgar bo'lmadi.",
        "## \"Desantchilar\"",
        "Respublikaning rahbar lavozimlariga Rossiyadan mingga yaqin kishi yuborildi. Xalq ularni \"desantchilar\" deb atadi. Ular mahalliy tilni ham, sharoitni ham bilmasdi.",
        "## Tergov usullari",
        "1985–1990-yillarda 40 mingga yaqin kishi tergov qilindi, besh mingdan ortig'i javobgarlikka tortildi. Ko'p odam prokuror ruxsatisiz ushlab turildi. Qamalganlar va ularning oilasiga tazyiq o'tkazildi. Aybi borlar bilan birga ko'plab begunoh kishi ham jazolandi.",
        "## \"O'zbeklar ishi\"",
        "Qo'shib yozish va poraxo'rlik SSSRning hamma joyida bor edi. Shunga qaramay, Moskva matbuoti uni \"o'zbeklar ishi\" deb ko'rsatib, butun xalqni badnom qildi. Marhum Sharof Rashidovning nomi ham qoralandi. Bu adolatsizlik odamlarning sovet hokimiyatiga ishonchini yo'qotdi. Keyinchalik, 1989-yildan boshlab, ishlar qayta ko'rilib, minglab kishi oqlandi.",
    ],
    27: [
        "## Qayta qurish",
        "1985-yil aprelda Gorbachyov jamiyatni isloh qilish yo'lini e'lon qildi. Bu siyosat qayta qurish deb ataldi. Avval iqtisodni jadallashtirish ko'zlandi, 1987-yildan demokratiya va oshkoralik haqida gap ketdi. Matbuot erkinroq yoza boshladi.",
        "## Muvaffaqiyatsizlik sabablari",
        "Islohotning puxta dasturi yo'q edi. Partiya amaldorlari hokimiyatni qo'ldan bergisi kelmadi. Respublikalarga haqiqiy mustaqillik berilmadi. Do'konlarda mol kamaydi, odamlarning noroziligi oshdi.",
        "## Farg'ona fojiasi",
        "1989-yil may oyida Quvasoyda yoshlar janjali chiqdi. Iyun boshida u mahalliy aholi va mesxeti turklari o'rtasidagi to'qnashuvga aylandi. Qo'qonda askarlar namoyishchilarga o't ochdi. Rasmiy ma'lumotga ko'ra, 103 kishi halok bo'ldi, mingdan ortig'i yaralandi. 757 ta uy yondirildi. Yangi rahbar Islom Karimov vaziyatni tinchlantirishga kirishdi.",
        "## Davlat tili",
        "1989-yil 21-oktabrda o'zbek tiliga davlat tili maqomi berildi. Bu milliy uyg'onishning muhim bosqichi bo'ldi. Qonun respublikada yashovchi boshqa xalqlarning tillarini rivojlantirish imkonini ham saqladi.",
        "## O'sh voqealari",
        "1990-yil iyunda qo'shni Qirg'izistonning O'sh va O'zgan shaharlarida o'zbeklar va qirg'izlar o'rtasida qonli to'qnashuv bo'ldi. Ko'p begunoh odam halok bo'ldi. O'zbekiston rahbariyati va xalqi og'ir-bosiqlik bilan ish tutib, mojaroning butun vodiyga yoyilishiga yo'l qo'ymadi.",
    ],
    28: [
        "## Yangi siyosat",
        "1989-yil 23-iyunda O'zbekiston Kompartiyasiga Islom Karimov rahbar bo'ldi. U respublika manfaatini himoya qilish, tarix va milliy urf-odatlarni tiklash zarurligini aytdi. 1988-yil noyabrda \"Birlik\" harakati, 1990-yil aprelda \"Erk\" partiyasi tuzildi. Ular mustaqillik va demokratiyani talab qildi, ammo 1992-yildan faoliyati to'xtadi.",
        "## Prezidentlik",
        "1990-yil 24-martda ittifoqdosh respublikalar orasida birinchi bo'lib O'zbekistonda prezident lavozimi joriy qilindi. Prezident etib Islom Karimov saylandi. Noyabrda hukumat Vazirlar Mahkamasiga aylantirildi.",
        "## Mustaqillik deklaratsiyasi",
        "1990-yil 20-iyunda Oliy Sovet Mustaqillik deklaratsiyasini qabul qildi. U respublika qonunlarining ustunligini belgiladi. Dekabrda Qoraqalpog'iston ham suverenitet haqida deklaratsiya qabul qildi.",
        "## SSSRning parchalanishi",
        "1991-yil martda Ittifoqni saqlash haqida referendum o'tdi. Gorbachyov va to'qqiz respublika rahbari yangi ittifoq shartnomasini tayyorladi. 19–21-avgustda Moskvada bir guruh rahbar davlat to'ntarishiga urindi. Isyon yengildi, biroq Ittifoqni saqlab qolish imkoni yo'qoldi.",
        "## Mustaqillik",
        "1991-yil 31-avgustda Oliy Kengash O'zbekistonning davlat mustaqilligini e'lon qildi. Shu kuni mustaqillik asoslari haqida 17 moddali qonun qabul qilindi. 1-sentabr bayram deb belgilandi. 29-dekabrda muqobil asosda prezident saylovi o'tdi, unda Islom Karimov g'olib chiqdi. SSSR dekabr oxirida tugadi.",
    ],
}

TOPICS = [
    topic(26, "O'zbekistonda paxta ishi va uning oqibatlari", TEXT[26], [
        tf("Sharof Rashidov 1983-yilda vafot etgan.", "T", "Oktabr oyida."),
        tf("\"Desantchilar\" mahalliy kadrlar edi.", "F", "Rossiyadan yuborilgan rahbarlar."),
        tf("Qo'shib yozish faqat O'zbekistonda bo'lgan.", "F", "SSSRning hamma joyida uchragan."),
        tf("Tergovda begunoh odamlar ham jazolangan.", "T", "Keyin ko'pi oqlangan."),
        mcq("Tergov guruhini kim boshqargan?", ["Gdlyan va Ivanov", "Ligachev va Gromiko", "Andropov va Chernenko", "Nishonov va Karimov"], "Moskvadan yuborilgan."),
        mcq("Kampaniya qaysi plenumdan keyin avj oldi?", ["1984-yilgi XVI plenum", "1952-yilgi X plenum", "1985-yilgi aprel plenumi", "1991-yilgi plenum"], "23-iyunda o'tgan."),
        mcq("Rashidovdan keyin respublikaga kim rahbar bo'ldi?", ["Inomjon Usmonxo'jayev", "Islom Karimov", "Rafiq Nishonov", "Sobir Kamolov"], "1983–1988-yillar."),
        mcq("Matbuot bu ishni qanday atadi?", ["\"O'zbeklar ishi\"", "\"Oltin ishi\"", "\"Gaz ishi\"", "\"Orol ishi\""], "Xalqni badnom qilish uchun."),
    ], terms=[
        ("Qo'shib yozish", "bajarilmagan ishni hisobotda bajarilgan deb ko'rsatish"),
        ("Desantchi", "bu yerda: Markazdan yuborilgan rahbar"),
        ("Sanksiya", "bu yerda: prokuror ruxsati"),
    ], dates=[
        ("1983-yil oktabr", "Sharof Rashidov vafoti"),
        ("1984-yil 23-iyun", "XVI plenum"),
        ("1985-yil 11-mart", "Gorbachyov rahbar bo'ldi"),
    ], people=[
        ("Inomjon Usmonxo'jayev", "O'zbekiston rahbari, 1983–1988"),
        ("Rafiq Nishonov", "O'zbekiston rahbari, 1988–1989"),
    ]),

    topic(27, "Qayta qurish siyosati va uning inqirozi. Farg'ona fojialari", TEXT[27], [
        tf("Qayta qurish 1985-yilda e'lon qilingan.", "T", "Aprel plenumida."),
        tf("Qayta qurish to'liq muvaffaqiyat qozongan.", "F", "Inqirozga uchragan."),
        tf("O'zbek tiliga 1989-yilda davlat tili maqomi berilgan.", "T", "21-oktabrda."),
        tf("O'sh voqealari O'zbekiston hududida bo'lgan.", "F", "Qirg'iziston hududida."),
        mcq("Farg'ona fojiasi qachon bo'ldi?", ["1989-yil iyun", "1985-yil aprel", "1991-yil avgust", "1990-yil mart"], "Quvasoydagi janjaldan boshlangan."),
        mcq("Qayta qurish tashabbuskori kim?", ["Gorbachyov", "Brejnev", "Xrushchev", "Yelsin"], "SSSR rahbari."),
        mcq("Oshkoralik nimani anglatadi?", ["Axborot va so'z ochiqligini", "Senzurani", "Paxta rejasini", "Harbiy holatni"], "1987-yildan kuchaydi."),
        mcq("O'zgan shahri qaysi mamlakatda?", ["Qirg'iziston", "Tojikiston", "Qozog'iston", "Turkmaniston"], "O'sh yaqinida."),
    ], terms=[
        ("Qayta qurish", "Gorbachyovning islohot siyosati"),
        ("Oshkoralik", "axborot va fikr ochiqligi"),
        ("Partokratiya", "partiya amaldorlari hukmronligi"),
    ], dates=[
        ("1985-yil aprel", "qayta qurish e'lon qilindi"),
        ("1989-yil iyun", "Farg'ona fojiasi"),
        ("1989-yil 21-oktabr", "Davlat tili haqidagi qonun"),
        ("1990-yil iyun", "O'sh voqealari"),
    ], people=[("Mixail Gorbachyov", "SSSRning oxirgi rahbari")]),

    topic(28, "O'zbekiston mustaqillikka erishish ostonasida", TEXT[28], [
        tf("Prezident lavozimi 1990-yil 24-martda joriy qilingan.", "T", "Ittifoqdosh respublikalar orasida birinchi."),
        tf("Mustaqillik deklaratsiyasi 1991-yil avgustda qabul qilingan.", "F", "1990-yil 20-iyunda."),
        tf("Davlat to'ntarishiga urinish 1991-yil avgustda bo'lgan.", "T", "19–21-avgust."),
        tf("\"Birlik\" harakati 1970-yilda tuzilgan.", "F", "1988-yil noyabrda."),
        mcq("O'zbekiston mustaqilligi qachon e'lon qilindi?", ["1991-yil 31-avgust", "1990-yil 20-iyun", "1991-yil 25-dekabr", "1992-yil 8-dekabr"], "Oliy Kengash sessiyasida."),
        mcq("Mustaqillik asoslari haqidagi qonun necha moddadan iborat?", ["17", "7", "128", "30"], "31-avgustda qabul qilingan."),
        mcq("\"9+1\" nimani anglatgan?", ["To'qqiz respublika va Markazni", "Partiyalar sonini", "Saylov sanasini", "Vazirlar sonini"], "1991-yil aprel bayonoti."),
        mcq("Muqobil prezident saylovi qachon o'tdi?", ["1991-yil 29-dekabr", "1990-yil 24-mart", "1991-yil 17-mart", "1989-yil 23-iyun"], "Islom Karimov g'olib chiqqan."),
    ], terms=[
        ("Deklaratsiya", "muhim qarorni e'lon qiluvchi bayonot"),
        ("Referendum", "umumxalq ovoz berishi"),
        ("Suverenitet", "davlatning mustaqil hokimiyati"),
    ], dates=[
        ("1990-yil 24-mart", "prezidentlik joriy qilindi"),
        ("1990-yil 20-iyun", "Mustaqillik deklaratsiyasi"),
        ("1991-yil 31-avgust", "mustaqillik e'lon qilindi"),
    ], people=[
        ("Islom Karimov", "O'zbekistonning birinchi prezidenti"),
        ("Boris Yelsin", "Rossiya prezidenti"),
    ]),
]
