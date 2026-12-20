"""11-sinf «Jahon tarixi» (2018) — 4–8-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Chechenistondagi birinchi urush 1994–1996, ikkinchisi 1999-yilda boshlangan (darslikda 1996–2000).
- 1993-yilgi saylovda qatnashgan blok nomi «Rossiya tanlovi» (darslikda «Rossiya yo'li»).
- Igor Dodon 2016-yil noyabrda saylangan (darslikda 2017-yil may).
- Tallindagi yodgorlik bilan bog'liq to'qnashuv 2007-yil aprelda bo'lgan (darslikda 2011).
- Ilhom Aliyev 2003-yil oktabrda, otasining vafotidan oldin saylangan (darslikda keyin).
- Qozog'iston poytaxtini ko'chirish qarori 1994-yilda qabul qilingan (darslikda 1993), amalda 1997-yilda ko'chirilgan.
- Qrimdagi 2014-yilgi referendumni BMT Bosh Assambleyasi haqiqiy emas deb topgan — matnga qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. 1991–2017-yillarda dunyo mamlakatlari"

TEXT = {
    4: [
        "## Shok terapiyasi",
        "Rossiyadagi islohotlarni Yegor Gaydar boshladi. 1992-yil 1-yanvardan narxlar erkin qo'yib yuborildi va keskin oshdi. Ishlab chiqarish kamaydi, odamlar qashshoqlashdi. 1999-yilga kelib tashqi qarz 130 milliard dollardan oshdi. Boylar va kambag'allar orasidagi farq keskin oshdi.",
        "## 1993-yilgi inqiroz",
        "Prezident Boris Yelsin Xalq deputatlari syezdi va Oliy Sovetni tarqatib yubordi. Deputatlar bunga qarshi chiqdi. Oliy Sovet binosi o'rab olinib, o'qqa tutildi. Dekabrda Davlat Dumasiga saylov o'tdi va yangi Konstitutsiya qabul qilindi. Shu bilan sovetlar tizimi tugadi.",
        "## Millatlar masalasi",
        "1992-yil martda Federativ shartnoma imzolandi. Tatariston va Checheniston unga qo'shilmadi. Tatariston 1994-yilda markaz bilan vakolatlarni bo'lish haqida kelishdi. Chechenistonda esa 1994–1996-yillarda va 1999-yildan boshlab og'ir urushlar bo'ldi.",
        "## Vladimir Putin davri",
        "2000-yil martda Vladimir Putin prezident etib saylandi. U markaziy hokimiyatni kuchaytirdi. 2008-yil avgustda Rossiya Gruziya bilan urushdi va Abxaziya hamda Janubiy Osetiyaning mustaqilligini tan oldi.",
        "## Ukraina va Suriya",
        "2014-yilda Rossiya Qrimdagi referendumdan keyin yarimorolni o'z tarkibiga qo'shib oldi. BMT Bosh Assambleyasi bu referendumni haqiqiy emas deb topdi. Donetsk va Luganskda qurolli mojaro boshlandi. 2015-yil sentabrdan Rossiya havo kuchlari Suriyadagi urushda qatnashdi.",
    ],
    5: [
        "## Ukraina mustaqilligi",
        "Ukraina 1991-yil 24-avgustda mustaqilligini e'lon qildi. Dekabrdagi referendum buni tasdiqladi, Leonid Kravchuk birinchi prezident bo'ldi. Iqtisodiyot og'ir inqirozga tushdi. 1996-yilda yangi konstitutsiya qabul qilindi va milliy valuta — grivna chiqarildi.",
        "## Ikki marta maydonda",
        "2004-yilgi saylov natijasi ommaviy norozilik uyg'otdi. Qayta ovoz berishda Viktor Yushchenko g'olib chiqdi. 2010-yilda Viktor Yanukovich saylandi. 2013-yilda u Yevropa Ittifoqi bilan kelishuvni imzolamadi va \"Yevromaydan\" namoyishlari boshlandi. 2014-yilda Yanukovich mamlakatdan ketdi, Petro Poroshenko prezident bo'ldi.",
        "## Sharqdagi urush",
        "2014-yilda Rossiya Qrimni qo'shib oldi. Donetsk va Luganskda Ukraina armiyasi bilan Rossiya qo'llagan qurolli guruhlar o'rtasida urush boshlandi. 2014 va 2015-yillarda Minskda kelishuvlar imzolandi, ammo otishmalar to'xtamadi.",
        "## Belarus",
        "1994-yilda Aleksandr Lukashenko prezident etib saylandi. Referendumdan keyin rus tili ham davlat tili bo'ldi, prezident vakolatlari kengaydi. Rossiya bilan Ittifoq davlati tuzish haqida shartnoma imzolandi. Mamlakat sut mahsulotlari ishlab chiqarishi bilan mashhur.",
        "## Moldova",
        "Moldova 1991-yil 27-avgustda mustaqil bo'ldi, birinchi prezident — Mircha Snegur. Dnestrbo'yida qurolli mojaro bo'lib, hudud markazga bo'ysunmay qoldi. Iqtisodiyot qishloq xo'jaligiga tayanadi. 2016-yilda Igor Dodon prezident etib saylandi.",
    ],
    6: [
        "## Boltiq yo'lbarslari",
        "Latviya, Litva va Estoniya mustaqillikdan keyin tez bozor iqtisodiyotiga o'tdi. 2004-yilda uchalasi NATO va Yevropa Ittifoqiga kirdi. Tez o'sgani uchun ularni \"Boltiq yo'lbarslari\" deb atashdi. 2008–2009-yillardagi inqiroz bu o'sishni to'xtatdi.",
        "## Latviya",
        "Latviya 1990-yil 4-mayda mustaqilligini e'lon qildi. Sovet davrida qurilgan VEF va RAF kabi yirik zavodlar yopildi. Davlat bank va logistika sohasini rivojlantirdi. Ishsizlik tufayli ko'p odam G'arbga ketdi. Sovet davrida ko'chib kelgan rusiyzabon aholining bir qismi fuqarolik ololmadi.",
        "## Litva",
        "1988-yilda \"Sayudis\" harakati tuzildi. 1990-yil 11-martda Litva mustaqillik e'lon qildi. 1991-yil 13-yanvarda Vilnyusda sovet askarlari teleminorani egallashga urinib, 14 kishini o'ldirdi. Aholining ko'pi litvalik bo'lgani uchun fuqarolik hammaga berildi.",
        "## Estoniya",
        "1988-yil 16-noyabrda Estoniya Oliy Kengashi suverenitet haqida deklaratsiya qabul qildi. Mustaqillikdan keyin fuqarolik olish shartlari qat'iy bo'ldi. 2007-yilda Tallindagi sovet askari haykalini ko'chirish paytida tartibsizlik chiqdi, bir kishi halok bo'ldi.",
        "## Xavfsizlik",
        "Uchala davlat ham yevro hududiga kirdi. Ukrainadagi voqealardan keyin ular Rossiyadan xavotirga tushdi. 2016–2017-yillarda bu yerga NATO askarlari joylashtirildi. Rossiya bundan norozi bo'ldi.",
    ],
    7: [
        "## Ozarbayjon",
        "Ozarbayjon 1991-yil 18-oktabrda mustaqil bo'ldi. 1990-yil yanvarda Bokuga sovet qo'shinlari kirib, ko'p odamni o'ldirgan edi. 1992-yilda Xalq fronti yetakchisi Abulfayz Elchibey hokimiyatga keldi. 1993-yilda prezident bo'lgan Haydar Aliyev mamlakatda tinchlik o'rnatdi. 2003-yilda uning o'g'li Ilhom Aliyev saylandi. Iqtisodiyot neft va gazga tayanadi.",
        "## Tog'li Qorabog'",
        "Bu viloyat Ozarbayjon hududida, lekin aholisining ko'pi arman edi. 1980-yillar oxirida u Armanistonga qo'shilishni so'radi va mojaro urushga aylandi. 1994-yilda o't ochish to'xtatildi, masala esa uzoq yillar hal bo'lmadi.",
        "## Gruziya",
        "Gruziya 1991-yil 9-aprelda mustaqillik e'lon qildi. Birinchi prezident Zviad Gamsaxurdiya tez orada ag'darildi. Uning o'rniga Eduard Shevardnadze keldi. 2003-yildagi \"Atirgullar inqilobi\"dan keyin Mixail Saakashvili prezident bo'ldi.",
        "## Saakashvili davri",
        "U soliqlarni kamaytirdi va korrupsiyaga qarshi kurashdi. 2008-yilda Rossiya bilan urush bo'ldi. Shundan keyin Rossiya Abxaziya va Janubiy Osetiyani mustaqil deb tan oldi. 2012-yilgi parlament saylovida \"Gruziya orzusi\" g'olib chiqdi.",
        "## Armaniston",
        "1991-yil 21-sentabrdagi referendumda aholi mustaqillikni yoqladi. Levon Ter-Petrosyan birinchi prezident bo'ldi. Ozarbayjon va Turkiya bilan chegaralar yopiq edi, shuning uchun Armaniston Rossiyaga tayandi. 2008-yildan mamlakatni Serj Sargsyan boshqardi.",
    ],
    8: [
        "## Qozog'iston",
        "Qozog'iston 1991-yil 16-dekabrda mustaqil bo'ldi. Nursulton Nazarboyev birinchi prezident etib saylandi. 1993-yilda milliy valuta — tenge chiqarildi. Poytaxt Akmolaga ko'chirildi, shahar 1998-yildan Ostona deb ataldi. Iqtisodiyot neft, gaz va metallurgiyaga tayanadi. 2011-yilda Janaozenda neftchilar noroziligi qonli tugadi.",
        "## Turkmaniston",
        "1991-yil oktabrdagi referendumda aholi mustaqillikni yoqladi. Saparmurod Niyozov \"Turkmanboshi\" unvonini oldi va 1999-yilda umrbod prezident deb e'lon qilindi. U 2006-yilda vafot etgach, Gurbanguli Berdimuhamedov saylandi. Asosiy boylik — tabiiy gaz. 2017-yilda Ashxobodda yopiq inshootlardagi Osiyo o'yinlari o'tdi.",
        "## Tojikiston",
        "Tojikiston 1991-yil 9-sentabrda mustaqil bo'ldi. 1992–1997-yillarda fuqarolar urushi mamlakatga katta zarar yetkazdi. 1994-yilda Imomali Rahmonov prezident etib saylandi. Tog'li mamlakatning suv energiyasi zaxirasi katta. Tinchlik kelishuvi 1997-yilda imzolandi.",
        "## Qirg'iziston",
        "Qirg'iziston 1991-yil 31-avgustda mustaqillik e'lon qildi. Birinchi prezident Asqar Akayev 2005-yilda \"Lolalar inqilobi\" bilan, Kurmanbek Bakiyev 2010-yilda ag'darildi. Muvaqqat hukumatni Roza Otunbayeva boshqardi.",
        "## O'sh voqealari va keyingi yillar",
        "2010-yil iyunda O'sh va Jalolobodda o'zbek aholisiga qarshi qonli voqealar bo'ldi. 2011-yilda Almazbek Atambayev, 2017-yilda Sooronbay Jeenbekov prezident etib saylandi. 2017-yildan O'zbekiston bilan munosabatlar ancha yaxshilandi.",
    ],
}

TOPICS = [
    topic(4, "1991–2017-yillarda Rossiya Federatsiyasi", TEXT[4], [
        tf("Rossiyada narxlar 1992-yil 1-yanvardan erkin qo'yib yuborilgan.", "T", "\"Shok terapiyasi\"ning bir qismi."),
        tf("Tatariston 1992-yilda Federativ shartnomani imzolagan.", "F", "Tatariston va Checheniston imzolamagan."),
        tf("Yangi Konstitutsiya 1993-yil dekabrda qabul qilingan.", "T", "Sovetlar tizimi tugagan."),
        tf("Vladimir Putin birinchi marta 2008-yilda prezident etib saylangan.", "F", "2000-yil martda."),
        mcq("1992-yildagi islohotlarni kim boshqargan?", ["Yegor Gaydar", "Mixail Gorbachyov", "Viktor Yushchenko", "Mintimer Shaymiyev"], "Narxlar erkinlashtirilgan."),
        mcq("2008-yil avgustda Rossiya qaysi davlat bilan urushdi?", ["Gruziya", "Moldova", "Ozarbayjon", "Estoniya"], "Janubiy Osetiya sabab bo'ldi."),
        mcq("Rossiya havo kuchlari 2015-yildan qayerdagi urushda qatnashdi?", ["Suriya", "Iroq", "Liviya", "Afg'oniston"], "Sentabr oyidan."),
        mcq("2014-yilgi Qrim referendumini BMT Bosh Assambleyasi qanday baholadi?", ["Haqiqiy emas deb topdi", "Qo'llab-quvvatladi", "Ko'rib chiqmadi", "Takrorlashni buyurdi"], "Ukraina hududiy yaxlitligi tan olindi."),
    ], terms=[
        ("Shok terapiyasi", "bozor iqtisodiyotiga juda tez va keskin o'tish usuli"),
        ("Davlat Dumasi", "Rossiya parlamentining quyi palatasi"),
        ("Federatsiya", "ma'lum huquqqa ega hududlardan tuzilgan davlat"),
    ], dates=[
        ("1992-yil mart", "Federativ shartnoma"),
        ("1993-yil dekabr", "yangi Konstitutsiya"),
        ("1994–1996-yillar", "birinchi chechen urushi"),
        ("2014-yil", "Qrimning qo'shib olinishi"),
    ], people=[
        ("Boris Yelsin", "Rossiya prezidenti, 1991–1999"),
        ("Yegor Gaydar", "iqtisodiy islohotlar rahbari"),
        ("Vladimir Putin", "2000-yilda saylangan Rossiya prezidenti"),
    ]),

    topic(5, "1991–2017-yillarda Ukraina, Belarus va Moldova", TEXT[5], [
        tf("Leonid Kravchuk Ukrainaning birinchi prezidenti bo'lgan.", "T", "1991-yil dekabrda saylangan."),
        tf("Viktor Yanukovich 2013-yilda Yevropa Ittifoqi bilan kelishuvni imzolagan.", "F", "Imzolashdan bosh tortgan, namoyishlar boshlangan."),
        tf("Belarusda rus tili ham davlat tili hisoblanadi.", "T", "Referendumdan keyin."),
        tf("Minsk kelishuvlaridan keyin Ukraina sharqida urush butunlay to'xtagan.", "F", "Otishmalar davom etgan."),
        mcq("Ukrainaning milliy valutasi qaysi?", ["Grivna", "Rubl", "Ley", "Tenge"], "1996-yilda chiqarilgan."),
        mcq("Aleksandr Lukashenko qachon prezident etib saylandi?", ["1994-yil", "1991-yil", "2000-yil", "2004-yil"], "Belarusning birinchi prezidenti."),
        mcq("Moldovaning qaysi hududida mojaro bo'lgan?", ["Dnestrbo'yi", "Qrim", "Kosovo", "Abxaziya"], "Hudud markazga bo'ysunmay qolgan."),
        mcq("\"Yevromaydan\" namoyishlari qaysi mamlakatda bo'lgan?", ["Ukraina", "Belarus", "Moldova", "Litva"], "2013–2014-yillarda."),
    ], terms=[
        ("Referendum", "muhim masala bo'yicha umumxalq ovoz berishi"),
        ("Korrupsiya", "amaldorning vakolatidan shaxsiy foyda uchun foydalanishi"),
        ("Unitar davlat", "yagona markazdan boshqariladigan davlat"),
    ], dates=[
        ("1991-yil 24-avgust", "Ukraina mustaqilligi"),
        ("1991-yil 27-avgust", "Moldova mustaqilligi"),
        ("2004-yil", "Ukrainada saylov bo'yicha norozilik"),
        ("2015-yil fevral", "ikkinchi Minsk kelishuvi"),
    ], people=[
        ("Petro Poroshenko", "2014-yilda saylangan Ukraina prezidenti"),
        ("Aleksandr Lukashenko", "Belarus prezidenti"),
        ("Igor Dodon", "2016-yilda saylangan Moldova prezidenti"),
    ]),

    topic(6, "1991–2017-yillarda Boltiqbo'yi davlatlari", TEXT[6], [
        tf("Boltiqbo'yi davlatlari 2004-yilda NATOga kirgan.", "T", "Shu yili Yevropa Ittifoqiga ham."),
        tf("Litva mustaqillikni uch davlat ichida eng oxirida e'lon qilgan.", "F", "1990-yil 11-martda, birinchi bo'lib."),
        tf("\"Sayudis\" harakati Litvada tuzilgan.", "T", "1988-yilda."),
        tf("Latviyada VEF va RAF zavodlari hozir ham eng yirik korxonalar.", "F", "Ular mustaqillikdan keyin yopilgan."),
        mcq("Nega bu davlatlar \"Boltiq yo'lbarslari\" deb atalgan?", ["Iqtisodiyoti tez o'sgani uchun", "Kuchli armiyasi uchun", "O'rmonlari ko'p bo'lgani uchun", "Sport yutuqlari uchun"], "O'sish 2008-yilgacha davom etdi."),
        mcq("1991-yil 13-yanvarda Vilnyusda nima bo'ldi?", ["Sovet askarlari 14 kishini o'ldirdi", "NATOga kirish hujjati imzolandi", "Yevro joriy qilindi", "Prezident saylandi"], "Odamlar teleminorani himoya qilgan."),
        mcq("2007-yilda Tallinda nima sabab tartibsizlik chiqdi?", ["Sovet askari haykali ko'chirilgani", "Narxlar oshgani", "Saylov natijasi", "Zavod yopilgani"], "Rossiya ham norozilik bildirgan."),
        mcq("Litvada fuqarolik kimlarga berildi?", ["Barcha aholiga", "Faqat litvaliklarga", "Faqat oliy ma'lumotlilarga", "Hech kimga"], "Aholining ko'p qismi litvalik edi."),
    ], terms=[
        ("Logistika", "yuklarni bir joydan boshqa joyga yetkazishni tashkil qilish"),
        ("Demografiya", "aholi va uning o'zgarishini o'rganadigan fan"),
        ("Suverenitet", "davlatning mustaqil qaror qabul qilish huquqi"),
    ], dates=[
        ("1988-yil 16-noyabr", "Estoniya suvereniteti deklaratsiyasi"),
        ("1990-yil 11-mart", "Litva mustaqilligi"),
        ("1990-yil 4-may", "Latviya mustaqilligi"),
        ("2004-yil", "NATO va Yevropa Ittifoqiga a'zolik"),
    ], people=[
        ("Dalya Gribauskayte", "Litva prezidenti"),
        ("Kersti Kalyulayd", "Estoniya prezidenti"),
        ("Raymonds Veyonis", "Latviya prezidenti"),
    ]),

    topic(7, "1991–2017-yillarda Kavkazorti davlatlari", TEXT[7], [
        tf("Haydar Aliyev 1993-yilda Ozarbayjon prezidenti bo'lgan.", "T", "Undan oldin Elchibey boshqargan."),
        tf("Tog'li Qorabog' Gruziya hududida joylashgan.", "F", "Ozarbayjon hududida."),
        tf("\"Atirgullar inqilobi\" Gruziyada bo'lgan.", "T", "2003-yilda."),
        tf("Armaniston chegaralari Ozarbayjon va Turkiyaga doim ochiq bo'lgan.", "F", "Qorabog' mojarosi tufayli yopiq edi."),
        mcq("Gruziyaning birinchi prezidenti kim?", ["Zviad Gamsaxurdiya", "Eduard Shevardnadze", "Mixail Saakashvili", "Georgiy Margvelashvili"], "Tez orada ag'darilgan."),
        mcq("Ozarbayjon iqtisodiyoti asosan nimaga tayanadi?", ["Neft va gazga", "Paxtaga", "Oltinga", "Turizmga"], "Kaspiy konlari muhim."),
        mcq("Rossiya 2008-yilda qaysi hududlarni mustaqil deb tan oldi?", ["Abxaziya va Janubiy Osetiya", "Qorabog' va Naxichevan", "Ajariya va Megreliya", "Checheniston va Dog'iston"], "Gruziya bilan urushdan keyin."),
        mcq("Armanistonning birinchi prezidenti kim?", ["Levon Ter-Petrosyan", "Serj Sargsyan", "Abulfayz Elchibey", "Ilhom Aliyev"], "1991-yil oktabrda saylangan."),
    ], terms=[
        ("Siyosiy elita", "hokimiyat va boshqaruvda asosiy rol o'ynaydigan guruh"),
        ("Avtonom viloyat", "ichki ishlarida ma'lum mustaqillikka ega hudud"),
        ("Muxolifat", "hokimiyat siyosatiga qarshi chiqadigan kuchlar"),
    ], dates=[
        ("1991-yil 9-aprel", "Gruziya mustaqilligi"),
        ("1991-yil 18-oktabr", "Ozarbayjon mustaqilligi"),
        ("1994-yil", "Qorabog'da o't ochish to'xtatildi"),
        ("2003-yil", "Gruziyada \"Atirgullar inqilobi\""),
    ], people=[
        ("Haydar Aliyev", "Ozarbayjon prezidenti, 1993–2003"),
        ("Eduard Shevardnadze", "Gruziya rahbari, 1992–2003"),
        ("Mixail Saakashvili", "islohotchi Gruziya prezidenti"),
        ("Serj Sargsyan", "2008-yildan Armaniston prezidenti"),
    ]),

    topic(8, "1991–2017-yillarda Markaziy Osiyo davlatlari", TEXT[8], [
        tf("Qozog'iston 1991-yil 16-dekabrda mustaqil bo'lgan.", "T", "Birinchi prezident — Nursulton Nazarboyev."),
        tf("Tojikistonda fuqarolar urushi 2005-yilda boshlangan.", "F", "1992–1997-yillarda bo'lgan."),
        tf("\"Lolalar inqilobi\" Asqar Akayevni hokimiyatdan ketkazgan.", "T", "2005-yilda."),
        tf("Turkmaniston iqtisodiyotining asosiy boyligi — ko'mir.", "F", "Tabiiy gaz."),
        mcq("Qozog'istonning milliy valutasi qaysi?", ["Tenge", "Som", "Somoniy", "Manat"], "1993-yilda chiqarilgan."),
        mcq("\"Turkmanboshi\" unvonini kim olgan?", ["Saparmurod Niyozov", "Gurbanguli Berdimuhamedov", "Imomali Rahmonov", "Asqar Akayev"], "2006-yilda vafot etgan."),
        mcq("2010-yilda Qirg'izistonda muvaqqat hukumatni kim boshqardi?", ["Roza Otunbayeva", "Kurmanbek Bakiyev", "Almazbek Atambayev", "Sooronbay Jeenbekov"], "Bakiyev ag'darilgandan keyin."),
        mcq("Tojikistonning qaysi energiya imkoniyati katta?", ["Suv energiyasi", "Atom energiyasi", "Neft", "Ko'mir"], "Mamlakat tog'li va daryolari ko'p."),
    ], terms=[
        ("Transmilliy korporatsiya", "bir nechta mamlakatda ishlaydigan yirik kompaniya"),
        ("Muvaqqat hukumat", "saylovgacha vaqtincha boshqaradigan hukumat"),
        ("Fuqarolar urushi", "bir davlat ichidagi kuchlar o'rtasidagi urush"),
    ], dates=[
        ("1991-yil 31-avgust", "Qirg'iziston mustaqilligi"),
        ("1991-yil 9-sentabr", "Tojikiston mustaqilligi"),
        ("2005-yil", "\"Lolalar inqilobi\""),
        ("2010-yil iyun", "O'sh va Jaloloboddagi qonli voqealar"),
    ], people=[
        ("Nursulton Nazarboyev", "Qozog'istonning birinchi prezidenti"),
        ("Imomali Rahmonov (Rahmon)", "1994-yildan Tojikiston prezidenti"),
        ("Asqar Akayev", "Qirg'izistonning birinchi prezidenti"),
    ]),
]
