"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — V bo'lim, 37–44-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yuliy Sezar imperator emas, umrbod diktator bo'lgan; birinchi imperator — Oktavian Avgust.
- Oktavian «Avgust» nomini mil. avv. 27-yilda olgan (darslikda 29-yil).
- Baxus — vino xudosi (darslikda «may xudosi»).
- Gladiator taqdirini barmoq ishorasi bilan hal qilish tafsiloti aniq emas; jang oxirida qarorni tomoshani o'tkazuvchi bergan.
- Xalq tribunlari yashirin emas, dastlab ochiq ovoz bilan saylangan; bu tafsilot kiritilmadi.
- Vizantiy 330-yilda poytaxt bo'lganda «barcha eski binolar buzilgani» tasdiqlanmagan — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bo'lim. Qadimgi Rim"

TEXT = {
    37: [
        "## Yarimorol tabiati",
        "Italiya Apennin yarimorolida joylashgan. Iqlimi iliq, yomg'ir yetarli, yeri unumdor. Shuning uchun odamlar qadimdan dehqonchilik va chorvachilik bilan shug'ullangan. Eng katta daryosi — Po. \"Italiya\" so'zini \"buzoqlar yurti\" degan ma'no bilan bog'lashadi.",
        "## Qadimgi qabilalar",
        "Yarimorolda lig'urlar, italiklar va boshqa qabilalar yashagan. Shimoli-g'arbda etrusklar bor edi. Ular 12 shahar ittifoqini tuzgan va dengizda savdo qilgan. Janubda yunonlar koloniyalar qurgan. Etrusklar Karfagen bilan birga yunonlarga qarshi urushgan, lekin yengilgan.",
        "## Romul va Rem",
        "Rivoyatga ko'ra, egizak chaqaloqlar Romul va Rem daryoga tashlangan. Ularni ona bo'ri topib emizgan, keyin cho'pon tarbiyalagan. Katta bo'lgach, ular shahar qurmoqchi bo'ldi. Janjalda Romul ukasini o'ldirdi va shaharga o'z nomini berdi. Rimning afsonaviy tug'ilgan yili — miloddan avvalgi 753-yil.",
        "## Yetti tepalik shahri",
        "Aslida Rim Tibr daryosi bo'yidagi kichik qishloqlarning birlashishidan paydo bo'lgan. U yetti tepalikda turgan. Daryo va botqoqlar uni dushmandan himoya qilgan. Kapitoliy tepaligida qal'a bo'lgan.",
        "## Podsholarning quvilishi",
        "Avval Rimni podsholar boshqargan. Oxirgi podsho Mag'rur Tarkviniy juda zolim edi. Xalq qo'zg'olon ko'tarib, uni haydadi. Miloddan avvalgi 509-yilda Rim respublika bo'ldi. Endi hokimiyat bir odam qo'lida to'planmasligi kerak edi.",
    ],
    38: [
        "## \"Umumiy ish\"",
        "\"Respublika\" lotincha \"umumiy ish\" degani. Rimda muhim masalalarni Xalq majlisi hal qilgan. U qonun qabul qilgan, urush e'lon qilgan va amaldorlarni saylagan. Lekin eng ta'sirli organ Senat, ya'ni oqsoqollar kengashi edi. Unda 300 kishi bo'lgan.",
        "## Konsullar",
        "Har yili ikki konsul saylangan. Ular davlatni boshqargan va urushda qo'shinga boshchilik qilgan. Ikkalasi bir-biri bilan kelishib ishlashi shart edi. Juda xavfli paytda bir kishi diktator qilib tayinlangan. U to'liq hokimiyatga ega bo'lgan, lekin faqat olti oyga.",
        "## Patritsiylar va plebeylar",
        "Patritsiylar — eski zodagon oilalar. Plebeylar — oddiy xalq. Avval davlatni faqat patritsiylar boshqargan. Plebeylar teng huquq uchun uzoq kurashdi. Bir gal ular shahardan chiqib ketib, yangi shahar quramiz deb qo'rqitdi.",
        "## Xalq tribuni",
        "Kurash natijasida xalq tribuni lavozimi paydo bo'ldi. Tribun oddiy odamlarni himoya qilgan. U \"veto\" — \"taqiqlayman\" deb, yomon qonunni to'xtata olgan. Bu so'z hozir ham siyosatda ishlatiladi.",
        "## 12 jadval qonunlari",
        "Avval qonunlar yozilmagan, sudya xohlaganicha hukm chiqargan. Plebeylar talabi bilan ular 12 lavhaga yozilib, Forum maydoniga qo'yildi. Qonunlar hali to'liq teng emas edi. Faqat miloddan avvalgi III asr boshida hamma fuqaro qonun oldida tenglashdi. Qullarga esa bu huquqlar berilmagan.",
    ],
    39: [
        "## Rim shaharlari",
        "Rimliklar shaharni reja bilan qurgan. O'rtada Forum maydoni bo'lgan. U yerda bozor, ibodatxona va yig'ilish joyi joylashgan. Shaharda do'kon, hammom va dorixonalar ham bor edi. Suv tog'lardan akveduk orqali kelgan. Akveduk — ko'prikka o'xshash suv yo'li.",
        "## Uylar",
        "Ko'pchilik ko'p qavatli uylarda yashagan. Boylarning villalari keng va isitiladigan edi. Pollar mozaika — mayda rangli toshlardan terilgan rasmlar bilan bezatilgan. Devorlarda nam suvoqqa chizilgan rasmlar — freskalar bo'lgan.",
        "## Kiyim",
        "Erkak fuqarolar toga degan keng oq mato o'ragan. Bolalar togasining chetida rangli yo'l bo'lgan. Katta bo'lganda ular oddiy oq toga kiygan. Kiyimga qarab odamning mavqeyini bilish mumkin edi.",
        "## Xudolar",
        "Rim xudolari yunonlarnikiga juda o'xshaydi. Yupiter — bosh xudo, Mars — urush, Neptun — dengiz xudosi. Venera sevgi ilohasi, Vulqon olov va temirchilik xudosi edi. Fortuna taqdirni, Yustitsiya adolatni bildirgan.",
        "## Kohinlar",
        "Marosimlarni pontifiklar nazorat qilgan. Avgurlar qushlar uchishiga qarab fol ochgan. Belgilar yomon chiqsa, muhim ish keyinga qoldirilgan. Iloha Vesta ibodatxonasida vestalka ayollar muqaddas olovni saqlagan. Olov o'chmasa, Rim ham yashaydi deb ishonishgan.",
    ],
    40: [
        "## Rim qo'shini",
        "Rim kuchining asosi armiya edi. Eng katta qismi legion deb atalgan. U kogortalarga, kogortalar esa senturiyalarga bo'lingan. Askarlar qattiq mashq qilgan. Qal'a devorini katapulta degan mashina bilan buzishgan. Qo'shin tez yurishi uchun tekis tosh yo'llar qurilgan. Katta g'alabadan keyin Rimda triumf — tantanali yurish o'tkazilgan.",
        "## Rim va Karfagen",
        "Karfagen Shimoliy Afrikadagi boy savdo shahri edi. Rim bilan Karfagen Sitsiliya oroli uchun urush boshladi. Uchta urush bo'ldi. Ular Puni urushlari deyiladi. Birinchisida Rim yengib, Sitsiliyani oldi.",
        "## Gannibal",
        "Ikkinchi urushda Karfagen sarkardasi Gannibal qo'shin va fillar bilan Alp tog'laridan oshib o'tdi. Miloddan avvalgi 216-yilda Kann yonida Rim qo'shinini o'rab olib, deyarli yo'q qildi.",
        "## Karfagenning tugashi",
        "Rim sarkardasi Ssipion jangni Afrikaga ko'chirdi. Gannibal vatanini himoya qilish uchun qaytdi. 202-yilda Zama yonida u yengildi. Uchinchi urushda rimliklar Karfagenni uzoq qamal qildi. 146-yilda shahar butunlay vayron bo'ldi.",
        "## Provinsiyalar",
        "Bosib olingan yerlar provinsiya deyilgan. Ularni Rim noiblari boshqargan. Rimliklar \"Bo'lib tashla va hukmronlik qil\" degan siyosat yuritgan. Shunda xalqlar birlashib qo'zg'ola olmagan. Provinsiyalar Rimga soliq va don yuborgan.",
    ],
    41: [
        "## Arzon qullar",
        "Rim ko'p urushda yutib, minglab asirni qul qildi. Ular dala, kon va uylarda ishlagan. Qonunda qul odam emas, buyumdek hisoblangan. Unga haq to'lanmagan, shuning uchun u yaxshi ishlashga intilmagan.",
        "## Kolonlar",
        "Keyinroq yer egalari qul mehnati kam foyda berishini tushundi. Ular yerni kichik bo'laklarga bo'lib, kambag'allarga ijaraga berdi. Bunday dehqon kolon deyilgan. U hosilning bir qismini yer egasiga bergan. Ba'zi qullarga ham yer, uy va asbob berilgan.",
        "## Gladiatorlar",
        "Rimliklar gladiatorlar jangini tomosha qilishni yaxshi ko'rgan. Gladiatorlar ko'pincha qul yoki asir bo'lgan. Ular maxsus maktabda jang qilishni o'rgangan. Arenada bir-biri bilan yoki yirtqich hayvonlar bilan olishgan. Eng katta arena — Kolizey.",
        "## Spartak",
        "Miloddan avvalgi 74-yilda Kapuyadagi maktabdan bir guruh gladiator qochdi. Ularga frakiyalik Spartak boshchilik qildi. Ular Vezuviy tog'iga chiqdi. Rimliklar yo'lni to'sganda, qullar tok novdasidan narvon to'qib, boshqa tomondan tushdi va dushmanni yengdi. Minglab qul ularga qo'shildi.",
        "## Qo'zg'olon oxiri",
        "Spartak bir necha Rim qo'shinini yengdi. Ammo qo'zg'olonchilar orasida kelishmovchilik chiqdi. 71-yilda sarkarda Krass ularni tor-mor qildi. Spartak jangda halok bo'ldi. Olti mingga yaqin asir yo'l bo'yida xochga mixlandi. Bu qadimgi dunyodagi eng katta qullar qo'zg'oloni edi.",
    ],
    42: [
        "## Nega respublika zaiflashdi?",
        "Rim juda kattalashdi. Uni eski tartib bilan boshqarish qiyin edi. Askarlar endi davlatga emas, maosh va o'lja beradigan sarkardasiga sodiq bo'ldi. Kuchli sarkardalar hokimiyat uchun kurasha boshladi. Senat esa ularni to'xtata olmadi.",
        "## Yuliy Sezar",
        "Sezar Galliyani, hozirgi Fransiya yerlarini bosib olib, mashhur bo'ldi. Miloddan avvalgi 49-yilda u qo'shini bilan Rubikon daryosidan o'tdi. \"Qur'a tashlandi\" degan so'zi shundan qolgan. U raqibi Pompeyni yengib, umrbod diktator bo'ldi.",
        "## Sezarning o'ldirilishi",
        "Ba'zi senatorlar Sezar podsho bo'lib oladi deb qo'rqdi. 44-yilda Brut va boshqalar uni Senat majlisida xanjar bilan o'ldirdi. Lekin respublika tiklanmadi. Yangi fuqarolar urushi boshlandi.",
        "## Oktavian va Kleopatra",
        "Sezarning yosh qarindoshi Oktavian Mark Antoniy bilan birga Brutni yengdi. Keyin ikkalasi Rim yerlarini bo'lib oldi. Antoniy Misr malikasi Kleopatra bilan birlashdi. 31-yilda Oktavian ularning flotini yengdi. Misr Rim provinsiyasiga aylandi.",
        "## Birinchi imperator",
        "Oktavian Senatdan Avgust — \"muqaddas, ulug'\" degan nom oldi. U Rimning birinchi imperatori hisoblanadi. Uning davrida tinchlik o'rnatildi va ko'p bino qurildi. Milodiy II asr boshida Trayan davrida imperiya eng keng chegaralariga yetdi.",
    ],
    43: [
        "## III asr inqirozi",
        "Milodiy III asrda Rim kuchsizlana boshladi. Imperatorlarni ko'pincha armiya tayinlagan va ag'dargan. Chegarada german qabilalari ko'paydi. Rimliklar ularni \"varvar\" deb atagan. Qo'shin saqlash qimmat edi, soliqlar oshdi. Savdo ham ancha kamaydi.",
        "## Ikki imperiya",
        "Imperator Konstantin 330-yilda poytaxtni Bosfor bo'yidagi Vizantiy shahriga ko'chirdi. Shahar Konstantinopol deb atala boshladi. Hozir bu Istanbul. 395-yilda imperator Feodosiy vafot etdi. Davlat uning ikki o'g'li orasida G'arbiy va Sharqiy Rim imperiyalariga bo'lindi.",
        "## Rimning talanishi",
        "410-yilda Alarix boshchiligidagi gotlar Rimni olib, uch kun taladi. Bu hammani larzaga soldi, chunki Rimni \"boqiy shahar\" deyishardi. 452-yilda xunnlar hukmdori Attila Italiyaga bostirib kirdi. 455-yilda vandallar shaharni ikki hafta taladi. Ko'p haykal va buyumlar yo'qoldi. \"Vandalizm\" so'zi shundan olingan.",
        "## 476-yil",
        "476-yilda german sarkardasi Odoakr so'nggi imperator Romulni taxtdan tushirdi. G'arbiy Rim imperiyasi tugadi. Tarixchilar shu yilni qadimgi dunyo tarixining oxiri, o'rta asrlarning boshi deb hisoblaydi.",
        "## Sharqiy imperiya",
        "Sharqiy Rim imperiyasi esa yashab qoldi. U boyroq va yaxshiroq himoyalangan edi. Keyin u Vizantiya deb ataldi va yana ming yilga yaqin yashadi.",
    ],
    44: [
        "## Shahar hayoti",
        "Boylar tepalikdagi bog'li uylarda yashagan. Kambag'allarning ko'chalari tor va iflos edi. Termalar — jamoat hammomlari hammaga ochiq bo'lgan. Ularda hovuz, sport zali va hatto kutubxona bor edi. Odamlar u yerda suhbatlashgan ham.",
        "## Ta'lim",
        "Maktab pullik bo'lgani uchun kambag'al bolalar kam o'qigan. Bolalar yozish, o'qish va hisobni o'rgangan. Boylarning farzandlari keyin tarix, geometriya va yunon tilini o'qigan. Siyosatchi bo'lish uchun ritorika — chiroyli gapirish san'ati kerak edi.",
        "## Qurilish",
        "Rimliklar mustahkam betondan ko'p foydalangan. Shu tufayli katta gumbazlar qurildi. Panteon — hamma xudolar ibodatxonasi, uning ulkan gumbazi bor. Kolizey minglab tomoshabinni sig'dirgan. Yo'llar butun davlatni bog'lagan. \"Hamma yo'llar Rimga olib boradi\" degan maqol shundan.",
        "## Tarixchilar",
        "Tit Liviy Rim tarixini yozgan. Plutarx mashhur yunon va rimliklar hayoti haqida kitob qoldirgan. Kvint Kursiy Ruf Aleksandr yurishlari haqida yozgan.",
        "## Xristianlik",
        "Milodiy I asrda Falastinda xristianlik paydo bo'ldi. U Iso Masih ta'limotiga asoslangan. Rim hokimlari avval xristianlarni qattiq ta'qib qildi. 313-yilda imperator Konstantin ularga erkin ibodat qilishga ruxsat berdi. Iso hayoti haqidagi kitoblar Injil deyiladi, bu \"xushxabar\" degani. Hozir xristianlik dunyodagi eng katta dinlardan biri.",
    ],
}

