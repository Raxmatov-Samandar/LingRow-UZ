"""11-sinf «O'zbekiston tarixi» (2018) — 17–20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- O'sh voqealari 2010-yil iyunda bo'lgan (darslikda iyul).
- «Yer ostida Mendeleyev davriy tizimining barcha elementlari bor» degan gap bo'rttirilgan — matnga kiritilmadi.
- Diplomatik aloqalar, elchixonalar va korxonalar soni 2018-yilgi holat bo'yicha.
"""
from helpers import mcq, tf, topic

CHAPTER = "8-bob. O'zbekistonning tashqi siyosati va ikki tomonlama munosabatlari"

TEXT = {
    17: [
        "## Qulay tomonlar",
        "O'zbekiston Markaziy Osiyoning o'rtasida joylashgan. Qadimda bu yerdan Buyuk ipak yo'li o'tgan. Mamlakat mintaqadagi transport, energetika va suv tizimining markazida turadi. Gaz, rangli metallar va unumdor yerlar bor.",
        "## Qiyin tomonlar",
        "Mamlakat dengizga chiqa olmaydi, eng yaqin portlargacha uch ming kilometrga yaqin yo'l bor. Suv zaxirasi cheklangan, Orol dengizi qurigan. Afg'onistondagi urush va narkotik savdosi xavf tug'dirgan. Kuchli davlatlarning manfaatlari ham shu mintaqada to'qnashadi.",
        "## Huquqiy asos",
        "Konstitutsiyaning 17-moddasi tashqi siyosat qoidalarini belgilagan. 1996-yilda tashqi siyosat prinsiplari haqida qonun chiqdi. 2012-yil sentabrda Tashqi siyosiy faoliyat konsepsiyasi e'lon qilindi. Unga ko'ra, O'zbekiston harbiy bloklarga qo'shilmaydi, o'z yerida chet el harbiy bazalariga ruxsat bermaydi va xorijga qo'shin yubormaydi.",
        "## Tamoyillar",
        "Davlatlar teng, chegaralar daxlsiz, nizolar tinch yo'l bilan hal qilinadi. Boshqa davlatning ichki ishiga aralashilmaydi. Bir davlat bilan yaqinlashish boshqasidan uzoqlashish hisobiga bo'lmasligi kerak.",
        "## Natijalar",
        "2018-yilga kelib 133 davlat bilan diplomatik aloqa o'rnatildi, Toshkentda 45 ta elchixona ishladi. 2018-yil yanvarda Prezident birinchi marta O'zbekistonning chet eldagi elchilari bilan ochiq yig'ilish o'tkazdi.",
    ],
    18: [
        "## Umumiy yo'l",
        "Markaziy Osiyoning besh davlatini tarix, madaniyat va qo'shnichilik bog'laydi. 1993-yil yanvarda ularning rahbarlari Toshkentda uchrashdi. Orol muammosi Qizil O'rda, Nukus va boshqa shaharlardagi uchrashuvlarda muhokama qilindi. 2017-yildan qo'shnilar bilan munosabatda yangi davr boshlandi. Chegaralar ochildi, savdo ko'paydi, odamlar qarindoshlarinikiga osonroq boradigan bo'ldi.",
        "## Qozog'iston",
        "1992-yilda Turkistonda do'stlik, 1998-yilda abadiy do'stlik shartnomasi imzolandi. 2001–2002-yillarda ikki davlat chegarasi kelishib olindi. 2013-yilda strategik sheriklik shartnomasi tuzildi. 2018-yil Qozog'istonda O'zbekiston yili bo'ldi.",
        "## Qirg'iziston",
        "2010-yil iyundagi qonli voqealar paytida O'zbekiston 100 mingdan ortiq qochqinni qabul qildi. 2017-yil sentabrda chegaraning 85 foizi bo'yicha bitim imzolandi. Yetti yil yopiq turgan chegara postlari ochildi. Odamlar yana bemalol borib-kela boshladi.",
        "## Tojikiston",
        "1992–1997-yillardagi fuqarolar urushi hamkorlikka xalaqit berdi. 2017-yil aprelda 25 yillik tanaffusdan keyin Toshkent–Dushanbe samolyot qatnovi tiklandi. 2018-yil martda Shavkat Mirziyoyev Tojikistonga tashrif buyurdi. Viza masalasi yengillashdi va yangi kelishuvlar imzolandi.",
        "## Turkmaniston",
        "Shavkat Mirziyoyev Prezident sifatida birinchi rasmiy tashrifini 2017-yil mart oyida Turkmanistonga qildi. O'shanda strategik sheriklik shartnomasi imzolandi. Iqtisodiyot, transport va madaniyat bo'yicha ham kelishuvlar tuzildi.",
    ],
    19: [
        "## Rossiya",
        "Davlatlararo munosabatlar asoslari haqidagi shartnoma 1992-yilda imzolandi. 2004-yilda strategik sheriklik, 2005-yilda ittifoqchilik munosabatlari haqida shartnoma tuzildi. 2017-yil aprelda Shavkat Mirziyoyev Moskvaga bordi. Tashrifda 16 milliard dollarlik 55 ta hujjat imzolandi.",
        "## Xitoy",
        "Xitoy O'zbekiston mustaqilligini 1991-yil 27-dekabrda tan oldi. 1992-yil yanvarda diplomatik aloqa o'rnatildi. 2012-yilda munosabatlar strategik sheriklik darajasiga ko'tarildi. 2017-yil maydagi tashrifda 23 milliard dollarlik 105 ta hujjat imzolandi. O'sha yilgi barcha xorijiy kelishuvlarning uchdan biridan ko'pi Xitoyga to'g'ri keldi.",
        "## AQSh",
        "1992-yil fevralda AQSh bilan diplomatik aloqa o'rnatildi, martda Toshkentda AQSh elchixonasi ochildi. 1996-yilda Islom Karimov Prezident Bill Klinton bilan uchrashdi, shu yili O'zbekistonning Vashingtondagi elchixonasi ochildi. 2002-yilda ham davlat rahbari AQShga tashrif buyurdi.",
        "## Ar-Riyod uchrashuvi",
        "2017-yil mayda Ar-Riyodda AQSh va arab-musulmon davlatlari sammiti bo'ldi. Shu yerda Shavkat Mirziyoyev Prezident Donald Tramp bilan ilk bor uchrashdi.",
        "## Nyu-York safari",
        "2017-yil sentabrda Prezident BMT sessiyasi uchun Nyu-Yorkka bordi. U BMT Bosh kotibi Antoniu Guterrish, Xalqaro valyuta jamg'armasi va Jahon banki rahbarlari bilan suhbatlashdi. U yerda yashaydigan vatandoshlar bilan ham uchrashdi.",
    ],
    20: [
        "## Yaponiya",
        "Diplomatik aloqalar 1992-yil yanvarda o'rnatildi. 2002-yilda Islom Karimov Tokioda Bosh vazir Dzyunitiro Koidzumi bilan uchrashdi va strategik sheriklik haqida bayonot imzolandi. 2004-yilda Soka universitetida Alisher Navoiyga haykal qo'yildi. 2015-yilda Bosh vazir Sindzo Abe O'zbekistonga keldi. O'shanda 8,5 milliard dollarlik loyihalar kelishildi.",
        "## Hindiston",
        "Islom Karimov birinchi rasmiy tashrifini 1991-yil avgustda Hindistonga qilgan. 1992-yil martda diplomatik aloqa o'rnatildi. 1993-yilda davlatlararo munosabatlar shartnomasi tuzildi. 2015-yilda Hindiston Bosh vaziri Narendra Modi O'zbekistonga keldi. Hind sarmoyasi bilan 60 dan ortiq korxona ishladi.",
        "## Koreya Respublikasi",
        "Diplomatik aloqa 1992-yil yanvarda boshlangan. Shu yildan Toshkentda Koreya ta'lim markazi ishlaydi. 2018-yilga kelib Koreya sarmoyasi bilan 400 dan ortiq korxona ochildi. 2017-yil noyabrda Shavkat Mirziyoyev Seulga davlat tashrifi bilan bordi va Prezident Mun Chje In bilan uchrashdi.",
        "## Janubi-Sharqiy Osiyo",
        "Bu mintaqada o'nta rivojlanayotgan mamlakat bor edi. Indoneziya, Malayziya, Singapur va Tailand ayniqsa tez o'sgan. Ularning islohot tajribasi yosh mustaqil davlat uchun foydali bo'ldi.",
        "## Yo'l xaritalari",
        "2017-yildan kelishuvlar qog'ozda qolmasligi uchun 40 ta \"yo'l xaritasi\" tuzildi. Ularda har bir ish, muddat va mas'ullar aniq yozildi.",
    ],
}

