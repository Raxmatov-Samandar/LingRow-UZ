"""11-sinf «Jahon tarixi» (2025) — 14–19-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xitoy 2010-yilda iqtisodiyot hajmi bo'yicha ikkinchi o'ringa chiqqan; O'zbekiston bilan savdo raqami (darslikda 320 million dollar) xato bo'lgani uchun olinmadi.
- «Abenomika» maqsadi inflyatsiyani 2% gacha oshirish edi (darslikda pasaytirish).
- Vyetnamda islohotlar 1986-yilda boshlangan (darslikda 1991).
- Rajiv Gandi o'ldirilganda sobiq bosh vazir edi; 1998-yilda Bharatiya Janata partiyasi yutgan (darslikda «Lok Sabha» — bu parlament palatasi nomi).
- Sulaymon Demirel «To'g'ri yo'l» partiyasi yetakchisi edi (darslikda «Ona vatan»).
"""
from helpers import mcq, tf, topic

CHAPTER = "4-bob. Osiyo, Afrika va Lotin Amerikasi mamlakatlari"

TEXT = {
    14: [
        "## Katta farqlar",
        "2025-yilda Yer aholisi 8,2 milliarddan oshdi. Uning to'rtdan uch qismidan ko'pi Osiyo, Afrika va Lotin Amerikasida yashaydi. Bu mintaqalarda boy davlatlar ham, juda kambag'al davlatlar ham bor. Modernizatsiya hamma joyda bir xil kechmadi.",
        "## Qoloqlik sabablari",
        "Ko'p mamlakat mustamlakachilikdan kuchsiz iqtisodiyot bilan chiqdi. Urushlar, davlat to'ntarishlari va xomashyo narxiga bog'liqlik rivojlanishga xalaqit berdi. Tibbiyot yaxshilangach, aholi juda tez ko'paydi. Bu \"demografik portlash\" deyiladi. Masalan, Afrika aholisi 1955-yildan 2025-yilgacha olti barobar oshdi.",
        "## Uch guruh",
        "Birinchi guruhga Afg'oniston, Nepal, Gaiti va Tropik Afrikaning ko'p davlati kabi kam rivojlangan mamlakatlar kiradi. Ikkinchi guruhda Misr, Jazoir, Peru kabi o'rtacha rivojlangan mamlakatlar bor. Neft qazuvchi arab davlatlari ham shu yerda alohida o'rin tutadi.",
        "## Yangi industrial mamlakatlar",
        "Uchinchi guruh Janubiy Koreya, Singapur, Malayziya kabi davlatlardan iborat. Ular ta'lim, sanoat va eksportga katta mablag' sarfladi. Xorijiy sarmoya jalb qilindi. Natijada qisqa vaqtda turmush darajasi keskin ko'tarildi.",
        "## Turkiy davlatlar",
        "1992-yilda Anqarada turkiy tilli davlatlarning birinchi sammiti o'tdi. Keyinroq bu hamkorlik Turkiy davlatlar tashkilotiga aylandi. 2019-yilda O'zbekiston unga a'zo bo'ldi. Tashkilot savdo, transport va madaniy aloqalarni rivojlantiradi.",
    ],
    15: [
        "## Siyosiy tizim",
        "Xitoyni Kommunistik partiya boshqaradi. 1989-yilda Pekindagi Tyananmen maydonida talabalar demokratik o'zgarishlar talab qildi. Namoyish armiya kuchi bilan bostirildi, ko'p odam halok bo'ldi. Siyosiy tizim o'zgarmadi, lekin iqtisodiy islohotlar davom etdi.",
        "## Den Syaopin islohotlari",
        "Islohotlarni Den Syaopin 1978-yildan boshlagan. Dehqonlar hosilining bir qismini bozorda sotadigan bo'ldi. Dengiz bo'yida maxsus iqtisodiy zonalar ochildi va chet el sarmoyasi keldi. 2010-yilda Xitoy iqtisodiyot hajmi bo'yicha Yaponiyadan o'tib, dunyoda ikkinchi o'ringa chiqdi.",
        "## Si Szinpin davri",
        "2012-yilda Si Szinpin partiya rahbari, 2013-yilda davlat raisi bo'ldi. 2018-yilda raislikka saylanish muddati cheklovi olib tashlandi. 2013-yilda \"Bir makon, bir yo'l\" tashabbusi boshlandi. U yo'l, port va temiryo'llar orqali ko'p mamlakatlarni bog'laydi.",
        "## Hududlar",
        "1997-yilda Gonkong Britaniyadan, 1999-yilda Makao Portugaliyadan Xitoyga qaytdi. Ularda \"bir mamlakat, ikki tizim\" tamoyili qo'llandi. Tayvan masalasi hal bo'lmagan. Shinjondagi uyg'urlar huquqi xalqaro tashkilotlarni tashvishga soladi.",
        "## Muammolar va texnologiya",
        "\"Bitta oila — bitta farzand\" siyosati 2016-yilda bekor qilindi. Endi aholi tez qarimoqda. Havo va suv ifloslanishi ham og'ir muammo. Shu bilan birga, Xitoy sun'iy intellekt, elektromobil va aloqa texnologiyasida yetakchilardan biriga aylandi. AQSH bilan savdo ziddiyati davom etmoqda.",
    ],
    16: [
        "## Yaponiya inqirozi",
        "1980-yillarda Yaponiya elektronika va avtomobil sanoatida dunyo yetakchisi edi. Yer va aksiyalar narxi haddan tashqari oshib ketdi. 1990-yillar boshida narxlar qulab, banklar qiynaldi. Bu davr \"yo'qotilgan o'n yillik\" deb ataldi.",
        "## Yaponiya islohotlari",
        "2001-yildan bosh vazir Dzyunitiro Koidzumi bank va davlat xizmatlarini isloh qildi. 2012–2020-yillarda Sindzo Abe \"Abenomika\" siyosatini yuritdi. U pul miqdorini oshirdi va eksportni qo'llab-quvvatladi. Ishsizlik kamaydi, ammo o'sish past bo'lib qoldi. Yaponiyada tug'ilish kam va aholi tez qarimoqda.",
        "## Koreyaning bo'linishi",
        "Ikkinchi jahon urushidan keyin Koreya ikkiga bo'lindi. 1950–1953-yillarda ikki qism o'rtasida urush bo'ldi. U sulh bilan to'xtadi, tinchlik shartnomasi imzolanmagan. 1991-yilda ikkala davlat BMTga a'zo bo'ldi.",
        "## Shimoliy Koreya",
        "Bu yerda yagona partiya va Kim oilasi hukmron. Kim Ir Sendan keyin 1994-yilda Kim Chen Ir, 2011-yilda Kim Chen In hokimiyatga keldi. Iqtisodiy ahvol og'ir bo'lsa ham, davlat yadro qurolini yaratdi. Shu sababli unga xalqaro sanksiyalar qo'yilgan.",
        "## Janubiy Koreya",
        "1980-yillar oxirida harbiy boshqaruvdan demokratiyaga o'tildi. 1997-yilgi moliyaviy inqirozdan mamlakat tez chiqib oldi. Samsung, Hyundai kabi kompaniyalar dunyoga mashhur. Koreys musiqasi, seriallari va taomlari ham keng tarqaldi. 2019-yilda O'zbekiston bilan alohida strategik sheriklik o'rnatildi.",
    ],
    17: [
        "## Mintaqa",
        "Janubi-sharqiy Osiyoda o'n bitta davlat bor. Ulardan ko'pi 1967-yilda tuzilgan ASEAN tashkilotiga birlashgan. Tashkilot savdo va xavfsizlik bo'yicha hamkorlik qiladi. 1997-yilda Tailanddan boshlangan Osiyo moliyaviy inqirozi ko'p davlatlarga og'ir zarba berdi.",
        "## Vyetnam, Laos, Kambodja",
        "Vyetnamni Kommunistik partiya boshqaradi. 1986-yildan bozor islohotlari boshlandi, dehqonlar yerdan uzoq muddat foydalanish huquqini oldi. Mamlakat guruch va elektronika eksport qiladigan davlatga aylandi. Laosda ham bir partiyali tizim saqlangan. Kambodjada uzoq urushdan keyin BMT yordamida 1993-yilda saylov o'tkazildi.",
        "## Malayziya va Singapur",
        "Mahathir Muhammad davrida Malayziya xomashyo sotuvchi mamlakatdan sanoat davlatiga aylandi. Singapur 1965-yilda mustaqil bo'lgan kichik shahar-davlatdir. Ta'lim, tartib va poraxo'rlikka qarshi kurash unga muvaffaqiyat keltirdi. Bugun u yirik port va moliya markazi.",
        "## Indoneziya",
        "Indoneziya 17 mingdan ortiq oroldan iborat, u dunyodagi eng ko'p musulmon yashaydigan davlat. 1998-yilda 32 yil hukm surgan Suxarto iste'foga chiqdi. 2002-yilda Sharqiy Timor mustaqil bo'ldi. 2024-yilda Prabovo Subianto prezident etib saylandi.",
        "## Filippin",
        "Filippin uzoq vaqt Ispaniya, keyin AQSH mustamlakasi bo'lgan. 1946-yilda mustaqillikka erishdi. Rodrigo Duterte davrida giyohvand moddalarga qarshi kampaniyada minglab odam o'ldirildi. 2025-yilda u Xalqaro jinoyat sudi orderi bilan qamoqqa olindi.",
    ],
    18: [
        "## Bozor islohotlari",
        "1991-yilda saylov kampaniyasi paytida sobiq bosh vazir Rajiv Gandi terrorchi tomonidan o'ldirildi. Yangi hukumatni Narasimha Rao boshqardi. U davlat aralashuvini kamaytirdi, soliqlarni isloh qildi va chet el sarmoyasiga yo'l ochdi. Iqtisodiyot tez o'sa boshladi.",
        "## Siyosiy hayot",
        "1998-yilda Bharatiya Janata partiyasi yetakchisi Atal Bihari Vajpayi bosh vazir bo'ldi. 2004-yilda Hindiston milliy kongressi yutib, hukumatni Manmohan Singh boshqardi. 2014-yildan bosh vazir Narendra Modi. Hindiston dunyodagi eng katta demokratiya hisoblanadi, saylovlarda yuz millionlab odam qatnashadi.",
        "## Yuksak texnologiyalar",
        "Hindiston dasturchilari butun dunyoda mashhur. Bangalor shahri axborot texnologiyalari markazidir. 2023-yilda hind kosmik apparati Oyning janubiy qutbi yaqiniga qo'ndi. Xarid qobiliyati bo'yicha mamlakat iqtisodiyoti Xitoy va AQSHdan keyin uchinchi o'rinda.",
        "## Muammolar",
        "Aholi 1,4 milliarddan oshdi va Hindiston bu bo'yicha Xitoydan o'tib, birinchi o'ringa chiqdi. Kambag'allik, savodsizlik va ishsizlik saqlanmoqda. Turli din va millatlar o'rtasida ba'zan to'qnashuv bo'ladi. Kashmir masalasi Pokiston bilan munosabatni keskinlashtiradi.",
        "## Tashqi siyosat",
        "Hindiston 1998-yilda yadro qurolini ochiq sinadi. U BRIKS, SHHT va G20 a'zosi. Mamlakat BMT Xavfsizlik kengashining doimiy a'zosi bo'lishga intiladi. Markaziy Osiyo davlatlari bilan muntazam muloqot olib boradi.",
    ],
    19: [
        "## 1990-yillar",
        "Turkiyada bir necha marta harbiylar davlat to'ntarishi qilgan. 1993-yilda prezident Turgut O'zal vafot etdi, o'rniga Sulaymon Demirel saylandi. Hukumatni Tansu Chiller boshqardi, u Turkiyaning birinchi ayol bosh vaziri edi. 1997-yilda bosh vazir Najmiddin Erbakan harbiylar bosimi ostida ketdi.",
        "## Rejep Tayyip Erdog'an",
        "2002-yilda \"Adolat va taraqqiyot\" partiyasi saylovda yutdi. 2003-yilda uning yetakchisi Rejep Tayyip Erdog'an bosh vazir bo'ldi. 2014-yilda xalq birinchi marta prezidentni to'g'ridan to'g'ri sayladi va Erdog'an g'olib chiqdi.",
        "## To'ntarishga urinish",
        "2016-yil iyulda harbiylarning bir qismi hokimiyatni egallashga urindi. Prezident xalqni ko'chaga chiqishga chaqirdi, isyon bostirildi. Favqulodda holat ikki yil davom etdi. 2017-yilgi referendum prezident vakolatini kuchaytirdi, bosh vazir lavozimi bekor qilindi.",
        "## Iqtisodiyot",
        "Turkiya to'qimachilik, avtomobil, maishiy texnika va qurilish sohasida kuchli. Har yili o'n millionlab sayyoh keladi. 2002–2012-yillarda iqtisodiyot tez o'sdi. Keyin lira qadrsizlandi va narxlar oshdi. Suriyadagi urushdan qochgan millionlab odam Turkiyaga joylashdi.",
        "## Geografiya va hamkorlik",
        "Istanbul ikki qit'ada — Yevropa va Osiyoda joylashgan. Mamlakat qirg'og'ini Qora, Marmar, Egey va O'rtayer dengizlari yuvadi. Turkiya NATO a'zosi. O'zbekiston bilan savdo 2017-yildan keyin ikki barobardan ko'proq oshdi, minglab qo'shma korxona ishlaydi.",
    ],
}

