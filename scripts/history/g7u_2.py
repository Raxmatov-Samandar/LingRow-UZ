"""7-sinf «O'zbekiston tarixi» (2022) — 8–11-mavzular (Turk xoqonligi). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "IV–VII asrlar"

TEXT = {
    8: [
        "## Xoqonlikning tashkil topishi",
        "VI asr o'rtalarida Oltoy va Janubiy Sibirdagi turkiy qabilalarni birlashtirgan yangi davlat — Turk xoqonligi vujudga keldi. Yettisuv va Sharqiy Turkistonga tutash yerlardagi qabilalar bo'ysundirilib, Oltoy xoqonlik markazi qilindi, asoschisi Bumin edi. \"Turk\" so'zi baquvvat, barkamol, odil kabi ma'nolarni anglatadi; turkiylar eng qadimiy va yirik etnoslardan biridir. Xoqonlik hududi Sirdaryo va Orol bo'ylarigacha cho'zilgan, eng kuchaygan paytda esa Oxota dengizidan Qrimgacha, Sibirdan Hindistongacha bo'lgan yerlarni egallagan.",
        "## Eftaliylarning tugatilishi",
        "Turk xoqonligi eftaliylarga qarshi sosoniylar hukmdori Xusrav I Anushervon bilan harbiy ittifoq tuzdi; ittifoq Eron shohining turk xoqoni Istamiga kuyov bo'lishi bilan mustahkamlandi. Turklarning g'arbga yurishlariga \"Yabg'u xoqon\" unvonli Istami boshchilik qilgan. Eftaliylar shimolni himoya qilish bilan band bo'lgan paytda sosoniylar janubdagi Toxariston va Chag'oniyonni tortib oldi. Ikki tomondan zarba yegan Eftaliylar davlati parchalanib, Amudaryoning janubiy qirg'oqlarigacha bo'lgan viloyatlar Eronga, o'ng sohili bo'ylab Kaspiygacha bo'lgan yerlar Turk xoqonligiga o'tdi.",
        "## Xoqonlikning bo'linishi",
        "Yirik qabila va ittifoqlar markaziy hokimiyatga bo'ysunmaslikka, joylardagi hokimlar mustaqil bo'lishga intilgan; bo'ysundirilgan yerlarni mahalliy hokimlar orqali boshqarish xoqonlikni zaiflashtirgan. Vizantiya, Xitoy va Eron bilan doimiy raqobat ham ahvolni og'irlashtirdi. Natijada VI asrning 80-yillari oxirida Turk xoqonligi Sharqiy va G'arbiy xoqonliklarga bo'lindi. Yettisuv, Sharqiy Turkiston, Sirdaryo va Amudaryo havzalari G'arbiy xoqonlikka, Janubiy Sibir, Urxun havzasi (Mo'g'uliston) va Shimoliy Xitoy Sharqiy xoqonlikka qaragan.",
        "## Boshqaruv",
        "Xoqonlik o'z mafkurasiga ko'ra \"el\" deb atalgan, \"mangu el\", \"Tangri el\", \"turk eli\" kabi iboralar shakllangan. El va xoqon hokimiyati Tangri tomonidan Bumin mansub Ashina xonadoniga berilgan, deb ishonilgan, shuning uchun bu xonadon hokimiyati ilohiylashtirilgan; hukmdor ishonchni oqlamasa, Tangri bergan hokimiyat qaytarib olinadi, deb tushunilgan. Xoqonlik asosini turkiy qabilalar ittifoqi tashkil etgan va uni xoqon boshqargan. O'n ming suvoriyga ega tuman boshi \"shod\" deyilgan, o'n o'q budun yoki elning hokimi \"yabg'u\" (\"jabg'u\") deb atalib, bu darajaga faqat xoqon urug'ining qarindoshlari ko'tarilgan. Ko'chmanchi chorvador aholi \"budun\" yoki \"qora budun\" deyilgan.",
        "## Qonunlar va e'tiqodlar",
        "Davlat faqat urf-odat bilan emas, yozma qonunlar bilan ham boshqarilgan: Samarqanddagi ibodatxonada saqlangan \"Turk qonunnomasi\"dan jazo berishda foydalanilgan. Sug'dda oldi-sotdi va nikoh shartnomalari guvohlar oldida yozilib, muhr bilan tasdiqlangan. Xoqonlikning mafkuraviy asosi shomonlik — ajdodlar, Osmon (Tangri) va yer-suvga sig'inish edi; qadimgi turklar o'z dinini \"qam\" deb atagan. Tangrichilikka ko'ra Tangri — moviy Osmon sohibi, shuning uchun ko'k rang ilohiy buyuklik ramzi hisoblangan, to'rt tomoni teng salb — \"adji\" diniy ramz bo'lgan. Zardushtiylik, moniylik, nasroniylik va buddaviylik ham tarqalgan; Quva va Ajinatepadan Budda haykallari topilgan, Ajinatepa Buddasining bo'yi 12 metr. Turkiylarda bo'ri ilohiylashtirilib, nishonlarda tasvirlangan. Ular o'limni bir hayotdan boshqasiga o'tish deb bilib, marhumni kiyim va buyumlari bilan dafn etgan.",
    ],
    10: [
        "## G'arbiy xoqonlikning yuksalishi",
        "G'arbiy xoqonlik ijtimoiy, iqtisodiy va madaniy jihatdan Sharqiy xoqonlikdan keskin farq qilgan: aholisining katta qismi o'troq dehqonchilik, hunarmandchilik va savdo bilan shug'ullangan. VII asrning birinchi choragida xoqonlik taraqqiy etdi. Xoqon To'n yabg'u davrida boshqaruv isloh qilinib, viloyat hokimlarini markaz bilan bog'lash va nazorat qilish uchun mahalliy hukmdorlarga \"yabg'u\" unvoni berildi. Xoqon o'z noiblari — tudunlar orqali hokimliklarni nazorat qilgan, \"o'nlik\" tizimi joriy etilgan, vassal hokimliklarda qarorgohlar qurilgan. Suyab (Oq Beshim), Beshbaliq (Turfan), Ek-tog' kabi shaharlar qarorgoh vazifasini bajargan, barcha lavozim egalari harbiy unvonga ega bo'lishi shart edi.",
        "## Mahalliy hukmdorlar",
        "Markaz asosan tinchlik, chegaralar, soliq, savdo va diplomatiya bilan shug'ullanib, bo'ysundirilgan yerlarga ma'lum erkinlik bergan. Shuning uchun Farg'ona, Sug'd, Choch, Toxariston, Xorazm va boshqa mulklarni mahalliy sulolalar boshqargan va faqat boj to'lab, mustaqilligini saqlagan. Oliy hukmdor Sug'd va Farg'onada \"ixshid\", Toxaristonda \"malikshoh\", Xorazmda \"xorazmshoh\", Keshda \"ixrid\", Buxoroda \"xudot\", Ustrushonada \"afshin\", Chochda \"tudun\" deb atalgan. Sug'dga Panjikentdan Karmanagacha bo'lgan yerlar kirgan, Buxoro VII asrdan mustaqil mulklar ittifoqi bo'lgan; Sug'd hokimlari ba'zan Choch va Xorazm bilan birlashib, qurultoy o'tkazgan. Farg'ona bu ittifoqqa kirmagan alohida davlat edi.",
        "## Xo'jalik va savdo",
        "Xitoy manbalariga ko'ra, turklarda doimiy manzil bo'lmasa ham, har biriga ajratilgan yer bo'lgan va unda donli ekinlar ekilgan, bog'larga katta e'tibor berilgan. Shaharlarda kulolchilik, to'qimachilik, sarrojlik, misgarlik, chilangarlik, temirchilik va zargarlik rivojlangan. Farg'ona va Sug'dda oltin, temir, mis, Iloqda qo'rg'oshin, kumush va oltin, Shahrisabzda tosh va tuz qazib olingan. Savdogarlar orasida sug'diylar mavqeyi baland edi. VII asrning birinchi yarmida Xitoy bilan iqtisodiy aloqalar faollashib, u yerga to'qqiz marta savdo elchiligi yuborildi; bir yilning o'zida Buxoro, Samarqand, Ishtixon va Ustrushonadan katta birlashgan karvon Xitoyga yetib borgan.",
        "## Yozuv va madaniyat",
        "Turk-runiy (Urxun-Yenisey) yozuvi, Kultegin bitiklari, Bilga xoqon yodnomasi turk yozma madaniyatining qadimiyligini ko'rsatadi. Turonda turkiy yozuv bilan birga sug'd va xorazm yozuvlari ham ishlatilgan, sug'd yozuvi chapdan o'ngga yozilgan. Mahmud Qoshg'ariy \"Devonu lug'otit-turk\" (XI asr) asarida shaharlarda sug'd-turk ikki tilliligi odat bo'lganini qayd etgan. O'sha davrda ham Navro'z keng nishonlangan. Bolalar 5 yoshdan savod va hisobga o'qitilgan, balog'atga yetgach, savdo ishlarini o'rganish uchun boshqa mamlakatlarga yuborilgan.",
        "## Abruy qo'zg'oloni va qonunlar",
        "Xoqonlik davrida dehqonlar yerlarni egallab, zulm kuchaydi: yeridan ajralgan kashovarzlar qaram kadivarlarga aylandi. Bunga qarshi Buxoroda xoqon xonadoniga mansub Abruy boshchiligida qo'zg'olon ko'tarildi. Mulkdor dehqonlar va boy savdogarlar Taroz atrofiga qochib, turk xoqonidan yordam so'radi; xoqon Qoracho'rin o'g'li Sheri Kishvar (El Arslon) boshchiligida qo'shin yubordi, Abruy o'ldirilib, qo'zg'olon bostirildi va kadivarlar xo'jayinlariga qaytarildi. Narshaxiyning \"Buxoro tarixi\"ga ko'ra, Sheri Kishvar Buxoro shahristonini qurib, yigirma yil podsholik qilgan. Xoqonlikda jinoyatga qarshi qonunlar bo'lgan: davlatga qarshi jinoyat va qasddan odam o'ldirish uchun o'lim jazosi, o'g'rilik uchun qo'l yoki oyoq kesish, boshqa zarar uchun o'n barobar tovon belgilangan.",
    ],
}

TOPICS = [
    topic(8, "Turk xoqonligi", TEXT[8], [
        tf("Turk xoqonligining asoschisi Bumin bo'lgan.", "T", "Xoqonlik markazi Oltoy edi."),
        tf("Turk xoqonligi VII asr oxirida ikkiga bo'lingan.", "F", "U VI asrning 80-yillari oxirida bo'lingan."),
        tf("Turk xoqonligi eftaliylarga qarshi sosoniylar bilan ittifoq tuzgan.", "T", "Xusrav I Anushervon bilan."),
        tf("Bumin xoqon 30 yil hukmronlik qilgan.", "N", "Buminning hukmronlik muddati aytilmagan."),
        mcq("O'n ming suvoriyga ega tuman boshi qanday atalgan?", ["Shod", "Yabg'u", "Tudun", "Ixshid"], "Shod."),
        mcq("Turkiylarda hokimiyat qaysi xonadonga Tangri tomonidan berilgan deb ishonilgan?", ["Ashina", "Afrig'", "Eftalon", "Somon"], "Ashina xonadoniga."),
        mcq("Qadimgi turklar o'z dinini qanday atagan?", ["Qam", "Adji", "Budun", "El"], "\"Qam\"."),
        mcq("Ajinatepa Budda haykalining bo'yi qancha?", ["12 metr", "25 metr", "5 metr", "40 metr"], "12 metr."),
    ], terms=[
        ("Xoqon", "turk davlati oliy hukmdori"),
        ("Yabg'u (jabg'u)", "o'n o'q budun yoki el hokimi"),
        ("Shod", "o'n ming suvoriyli tuman boshi"),
        ("Budun", "ko'chmanchi chorvador aholi, xalq"),
        ("Tangrichilik", "Osmon — Tangriga sig'inish"),
    ], dates=[
        ("VI asr o'rtasi", "Turk xoqonligi tashkil topdi"),
        ("VI asr 80-yillari oxiri", "xoqonlik Sharqiy va G'arbiyga bo'lindi"),
    ], people=[
        ("Bumin", "Turk xoqonligi asoschisi"),
        ("Istami", "g'arbga yurishlarga boshchilik qilgan yabg'u xoqon"),
        ("Xusrav I Anushervon", "sosoniylar shohi"),
    ]),

    topic(10, "G'arbiy Turk xoqonligi", TEXT[10], [
        tf("G'arbiy xoqonlik aholisining katta qismi o'troq hayot kechirgan.", "T", "Dehqonchilik, hunarmandchilik va savdo bilan shug'ullangan."),
        tf("Farg'ona Sug'd siyosiy ittifoqiga kirgan.", "F", "Farg'ona alohida mustaqil davlat bo'lgan."),
        tf("Abruy qo'zg'oloni Buxoroda bo'lgan.", "T", "Uni Sheri Kishvar bostirgan."),
        tf("To'n yabg'u Samarqandda tug'ilgan.", "N", "Uning tug'ilgan joyi aytilmagan."),
        mcq("Sug'd va Farg'onada oliy hukmdor qanday atalgan?", ["Ixshid", "Xudot", "Afshin", "Ixrid"], "Ixshid."),
        mcq("Buxoro hukmdori qanday atalgan?", ["Xudot", "Ixshid", "Tudun", "Malikshoh"], "Xudot."),
        mcq("Abruy qo'zg'olonini bostirgan sarkarda kim?", ["Sheri Kishvar", "Istami", "Bumin", "To'n yabg'u"], "Qoracho'rin o'g'li Sheri Kishvar (El Arslon)."),
        mcq("VII asrning birinchi yarmida Xitoyga necha marta savdo elchiligi yuborilgan?", ["To'qqiz", "Uch", "O'n ikki", "Bir"], "To'qqiz marta."),
    ], terms=[
        ("Tudun", "xoqon noibi; Chochda hukmdor unvoni"),
        ("Ixshid", "Sug'd va Farg'ona hukmdori"),
        ("Afshin", "Ustrushona hukmdori"),
        ("Qurultoy", "hokimlar kengashi"),
    ], dates=[
        ("VII asr birinchi choragi", "G'arbiy xoqonlik yuksalishi, To'n yabg'u islohotlari"),
        ("XI asr", "\"Devonu lug'otit-turk\" yozildi"),
    ], people=[
        ("To'n yabg'u", "G'arbiy Turk xoqoni, islohotchi"),
        ("Abruy", "Buxorodagi qo'zg'olon rahbari"),
        ("Sheri Kishvar", "Buxoro shahristonini qurgan hukmdor"),
        ("Narshaxiy", "\"Buxoro tarixi\" muallifi"),
    ]),
]
