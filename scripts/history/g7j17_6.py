"""7-sinf «Jahon tarixi» (2017) — IV bob, 28–33-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Vladimir Monomax — Yaroslav Donishmandning o'g'li emas, nabirasi.
- 1147-yil — Moskva yilnomada birinchi marta tilga olingan yil (Kiyev ustidan g'alaba sanasi emas).
- Gabsburglar taxtda doimiy ravishda 1438-yildan (darslikda 1437).
- Sorbonna — Rober de Sorbon ochgan kollej (1257); universitet undan oldin bor edi.
- Gutenberg dastgohi — taxminan 1445–1450-yillar.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. Yevropada markazlashgan davlatlarning tashkil topishi"

TEXT = {
    28: [
        "## Xo'jalikning o'sishi",
        "XII asrdan Germaniyada o'rmon va botqoqlar ekinzorga aylantirildi. Don, zig'ir va uzum yetishtirildi. Kyoln, Frankfurt, Nyurnberg va Augsburg yirik shaharlarga aylandi. Nemis ustalarining movuti va qurol-aslahasi boshqa yurtlarda ham mashhur edi.",
        "## Fridrix Barbarossa",
        "Fridrix I (1152–1190) \"Barbarossa\", ya'ni \"qizil soqol\" deb atalgan. U boy Italiya shaharlarini bo'ysundirmoqchi bo'ldi. Milan qarshilik ko'rsatgani uchun vayron qilindi. Lekin shaharlar Lombardiya ligasiga birlashdi. 1176-yilda Lenyano jangida ular imperator ritsarlarini yengdi. Fridrix shaharlarning erkinligini tan oldi.",
        "## Fridrix II",
        "Barbarossaning nabirasi Fridrix II umrining ko'pini Sitsiliyada o'tkazdi. U arab va yunon tillarini bilgan. Saroyiga turli xalq olimlarini to'plagan. Neapolda universitet ochgan, ov qushlari haqida kitob yozgan. Zamondoshlari uni \"Jahon hayrati\" deb atagan.",
        "## Zaif imperator",
        "Fridrix II dan keyin yigirma yilcha kuchli imperator bo'lmadi. 1273-yilda knyazlar Rudolf Gabsburgni sayladi. 1438-yildan Gabsburglar taxtni uzoq vaqt qo'ldan bermadi. Biroq Germaniya yuzlab mustaqil yerlarga bo'lingan holda qoldi. Fransiya va Angliyadan farqli ravishda u birlashmadi.",
        "## Shaharlar ittifoqi",
        "Qirol himoya qila olmagani uchun shaharlar o'zlari birlashdi. Shimolda Ganza ittifoqi dengiz savdosini qo'lga oldi. U XIV asrda hatto Daniya qirolini yengdi. Janubda Shvabiya shaharlari ittifoqi tuzildi. U Italiya bilan savdo qilgan. Reyn bo'yidagi shaharlar ham boyib bordi.",
    ],
    29: [
        "## Tarqoqlik",
        "XI asr oxiridan Kiyev Rusi parchalana boshladi. Knyazlar o'zaro urushdi. Ayrimlari qipchoqlar bilan birlashib, qo'shnisiga hujum qildi. 1097-yilda knyazlar Lyubech shahrida yig'ildi. Bunga Yaroslav Donishmandning nabirasi Vladimir Monomax ham harakat qildi. Qaror shunday edi: har kim o'z yeriga egalik qilsin.",
        "## Ko'p knyazliklar",
        "Urushlar baribir to'xtamadi. XII asr o'rtasida 15 ta mustaqil knyazlik bor edi. Mo'g'ullar bosqini oldidan ularning soni 50 taga yetdi. Kiyev knyazi endi hammaga buyruq bera olmasdi.",
        "## Novgorod respublikasi",
        "Novgorod hunarmandchilik va savdo markazi edi. U yerda boyarlar, ya'ni yirik yer egalari juda kuchli bo'lgan. 1136-yilda novgorodliklar knyazini haydab yubordi. Shundan keyin shaharni xalq yig'ini — veche, saylangan hokim va yepiskop boshqardi. Knyaz faqat qo'shin uchun taklif qilingan. Novgorod respublikaga aylandi.",
        "## Vladimir-Suzdal knyazligi",
        "Shimoli-sharqda Vladimir-Suzdal knyazligi kuchaydi. Uni Monomaxning o'g'li Yuriy Dolgorukiy boshqardi. Bu yerda Rostov, Suzdal, Yaroslavl va Vladimir shaharlari o'sdi. Yangi yerlarga janubdan ko'p odam ko'chib keldi.",
        "## Moskva",
        "Yilnomada Moskva birinchi marta 1147-yilda tilga olinadi. Yuriy Dolgorukiy u yerda mehmon kutgan. Avval bu kichik qo'rg'on edi. U daryo bo'yida, savdo yo'llari ustida joylashgan. XIV asrdan Moskva tez o'sdi. Keyinchalik u rus yerlarini birlashtirgan markazga aylandi.",
    ],
    30: [
        "## Kalka jangi",
        "1223-yilda mo'g'ullar Kavkaz orqali janubiy dashtlarga chiqdi. Qipchoqlar rus knyazlaridan yordam so'radi. Kalka daryosi bo'yida jang bo'ldi. Ruslar va qipchoqlar birga harakat qilmadi. Mo'g'ullar ularni tor-mor etdi.",
        "## Botuxon yurishi",
        "Chingizxonning nabirasi Botuxon 1237-yilda Rusga hujum boshladi. Tarqoq knyazliklar bir-biriga yordam bermadi. Avval Ryazan, keyin Vladimir olindi. 1240-yilda Kiyev vayron qilindi. Keyin qo'shin Polsha va Vengriyagacha yetdi.",
        "## Oltin O'rda hukmronligi",
        "Botuxon Volga bo'yida Oltin O'rda davlatini tuzdi. Poytaxti Saroy Botu edi. Rus knyazlari xondan yorliq olib hukmronlik qilgan va boj to'lagan. Shaharlar vayron bo'ldi, ko'p usta asir ketdi. Rusning rivojlanishi sekinlashdi.",
        "## Neva jangi",
        "Shu paytda g'arbdan ham xavf keldi. Nemis ritsarlari Boltiqbo'yi xalqlarini bosib oldi. Shvedlar esa 1240-yilda Neva daryosiga kirdi. Novgorod knyazi Aleksandr tezkor hujum bilan ularni yengdi. Shundan keyin u Nevskiy deb atala boshladi.",
        "## Muz ustidagi jang",
        "Nemis ritsarlari Pskovni oldi va Novgorodga yaqinlashdi. Aleksandr Nevskiy Pskovni ozod qildi. 1242-yil aprelda Chud ko'li muzi ustida hal qiluvchi jang bo'ldi. Og'ir qurollangan ritsarlar qurshab olindi va yengildi. Bu g'alaba g'arbdagi bosqinni to'xtatdi. Jang tarixda \"Muz ustidagi jang\" nomi bilan mashhur. Aleksandr mo'g'ullar bilan esa tinch yashashga harakat qildi.",
    ],
    31: [
        "## Birlashish sabablari",
        "Mo'g'ul bosqinidan keyin rus shaharlari asta-sekin tiklandi. Hunarmandchilik va savdo jonlandi. Viloyatlar o'rtasida aloqa kuchaydi. Oltin O'rdaga qarshi kurashish uchun ham birlashish kerak edi.",
        "## Moskva va Tver",
        "XIV asr boshida ikki shahar yetakchilik uchun kurashdi: Moskva va Tver. Xonlik yorlig'ini olgan knyaz butun Rusdan soliq yig'gan. Knyaz Ivan Kalita (1325–1340) bu huquqni qo'lga kiritdi. \"Kalita\" — pul hamyoni degani. U boylik to'plab, yangi yerlar sotib oldi. Moskva kuchaydi.",
        "## Kulikovo jangi",
        "XIV asr o'rtasidan Oltin O'rdada taxt uchun urushlar boshlandi. Moskva knyazi Dmitriy bundan foydalandi. 1378-yilda u Voja daryosi bo'yida g'alaba qildi. 1380-yilda Don yonidagi Kulikovo maydonida Mamay qo'shinini yengdi. Shundan keyin Dmitriy Donskoy deb ataldi. Ammo ikki yildan so'ng To'xtamishxon Moskvani yana bo'ysundirdi.",
        "## Amir Temurning zarbasi",
        "Amir Temur To'xtamishni 1391-yilda Qunduzchada va 1395-yilda Terek daryosi bo'yida yengdi. Oltin O'rda shaharlari vayron bo'ldi, savdo yo'llari o'zgardi. Davlat qayta tiklana olmadi. Bu rus yerlarining ozod bo'lishiga katta yordam berdi.",
        "## Mustaqillik",
        "Ivan III davrida Moskva deyarli barcha rus yerlarini birlashtirdi. 1480-yilda u Oltin O'rdaga boj to'lashdan bosh tortdi. Xon jang qilishga botinolmay qaytib ketdi. Shu bilan ikki yarim asrga yaqin davom etgan hukmronlik tugadi.",
    ],
    32: [
        "## Odamlar dunyosi",
        "O'rta asr odami hayotini yil fasllariga qarab qurgan. Kasallik va ocharchilik ko'p edi. Qirq yoshdan oshgan odam keksa hisoblangan. Salib yurishlari va savdo odamlarning ko'zini ochdi. Marko Polo kabi sayyohlar uzoq yurtlar haqida hikoya qildi.",
        "## Universitetlar",
        "Shaharlarda cherkovga bog'liq bo'lmagan maktablar ochildi. XII asrdan universitetlar paydo bo'ldi. Dastlabkilari Bolonya va Parijda edi. Keyin Oksford va Kembrij ochildi. O'qituvchilar magistr, talabalar shkolyar deb atalgan. Rektorni saylashgan, fakultetni dekan boshqargan. Yotoqxona-kollejlar ham bo'lgan. Ulardan biri Rober de Sorbon ochgan Sorbonna edi. Uning nomi keyin butun Parij universitetiga o'tdi.",
        "## Kitob bosish",
        "Avval kitob qo'lda ko'chirilgan va qimmat turgan. XIV asrda qog'oz keng tarqaldi. XV asr o'rtasida nemis ustasi Iogann Gutenberg bosma dastgoh yaratdi. Endi yuzlab nusxani tez chiqarish mumkin bo'ldi. Kitob arzonlashdi, bilim keng yoyildi.",
        "## Rojer Bekon",
        "Oksford olimi Rojer Bekon XIII asrda yashagan. U haqiqatni tajriba va kuzatish bilan topish kerak degan. O'zi yuradigan kema va uchadigan mashinalar bo'lishini oldindan aytgan. Cherkov uni ta'qib qilgan.",
        "## Alkimyo va astrologiya",
        "Alkimyogarlar oddiy metallni oltinga aylantiradigan \"sehrli tosh\"ni izlagan. Uni topishmadi, lekin kislota, bo'yoq va yangi asboblar yaratishdi. Munajjimlar yulduzlarga qarab kelajakni aytishga uringan. Ularning kuzatishlari astronomiyaga foyda keltirdi.",
    ],
    33: [
        "## Roman va gotika uslubi",
        "XI asrdan cherkovlar toshdan qurila boshladi. Roman uslubidagi bino qalin devorli, kichik derazali bo'lib, qal'aga o'xshagan. XII asrda Fransiyada gotika uslubi paydo bo'ldi. Bunday ibodatxonalar juda baland, gumbazi uchli va derazalari katta. Parijdagi Bibi Maryam ibodatxonasi va Milan ibodatxonasi shu uslubda qurilgan.",
        "## Haykal va vitraj",
        "Ibodatxonalar avliyo va qirollar haykallari bilan bezatilgan. Bibi Maryam haykallari ona mehrini ifodalagan. Derazalarga rangli shishadan rasm — vitraj o'rnatilgan. Quyosh tushganda ichkari rang-barang nurga to'lgan. Kitoblar miniatyura degan mayda rasmlar bilan bezatilgan.",
        "## Arab va Vizantiya ta'siri",
        "Ispaniyadagi Al-Hamro va Al-Qasar saroylarini arab ustalari qurgan. Venetsiyadagi Avliyo Mark ibodatxonasi Vizantiya uslubida bunyod etilgan.",
        "## Uyg'onish davri",
        "XIV asrda Italiyada yangi madaniyat tug'ildi. U Uyg'onish, ya'ni Renessans deb ataladi. Uning vakillari qadimgi yunon va rim merosini qayta o'rgandi. Ular eng muhimi inson, uning aqli va go'zalligi deb bildi. Shuning uchun ularni gumanistlar deyishadi. Boy Florensiya bu madaniyatning asosiy markazi edi. Venetsiya kitob bosish bilan mashhur bo'ldi.",
        "## Ilk gumanistlar",
        "Franchesko Petrarka (1304–1374) birinchi gumanist shoir hisoblanadi. U \"Qo'shiqlar kitobi\"da sevgi va insoniy tuyg'ularni kuylagan. Uning do'sti Bokkachcho hikoyalar yozgan. Florensiya davlat arbobi Salyutati esa tarix, til va axloqni o'rganish insonni tarbiyalaydi, deb ta'kidlagan.",
    ],
}

TOPICS = [
    topic(28, "Germaniya", TEXT[28], [
        tf("Barbarossa \"qizil soqol\" degani.", "T", "Bu Fridrix I ning laqabi."),
        tf("Germaniya XV asrda yagona davlatga birlashdi.", "F", "U yuzlab yerlarga bo'lingan holda qoldi."),
        tf("Fridrix II \"Jahon hayrati\" deb atalgan.", "T", "Bilimdonligi uchun."),
        tf("Lenyanoda imperator g'alaba qildi.", "F", "Italiya shaharlari yengdi."),
        mcq("Neapol universitetini kim ochgan?", ["Fridrix II", "Barbarossa", "Rudolf", "Innokentiy III"], "Hukmdor ochgan universitet."),
        mcq("1273-yilda kim saylandi?", ["Rudolf Gabsburg", "Otton I", "Karl V", "Genrix I"], "Gabsburglar sulolasidan."),
        mcq("Shimoliy shaharlar ittifoqi qanday atalgan?", ["Ganza", "Shvabiya", "Lombardiya", "Levant"], "Daniya bilan ham urushgan."),
        mcq("Shaharlar nega ittifoq tuzgan?", ["Markaziy hokimiyat zaif bo'lgani uchun", "Din o'zgargani uchun", "Dengiz qurigani uchun", "Papa buyurgani uchun"], "O'zini o'zi himoya qilgan."),
    ], terms=[
        ("Ganza", "shimoliy nemis shaharlari savdo ittifoqi"),
        ("Kommuna", "o'zini o'zi boshqaradigan shahar"),
    ], dates=[
        ("1152–1190-yillar", "Barbarossa hukmronligi"),
        ("1176-yil", "Lenyano jangi"),
        ("1273-yil", "Rudolf Gabsburg saylandi"),
    ], people=[
        ("Fridrix I Barbarossa", "German imperatori"),
        ("Fridrix II", "bilimdon imperator"),
    ]),

    topic(29, "Rus knyazliklari", TEXT[29], [
        tf("Novgorodni veche boshqargan.", "T", "U boyarlar respublikasi edi."),
        tf("Lyubech yig'ini urushlarni butunlay tugatdi.", "F", "O'zaro urushlar davom etdi."),
        tf("Moskva 1147-yilda birinchi marta tilga olingan.", "T", "Yilnomada yozilgan."),
        tf("Mo'g'ullar oldidan Rus bitta davlat edi.", "F", "50 ga yaqin knyazlik bor edi."),
        mcq("Boyar kim?", ["Yirik yer egasi", "Qul", "Kohin", "Chet ellik savdogar"], "Knyaz hokimiyatini cheklagan."),
        mcq("Novgorod knyazini qachon haydadi?", ["1136-yil", "1097-yil", "1147-yil", "1240-yil"], "Shundan keyin respublika bo'ldi."),
        mcq("Yuriy Dolgorukiy qaysi yerni boshqargan?", ["Vladimir-Suzdal", "Novgorod", "Galich", "Kiyev Rusining janubi"], "Volga va Oka oralig'i."),
        mcq("Lyubech qarori qanday edi?", ["Har kim o'z yeriga egalik qilsin", "Hamma Moskvaga bo'ysunsin", "Veche yopilsin", "Boj to'lansin"], "1097-yilda."),
    ], terms=[
        ("Boyar", "rus yirik yer egasi"),
        ("Respublika", "hokimiyat saylab qo'yiladigan davlat"),
    ], dates=[
        ("1097-yil", "Lyubech yig'ini"),
        ("1136-yil", "Novgorod respublikasi"),
        ("1147-yil", "Moskva birinchi marta tilga olindi"),
    ], people=[
        ("Vladimir Monomax", "rus knyazi"),
        ("Yuriy Dolgorukiy", "Vladimir-Suzdal knyazi"),
    ]),

    topic(30, "Ruslarning bosqinchilarga qarshi kurashi", TEXT[30], [
        tf("Botuxon Chingizxonning nabirasi edi.", "T", "U Oltin O'rdani tuzdi."),
        tf("Chud ko'lida nemis ritsarlari yengdi.", "F", "Aleksandr Nevskiy yengdi."),
        tf("Kiyev 1240-yilda vayron qilindi.", "T", "Botuxon yurishida."),
        tf("Neva jangida mo'g'ullar yengildi.", "F", "Unda shvedlar yengildi."),
        mcq("Kalka jangi qachon bo'ldi?", ["1223-yil", "1237-yil", "1242-yil", "1380-yil"], "Mo'g'ullar bilan birinchi jang."),
        mcq("Ruslar mo'g'ullardan nega yengildi?", ["Knyazliklar tarqoq edi", "Qo'shini yo'q edi", "Ular taslim bo'ldi", "Kiyev neytral edi"], "Bir-biriga yordam bermagan."),
        mcq("Aleksandr nega Nevskiy deb atalgan?", ["Neva daryosidagi g'alaba uchun", "Shu shaharda tug'ilgani uchun", "Xon bergan nom", "Otasining ismi"], "1240-yilgi jang."),
        mcq("Oltin O'rda poytaxti qaysi?", ["Saroy Botu", "Qoraqurum", "Moskva", "Pskov"], "Volga quyi oqimida."),
    ], terms=[
        ("Yorliq", "xon bergan boshqaruv hujjati"),
        ("Boj", "tobe yurt to'laydigan to'lov"),
    ], dates=[
        ("1223-yil", "Kalka jangi"),
        ("1240-yil", "Neva jangi, Kiyevning qulashi"),
        ("1242-yil", "Muz ustidagi jang"),
    ], people=[
        ("Botuxon", "Oltin O'rda asoschisi"),
        ("Aleksandr Nevskiy", "Novgorod knyazi"),
    ]),

    topic(31, "Rus knyazliklarida markazlashish jarayonlari", TEXT[31], [
        tf("Kulikovo jangi 1380-yilda bo'ldi.", "T", "Dmitriy Donskoy yengdi."),
        tf("Kulikovodan keyin Rus darrov ozod bo'ldi.", "F", "To'xtamish yana bo'ysundirdi."),
        tf("Amir Temur To'xtamishni yengdi.", "T", "1391 va 1395-yillarda."),
        tf("Ivan Kalita Tver knyazi edi.", "F", "U Moskva knyazi edi."),
        mcq("\"Kalita\" nima degani?", ["Pul hamyoni", "Qizil soqol", "Donishmand", "Jasur"], "U boylik to'plagan."),
        mcq("Boj to'lashni kim to'xtatdi?", ["Ivan III", "Dmitriy Donskoy", "Yuriy Dolgorukiy", "Igor"], "1480-yilda."),
        mcq("Kulikovoda mo'g'ullarga kim boshchilik qilgan?", ["Mamay", "Botuxon", "To'xtamish", "O'zbekxon"], "Oltin O'rda tumanboshisi."),
        mcq("Yorliq nega muhim edi?", ["Rusdan soliq yig'ish huquqini bergan", "Chet elga chiqargan", "Yozuvni o'rgatgan", "Dinni o'zgartirgan"], "Moskva uni qo'lga kiritdi."),
    ], terms=[
        ("Yorliq", "xonning ruxsat hujjati"),
        ("Tumanboshi", "10 ming kishilik qo'shin boshlig'i"),
    ], dates=[
        ("1380-yil", "Kulikovo jangi"),
        ("1395-yil", "Terek jangi"),
        ("1480-yil", "Oltin O'rda hukmronligi tugadi"),
    ], people=[
        ("Ivan Kalita", "Moskva knyazi"),
        ("Dmitriy Donskoy", "Kulikovo g'olibi"),
        ("Ivan III", "rus yerlarini birlashtirgan knyaz"),
    ]),

    topic(32, "Yevropa madaniyati", TEXT[32], [
        tf("Gutenberg bosma dastgoh yaratdi.", "T", "XV asr o'rtasida."),
        tf("Alkimyogarlar oltin yasashni uddaladi.", "F", "Lekin kislota va bo'yoqlar topishdi."),
        tf("Bolonya universiteti eng qadimgilaridan.", "T", "XII asrdan mashhur."),
        tf("Rojer Bekon tajribani keraksiz degan.", "F", "U tajriba va kuzatishni talab qilgan."),
        mcq("Shkolyar kim?", ["Talaba", "Rektor", "Rohib", "Savdogar"], "O'qituvchi magistr deyilgan."),
        mcq("Fakultetni kim boshqargan?", ["Dekan", "Papa", "Gersog", "Sherif"], "Hozir ham shunday."),
        mcq("Kitob nega arzonlashdi?", ["Qog'oz va bosma dastgoh tufayli", "Rohiblar ko'paygani uchun", "Teri arzonlashgani uchun", "Maktablar yopilgani uchun"], "Nusxa tez chiqqan."),
        mcq("Munajjimlar nimani kuzatgan?", ["Yulduzlarni", "Baliqlarni", "Metallarni", "Daraxtlarni"], "Kelajakni bilmoqchi bo'lgan."),
    ], terms=[
        ("Universitet", "oliy o'quv yurti"),
        ("Alkimyo", "metallni oltinga aylantirishga urinish"),
        ("Astrologiya", "yulduzlarga qarab bashorat qilish"),
    ], dates=[
        ("XII asr", "dastlabki universitetlar"),
        ("XV asr o'rtasi", "kitob bosish boshlandi"),
    ], people=[
        ("Iogann Gutenberg", "bosma dastgoh ixtirochisi"),
        ("Rojer Bekon", "tajriba tarafdori bo'lgan olim"),
        ("Rober de Sorbon", "Sorbonna kollejiga asos solgan"),
    ]),

    topic(33, "Yevropada me'morchilik, san'at va adabiyot", TEXT[33], [
        tf("Gotika Fransiyada paydo bo'lgan.", "T", "XII asrda."),
        tf("Vitraj yog'ochdan yasalgan.", "F", "Rangli shishadan yasalgan."),
        tf("Petrarka ilk gumanist shoir.", "T", "\"Qo'shiqlar kitobi\" muallifi."),
        tf("Gotika binolari past va qorong'i edi.", "F", "Baland, derazalari katta bo'lgan."),
        mcq("Uyg'onish davri qayerda boshlandi?", ["Italiyada", "Angliyada", "Rusda", "Xitoyda"], "Markazi Florensiya edi."),
        mcq("Gumanistlar nimani birinchi o'ringa qo'ygan?", ["Insonni", "Urushni", "Oltinni", "Papani"], "Inson aqli va go'zalligi."),
        mcq("Miniatyura nima?", ["Kitobdagi mayda rasm", "Baland minora", "Uchli gumbaz", "Cholg'u"], "Qo'lyozmani bezagan."),
        mcq("Qaysi bino gotika uslubida?", ["Parijdagi Bibi Maryam ibodatxonasi", "Al-Hamro", "Avliyo Mark", "Qutb Minor"], "Uchli gumbazlari bor."),
    ], terms=[
        ("Gotika", "baland, uchli gumbazli me'morchilik uslubi"),
        ("Vitraj", "rangli shishadan rasm"),
        ("Gumanizm", "insonni ulug'laydigan qarash"),
        ("Renessans", "Uyg'onish davri"),
    ], dates=[
        ("XII asr", "gotika uslubi"),
        ("XIV asr", "Italiyada Uyg'onish boshlandi"),
    ], people=[
        ("Franchesko Petrarka", "gumanist shoir"),
        ("Bokkachcho", "italyan yozuvchisi"),
        ("Kolyuchcho Salyutati", "Florensiya davlat arbobi, gumanist"),
    ]),
]
