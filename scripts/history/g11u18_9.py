"""11-sinf «O'zbekiston tarixi» (2018) — 21–22-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Jahon savdo tashkiloti BMTning ixtisoslashgan muassasasi emas, O'zbekiston unga hali a'zo bo'lmagan; Xalqaro Olimpiya qo'mitasi ham BMT tuzilmasi emas (darslikda shu qatorda sanalgan).
- Qambarota GESi Norin daryosida (Sirdaryoning yuqori irmog'i) rejalashtirilgan; Rog'un to'g'onining loyiha balandligi 335 metr (darslikda 350).
- MDHga 1991-yil 8-dekabrda Belovej o'rmonida (Viskuli) asos solingan (darslikda Minsk).
- Ukraina MDH Nizomini tasdiqlamagan va 2018-yilda organlaridagi vakillarini chaqirib olgan; matnda shunga yarasha yozildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "9-bob. Ko'p tomonlama hamkorlik aloqalarining rivojlanishi"

TEXT = {
    21: [
        "## BMTga a'zolik",
        "O'zbekiston 1992-yil 2-martda BMTga qabul qilindi. 1993-yil sentabrda Islom Karimov Bosh Assambleyada ilk bor nutq so'zladi. U Markaziy Osiyoni yadro qurolidan xoli hudud deb e'lon qilishni taklif etdi. Orol muammosini ham ko'tardi. Shavkat Mirziyoyevning ilk nutqi 2017-yil 19-sentabrda, 72-sessiyada bo'ldi.",
        "## YuNESKO",
        "O'zbekiston 1993-yil 29-oktabrda YuNESKOga kirdi. Xiva, Buxoro, Shahrisabz va Samarqand jahon merosi ro'yxatidan joy oldi. 1995-yilda Samarqandda Markaziy Osiyo tadqiqotlari xalqaro instituti ochildi.",
        "## Afg'oniston",
        "1997-yilda O'zbekiston \"6+2\" guruhini tuzishni taklif qildi. Unga Afg'onistonning olti qo'shnisi, AQSh va Rossiya kirdi. 1999-yilda Toshkentda urushayotgan tomonlar bir stolga o'tirdi. 2010-yilda O'zbekiston Hayraton–Mozori Sharif temir yo'lini qurib berdi. Qobulga elektr energiyasi ham yetkazildi.",
        "## Orol",
        "1993-yilda besh davlat Orolni qutqarish xalqaro jamg'armasini tuzdi. 2013-yilda Orolbo'yiga yordam dasturi BMTda tarqatildi. Dengizning qurishi iqlim va sog'liqqa zarar yetkazadi.",
        "## Chegarani kesib o'tuvchi daryolar",
        "Amudaryo va Sirdaryo bir necha davlatdan oqib o'tadi. O'zbekiston Rog'un GESi qurilishi suvni kamaytirishidan xavotirda edi va xalqaro tekshiruv talab qildi. 2017-yilda uning fikri yumshadi: qurilishda barcha davlatlar manfaati hisobga olinishi kerak.",
    ],
    22: [
        "## MDHning tug'ilishi",
        "1991-yil 8-dekabrda Rossiya, Ukraina va Belarus rahbarlari Mustaqil Davlatlar Hamdo'stligiga asos soldi. 21-dekabrda Almatida 11 davlat, jumladan, O'zbekiston qo'shildi. Maqsad uzoq yillar bir davlat bo'lgan mamlakatlarning aloqalarini teng huquqli asosda davom ettirish edi.",
        "## MDH tarixi",
        "1993-yilda Nizom qabul qilindi, Gruziya ham a'zo bo'ldi. 1994-yilda Davlatlararo iqtisodiy qo'mita tuzildi. 2005-yilda Turkmaniston to'liq a'zolikdan voz kechdi. 2008-yilgi urushdan keyin Gruziya chiqishini e'lon qildi va 2009-yilda tashkilotni tark etdi.",
        "## Shanxay beshligi",
        "1996-yilda Xitoy, Rossiya, Qozog'iston, Qirg'iziston va Tojikiston chegaralarda harbiy ishonch haqida shartnoma tuzdi. Shundan \"Shanxay beshligi\" paydo bo'ldi.",
        "## Shanxay hamkorlik tashkiloti",
        "2001-yilda O'zbekiston qo'shildi va guruh Shanxay hamkorlik tashkiloti — ShHTga aylandi. Uning Kotibiyati Pekinda joylashgan, rasmiy tillari rus va xitoy. 2002-yilda Xartiya va Mintaqaviy antiterror tuzilmasi haqida hujjatlar imzolandi. 2017-yilda Ostonada Hindiston va Pokiston a'zo bo'ldi.",
        "## Maqsad va moliyaviy aloqalar",
        "ShHT terrorizm, ayirmachilik va ekstremizmga qarshi kurashadi, savdoni rivojlantiradi. Tashkilot sammitlari 2004, 2010 va 2016-yillarda Toshkentda o'tdi. O'zbekiston Jahon banki va Xalqaro valyuta jamg'armasi bilan ham hamkorlik qiladi. Ular islohotlarga kredit va maslahat beradi.",
    ],
}

TOPICS = [
    topic(21, "BMT doirasidagi faoliyat va tinchlikparvar siyosat", TEXT[21], [
        tf("O'zbekiston BMTga 1992-yil 2-martda qabul qilingan.", "T", "Teng huquqli a'zo bo'lgan."),
        tf("\"6+2\" guruhi Orol muammosi uchun tuzilgan.", "F", "Afg'oniston muammosi uchun."),
        tf("O'zbekiston Hayraton–Mozori Sharif temir yo'lini qurgan.", "T", "2010-yilda."),
        tf("Amudaryo faqat O'zbekiston hududida oqadi.", "F", "Bir necha davlatdan o'tadi."),
        mcq("1993-yilda Islom Karimov BMTda nimani taklif qildi?", ["Markaziy Osiyoni yadro qurolidan xoli hudud qilish", "Yangi valyuta kiritish", "Kurashni Olimpiadaga qo'shish", "ShHTni tuzish"], "48-sessiyada."),
        mcq("Orolni qutqarish xalqaro jamg'armasi qachon tuzildi?", ["1993-yil", "1985-yil", "2001-yil", "2017-yil"], "Besh davlat ta'sis etgan."),
        mcq("\"6+2\" guruhidagi \"ikki\" kim?", ["AQSh va Rossiya", "Xitoy va Eron", "Hindiston va Yaponiya", "Pokiston va Turkiya"], "Olti — Afg'onistonning qo'shnilari."),
        mcq("Markaziy Osiyo tadqiqotlari xalqaro instituti qaysi shaharda?", ["Samarqand", "Toshkent", "Buxoro", "Parij"], "1995-yilda ochilgan."),
    ], terms=[
        ("Transchegaraviy daryo", "bir necha davlat hududidan o'tadigan daryo"),
        ("Bosh Assambleya", "BMTning barcha a'zolari qatnashadigan asosiy organi"),
        ("YuNESKO", "BMTning ta'lim, fan va madaniyat tashkiloti"),
    ], dates=[
        ("1992-yil 2-mart", "BMTga a'zolik"),
        ("1993-yil", "YuNESKOga a'zolik; Orol jamg'armasi"),
        ("1999-yil", "Toshkentda \"6+2\" uchrashuvi"),
        ("2017-yil 19-sentabr", "Shavkat Mirziyoyevning BMTdagi ilk nutqi"),
    ], people=[
        ("Antoniu Guterrish", "BMT Bosh kotibi, 2017-yilda Samarqandga kelgan"),
        ("Muhammad Ashraf G'ani", "Afg'oniston Prezidenti"),
    ]),

    topic(22, "Mintaqaviy tashkilotlar doirasidagi hamkorlik", TEXT[22], [
        tf("ShHT 2001-yilda tuzilgan.", "T", "O'zbekiston qo'shilganidan keyin."),
        tf("Gruziya hozir ham MDH a'zosi.", "F", "2009-yilda chiqqan."),
        tf("Hindiston va Pokiston ShHTga 2017-yilda a'zo bo'lgan.", "T", "Ostona sammitida."),
        tf("O'zbekiston \"Shanxay beshligi\"ning boshidan a'zosi edi.", "F", "2001-yilda qo'shilgan."),
        mcq("MDHga 1991-yil 8-dekabrda qaysi davlatlar asos soldi?", ["Rossiya, Ukraina, Belarus", "Xitoy, Rossiya, Qozog'iston", "O'zbekiston, Qozog'iston, Qirg'iziston", "Gruziya, Armaniston, Ozarbayjon"], "Keyin boshqa respublikalar qo'shildi."),
        mcq("ShHT Kotibiyati qaysi shaharda joylashgan?", ["Pekin", "Shanxay", "Toshkent", "Moskva"], "Tashkilot Shanxayda tuzilgan bo'lsa ham."),
        mcq("ShHTning asosiy vazifalaridan biri nima?", ["Terrorizmga qarshi kurash", "Yagona pul chiqarish", "Olimpiada o'tkazish", "Kosmosga uchish"], "Mintaqaviy antiterror tuzilmasi shu bilan shug'ullanadi."),
        mcq("O'zbekiston MDHga qaysi shahardagi uchrashuvda qo'shildi?", ["Almati", "Minsk", "Ashxobod", "Pekin"], "1991-yil 21-dekabr."),
    ], terms=[
        ("MDH", "Mustaqil Davlatlar Hamdo'stligi"),
        ("ShHT", "Shanxay hamkorlik tashkiloti"),
        ("Xartiya", "tashkilotning asosiy qoidalari yozilgan hujjat"),
        ("Ayirmachilik", "davlatning bir qismini zo'rlik bilan ajratib olishga intilish"),
    ], dates=[
        ("1991-yil 21-dekabr", "O'zbekiston MDHga qo'shildi"),
        ("1996-yil", "\"Shanxay beshligi\""),
        ("2001-yil", "ShHT tuzildi"),
        ("2017-yil", "Hindiston va Pokiston ShHTga kirdi"),
    ]),
]
