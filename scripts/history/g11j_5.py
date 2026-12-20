"""11-sinf «Jahon tarixi» (2025) — 20–26-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Suriyada namoyishlar Daraa shahridan boshlangan (darslikda Darayya); Asad hokimiyati 2024-yil 8-dekabrda qulagan.
- Dunyodagi eng baland bino — Dubaydagi Burj Xalifa, 828 m (darslikda qurilishi to'xtagan «Pentominium»).
- 1947-yilgi 181-rezolyutsiyani BMT Bosh Assambleyasi qabul qilgan (darslikda Xavfsizlik Kengashi).
- Yosir Arofat 2004-yilda vafot etgan (darslikda 2006); «Hamas» G'azoni 2007-yilda nazoratga olgan (darslikda 2005).
- Ruandadagi genotsid qurbonlari soni turlicha baholanadi (500 mingdan 1 milliongacha).
- Sudan (2011-yilgi bo'linish, 2023-yilgi urush) va JAR (aparteid tugashi) haqidagi faktlar umumiy ma'lumotdan qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "4-bob. Osiyo, Afrika va Lotin Amerikasi mamlakatlari"

TEXT = {
    20: [
        "## Islom inqilobidan keyin",
        "1979-yilgi inqilob Eronda shoh hokimiyatini ag'dardi. Mamlakat Islom Respublikasi bo'ldi, oliy hokimiyat diniy rahbar qo'liga o'tdi. Prezident va parlament ham saylanadi. Inqilobdan keyin Eronning AQSH va Isroil bilan munosabati keskin yomonlashdi.",
        "## Islohotlar va orqaga qaytish",
        "1997-yilda Muhammad Hotamiy prezident bo'ldi. U jamiyatga ko'proq erkinlik berish va G'arb bilan muloqot qilish tarafdori edi. 2005-yilda saylangan Mahmud Ahmadinejod qattiqqo'l siyosat yuritdi va avvalgi islohotlarni to'xtatdi.",
        "## Yadro dasturi",
        "G'arb davlatlari Eronni yadro quroli yaratishda aybladi, Eron dasturi tinch maqsadda ekanini aytdi. 2015-yilda prezident Hasan Ruhoniy davrida oltita davlat bilan kelishuv imzolandi. 2018-yilda AQSH undan chiqdi va sanksiyalarni qaytardi.",
        "## So'nggi voqealar",
        "2021-yilda Ibrohim Raisiy prezident bo'ldi, 2024-yilda u vertolyot halokatida vafot etdi. O'rniga Mas'ud Pazishkiyon saylandi. 2025-yil iyunda Isroil Eronga zarba berdi, Eron raketalar bilan javob qaytardi. AQSH ham Eronning yadro obyektlarini bombardimon qildi. O'n ikki kunlik urush otashkesim bilan to'xtadi.",
        "## Jamiyat va iqtisod",
        "Eron neft va gazga juda boy. Ta'lim rivojlangan, talabalar orasida qizlar ko'p. 2009-yilda mamlakat o'z sun'iy yo'ldoshini uchirdi. Ammo sanksiyalar, suv tanqisligi va ishsizlik aholini qiynaydi. 2023-yilda O'zbekiston Prezidenti Eronga rasmiy tashrif buyurdi.",
    ],
    21: [
        "## Pokiston 1990-yillarda",
        "1990-yillarda Pokistonda Benazir Bhutto va Navoz Sharif navbatma-navbat hukumatni boshqardi. Ularning hukumatlari poraxo'rlikda ayblanib iste'foga chiqarildi. 1998-yilda mamlakat yadro qurolini sinadi. 1999-yilda general Parvez Musharraf harbiy to'ntarish qildi.",
        "## Pokiston XXI asrda",
        "2001-yildan Musharraf terrorizmga qarshi kurashda AQSHni qo'llab-quvvatladi. 2007-yilda Benazir Bhutto suiqasdda halok bo'ldi. 2018-yilda sobiq kriket yulduzi Imron Xon bosh vazir bo'ldi, 2022-yilda parlament uni lavozimidan chetlatdi. Hukumatni Shahboz Sharif boshqardi. Pokiston 2017-yilda SHHTga a'zo bo'lgan.",
        "## Afg'onistondagi ichki urush",
        "1992-yilda mujohidlar Kobulni egalladi, ammo tez orada o'zaro urush boshladi. 1994-yilda tolibon harakati paydo bo'ldi va 1996-yilda hokimiyatni oldi. Ular qattiq tartib o'rnatdi, Bomiyondagi ulkan Budda haykallarini portlatdi. Usoma bin Lodin shu yerda boshpana topdi.",
        "## 2001–2021-yillar",
        "11-sentabr hujumlaridan keyin AQSH va ittifoqchilari tolibon hukumatini ag'dardi. 2004-yilda Hamid Karzay, 2014-yilda Ashraf G'ani prezident bo'ldi. Yangi konstitutsiya ayollarga teng huquq berdi. Lekin urush to'xtamadi.",
        "## Tolibonning qaytishi",
        "2021-yil 15-avgustda xorijiy qo'shinlar chiqib ketayotgan paytda tolibon Kobulni qayta egalladi. Qizlarning oltinchi sinfdan keyin o'qishi taqiqlandi, ayollarning ishlashi cheklandi. O'zbekiston qo'shni sifatida insonparvarlik yordami beradi va Termizda savdo markazi ochgan.",
    ],
    22: [
        "## Suriyada Asadlar hukmronligi",
        "1970-yilda Hofiz Asad Suriyada hokimiyatni egalladi. 2000-yilda u vafot etgach, o'g'li Bashar Asad prezident bo'ldi. Dastlab ayrim islohotlar o'tkazildi. Biroq qurg'oqchilik, ishsizlik va erkinlik yo'qligi norozilikni kuchaytirdi.",
        "## Fuqarolar urushi",
        "2011-yilda \"Arab bahori\" Suriyaga ham yetib keldi. Daraa shahridagi namoyishlar kuch bilan bostirildi va urush boshlandi. Rossiya va Eron Asadni, AQSH va Turkiya turli muxolif kuchlarni qo'lladi. 2014-yilda ISHID terrorchi guruhi Suriya va Iroqning katta qismini egalladi. 2017–2019-yillarda u mag'lub etildi. Millionlab suriyaliklar qochqin bo'ldi.",
        "## Asadning qulashi",
        "2024-yil oxirida qurolli muxolifat tez hujum bilan Halab va Damashqni egalladi. Bashar Asad Rossiyaga qochdi. Yangi rahbarlar tinchlik o'rnatishga va davlatni tiklashga va'da berdi.",
        "## Iroq",
        "1990-yilda Saddam Husayn Kuvaytga bostirib kirdi va mag'lub bo'ldi. 2003-yilda AQSH va Britaniya Iroqqa qo'shin kiritib, uni ag'dardi. Urushga sabab qilib ko'rsatilgan ommaviy qirg'in quroli topilmadi. Mamlakatda uzoq zo'ravonlik davri boshlandi. 2005-yilgi Konstitutsiya Iroqni federativ respublika deb belgiladi. Unda shia, sunniy va kurdlar yashaydi.",
        "## \"Mehr\" operatsiyasi",
        "2019-yildan O'zbekiston urush hududlarida qolgan fuqarolarini qaytardi. Beshta \"Mehr\" operatsiyasida 500 dan ortiq ayol va bola vataniga olib kelindi.",
    ],
    23: [
        "## Saudiya Arabistoni",
        "Ko'rfaz arab mamlakatlariga oltita davlat kiradi. Eng kattasi — Saudiya Arabistoni. Uning boyligi neftga tayanadi. Makka va Madina musulmonlar uchun muqaddas shaharlardir. Hozir podshoh Salmon, ammo amalda ko'p ishni valiahd Muhammad bin Salmon boshqaradi. U turizm va yangi sohalarni rivojlantirmoqda, ayollarga ko'proq huquq berildi.",
        "## Birlashgan Arab Amirliklari",
        "Bu davlat 1971-yilda yettita amirlikdan tashkil topgan. Poytaxti — Abu Dabi. Aholining ko'p qismi chet ellik ishchilardir. Dubay savdo va turizm markaziga aylandi. U yerdagi Burj Xalifa binosi 828 metr bo'lib, dunyoda eng baland.",
        "## Kuvayt",
        "Kuvayt 1961-yilda mustaqil bo'ldi va neft hisobiga boyidi. 1990-yil avgustda Iroq uni bosib oldi. 1991-yil fevralda xalqaro kuchlar mamlakatni ozod qildi. Chekinayotgan Iroq qo'shini neft quduqlarini yoqib yubordi.",
        "## Qatar va Bahrayn",
        "Qatar tabiiy gazga juda boy, aholi jon boshiga daromadi dunyoda eng yuqorilar qatorida. 2022-yilda bu yerda futbol bo'yicha jahon chempionati o'tdi. Bahrayn 30 dan ortiq oroldan iborat, u moliya va neftni qayta ishlash markazidir.",
        "## O'mon va umumiy yo'l",
        "O'monda 1996-yilda birinchi konstitutsiya qabul qilingan. Bu davlatlar neft bir kun tugashini biladi. Shuning uchun ular iqtisodini xilma-xil qilmoqda: turizm, sanoat, quyosh energiyasi rivojlanmoqda. Ularning kompaniyalari O'zbekistonda ham elektr stansiyalari qurmoqda.",
    ],
    24: [
        "## Muammoning boshlanishi",
        "1947-yilda BMT Falastinda ikki davlat — yahudiy va arab davlatlarini tuzishni taklif qildi. Yahudiylar rejani qabul qildi, arablar uni adolatsiz deb rad etdi. 1948-yilda Isroil davlati e'lon qilindi va birinchi arab–isroil urushi boshlandi. Yuz minglab falastinlik uyidan ayrildi. 1967-yilgi urushda Isroil G'arbiy sohil, G'azo va Sharqiy Quddusni egalladi.",
        "## Tinchlikka urinish",
        "Falastin kurashiga Yosir Arofat boshchiligidagi Falastinni ozod qilish tashkiloti rahbarlik qildi. 1993-yilda Oslo kelishuvi imzolandi, tomonlar bir-birini tan oldi. Falastin avtonomiyasi tuzildi. 1994-yilda Arofat, Is'hoq Rabin va Shimon Peres Nobel mukofotini oldi. 1995-yilda Rabinni kelishuvga qarshi bo'lgan yahudiy o'ldirdi.",
        "## Yangi ziddiyat",
        "2000-yilda Kemp-Deviddagi muzokara natijasiz tugadi. Eng qiyin masala Quddus maqomi edi. Arofatdan keyin Mahmud Abbos rahbar bo'ldi. 2007-yilda G'azo \"Hamas\" nazoratiga o'tdi.",
        "## G'azodagi urush",
        "2023-yil 7-oktabrda \"Hamas\" Isroilga hujum qildi, 1200 ga yaqin odam halok bo'ldi. Isroilning javob urushida G'azo vayron bo'ldi, o'n minglab falastinlik halok bo'ldi. BMT og'ir gumanitar falokat haqida ogohlantirdi.",
        "## Ikki davlat yechimi",
        "Ko'p davlat tinchlik uchun ikki mustaqil davlat bo'lishi kerak deb hisoblaydi. O'zbekiston ham shu fikrda. 2012-yilda Falastin BMTda kuzatuvchi davlat maqomini oldi. O'zbekiston yarador falastinlik ayol va bolalarni davoladi.",
    ],
    25: [
        "## Mintaqa",
        "Lotin Amerikasida 33 ta mustaqil davlat bor. Aholi asosan ispan va portugal tillarida gapiradi. XX asr oxirida harbiy diktaturalar o'rniga saylangan hukumatlar keldi. Ko'p davlatda prezidentlik boshqaruvi o'rnatilgan.",
        "## Neoliberal islohotlar",
        "1990-yillarda davlat korxonalari sotildi, bozor erkinlashtirildi. Chilida bu yo'l o'sish keltirdi. Boshqa joylarda inqiroz bo'ldi: 1994-yilda Meksikada pul keskin qadrsizlandi. 2001-yilda Argentina qarzini to'lay olmasligini e'lon qildi. Bu defolt deyiladi.",
        "## Ijtimoiy norozilik",
        "Boylar va kambag'allar orasidagi farq juda katta. 1994-yilda Meksikada hindular yer va huquq talab qilib qo'zg'oldi. Boliviya, Ekvador va Peruda ham mahalliy xalqlar o'z huquqi uchun kurashdi. Kolumbiyada narkotik savdosi og'ir muammo bo'lib qoldi.",
        "## Yirik davlatlar",
        "Braziliya mintaqaning eng katta iqtisodiyoti va BRIKS a'zosidir. 2003-yildan prezident Lula da Silva kambag'al oilalarga yordam dasturini yo'lga qo'ydi. Meksika AQSH va Kanada bilan erkin savdo hududiga kirgan, eksportining ko'p qismi sanoat mahsulotlari. 2023-yilda Argentinada Xaver Miley prezident bo'ldi va davlat xarajatlarini keskin qisqartirdi.",
        "## Kuba va Venesuela",
        "Kubada 1959-yildan kommunistik tuzum saqlanmoqda. SSSR yordami to'xtagach, orolda ahvol og'irlashdi. Venesuelada Ugo Chaves sotsialistik siyosat yuritdi va AQSHga qarshi chiqdi. Keyinroq mamlakat chuqur iqtisodiy inqirozga tushdi.",
    ],
    26: [
        "## Misr",
        "2011-yilda \"Arab bahori\" paytida 30 yil hukm surgan Husni Muborak iste'foga chiqdi. 2012-yilda \"Musulmon birodarlar\" vakili Muhammad Mursiy prezident bo'ldi. 2013-yilda armiya uni ag'dardi. 2014-yildan mamlakatni Abdulfattoh as-Sisi boshqaradi. Misr iqtisodi turizm va Suvaysh kanaliga tayanadi.",
        "## Liviya va Sudan",
        "Liviyani Muammar Qazzofiy 42 yil boshqardi. Neft daromadi ta'lim va tibbiyotga sarflandi, lekin siyosiy erkinlik bo'lmadi. 2011-yilda qo'zg'olon va NATO zarbalaridan keyin u o'ldirildi, mamlakat parchalanib ketdi. 2011-yilda Janubiy Sudan Sudandan ajraldi.",
        "## Ruanda fojiasi",
        "1994-yilda Ruandada xutu radikallari tutsi xalqini qirg'in qildi. Taxminan yuz kunda 800 mingga yaqin odam o'ldirildi. Bu genotsid XX asrning eng og'ir fojialaridan biridir. Liberiya va Syerra Leonedagi urushlar ham ko'p qurbon keltirdi.",
        "## Kongo va Janubiy Afrika",
        "1997-yilda Kongoda Mobutu diktaturasi ag'darildi. Keyingi urushga ko'p qo'shni davlat aralashdi. Janubiy Afrikada esa irqchilikka asoslangan aparteid tuzumi tugadi. 1994-yilda Nelson Mandela birinchi qora tanli prezident bo'ldi.",
        "## Muammo va umid",
        "Afrikaning ko'p davlatida kambag'allik, kasallik va poraxo'rlik saqlanmoqda. Aholi dunyodagi eng yosh va eng tez o'sayotgan aholidir. Shu bilan birga, XXI asrda ko'p davlatda iqtisodiyot o'sa boshladi. 2002-yilda Afrika Ittifoqi tuzildi, u qit'a davlatlarini hamkorlikka chorlaydi.",
    ],
}

TOPICS = [
    topic(20, "Eron Islom Respublikasi", TEXT[20], [
        tf("Islom inqilobi 1979-yilda bo'lgan.", "T", "Shoh hokimiyati ag'darildi."),
        tf("Muhammad Hotamiy qattiqqo'l konservator edi.", "F", "Islohotchi edi."),
        tf("AQSH 2018-yilda yadro kelishuvidan chiqqan.", "T", "Sanksiyalar qaytdi."),
        tf("Eronda neft yo'q.", "F", "Neft va gazga juda boy."),
        mcq("Yadro kelishuvi qachon imzolandi?", ["2015-yil", "1997-yil", "2005-yil", "2024-yil"], "Oltita davlat bilan."),
        mcq("2024-yilda kim prezident etib saylandi?", ["Mas'ud Pazishkiyon", "Hasan Ruhoniy", "Ibrohim Raisiy", "Muhammad Hotamiy"], "Raisiy halokatidan keyin."),
        mcq("Teokratiya nima?", ["Diniy rahbarlar hokimiyati", "Harbiylar hokimiyati", "Savdogarlar ittifoqi", "Qirol saylovi"], "Yunoncha \"xudo hokimiyati\"."),
        mcq("2025-yil iyunda Eron bilan qaysi davlat urushdi?", ["Isroil", "Turkiya", "Rossiya", "Hindiston"], "O'n ikki kunlik urush."),
    ], terms=[
        ("Teokratiya", "diniy rahbarlar boshqaradigan davlat tuzumi"),
        ("Izolyatsiya", "davlatni xalqaro hayotdan ajratib qo'yish"),
        ("Tolerantlik", "boshqa qarashlarga bag'rikenglik"),
    ], dates=[
        ("1979-yil", "Islom inqilobi"),
        ("2015-yil", "yadro kelishuvi"),
        ("2025-yil iyun", "Isroil bilan o'n ikki kunlik urush"),
    ], people=[
        ("Muhammad Hotamiy", "islohotchi prezident, 1997–2005"),
        ("Hasan Ruhoniy", "prezident, 2013–2021"),
    ]),

    topic(21, "Pokiston va Afg'oniston", TEXT[21], [
        tf("Tolibon 2021-yil avgustda Kobulni qayta egallagan.", "T", "15-avgust."),
        tf("Parvez Musharraf saylov orqali hokimiyatga kelgan.", "F", "1999-yilgi harbiy to'ntarish bilan."),
        tf("Pokiston SHHTga a'zo.", "T", "2017-yildan."),
        tf("Budda haykallarini Hamid Karzay hukumati portlatgan.", "F", "Tolibon portlatgan."),
        mcq("Benazir Bhutto kim?", ["Pokiston bosh vaziri", "Afg'on shoiri", "Hind olimasi", "Eron prezidenti"], "2007-yilda halok bo'lgan."),
        mcq("2018-yilda Pokiston bosh vaziri kim bo'ldi?", ["Imron Xon", "Navoz Sharif", "Parvez Musharraf", "Asif Ali Zardariy"], "Sobiq kriketchi."),
        mcq("2004-yilda Afg'oniston prezidenti kim bo'ldi?", ["Hamid Karzay", "Ashraf G'ani", "Muhammad Najibullo", "Mulla Umar"], "Yangi konstitutsiya bo'yicha."),
        mcq("Loyya Jirg'a nima?", ["Afg'on oqsoqollar kengashi", "Pokiston puli", "Harbiy qism", "Milliy taom"], "Umumafg'on yig'ilishi."),
    ], terms=[
        ("Tolibon", "Afg'onistondagi diniy-siyosiy harakat"),
        ("Mujohidlar", "sovet qo'shinlariga qarshi kurashgan qurolli guruhlar"),
        ("Loyya Jirg'a", "umumafg'on oqsoqollar kengashi"),
    ], dates=[
        ("1996-yil", "tolibon Kobulni egalladi"),
        ("1999-yil", "Pokistonda harbiy to'ntarish"),
        ("2021-yil 15-avgust", "tolibon hokimiyatga qaytdi"),
    ], people=[
        ("Benazir Bhutto", "Pokistonning birinchi ayol bosh vaziri"),
        ("Hamid Karzay", "Afg'oniston prezidenti, 2004–2014"),
    ]),

    topic(22, "Suriya va Iroq", TEXT[22], [
        tf("Suriyadagi urush 2011-yilda boshlangan.", "T", "\"Arab bahori\" davrida."),
        tf("Bashar Asad 2025-yilda ham Suriyani boshqargan.", "F", "2024-yil oxirida ag'darildi."),
        tf("Saddam Husayn 2003-yilda hokimiyatdan ayrilgan.", "T", "AQSH va Britaniya hujumidan keyin."),
        tf("Iroqda ommaviy qirg'in quroli topilgan.", "F", "Topilmadi."),
        mcq("ISHID nima?", ["Terrorchi guruh", "Savdo tashkiloti", "Universitet", "Telekanal"], "Suriya va Iroqda hududlarni egallagan."),
        mcq("\"Mehr\" operatsiyasining maqsadi nima?", ["O'zbekistonlik ayol va bolalarni vataniga qaytarish", "Neft olish", "Harbiy hujum", "Savdo qilish"], "500 dan ortiq kishi qaytarildi."),
        mcq("Iroq 1990-yilda qaysi davlatga bostirib kirdi?", ["Kuvayt", "Turkiya", "Eron", "Iordaniya"], "Keyin chekindi."),
        mcq("Bashar Asad qayerga qochdi?", ["Rossiyaga", "Misrga", "AQSHga", "Turkiyaga"], "2024-yil dekabr."),
    ], terms=[
        ("\"Arab bahori\"", "2010–2012-yillarda arab davlatlaridagi qo'zg'olonlar"),
        ("ISHID", "\"Iroq va Shom islom davlati\" terrorchi guruhi"),
        ("Qochqin", "urush yoki ta'qib tufayli vatanini tark etgan odam"),
    ], dates=[
        ("2003-yil", "AQSH Iroqqa bostirib kirdi"),
        ("2011-yil", "Suriyada urush boshlandi"),
        ("2024-yil dekabr", "Asad hokimiyati quladi"),
    ], people=[
        ("Saddam Husayn", "Iroq prezidenti"),
        ("Bashar Asad", "Suriya prezidenti, 2000–2024"),
    ]),

    topic(23, "Ko'rfaz arab mamlakatlari", TEXT[23], [
        tf("Birlashgan Arab Amirliklari yettita amirlikdan iborat.", "T", "1971-yilda tuzilgan."),
        tf("Makka va Madina Qatarda joylashgan.", "F", "Saudiya Arabistonida."),
        tf("2022-yilgi futbol jahon chempionati Qatarda o'tgan.", "T", "Arab davlatida birinchi marta."),
        tf("Kuvaytni 1990-yilda Eron bosib olgan.", "F", "Iroq."),
        mcq("Burj Xalifa qaysi shaharda?", ["Dubay", "Doha", "Ar-Riyod", "Maskat"], "Balandligi 828 metr."),
        mcq("Amirliklar poytaxti qaysi?", ["Abu Dabi", "Dubay", "Sharja", "Manama"], "Neftning ko'pi ham shu amirlikda."),
        mcq("Nega bu davlatlar turizmni rivojlantirmoqda?", ["Faqat neftga qaram bo'lmaslik uchun", "Neft sotish taqiqlangani uchun", "Aholi kamaygani uchun", "Urush uchun"], "Iqtisodni xilma-xil qilish."),
        mcq("Bahrayn qanday davlat?", ["Orollardan iborat", "Tog'li", "O'rmonli", "Dengizga chiqmaydigan"], "30 dan ortiq orol."),
    ], terms=[
        ("Amirlik", "amir boshqaradigan davlat yoki hudud"),
        ("Diversifikatsiya", "iqtisodiyotni xilma-xil qilish"),
        ("Arxipelag", "bir-biriga yaqin orollar guruhi"),
    ], dates=[
        ("1971-yil", "Amirliklar, Qatar va Bahrayn mustaqilligi"),
        ("1990–1991-yillar", "Iroqning Kuvaytga hujumi"),
        ("2022-yil", "Qatarda jahon chempionati"),
    ], people=[("Muhammad bin Salmon", "Saudiya Arabistoni valiahdi")]),

    topic(24, "Falastin va Isroil: ikki xalq uchun ikki davlat", TEXT[24], [
        tf("Isroil davlati 1948-yilda e'lon qilingan.", "T", "BMT rejasidan keyin."),
        tf("Oslo kelishuvida tomonlar bir-birini tan olgan.", "T", "1993-yil."),
        tf("Falastin BMTning to'la huquqli a'zosi bo'lgan.", "F", "2012-yilda kuzatuvchi davlat maqomini olgan."),
        tf("O'zbekiston ikki davlat yechimiga qarshi.", "F", "Uni qo'llab-quvvatlaydi."),
        mcq("Falastinni ozod qilish tashkilotiga kim boshchilik qildi?", ["Yosir Arofat", "Is'hoq Rabin", "Binyamin Netanyaxu", "Ariel Sharon"], "Nobel mukofoti sohibi."),
        mcq("Muzokaralarda eng qiyin masala nima edi?", ["Quddus maqomi", "Valyuta nomi", "Sport o'yinlari", "Til darslari"], "Uch din uchun muqaddas shahar."),
        mcq("Bosh vazir Is'hoq Rabin qachon o'ldirildi?", ["1995-yil", "1967-yil", "2000-yil", "2023-yil"], "Kelishuv muxoliflaridan biri tomonidan."),
        mcq("G'azodagi oxirgi yirik urush qachon boshlandi?", ["2023-yil oktabr", "2012-yil noyabr", "2006-yil iyul", "1993-yil sentabr"], "\"Hamas\" hujumidan keyin."),
    ], terms=[
        ("Ikki davlat yechimi", "Isroil va Falastinning yonma-yon mustaqil yashashi"),
        ("Intifada", "falastinliklar qo'zg'oloni"),
        ("Gumanitar falokat", "aholi oziq-ovqat, suv va dorisiz qolgan holat"),
    ], dates=[
        ("1947-yil", "BMTning ikki davlat rejasi"),
        ("1993-yil", "Oslo kelishuvi"),
        ("2012-yil", "Falastin BMTda kuzatuvchi davlat"),
    ], people=[
        ("Yosir Arofat", "Falastin rahbari"),
        ("Is'hoq Rabin", "Isroil bosh vaziri"),
        ("Mahmud Abbos", "Falastin prezidenti"),
    ]),

    topic(25, "Lotin Amerikasi mamlakatlari", TEXT[25], [
        tf("Argentina 2001-yilda defolt e'lon qilgan.", "T", "Qarzini to'lay olmagan."),
        tf("Braziliyada asosan ingliz tilida gapirishadi.", "F", "Portugal tilida."),
        tf("Meksika AQSH va Kanada bilan erkin savdo hududida.", "T", "1994-yildan."),
        tf("Kubada 1959-yilda qirollik tiklangan.", "F", "Inqilob bo'lib, keyin kommunistik tuzum o'rnatilgan."),
        mcq("Defolt nima?", ["Qarzni to'lay olmaslik", "Yangi valyuta", "Saylov", "Boylik"], "Argentina misoli."),
        mcq("Mintaqadan BRIKSga a'zo davlat qaysi?", ["Braziliya", "Chili", "Meksika", "Kuba"], "Mintaqaning eng katta iqtisodiyoti."),
        mcq("2023-yilda Argentina prezidenti kim bo'ldi?", ["Xaver Miley", "Nestor Kirshner", "Lula da Silva", "Ugo Chaves"], "Xarajatlarni qisqartirdi."),
        mcq("Lotin Amerikasida nechta mustaqil davlat bor?", ["33", "12", "54", "27"], "Qaram hududlar ham bor."),
    ], terms=[
        ("Defolt", "qarz majburiyatini bajara olmaslik"),
        ("Neoliberalizm", "erkin bozor va davlat rolini kamaytirish siyosati"),
        ("Populizm", "xalqqa yoqadigan va'dalar bilan siyosat yuritish"),
    ], dates=[
        ("1994-yil", "Meksikada inqiroz va hindular qo'zg'oloni"),
        ("2001-yil", "Argentina defolti"),
        ("2003-yil", "Lula da Silva prezident bo'ldi"),
    ], people=[
        ("Lula da Silva", "Braziliya prezidenti"),
        ("Ugo Chaves", "Venesuela prezidenti"),
    ]),

    topic(26, "Afrika mamlakatlari", TEXT[26], [
        tf("Husni Muborak 2011-yilda iste'foga chiqqan.", "T", "\"Arab bahori\" paytida."),
        tf("Ruandadagi genotsid 2011-yilda bo'lgan.", "F", "1994-yilda."),
        tf("Nelson Mandela Janubiy Afrikaning birinchi qora tanli prezidenti.", "T", "1994-yil."),
        tf("Afrika aholisi tez qarimoqda.", "F", "Dunyodagi eng yosh aholi."),
        mcq("Liviyani 42 yil kim boshqardi?", ["Muammar Qazzofiy", "Husni Muborak", "Mobutu", "Muhammad Mursiy"], "2011-yilda o'ldirilgan."),
        mcq("2011-yilda qaysi yangi davlat paydo bo'ldi?", ["Janubiy Sudan", "Liviya", "Ruanda", "Namibiya"], "Sudandan ajralgan."),
        mcq("Ruandada qaysi xalq qirg'in qilindi?", ["Tutsi", "Berber", "Arab", "Zulu"], "800 mingga yaqin qurbon."),
        mcq("Misr iqtisodi uchun qaysi kanal muhim?", ["Suvaysh", "Panama", "La-Mansh", "Korinf"], "Kemalardan haq olinadi."),
    ], terms=[
        ("Genotsid", "xalqni ataylab ommaviy qirish"),
        ("Aparteid", "Janubiy Afrikadagi irqiy ajratish tuzumi"),
        ("Afrika Ittifoqi", "qit'a davlatlari tashkiloti"),
    ], dates=[
        ("1994-yil", "Ruanda genotsidi; Mandela prezident bo'ldi"),
        ("2002-yil", "Afrika Ittifoqi"),
        ("2011-yil", "Misr va Liviyada hokimiyat almashdi"),
    ], people=[
        ("Nelson Mandela", "aparteidga qarshi kurashchi, prezident"),
        ("Muammar Qazzofiy", "Liviya rahbari"),
        ("Abdulfattoh as-Sisi", "Misr prezidenti"),
    ]),
]