TOPICS = [
    topic(17, "Tashqi siyosatning shakllanishi va ustuvor yo'nalishlari", TEXT[17], [
        tf("O'zbekiston Markaziy Osiyoning o'rtasida joylashgan.", "T", "Qadimda Buyuk ipak yo'li shu yerdan o'tgan."),
        tf("O'zbekistonning ochiq dengizga chiqish yo'li bor.", "F", "Eng yaqin portlar uch ming kilometrga yaqin."),
        tf("Konsepsiyaga ko'ra, mamlakatda chet el harbiy bazalari joylashtirilmaydi.", "T", "2012-yilgi hujjat."),
        tf("O'zbekiston harbiy bloklarga kirishni maqsad qilgan.", "F", "Harbiy-siyosiy bloklarda qatnashmaydi."),
        mcq("Tashqi siyosiy faoliyat konsepsiyasi qachon e'lon qilindi?", ["2012-yil", "1992-yil", "1996-yil", "2018-yil"], "Sentabr oyida."),
        mcq("Tashqi siyosat qoidalari Konstitutsiyaning qaysi moddasida edi?", ["17", "31", "93", "105"], "Suveren tenglik, kuch ishlatmaslik va boshqalar."),
        mcq("Qaysi holat geosiyosiy noqulaylik hisoblanadi?", ["Suv zaxirasining cheklangani", "Unumdor yerlar", "Gaz konlari", "Markaziy joylashuv"], "Orol fojiasi ham shu jumladan."),
        mcq("2018-yilga kelib nechta davlat bilan diplomatik aloqa bor edi?", ["133", "45", "193", "60"], "Toshkentda 45 ta elchixona ishlagan."),
    ], terms=[
        ("Geosiyosat", "geografik joylashuvning davlat siyosatiga ta'siri"),
        ("Diplomatiya", "davlatlararo muzokara va aloqalarni olib borish"),
        ("Suverenitet", "davlatning to'liq mustaqilligi"),
    ], dates=[
        ("1996-yil", "tashqi siyosat prinsiplari haqidagi qonun"),
        ("2012-yil sentabr", "Tashqi siyosiy faoliyat konsepsiyasi"),
        ("2018-yil yanvar", "elchilar bilan birinchi ochiq yig'ilish"),
    ]),

    topic(18, "Markaziy Osiyo mamlakatlari bilan hamkorlik", TEXT[18], [
        tf("Shavkat Mirziyoyevning birinchi rasmiy tashrifi Turkmanistonga bo'lgan.", "T", "2017-yil mart."),
        tf("O'zbekiston va Qozog'iston abadiy do'stlik shartnomasini 2017-yilda imzolagan.", "F", "1998-yilda."),
        tf("2017-yilda Qirg'iziston bilan chegara postlari ochilgan.", "T", "Ular yetti yil yopiq edi."),
        tf("Toshkent–Dushanbe samolyot qatnovi hech qachon to'xtamagan.", "F", "25 yillik tanaffusdan keyin tiklangan."),
        mcq("2010-yilda O'zbekiston qaysi davlatdan 100 mingdan ortiq qochqinni qabul qildi?", ["Qirg'iziston", "Tojikiston", "Afg'oniston", "Turkmaniston"], "Iyun voqealari."),
        mcq("Qaysi yillarda Tojikistonda fuqarolar urushi bo'ldi?", ["1992–1997", "1986–1990", "2001–2005", "2010–2012"], "1997-yilda milliy murosaga erishilgan."),
        mcq("Qozog'istonda O'zbekiston yili qachon bo'ldi?", ["2018-yil", "2013-yil", "2001-yil", "1998-yil"], "Keyingi yil O'zbekistonda Qozog'iston yili o'tdi."),
        mcq("1993-yilda mintaqa rahbarlari qaysi shaharda uchrashdi?", ["Toshkent", "Ostona", "Bishkek", "Moskva"], "Yanvar oyida."),
    ], terms=[
        ("Delimitatsiya", "davlat chegarasini shartnoma va xarita asosida belgilash"),
        ("Sammit", "davlat rahbarlarining uchrashuvi"),
        ("Strategik sheriklik", "davlatlarning uzoq muddatli yaqin hamkorligi"),
    ], dates=[
        ("1998-yil oktabr", "Qozog'iston bilan abadiy do'stlik shartnomasi"),
        ("2017-yil mart", "Turkmaniston bilan strategik sheriklik"),
        ("2017-yil sentabr", "Qirg'iziston bilan chegara bitimi"),
        ("2018-yil mart", "Tojikistonga tashrif"),
    ], people=[
        ("Nursulton Nazarboyev", "Qozog'iston Prezidenti"),
        ("Imomali Rahmon", "Tojikiston Prezidenti"),
        ("Gurbanguli Berdimuhamedov", "Turkmaniston Prezidenti"),
    ]),

    topic(19, "Rossiya, Xitoy va AQSh bilan munosabatlar", TEXT[19], [
        tf("Rossiya bilan strategik sheriklik shartnomasi 2004-yilda imzolangan.", "T", "Keyingi yili ittifoqchilik shartnomasi tuzilgan."),
        tf("Xitoy O'zbekiston mustaqilligini 2001-yilda tan olgan.", "F", "1991-yil 27-dekabrda."),
        tf("AQSh elchixonasi Toshkentda 1992-yilda ochilgan.", "T", "Mart oyida."),
        tf("Shavkat Mirziyoyev Donald Tramp bilan ilk bor Moskvada uchrashgan.", "F", "Ar-Riyodda, 2017-yil mayda."),
        mcq("2017-yildagi Xitoy tashrifida necha dollarlik hujjatlar imzolandi?", ["23 milliard", "16 milliard", "60 milliard", "8,5 milliard"], "Jami 105 ta hujjat."),
        mcq("1996-yilda Islom Karimov AQShning qaysi prezidenti bilan uchrashdi?", ["Bill Klinton", "Jorj Bush", "Barak Obama", "Donald Tramp"], "Shu yili elchixona ham ochildi."),
        mcq("Rossiya bilan ittifoqchilik shartnomasi qachon tuzildi?", ["2005-yil", "1992-yil", "1998-yil", "2017-yil"], "Moskvada."),
        mcq("2017-yil Nyu-York safari nima bilan bog'liq edi?", ["BMT Bosh Assambleyasi sessiyasi", "Olimpiada", "ShHT sammiti", "Savdo ko'rgazmasi"], "72-sessiya."),
    ], terms=[
        ("Elchixona", "davlatning boshqa mamlakatdagi rasmiy vakolatxonasi"),
        ("Bayonot", "tomonlarning rasmiy e'loni"),
        ("Deklaratsiya", "umumiy tamoyillar yozilgan hujjat"),
    ], dates=[
        ("1992-yil", "Rossiya, Xitoy va AQSh bilan diplomatik aloqalar"),
        ("2012-yil", "Xitoy bilan strategik sheriklik"),
        ("2017-yil may", "Ar-Riyod sammiti"),
    ], people=[
        ("Si Szinpin", "Xitoy Xalq Respublikasi Raisi"),
        ("Vladimir Putin", "Rossiya Prezidenti"),
        ("Donald Tramp", "AQSh Prezidenti"),
    ]),

    topic(20, "Yaponiya, Hindiston va Koreya Respublikasi bilan aloqalar", TEXT[20], [
        tf("Soka universitetida Alisher Navoiyga haykal o'rnatilgan.", "T", "2004-yilda, Tokioda."),
        tf("Islom Karimovning birinchi rasmiy tashrifi Yaponiyaga bo'lgan.", "F", "Hindistonga, 1991-yil avgustda."),
        tf("Toshkentda Koreya ta'lim markazi ishlaydi.", "T", "1992-yildan."),
        tf("Koreya sarmoyasi bilan atigi oltita korxona ochilgan.", "F", "400 dan ortiq."),
        mcq("2015-yilda O'zbekistonga kelgan Yaponiya Bosh vaziri kim?", ["Sindzo Abe", "Dzyunitiro Koidzumi", "Narendra Modi", "Mun Chje In"], "8,5 milliard dollarlik loyihalar kelishilgan."),
        mcq("Narendra Modi qaysi davlat rahbari?", ["Hindiston", "Koreya Respublikasi", "Indoneziya", "Singapur"], "O'zbekistonga 2015-yilda kelgan."),
        mcq("\"Yo'l xaritasi\" nima?", ["Ish, muddat va mas'ullar yozilgan reja", "Geografik atlas", "Temir yo'l jadvali", "Chegara chizig'i"], "Kelishuvlarni bajarish uchun tuziladi."),
        mcq("2017-yil noyabrda Prezident qaysi davlatga davlat tashrifi qildi?", ["Koreya Respublikasi", "Yaponiya", "Hindiston", "Malayziya"], "Mun Chje In taklifi bilan."),
    ], terms=[
        ("Ikki tomonlama aloqalar", "ikki davlat o'rtasidagi munosabatlar"),
        ("Sarmoya", "foyda olish uchun ishlab chiqarishga qo'yilgan mablag'"),
        ("Pragmatik siyosat", "amaliy foydaga tayanadigan siyosat"),
    ], dates=[
        ("1991-yil avgust", "Hindistonga birinchi tashrif"),
        ("2002-yil", "Yaponiya bilan strategik sheriklik bayonoti"),
        ("2017-yil noyabr", "Koreya Respublikasiga davlat tashrifi"),
    ], people=[
        ("Sindzo Abe", "Yaponiya Bosh vaziri"),
        ("Narendra Modi", "Hindiston Bosh vaziri"),
        ("Mun Chje In", "Koreya Respublikasi Prezidenti"),
    ]),
]
