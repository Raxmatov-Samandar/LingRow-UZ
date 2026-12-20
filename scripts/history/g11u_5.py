"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 17–20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "5-bob. Xalqaro munosabatlar va tashqi siyosat"

TEXT = {
    17: [
        "## Geosiyosiy o'rin",
        "O'zbekiston Markaziy Osiyoning o'rtasida joylashgan. Qadimda bu yerdan Buyuk ipak yo'li o'tgan. Bugun ham mamlakat Sharq va G'arb, Shimol va Janubni bog'laydigan yo'llar kesishgan joyda turadi. U mintaqaning barcha davlatlari va Afg'oniston bilan chegaradosh.",
        "## Qiyinchiliklar",
        "O'zbekistonning dengizga chiqish yo'li yo'q. Yuk dengizga yetguncha kamida ikki davlat hududidan o'tadi, bu esa tashishni qimmatlashtiradi. Qo'shni hududlardagi beqarorlik, terrorizm va Orol fojiasi ham muammo tug'diradi.",
        "## Diplomatiyaning boshlanishi",
        "Mustaqillikdan keyin Tashqi ishlar vazirligi mustaqil faoliyat boshladi. Boshqa davlatlarda elchixonalar ochildi. 1992-yilda diplomatlar tayyorlash uchun Jahon iqtisodiyoti va diplomatiya universiteti tashkil etildi. Darslikka ko'ra, 2025-yilda O'zbekiston 163 ta davlat bilan aloqa o'rnatgan.",
        "## Asosiy tamoyillar",
        "Konstitutsiyaning alohida bobi tashqi siyosatga bag'ishlangan. Unga ko'ra O'zbekiston davlatlarning tengligini hurmat qiladi, kuch ishlatmaydi, chegaralar daxlsizligini tan oladi va boshqalarning ichki ishiga aralashmaydi. Mamlakat harbiy bloklarga qo'shilmaydi. Nizolarni tinch yo'l bilan hal qilish tarafdori.",
        "## Ochiq siyosat",
        "2017-yildan tashqi siyosat faollashdi. Qo'shnilar bilan munosabat yaxshilandi, ko'p davlat fuqarolari uchun viza bekor qilindi. Toshkent, Samarqand, Buxoro va Xivada xalqaro anjumanlar o'tkazildi. Siyosatda pragmatizm, ya'ni amaliy foydaga qarab ish tutish ustun bo'ldi.",
    ],
    18: [
        "## Markaziy Osiyo",
        "Mintaqaga beshta davlat kiradi: O'zbekiston, Qozog'iston, Qirg'iziston, Tojikiston va Turkmaniston. Ilgari u O'rta Osiyo deyilardi. \"Markaziy Osiyo\" atamasi 1993-yilda Toshkentdagi uchrashuvdan keyin keng qo'llandi. Hududdagi xalqlarning tarixi va madaniyati yaqin.",
        "## Yaqinlashuv",
        "1994-yildan davlatlar iqtisodiy ittifoq tuzishga urindi, ammo 2006-yilga kelib bu jarayon to'xtadi. 2017-yildan munosabatlar keskin yaxshilandi. Yopiq chegara punktlari ochildi. 2018-yildan besh davlat rahbarlarining Maslahat uchrashuvlari o'tkaziladi. Birinchisi Ostonada, ikkinchisi Toshkentda bo'ldi.",
        "## Qozog'iston va Qirg'iziston",
        "Qozog'iston — mintaqadagi eng yirik savdo hamkorimiz. 1998-yilda u bilan Abadiy do'stlik shartnomasi imzolandi. Davlat chegarasi to'liq belgilandi. Qirg'iziston bilan ham chegara masalasi hal qilindi. Xitoy–Qirg'iziston–O'zbekiston temiryo'li qurilmoqda.",
        "## Tojikiston",
        "Uzoq yillar Tojikiston bilan munosabat sovuq edi. 2018-yildan vizalar bekor qilindi, yo'llar ochildi. 2024-yilda Ittifoqchilik munosabatlari to'g'risida shartnoma imzolandi. 2025-yilda Xo'jandda uch davlat rahbari \"Do'stlik\" stelasini ochdi. U O'zbekiston, Tojikiston va Qirg'iziston chegaralari tutashgan joyga bag'ishlangan.",
        "## Turkmaniston",
        "Turkmaniston bilan diplomatik munosabat 1993-yilda o'rnatildi. Shavkat Mirziyoyev 2017-yilda Prezident sifatida birinchi xorijiy safarini shu davlatga qildi. Alisher Navoiy va Maxtumquli ikki xalq uchun ham qadrli shoirlardir. Suvdan birgalikda foydalanish mintaqadagi eng muhim masala bo'lib qolmoqda.",
    ],
    19: [
        "## Rossiya",
        "Diplomatik munosabat 1992-yilda o'rnatildi. 2004-yilda strategik sheriklik, 2005-yilda ittifoqchilik shartnomasi imzolandi. Rossiya — yirik savdo sherigi, u yerda ko'plab vatandoshlarimiz ishlaydi. O'zbekistonda Lomonosov nomidagi Moskva davlat universiteti kabi oliygohlarning filiallari bor.",
        "## Xitoy",
        "Xitoy — O'zbekistonning eng yirik savdo hamkorlaridan biri. Angren–Pop yo'lidagi Qamchiq tunneli Xitoy kompaniyasi bilan birga qurildi. Jizzaxda Xitoyning BYD elektromobillari yig'iladi. Ikki davlat o'rtasida 30 kungacha vizasiz borib-kelish joriy qilindi. Toshkent va Samarqandda xitoy tilini o'rgatadigan Konfutsiy institutlari ishlaydi.",
        "## AQSH",
        "AQSH 1992-yilda Toshkentda elchixona ochdi. Hamkorlik xavfsizlik, savdo va ta'limni qamrab oladi. 2018-yilda Shavkat Mirziyoyev Vashingtonga birinchi rasmiy tashrifini qildi. \"C5+1\" uchrashuvlarida Markaziy Osiyoning besh davlati AQSH bilan muloqot qiladi. Toshkentda Vebster universiteti filiali ochilgan.",
        "## Yevropa Ittifoqi",
        "1996-yilda Florensiyada sheriklik bitimi imzolandi. 2025-yilda Samarqandda birinchi \"Markaziy Osiyo — Yevropa Ittifoqi\" sammiti bo'lib o'tdi.",
        "## Germaniya, Fransiya, Italiya",
        "Germaniya — Yevropa Ittifoqidagi eng yirik savdo hamkorimiz, Toshkentda Gyote instituti ishlaydi. Fransiya bilan arxeologlar birgalikda qazishma olib boradi. 2025-yilda ikki davlat strategik sheriklik o'rnatdi. Italiyaning Turin va Piza universitetlari filial ochgan. O'zbekiston Venetsiyadagi san'at biyennalesida qatnashadi.",
    ],
    20: [
        "## Yaponiya",
        "Yaponiya bilan munosabat 1992-yilda o'rnatildi. Yapon mutaxassislari yordamida Buxoro neftni qayta ishlash zavodi, temiryo'l va aeroportlar qurildi yoki yangilandi. 2004-yilda Soka universitetida Alisher Navoiy haykali o'rnatildi. \"Markaziy Osiyo + Yaponiya\" muloqoti faoliyat yuritadi.",
        "## Koreya Respublikasi",
        "Koreya bilan birga Asakada avtomobil zavodi qurildi. Navoiy aeroporti Koreya aviakompaniyasi ishtirokida yirik yuk markaziga aylandi. Jizzaxda KIA avtomobillari yig'iladi. Toshkentda Inha va boshqa koreys universitetlari filiallari ochilgan. Ko'plab o'zbekistonliklar Koreyada ishlaydi va o'qiydi. O'zbekistonda katta koreys jamoasi yashaydi, ular 1937-yilda Uzoq Sharqdan ko'chirilganlarning avlodlaridir.",
        "## Hindiston",
        "Ikki xalq aloqasi qadimiy, uni Buyuk ipak yo'li va Boburiylar davri bog'laydi. 1995-yilda Toshkentda Lal Bahodir Shastri nomidagi Hind madaniyati markazi ochildi. Amiti va Sharda universitetlari filial tashkil qildi. Hindiston dori-darmon va axborot texnologiyalari sohasida muhim hamkor.",
        "## Turkiya",
        "Turkiya O'zbekiston mustaqilligini birinchi bo'lib tan oldi. 1996-yilda Abadiy do'stlik va hamkorlik shartnomasi imzolandi. Samarqandda turk kompaniyasi bilan birga avtobus zavodi qurildi. Ikki xalqni til, din va madaniyat yaqinligi birlashtiradi.",
        "## Boshqa davlatlar",
        "O'zbekiston Indoneziya, Malayziya, Singapur, Saudiya Arabistoni, Birlashgan Arab Amirliklari va Qatar bilan ham hamkorlik qiladi. Arab davlatlari quyosh va shamol elektr stansiyalariga katta sarmoya kiritmoqda.",
    ],
}