TOPICS = [
    topic(37, "Qadimgi Italiya", TEXT[37], [
        tf("Rim Tibr daryosi bo'yida qurilgan.", "T", "U yetti tepalikda joylashgan."),
        tf("Etrusklar Italiyaning janubidagi yunonlar edi.", "F", "Ular shimoli-g'arbda yashagan alohida xalq."),
        tf("Rivoyatda egizaklarni ona bo'ri boqqan.", "T", "Bo'ri Rim ramziga aylangan."),
        tf("Rimda hamisha respublika bo'lgan.", "F", "Avval podsholar boshqargan."),
        mcq("Rimning afsonaviy tashkil topgan yili qaysi?", ["Mil. avv. 753-yil", "Mil. avv. 509-yil", "Mil. avv. 146-yil", "Milodiy 476-yil"], "Romul nomi bilan bog'lanadi."),
        mcq("Oxirgi podsho kim edi?", ["Mag'rur Tarkviniy", "Romul", "Sezar", "Gannibal"], "Xalq uni haydagan."),
        mcq("Kapitoliy tepaligida nima bo'lgan?", ["Qal'a", "Port", "Kon", "Bog'"], "Shaharni himoya qilgan."),
        mcq("Italiya qaysi yarimorolda?", ["Apennin", "Bolqon", "Arabiston", "Krit"], "Eng katta daryosi Po."),
    ], terms=[
        ("Italiklar", "Apennin yarimorolining qadimgi qabilalari"),
        ("Etrusklar", "Italiyaning shimoli-g'arbidagi qadimgi xalq"),
    ], dates=[
        ("mil. avv. 753-yil", "Rimga asos solingan sana (rivoyat)"),
        ("mil. avv. 509-yil", "Rim respublika bo'ldi"),
    ], people=[
        ("Romul", "Rimning afsonaviy asoschisi"),
        ("Mag'rur Tarkviniy", "Rimning oxirgi podshosi"),
    ]),

    topic(38, "Rim respublikasi", TEXT[38], [
        tf("Har yili ikki konsul saylangan.", "T", "Ular kelishib ishlashi kerak edi."),
        tf("Diktator umrbod tayinlangan.", "F", "Faqat olti oyga tayinlangan."),
        tf("Xalq tribuni qonunga veto qo'ya olgan.", "T", "Veto — \"taqiqlayman\" degani."),
        tf("12 jadval qonunlari faqat og'zaki bo'lgan.", "F", "Ular lavhalarga yozib qo'yilgan."),
        mcq("\"Respublika\" so'zining ma'nosi nima?", ["Umumiy ish", "Katta shahar", "Kuchli qo'shin", "Yetti tepalik"], "Lotincha so'z."),
        mcq("Plebeylar kimlar edi?", ["Oddiy xalq", "Kohinlar", "Qullar", "Chet el elchilari"], "Ular patritsiylar bilan tenglik uchun kurashgan."),
        mcq("Senat nima?", ["Oqsoqollar kengashi", "Bozor maydoni", "Harbiy qism", "Ibodatxona"], "300 a'zosi bo'lgan."),
        mcq("Qonun lavhalari qayerga qo'yilgan?", ["Forumga", "Kolizeyga", "Akropolga", "Kapuyaga"], "Hamma ko'rishi uchun."),
    ], terms=[
        ("Patritsiy", "eski zodagon oila vakili"),
        ("Plebey", "Rimdagi oddiy fuqaro"),
        ("Veto", "qarorni to'xtatish huquqi"),
        ("Konsul", "bir yilga saylangan oliy amaldor"),
    ], dates=[("mil. avv. VI asr oxiri", "respublika boshqaruvi boshlandi")]),

    topic(39, "Rim respublikasining hayoti", TEXT[39], [
        tf("Akveduk shaharga suv keltirgan.", "T", "U ko'prikka o'xshagan."),
        tf("Mars sevgi xudosi edi.", "F", "U urush xudosi, sevgi ilohasi Venera."),
        tf("Vestalkalar muqaddas olovni saqlagan.", "T", "Vesta ibodatxonasida."),
        tf("Toga — rimliklarning kemasi.", "F", "Bu erkaklarning kiyimi."),
        mcq("Yupiter qaysi yunon xudosiga o'xshaydi?", ["Zevsga", "Aidga", "Aresga", "Gefestga"], "Ikkalasi ham bosh xudo."),
        mcq("Avgurlar nima qilgan?", ["Qushlarga qarab fol ochgan", "Yo'l qurgan", "Qul sotgan", "Dori tayyorlagan"], "Yomon belgi chiqsa, ish qoldirilgan."),
        mcq("Mozaika nima?", ["Mayda toshlardan terilgan rasm", "Suv quvuri", "Oq kiyim", "Sport zali"], "Polni bezagan."),
        mcq("Shaharning markaziy maydoni nima deyilgan?", ["Forum", "Villa", "Legion", "Altar"], "Bozor va ibodatxona shu yerda edi."),
    ], terms=[
        ("Freska", "nam suvoqqa chizilgan rasm"),
        ("Villa", "boy rimlikning katta uyi"),
        ("Altar", "qurbonlik qilinadigan joy"),
    ], people=[
        ("Yupiter", "Rimning bosh xudosi"),
        ("Neptun", "dengiz xudosi"),
    ]),

    topic(40, "O'rtayer dengizida hukmronlik uchun kurash", TEXT[40], [
        tf("Gannibal Alp tog'laridan o'tgan.", "T", "Qo'shinida fillar ham bor edi."),
        tf("Kann jangida rimliklar g'alaba qozongan.", "F", "Ular og'ir mag'lub bo'lgan."),
        tf("Karfagen Shimoliy Afrikada joylashgan.", "T", "U boy savdo shahri edi."),
        tf("Ssipion Karfagen sarkardasi edi.", "F", "U Rim sarkardasi edi."),
        mcq("Birinchi Puni urushi nima uchun boshlandi?", ["Sitsiliya uchun", "Misr uchun", "Britaniya uchun", "Krit uchun"], "Ikkala davlat ham orolni xohlagan."),
        mcq("Gannibal qayerda yengildi?", ["Zama yonida", "Kann yonida", "Marafonda", "Fermopilda"], "Miloddan avvalgi 202-yilda."),
        mcq("Katapulta nima?", ["Tosh otadigan qamal quroli", "Kema", "Tantana", "Qalqon"], "U bilan devor buzilgan."),
        mcq("Provinsiya nima?", ["Rim bosib olgan o'lka", "Rim qo'shini", "Rim maydoni", "Rim qonuni"], "Uni noib boshqargan."),
    ], terms=[
        ("Legion", "Rim armiyasining katta qismi"),
        ("Triumf", "g'alabadan keyingi tantanali yurish"),
        ("Puni urushlari", "Rim va Karfagen urushlari"),
    ], dates=[
        ("mil. avv. 216-yil", "Kann jangi"),
        ("mil. avv. 202-yil", "Zama jangi"),
        ("mil. avv. 146-yil", "Karfagen vayron qilindi"),
    ], people=[
        ("Gannibal", "Karfagen sarkardasi"),
        ("Ssipion", "uni yenggan Rim sarkardasi"),
    ]),

    topic(41, "Qullar va gladiatorlar", TEXT[41], [
        tf("Spartak gladiator bo'lgan.", "T", "U Kapuyadagi maktabdan qochgan."),
        tf("Kolon — yerni ijaraga olgan dehqon.", "T", "U hosilning bir qismini yer egasiga bergan."),
        tf("Qullarga yaxshi maosh to'langan.", "F", "Ularga haq to'lanmagan."),
        tf("Qo'zg'olon Rimning taslim bo'lishi bilan tugagan.", "F", "Qo'zg'olon bostirilgan."),
        mcq("Spartakni kim yengdi?", ["Krass", "Sezar", "Gannibal", "Oktavian"], "Miloddan avvalgi 71-yilda."),
        mcq("Qullar Vezuviydan qanday tushdi?", ["Tok novdasidan to'qilgan narvonda", "Ot ustida", "Kemada", "Yer osti yo'lidan"], "Shunday qilib dushman orqasiga o'tdi."),
        mcq("Eng katta arena qaysi?", ["Kolizey", "Panteon", "Forum", "Akropol"], "U hozir ham Rimda turibdi."),
        mcq("Nega qullar yomon ishlagan?", ["Mehnatiga haq to'lanmagani uchun", "Ish juda osonligi uchun", "Bayram ko'pligi uchun", "Asbob oltindan bo'lgani uchun"], "Ularda manfaat yo'q edi."),
    ], terms=[
        ("Gladiator", "arenada jang qiladigan odam"),
        ("Kolon", "yer ijarachisi"),
        ("Amfiteatr", "tomosha uchun dumaloq inshoot"),
    ], dates=[("mil. avv. 74–71-yillar", "Spartak qo'zg'oloni")],
       people=[
        ("Spartak", "qullar qo'zg'oloni boshlig'i"),
        ("Mark Krass", "qo'zg'olonni bostirgan sarkarda"),
    ]),

    topic(42, "Rim respublikasining qulashi", TEXT[42], [
        tf("Sezar Galliyani bosib olgan.", "T", "Bu uni mashhur qilgan."),
        tf("Sezar qariganda o'z uyida vafot etgan.", "F", "Uni Senatda o'ldirishgan."),
        tf("Avgust Rimning birinchi imperatori hisoblanadi.", "T", "Asl ismi Oktavian edi."),
        tf("Sezar o'limidan keyin respublika darhol tiklangan.", "F", "Yangi fuqarolar urushi boshlangan."),
        mcq("Sezar qaysi daryodan o'tib urush boshladi?", ["Rubikon", "Tibr", "Nil", "Dunay"], "Miloddan avvalgi 49-yilda."),
        mcq("Kleopatra qaysi davlat malikasi edi?", ["Misr", "Karfagen", "Yunoniston", "Fors"], "U Antoniy bilan birlashgan."),
        mcq("Fitnachilardan biri kim edi?", ["Brut", "Trayan", "Pompey", "Krass"], "U Sezarning yaqini edi."),
        mcq("Imperiya kimning davrida eng keng bo'ldi?", ["Trayan", "Neron", "Romul", "Sezar"], "II asr boshida."),
    ], terms=[
        ("Imperator", "imperiyaning oliy hukmdori"),
        ("Diktator", "cheklanmagan hokimiyatga ega hukmdor"),
        ("Fuqarolar urushi", "bir davlat ichidagi urush"),
    ], dates=[
        ("mil. avv. 49-yil", "Sezar Rubikondan o'tdi"),
        ("mil. avv. 44-yil", "Sezar o'ldirildi"),
        ("mil. avv. 31-yil", "Oktavian Antoniyni yengdi"),
        ("milodiy 98-yil", "Trayan imperator bo'ldi"),
    ], people=[
        ("Yuliy Sezar", "sarkarda va diktator"),
        ("Oktavian Avgust", "birinchi Rim imperatori"),
        ("Kleopatra", "Misr malikasi"),
    ]),

    topic(43, "Rim imperiyasining qulashi va zavolga yuz tutishi", TEXT[43], [
        tf("395-yilda Rim imperiyasi ikkiga bo'lindi.", "T", "Feodosiyning ikki o'g'li orasida."),
        tf("Gotlarga Attila boshchilik qilgan.", "F", "Gotlarga Alarix, xunnlarga Attila."),
        tf("Konstantinopol — hozirgi Istanbul.", "T", "Avval Vizantiy deyilgan."),
        tf("476-yilda Sharqiy Rim imperiyasi quladi.", "F", "G'arbiy imperiya quladi."),
        mcq("So'nggi imperatorni kim taxtdan tushirdi?", ["Odoakr", "Alarix", "Attila", "Konstantin"], "476-yilda."),
        mcq("455-yilda Rimni kimlar taladi?", ["Vandallar", "Xunnlar", "Forslar", "Misrliklar"], "Ikki hafta davomida."),
        mcq("476-yil nimaning boshi hisoblanadi?", ["O'rta asrlarning", "Tosh davrining", "Respublikaning", "Yangi davrning"], "Qadimgi dunyo tarixi shu yil tugaydi."),
        mcq("Konstantin 330-yilda nima qildi?", ["Poytaxtni ko'chirdi", "Rimni yoqdi", "Misrni sotdi", "Taxtdan ketdi"], "Yangi poytaxt Bosfor bo'yida."),
    ], terms=[
        ("Vandalizm", "qadrli narsalarni bema'ni buzish"),
        ("Gotlar", "german qabilalaridan biri"),
        ("Vizantiya", "Sharqiy Rim imperiyasining keyingi nomi"),
    ], dates=[
        ("330-yil", "Konstantinopol poytaxt bo'ldi"),
        ("395-yil", "imperiya bo'lindi"),
        ("410-yil", "gotlar Rimni oldi"),
        ("476-yil", "G'arbiy Rim imperiyasi quladi"),
    ], people=[
        ("Alarix", "gotlar boshlig'i"),
        ("Attila", "xunnlar hukmdori"),
        ("Odoakr", "german sarkardasi"),
    ]),

    topic(44, "Qadimgi Rim madaniyati", TEXT[44], [
        tf("Panteon hamma xudolarga atalgan ibodatxona.", "T", "Ulkan gumbazi bor."),
        tf("Termalar faqat imperator uchun ochiq edi.", "F", "Ularga hamma kira olgan."),
        tf("Konstantin 313-yilda xristianlarga erkin ibodatga ruxsat bergan.", "T", "Undan oldin ular ta'qib qilingan."),
        tf("Rimliklar betonni bilmagan.", "F", "Ular betondan ko'p foydalangan."),
        mcq("Ritorika nima?", ["Chiroyli gapirish san'ati", "Yer o'lchash", "Suzish", "Qo'shiq aytish"], "Siyosatchilarga kerak edi."),
        mcq("Rim tarixini yozgan tarixchi kim?", ["Tit Liviy", "Gerodot", "Gomer", "Arximed"], "Plutarx esa mashhur odamlar hayotini yozgan."),
        mcq("Xristianlik qachon paydo bo'ldi?", ["Milodiy I asrda", "Mil. avv. V asrda", "Milodiy V asrda", "Mil. avv. VIII asrda"], "Falastinda."),
        mcq("Injil so'zi nimani bildiradi?", ["Xushxabar", "Qonun", "Yo'l", "Tarix"], "Iso hayoti haqidagi kitob."),
    ], terms=[
        ("Terma", "Rim jamoat hammomi"),
        ("Panteon", "barcha xudolar ibodatxonasi"),
        ("Injil", "Iso Masih haqidagi muqaddas kitob"),
    ], dates=[
        ("milodiy I asr", "xristianlik paydo bo'ldi"),
        ("313-yil", "xristianlarga ibodat erkinligi berildi"),
    ], people=[
        ("Iso Masih", "xristianlik asoschisi"),
        ("Tit Liviy", "Rim tarixchisi"),
        ("Plutarx", "yunon yozuvchisi va tarixchisi"),
    ]),
]