TOPICS = [
    topic(14, "Osiyo, Afrika va Lotin Amerikasi mamlakatlari siyosiy, ijtimoiy-iqtisodiy rivojlanishining asosiy yo'nalishlari", TEXT[14], [
        tf("2025-yilda Yer aholisi 8 milliarddan oshgan.", "T", "8,2 milliard."),
        tf("Singapur kam rivojlangan mamlakatlar guruhiga kiradi.", "F", "Yangi industrial mamlakat."),
        tf("Turkiy davlatlarning birinchi sammiti Anqarada o'tgan.", "T", "1992-yil."),
        tf("Afrika aholisi so'nggi 70 yilda kamaygan.", "F", "Olti barobar oshgan."),
        mcq("\"Demografik portlash\" nima?", ["Aholining juda tez ko'payishi", "Bomba portlashi", "Aholining kamayishi", "Shaharning vayron bo'lishi"], "Tibbiyot yaxshilangach yuz berdi."),
        mcq("Qaysi biri yangi industrial mamlakat?", ["Janubiy Koreya", "Nepal", "Gaiti", "Afg'oniston"], "Sanoat va eksportga tayangan."),
        mcq("Yangi industrial mamlakatlar nimaga katta mablag' sarfladi?", ["Ta'lim va sanoatga", "Urushga", "Saroylarga", "Faqat paxtaga"], "Xorijiy sarmoya ham keldi."),
        mcq("O'zbekiston Turkiy kengashga qachon a'zo bo'ldi?", ["2019-yil", "1992-yil", "2009-yil", "2001-yil"], "Hozir Turkiy davlatlar tashkiloti."),
    ], terms=[
        ("Modernizatsiya", "ishlab chiqarish va jamiyatni yangilash"),
        ("Demografik portlash", "aholining keskin ko'payishi"),
        ("Yangi industrial mamlakatlar", "qisqa vaqtda sanoat davlatiga aylangan mamlakatlar"),
    ], dates=[
        ("1992-yil", "turkiy davlatlarning birinchi sammiti"),
        ("2019-yil", "O'zbekiston Turkiy kengashga kirdi"),
    ]),

    topic(15, "Xitoy Xalq Respublikasi", TEXT[15], [
        tf("Xitoyni Kommunistik partiya boshqaradi.", "T", "1949-yildan beri."),
        tf("Gonkong 1997-yilgacha Yaponiyaga qarashli edi.", "F", "Buyuk Britaniyaga."),
        tf("\"Bir makon, bir yo'l\" tashabbusi 2013-yilda boshlangan.", "T", "Si Szinpin taklifi."),
        tf("Xitoyda hozir ham faqat bitta farzandga ruxsat beriladi.", "F", "2016-yilda bekor qilingan."),
        mcq("Iqtisodiy islohotlarni kim boshlagan?", ["Den Syaopin", "Mao Szedun", "Si Szinpin", "Xu Szintao"], "1978-yildan."),
        mcq("Tyananmen voqealari qachon bo'ldi?", ["1989-yil", "1978-yil", "1997-yil", "2008-yil"], "Pekinda."),
        mcq("2010-yilda Xitoy iqtisodi dunyoda nechanchi o'ringa chiqdi?", ["Ikkinchi", "Birinchi", "Beshinchi", "O'ninchi"], "Yaponiyadan o'tdi."),
        mcq("Gonkong va Makaoda qaysi tamoyil qo'llandi?", ["\"Bir mamlakat, ikki tizim\"", "\"Bitta oila — bitta farzand\"", "\"Ochiq osmon\"", "\"Yangi kurs\""], "Maxsus ma'muriy hududlar."),
    ], terms=[
        ("Maxsus iqtisodiy zona", "sarmoyador uchun yengillik berilgan hudud"),
        ("Urbanizatsiya", "shaharlar va shahar aholisining ko'payishi"),
        ("\"Bir makon, bir yo'l\"", "Xitoyning yo'l va savdo loyihasi"),
    ], dates=[
        ("1989-yil", "Tyananmen voqealari"),
        ("1997-yil", "Gonkong Xitoyga qaytdi"),
        ("2013-yil", "Si Szinpin davlat raisi bo'ldi"),
    ], people=[
        ("Den Syaopin", "Xitoy islohotlari asoschisi"),
        ("Si Szinpin", "Xitoy rahbari"),
    ]),

    topic(16, "Yaponiya va Koreya", TEXT[16], [
        tf("Koreya urushi 1953-yilda sulh bilan to'xtagan.", "T", "Tinchlik shartnomasi yo'q."),
        tf("Yaponiya aholisi tez yosharmoqda.", "F", "Aholi qarimoqda."),
        tf("Shimoliy Koreyada yadro quroli bor.", "T", "Shu sababli sanksiyalar qo'yilgan."),
        tf("Ikkala Koreya BMTga 1948-yilda a'zo bo'lgan.", "F", "1991-yilda."),
        mcq("\"Abenomika\" kimning siyosati?", ["Sindzo Abe", "Kim Chen In", "Dzyunitiro Koidzumi", "Ryutaro Xasimoto"], "2012–2020-yillar."),
        mcq("1990-yillar Yaponiyada qanday ataldi?", ["\"Yo'qotilgan o'n yillik\"", "\"Oltin asr\"", "\"Katta sakrash\"", "\"Yangi kurs\""], "Iqtisodiy turg'unlik."),
        mcq("2011-yilda Shimoliy Koreya rahbari kim bo'ldi?", ["Kim Chen In", "Kim Ir Sen", "Kim Chen Ir", "Kim Yen Sam"], "Otasidan keyin."),
        mcq("Samsung qaysi mamlakat kompaniyasi?", ["Janubiy Koreya", "Yaponiya", "Xitoy", "Singapur"], "Elektronika sanoati."),
    ], terms=[
        ("Sulh", "urush harakatlarini to'xtatish kelishuvi"),
        ("\"Yo'qotilgan o'n yillik\"", "Yaponiyada 1990-yillardagi turg'unlik"),
        ("\"Osiyo yo'lbarslari\"", "tez rivojlangan to'rtta Osiyo iqtisodiyoti"),
    ], dates=[
        ("1950–1953-yillar", "Koreya urushi"),
        ("1991-yil", "ikkala Koreya BMTga kirdi"),
        ("2012–2020-yillar", "\"Abenomika\""),
    ], people=[
        ("Sindzo Abe", "Yaponiya bosh vaziri"),
        ("Kim Chen In", "Shimoliy Koreya rahbari"),
    ]),

    topic(17, "Janubi-sharqiy Osiyo mamlakatlari", TEXT[17], [
        tf("Indoneziya 17 mingdan ortiq oroldan iborat.", "T", "Yava va Sumatra ular orasida."),
        tf("Singapur — hududi juda katta davlat.", "F", "Kichik shahar-davlat."),
        tf("Vyetnamda Kommunistik partiya hokimiyatda.", "T", "Bozor islohotlarini ham o'tkazdi."),
        tf("Filippin Fransiya mustamlakasi bo'lgan.", "F", "Ispaniya, keyin AQSH."),
        mcq("ASEAN nima?", ["Janubi-sharqiy Osiyo davlatlari tashkiloti", "Yapon kompaniyasi", "Yevropa banki", "Harbiy kema"], "1967-yilda tuzilgan."),
        mcq("1998-yilda kim iste'foga chiqdi?", ["Suxarto", "Mahathir Muhammad", "Rodrigo Duterte", "Prabovo Subianto"], "Indoneziyani 32 yil boshqargan."),
        mcq("2002-yilda qaysi davlat mustaqil bo'ldi?", ["Sharqiy Timor", "Singapur", "Laos", "Bruney"], "Indoneziyadan ajralgan."),
        mcq("Malayziyani sanoat davlatiga aylantirgan rahbar kim?", ["Mahathir Muhammad", "Suxarto", "Joko Vidodo", "Ferdinand Markos"], "Uzoq yil bosh vazir bo'lgan."),
    ], terms=[
        ("ASEAN", "Janubi-sharqiy Osiyo davlatlari assotsiatsiyasi"),
        ("Osiyo inqirozi", "1997–1998-yillardagi moliyaviy inqiroz"),
        ("Shahar-davlat", "bitta shahardan iborat davlat"),
    ], dates=[
        ("1986-yil", "Vyetnam islohotlari"),
        ("1997-yil", "Osiyo moliyaviy inqirozi"),
        ("2002-yil", "Sharqiy Timor mustaqilligi"),
    ], people=[
        ("Mahathir Muhammad", "Malayziya bosh vaziri"),
        ("Suxarto", "Indoneziya prezidenti"),
    ]),

    topic(18, "Hindiston Respublikasi", TEXT[18], [
        tf("Hindiston aholisi 1,4 milliarddan oshgan.", "T", "Dunyoda birinchi o'rinda."),
        tf("Narasimha Rao bozor islohotlarini to'xtatgan.", "F", "Aksincha, boshlab bergan."),
        tf("Hindiston yadro quroliga ega.", "T", "1998-yilda ochiq sinagan."),
        tf("Bangalor — neft qazish markazi.", "F", "Axborot texnologiyalari markazi."),
        mcq("2014-yildan bosh vazir kim?", ["Narendra Modi", "Manmohan Singh", "Atal Bihari Vajpayi", "Rajiv Gandi"], "Bharatiya Janata partiyasidan."),
        mcq("Kashmir masalasi Hindiston bilan qaysi davlat orasida?", ["Pokiston", "Yaponiya", "Nepal", "Indoneziya"], "Munosabatni keskinlashtiradi."),
        mcq("2023-yilda hind kosmik apparati qayerga qo'ndi?", ["Oyga", "Marsga", "Veneraga", "Yupiterga"], "Janubiy qutb yaqiniga."),
        mcq("Hindiston qaysi tashkilot a'zosi?", ["BRIKS", "NATO", "Yevropa Ittifoqi", "MDH"], "SHHT va G20 ga ham a'zo."),
    ], terms=[
        ("Devalvatsiya", "milliy valyuta kursini pasaytirish"),
        ("Liberallashtirish", "cheklovlarni kamaytirish"),
        ("G20", "eng yirik iqtisodiyotlar guruhi"),
    ], dates=[
        ("1991-yil", "Rajiv Gandi o'ldirildi; bozor islohotlari"),
        ("1998-yil", "yadro sinovlari"),
        ("2014-yil", "Narendra Modi bosh vazir bo'ldi"),
    ], people=[
        ("Narasimha Rao", "islohotchi bosh vazir"),
        ("Manmohan Singh", "bosh vazir, 2004–2014"),
        ("Narendra Modi", "Hindiston bosh vaziri"),
    ]),

    topic(19, "Turkiya Respublikasi", TEXT[19], [
        tf("Istanbul Yevropa va Osiyoda joylashgan.", "T", "Ikki qit'adagi shahar."),
        tf("Turkiyada hozir ham bosh vazir bor.", "F", "Lavozim bekor qilingan."),
        tf("2016-yilda harbiylar to'ntarishga uringan.", "T", "Isyon bostirildi."),
        tf("Turkiya NATOga a'zo emas.", "F", "A'zo."),
        mcq("Turkiyaning birinchi ayol bosh vaziri kim?", ["Tansu Chiller", "Najmiddin Erbakan", "Mesut Yilmaz", "Benazir Bhutto"], "1993-yildan."),
        mcq("Erdog'an qaysi partiyaga asos solgan?", ["\"Adolat va taraqqiyot\"", "\"Ona vatan\"", "\"To'g'ri yo'l\"", "Demokratik so'l"], "2002-yilda yutdi."),
        mcq("Xalq prezidentni birinchi marta to'g'ridan to'g'ri qachon sayladi?", ["2014-yil", "1993-yil", "2003-yil", "2018-yil"], "Ilgari parlament saylardi."),
        mcq("Qaysi dengiz Turkiya qirg'og'ini yuvadi?", ["Egey", "Kaspiy", "Qizil", "Boltiq"], "Qora, Marmar va O'rtayer dengizlari ham."),
    ], terms=[
        ("Davlat to'ntarishi", "hokimiyatni kuch bilan egallash"),
        ("Ekstraditsiya", "gumonlanuvchini boshqa davlatga topshirish"),
        ("Lira", "Turkiya valyutasi"),
    ], dates=[
        ("2003-yil", "Erdog'an bosh vazir bo'ldi"),
        ("2016-yil iyul", "to'ntarishga urinish"),
        ("2017-yil", "konstitutsiyaviy referendum"),
    ], people=[
        ("Turgut O'zal", "Turkiya prezidenti, 1989–1993"),
        ("Rejep Tayyip Erdog'an", "Turkiya prezidenti"),
    ]),
]