TOPICS = [
    topic(17, "O'zbekiston Respublikasi tashqi siyosatining shakllanishi va ustuvor yo'nalishlari", TEXT[17], [
        tf("O'zbekiston Markaziy Osiyoning barcha davlatlari bilan chegaradosh.", "T", "Afg'oniston bilan ham."),
        tf("O'zbekistonning dengiz portlari bor.", "F", "Dengizga chiqish yo'li yo'q."),
        tf("O'zbekiston harbiy bloklarga qo'shilmaydi.", "T", "Tashqi siyosat tamoyili."),
        tf("Diplomatiya universiteti 2017-yilda ochilgan.", "F", "1992-yilda."),
        mcq("Pragmatizm nimani bildiradi?", ["Amaliy foydaga qarab ish tutishni", "Urushga tayyorlanishni", "Yopiq siyosatni", "Bitta davlatga qaramlikni"], "Tashqi siyosat tamoyillaridan."),
        mcq("Qadimda O'zbekiston hududidan qaysi yo'l o'tgan?", ["Buyuk ipak yo'li", "Suvaysh kanali", "Transsibir yo'li", "Dengiz yo'li"], "Sharq va G'arbni bog'lagan."),
        mcq("Tashqi siyosatni amalga oshiruvchi vazirlik qaysi?", ["Tashqi ishlar vazirligi", "Ichki ishlar vazirligi", "Moliya vazirligi", "Sog'liqni saqlash vazirligi"], "Elchixonalar ham unga qaraydi."),
        mcq("Mintaqadagi ekologik fojia qaysi dengiz bilan bog'liq?", ["Orol", "Kaspiy", "Qora", "Azov"], "Suvi qurib borgan."),
    ], terms=[
        ("Geosiyosat", "davlat siyosatining geografik o'rniga bog'liqligi"),
        ("Diplomatiya", "davlatlar o'rtasida muzokara olib borish faoliyati"),
        ("Suveren tenglik", "barcha davlatlarning huquqi tengligi"),
    ], dates=[
        ("1992-yil", "Jahon iqtisodiyoti va diplomatiya universiteti"),
        ("2017-yil", "ochiq tashqi siyosat bosqichi"),
    ]),

    topic(18, "Markaziy Osiyo — O'zbekiston tashqi siyosatining ustuvor yo'nalishi", TEXT[18], [
        tf("Markaziy Osiyoga beshta davlat kiradi.", "T", "O'zbekiston ham ular orasida."),
        tf("Birinchi Maslahat uchrashuvi Toshkentda o'tgan.", "F", "2018-yilda Ostonada."),
        tf("Tojikiston bilan Ittifoqchilik shartnomasi 2024-yilda imzolangan.", "T", "Dushanbeda."),
        tf("Afg'oniston bilan O'zbekiston chegaradosh emas.", "F", "Chegaradosh."),
        mcq("\"Do'stlik\" stelasi qayerda ochildi?", ["Xo'jandda", "Ostonada", "Ashxobodda", "Olmaotada"], "2025-yil."),
        mcq("Qozog'iston bilan Abadiy do'stlik shartnomasi qachon imzolandi?", ["1998-yil", "1992-yil", "2013-yil", "2024-yil"], "2013-yilda strategik sheriklik bo'ldi."),
        mcq("Maxtumquli qaysi xalq shoiri?", ["Turkman", "Qirg'iz", "Qozoq", "Tojik"], "Navoiy bilan birga qadrlanadi."),
        mcq("Shavkat Mirziyoyev birinchi xorijiy safarini qayerga qildi?", ["Turkmanistonga", "Rossiyaga", "Xitoyga", "AQSHga"], "2017-yilda."),
    ], terms=[
        ("Strategik sheriklik", "uzoq muddatli va keng hamkorlik darajasi"),
        ("Integratsiya", "davlatlarning iqtisodiy va siyosiy yaqinlashuvi"),
        ("Stela", "ramziy ma'noli tik yodgorlik"),
    ], dates=[
        ("1998-yil", "Qozog'iston bilan Abadiy do'stlik shartnomasi"),
        ("2018-yil", "birinchi Maslahat uchrashuvi"),
        ("2025-yil", "\"Do'stlik\" stelasi"),
    ], people=[
        ("Qosim-Jomart To'qayev", "Qozog'iston Prezidenti"),
        ("Emomali Rahmon", "Tojikiston Prezidenti"),
        ("Sadir Japarov", "Qirg'iziston Prezidenti"),
    ]),

    topic(19, "O'zbekiston va dunyoning yetakchi mamlakatlari hamkorligi", TEXT[19], [
        tf("Qamchiq tunneli Xitoy kompaniyasi ishtirokida qurilgan.", "T", "Angren–Pop temiryo'lida."),
        tf("AQSH Toshkentda elchixonani 2018-yilda ochgan.", "F", "1992-yilda."),
        tf("Germaniya Yevropa Ittifoqidagi eng yirik savdo hamkorimiz.", "T", "Darslik ma'lumoti."),
        tf("\"C5+1\" formatida Xitoy qatnashadi.", "F", "Markaziy Osiyo davlatlari va AQSH."),
        mcq("\"Markaziy Osiyo — Yevropa Ittifoqi\" birinchi sammiti qayerda o'tdi?", ["Samarqandda", "Parijda", "Berlinda", "Ostonada"], "2025-yil."),
        mcq("Toshkentda nemis tilini qaysi muassasa o'rgatadi?", ["Gyote instituti", "Konfutsiy instituti", "Fransuz alyansi", "Vebster"], "Germaniya madaniyat markazi."),
        mcq("Rossiya bilan ittifoqchilik shartnomasi qachon imzolandi?", ["2005-yil", "1992-yil", "2018-yil", "2025-yil"], "2004-yilda strategik sheriklik."),
        mcq("Piza va Turin universitetlari qaysi davlatniki?", ["Italiya", "Fransiya", "Germaniya", "AQSH"], "O'zbekistonda filiallari bor."),
    ], terms=[
        ("Elchixona", "davlatning boshqa mamlakatdagi vakolatxonasi"),
        ("Sammit", "davlat rahbarlari uchrashuvi"),
        ("Biyennale", "ikki yilda bir o'tadigan yirik ko'rgazma"),
    ], dates=[
        ("1996-yil", "Yevropa Ittifoqi bilan sheriklik bitimi"),
        ("2005-yil", "Rossiya bilan ittifoqchilik shartnomasi"),
        ("2018-yil", "AQSHga rasmiy tashrif"),
    ]),

    topic(20, "O'zbekiston va Sharqning rivojlangan davlatlari aloqalari", TEXT[20], [
        tf("Turkiya O'zbekiston mustaqilligini birinchi bo'lib tan olgan.", "T", "1991-yil dekabrda."),
        tf("Navoiy haykali Soka universitetida o'rnatilgan.", "T", "Yaponiya, 2004-yil."),
        tf("Asakadagi avtomobil zavodi Hindiston bilan qurilgan.", "F", "Koreya bilan."),
        tf("O'zbekistonda koreyslar yashamaydi.", "F", "Katta koreys jamoasi bor."),
        mcq("Toshkentdagi Hind madaniyati markazi kimning nomi bilan ataladi?", ["Lal Bahodir Shastri", "Maxatma Gandi", "Javoharlal Neru", "Narendra Modi"], "1995-yilda ochilgan."),
        mcq("Koreya bilan qaysi aeroport yuk markaziga aylandi?", ["Navoiy", "Nukus", "Termiz", "Qarshi"], "Logistika markazi."),
        mcq("Turkiya bilan Abadiy do'stlik shartnomasi qachon imzolandi?", ["1996-yil", "2006-yil", "1991-yil", "2017-yil"], "Keyin strategik sheriklik."),
        mcq("Arab davlatlari asosan qaysi sohaga sarmoya kiritmoqda?", ["Quyosh va shamol energiyasiga", "Paxta terimiga", "Kosmosga", "Baliqchilikka"], "Yangi elektr stansiyalari."),
    ], terms=[
        ("Logistika", "yukni saqlash va yetkazishni tashkil etish"),
        ("Import", "chetdan tovar olib kelish"),
        ("Eksport", "chetga tovar sotish"),
    ], dates=[
        ("1995-yil", "Hind madaniyati markazi"),
        ("1996-yil", "Turkiya bilan Abadiy do'stlik shartnomasi"),
        ("2004-yil", "Soka universitetida Navoiy haykali"),
    ]),
]
