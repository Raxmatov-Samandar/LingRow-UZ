"""7-sinf «O'zbekiston tarixi» (2022) — 28–31-mavzular (g'aznaviylar, qoraxoniylar). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "X–XIII asr boshlari"

TEXT = {
    28: [
        "## G'aznaviylar davlatining tashkil topishi",
        "Somoniylar zaiflashgan og'ir davrda turk hojiblaridan iborat saroy qo'shinining nufuzi keskin oshdi; iqtidorli lashkarboshilar \"hojib ul-hujob\" kabi oliy mansablarga tayinlanib, ayrim viloyatlarni boshqarish huquqini ham oldi. 962–963-yillarda G'azna viloyatini noib va lashkar amiri sifatida Alptegin boshqardi va G'azna hamda Kobulni mustaqil idora etishga intildi. Shu tariqa G'aznaviylar davlati vujudga keldi, sulola nomi poytaxt G'azna shahridan olingan. G'azna — Afg'onistonning janubi-sharqidagi, metallsozlikning qadimiy markazlaridan biri bo'lgan shahar.",
        "## Sabuktegin va Mahmud G'aznaviy",
        "Sabuktegin asli Sirdaryo bo'yidagi barsxon turkiy qabilasidan bo'lib, yoshligida asir olinib qul qilib sotilgan, Alptegin uni o'z qaramog'iga olgan. U G'aznani somoniylar noibi sifatida boshqargan, ammo amalda mustaqil hokimdek ish yuritgan; somoniylarga yordam bergani uchun \"Nosiriddin ad-davla\" (\"Davlat va din himoyachisi\") nomini olgan. G'aznaviylarning nufuzi Sabuktegin davrida (977–997) ortdi. Uning o'g'li Mahmud G'aznaviy Xurosonni somoniylardan ajratib oldi va davlat Sharqning eng qudratli davlatlaridan biriga aylandi. Bag'dod xalifasi unga \"Yamin ud-davla va amin ul-milla\" unvoni hamda Xuroson hokimligiga yorliq, bayroq va nog'ora yubordi.",
        "## Harbiy yurishlar",
        "1006–1008-yillarda Xurosonga bostirib kirgan qoraxoniylarni Mahmud haydab chiqardi. 1017-yilda kuyovi xorazmshoh Ma'mun ibn Ma'munga suiqasd uyushtirilgach, u Xorazmga yurib, Hazorasp yonida Xorazm qo'shinini yengdi. Xorazmdan boyliklar bilan birga olimlar ham G'aznaga ko'chirildi, ular orasida Abu Rayhon Beruniy bor edi; Xorazmga sobiq bosh hojib Oltuntosh noib qilindi. Mahmud Chag'oniyon, Qabodiyon, Xuttalon, Erondagi Ray va Jilob yerlarini ham qo'shib oldi va 1030-yilda vafot etdi. Ray malikasi Sayida Xotun Mahmudning do'q-po'pisasiga dadil javob qaytargani uchun sulton uning hayotligida Rayga hujum qilmagan, Rayni faqat 1029-yilda egallagan.",
        "## Madaniyat",
        "Mahmud o'ljalarni ko'pincha obodonchilikka sarflagan: G'aznada ilk davlat madrasasini ochib, unga noyob qo'lyozmalar to'plagan, jome masjid va ulkan suv to'g'oni qurdirgan. Beruniy G'aznada hashamatli saroy, madrasa va bozorlar ko'pligini qayd etgan. Sultonning o'zi turkiy, arab va fors tillarini bilgan; saroyida Farruxiy, Sanoiy, Unsuriy, Manuchehriy, Utbiy, Gardiziy, Bayhaqiy kabi shoir va tarixchilar ijod qilgan. Beruniy sulton vafotidan keyin ham 1048-yilgacha G'aznada yashab, rasadxona ochgan. Firdavsiy taxallusini shoir Abul Qosimga sulton bergan, keyin ular orasida nizo chiqqan. Mahmud Ibn Sinoni ham saroyiga jalb qilmoqchi bo'lgan, ammo olim Xorazmdan chiqib ketgan.",
        "## Boshqaruv",
        "Boshqaruv markazida dargoh va devonlar turgan. Hojiblikning ulug' hojib, saroy hojibi, navbatchi hojib, hojib-jomador kabi shakllari bo'lib, ulug' hojib mamlakatda katta mavqega ega edi. Dargohda sipohdor, davotdor, pardador, martabador, xazinachi kabi mansablar bo'lgan. Manbalarda 5 ta devon — vazir, harbiy ishlar, elchilik, moliya va xat-xabar devonlari uchraydi. Viloyat boshlig'i voliy, viloyat ishlarini yurituvchi amid, shahar boshlig'i rais deyilgan. Bosh qo'mondon — sipohsolor bo'lib, Mahmud bu mansabga ukasi Muhammad Yusufni tayinlagan; yuqori lashkarboshilar salor, o'rtalari sarhang deyilgan, qo'shinda harbiy kemalar ham bo'lgan.",
    ],
    30: [
        "## Qoraxoniylarning kuchayishi",
        "X asrning ikkinchi yarmida ichki nizolar va taxt kurashlari Somoniylar davlatini zaiflashtirdi. Bundan Yettisuv va Qoshg'ardagi qarluq, chig'il, yag'mo kabi turkiy qabilalar foydalanib, kuchli davlat tuzdi. Isfijob hokimi Bilgakul o'zini xoqon deb e'lon qilgan; uning \"qora\" laqabi bo'lgani uchun tarixchilar sulola nomi \"qoraxon\"dan kelib chiqqan deb taxmin qiladi. Sotuq Bug'roxon davrida sulola islomni qabul qilgan. Qoraxoniylar Tyan-Shan va Yettisuvni egallagach, Farg'ona va Isfijobni, so'ng Samarqand va Buxoroni oldi. X asr oxirida Somoniylar davlati o'rnida ikki davlat: Qoshg'ardan Amudaryogacha — Qoraxoniylar, Shimoliy Hindistondan Kaspiy janubigacha — G'aznaviylar davlati vujudga keldi. 1005-yildan Buxoro, Samarqand va Amudaryogacha bo'lgan yerlar qoraxoniylarga o'tdi va ularning Turondagi hukmronligi 200 yilga yaqin davom etdi.",
        "## G'aznaviylar bilan munosabat",
        "Davlat Cherchen daryosidan Xorazmgacha bo'lgan hududni boshqargan, siyosiy markazlari Bolosog'un va Qoshg'ar edi; Buxoro, Samarqand, Chag'oniyon, Farg'ona esa viloyat (mulk) o'rnida bo'lgan. Qoraxoniylar g'aznaviylar bilan elchilik aloqalarini o'rnatgan, ammo keyin ularning yerlariga bir necha bor hujum qilgan. 1008-yilda Mahmud G'aznaviy 500 ta jangovar fil bilan qoraxoniylar qo'shinini yakson qildi va ular Xurosonga boshqa yurish qilmadi; Termiz, Qabodiyon, Xuttalon g'aznaviylarda qoldi.",
        "## Boshqaruv",
        "Davlatni \"qoraxon\" unvonli buyuk xon boshqargan, taxtga og'a-inichilik udumi bo'yicha sulolaning eng yoshi ulug' kishisi o'tirgan; xonlar tavg'achxon, arslonxon, bug'roxon kabi unvonlar bilan ham ulug'langan. Qoraxoniylar viloyatlarni sulola a'zolariga bo'lib berish — mulkchilik tartibini joriy qildi, bu markazlashgan tizimga zarba bo'ldi. Viloyatlarni takinlar (teginlar) boshqargan; \"tegin\" avval xoqon vorisi, keyin lashkarboshi unvoni bo'lgan. XI asrning uchinchi choragida davlat g'arbiy (Samarqand, Buxoro, Xuttalon, Chag'oniyon) va sharqiy (Yettisuv, Sharqiy Turkiston) xoqonliklarga bo'lindi. G'arbiy xoqonlikda somoniylar davridagi devonlar saqlangan. Hojiblar hukmdor va hokimlarning eng yaqin maslahatchilari hisoblangan; Yusuf Xos Hojib va Mahmud Qoshg'ariyga \"xos hojib\" unvoni berilgan. Dargohda mehmonlarni qabul qilish xizmati boshlig'i \"biruk\", xazinachi \"ag'ichi\" deyilgan, qo'shinda chovush, haylboshi, yuzboshi, mingboshi mansablari bo'lgan.",
        "## Xo'jalik",
        "Sug'orish tizimlari ta'mirlanib, yer osti va usti quvurlari, kanallar, suv omborlari qurilgani Buxoro, Samarqand, Farg'ona va Toshkent viloyatlarida dehqonchilikni yuksaltirdi. Qoramozor, Farg'ona, Nurota tog'lari, Buxoro va Ustrushonadagi oltin, kumush, mis, temir, qo'rg'oshin, simob, feruza, neft va marmar konlarida ko'p odamlar ishlagan. Temirchilik, kulolchilik, shishasozlik, zargarlik, to'qimachilik, ko'nchilik kabi o'ttizdan ortiq soha rivojlangan; imoratlarga rangli deraza oynalari o'rnatilgan. Sharqiy Turkistondan Xorazmgacha bo'lgan hududning birlashishi savdoga qulaylik yaratdi.",
        "## Madaniyat",
        "Ibrohim Nasr 1066-yilda Samarqanddagi shifoxonaga ikki karvonsaroyni vaqf qilib, daromadini bemorlar, dori-darmon va tabiblarga sarflattirgan. Buxoroda Minorai kalon, Surxondaryoda Jarqo'rg'on minorasi, Vobkentda masjid va minora, O'zgandda maqbaralar, Samarqandda madrasalar qurilgan; Raboti Malik karvonsaroyi ham shu davrga mansub. XI asrda Mahmud Qoshg'ariy \"Devonu lug'otit-turk\" asarini yozdi; unda muallif chizgan doira shaklidagi dunyo xaritasi bor. Bolosog'unda tug'ilgan Yusuf Xos Hojib \"Qutadg'u bilig\" asarini Qoshg'arda tugatib, Tavg'achxonga taqdim etgan; asarda elchilarga qo'yiladigan talablar — bilim, jasorat, astronomiya va matematikani bilish kabilar sanab o'tilgan.",
    ],
}

TOPICS = [
    topic(28, "G'aznaviylar", TEXT[28], [
        tf("G'aznaviylar sulolasi nomi G'azna shahridan olingan.", "T", "Shunday."),
        tf("Sabuktegin somoniylar xonadoniga mansub shahzoda bo'lgan.", "F", "U asir olinib qul qilib sotilgan, Alptegin uni qaramog'iga olgan."),
        tf("Beruniy 1017-yildan keyin G'aznaga keltirilgan.", "T", "Xorazmga yurishdan so'ng."),
        tf("Mahmud G'aznaviy G'aznada 20 ta madrasa qurdirgan.", "N", "Matnda faqat ilk davlat madrasasi tilga olinadi."),
        mcq("Mahmud G'aznaviy qachon vafot etgan?", ["1030-yilda", "1017-yilda", "1048-yilda", "997-yilda"], "1030-yilda."),
        mcq("G'aznaviylar qo'shinining bosh qo'mondoni qanday atalgan?", ["Sipohsolor", "Sarhang", "Amid", "Rais"], "Sipohsolor."),
        mcq("Mahmud Xorazm qo'shinini qayerda yengdi?", ["Hazorasp yonida", "Talas bo'yida", "Ray yaqinida", "Termizda"], "Hazorasp yonida."),
        mcq("Mahmud hayotligida hujum qilmagan Ray malikasi kim?", ["Sayida Xotun", "Bilqis", "Tumaris", "To'markaxotun"], "Sayida Xotun."),
    ], terms=[
        ("Sipohsolor", "bosh qo'mondon"),
        ("Voliy", "viloyat boshlig'i"),
        ("Amid", "viloyat boshqaruv ishlarini yurituvchi"),
        ("Xutba", "juma namozida hukmdor nomini aytib duo qilish"),
    ], dates=[
        ("962–963", "Alptegin G'aznani boshqardi"),
        ("977–997", "Sabuktegin davri"),
        ("1017-yil", "Mahmud Xorazmni egalladi"),
        ("1030-yil", "Mahmud G'aznaviy vafoti"),
    ], people=[
        ("Alptegin", "G'aznaviylar davlatiga asos solgan sarkarda"),
        ("Sabuktegin", "G'azna hokimi"),
        ("Mahmud G'aznaviy", "G'aznaviylarning eng qudratli hukmdori"),
        ("Oltuntosh", "Xorazm noibi"),
    ]),

    topic(30, "Qoraxoniylar", TEXT[30], [
        tf("Qoraxoniylar Sotuq Bug'roxon davrida islomni qabul qilgan.", "T", "Shunday."),
        tf("1008-yilda qoraxoniylar G'aznaviylarni yengib, Xurosonni egallagan.", "F", "1008-yilda Mahmud G'aznaviy qoraxoniylarni yakson qilgan."),
        tf("Qoraxoniylarda viloyatlarni takinlar boshqargan.", "T", "Shunday."),
        tf("Mahmud Qoshg'ariy Bolosog'unda tug'ilgan.", "N", "Bolosog'unda Yusuf Xos Hojib tug'ilgan; Qoshg'ariyning tug'ilgan joyi aytilmagan."),
        mcq("\"Qutadg'u bilig\" asarining muallifi kim?", ["Yusuf Xos Hojib", "Mahmud Qoshg'ariy", "Narshaxiy", "Beruniy"], "Yusuf Xos Hojib."),
        mcq("Qoraxoniylarda taxt qaysi udum bo'yicha o'tgan?", ["Og'a-inichilik", "Otadan to'ng'ich o'g'ilga", "Saylov orqali", "Xalifa tayinlashi bilan"], "Og'a-inichilik udumi bo'yicha."),
        mcq("Qoraxoniylar davriga mansub Buxorodagi mashhur inshoot qaysi?", ["Minorai kalon", "Somoniylar maqbarasi", "Registon madrasalari", "Ark"], "Minorai kalon."),
        mcq("Qoraxoniylar davlati qachon ikki xoqonlikka bo'lingan?", ["XI asrning uchinchi choragida", "X asr boshida", "XII asr oxirida", "IX asr o'rtasida"], "XI asrning uchinchi choragida."),
    ], terms=[
        ("Qoraxon", "qoraxoniylar buyuk xoni unvoni"),
        ("Takin (tegin)", "viloyat hokimi; avval xoqon vorisi"),
        ("Biruk", "mehmonlarni qabul qilish xizmati boshlig'i"),
        ("Ag'ichi", "xazinachi"),
    ], dates=[
        ("X asr oxiri", "Somoniylar o'rnida Qoraxoniylar va G'aznaviylar"),
        ("1008-yil", "Mahmud G'aznaviy qoraxoniylarni yengdi"),
        ("1066-yil", "Ibrohim Nasr shifoxonaga vaqf qildi"),
        ("XI asr", "\"Devonu lug'otit-turk\" yozildi"),
    ], people=[
        ("Bilgakul", "Isfijob hokimi"),
        ("Sotuq Bug'roxon", "islomni qabul qilgan qoraxoniy hukmdor"),
        ("Ibrohim Nasr", "qoraxoniy hukmdor"),
        ("Yusuf Xos Hojib", "\"Qutadg'u bilig\" muallifi"),
        ("Mahmud Qoshg'ariy", "\"Devonu lug'otit-turk\" muallifi"),
    ]),
]
