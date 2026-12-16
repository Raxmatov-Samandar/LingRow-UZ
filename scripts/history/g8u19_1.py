"""8-sinf «O'zbekiston tarixi» (2019, U. Jo'rayev va b.) — 1–4-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi "Rossiyaning sharqqa kengayishi Shayboniyxon yurishini tezlatdi" degan fikr XVI asr boshi uchun
asossiz (Rossiya bu hududlarga ancha keyin yetib kelgan) — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. XV asr oxiri – XVI asr boshlarida Movarounnahr va Xurosondagi siyosiy vaziyat"

TEXT = {
    1: [
        "## Dashti Qipchoq",
        "XI asrdan boshlab arab va fors manbalarida \"Dashti Qipchoq\" nomi uchraydi: bu Sirdaryoning yuqori oqimi va G'arbiy Tyanshandan Dneprning quyi oqimigacha cho'zilgan ulkan dashtlar. Ural (Yoyiq) daryosi uni sharqiy va g'arbiy qismlarga ajratgan. Rus manbalarida bu yerlar \"Poloveslar yeri\", Vizantiya manbalarida aholisi \"kumanlar\", Sharq manbalarida esa \"qipchoqlar\" deb atalgan. Sharqiy Dashti Qipchoq aholisi o'zbeklar deb atalgan. 1240-yillarda Jo'jixonning o'g'li Botuxon Oltin O'rdaga asos soldi; uluslar bo'linganda Sharqiy Dashti Qipchoq Jo'jining o'g'li Shaybonga tegdi.",
        "## O'zbek ulusi davlati",
        "Vaqt o'tib Shaybon ulusida markaziy hokimiyat zaiflashdi, ayniqsa 1425-yilda hukmdor Davlatshayx vafot etgach, taxt uchun kurash kuchaydi. Shunda uning yosh, ammo qobiliyatli sarkarda o'g'li Abulxayrxon maydonga chiqdi. Nizolardan charchagan qabilalar va ruhoniylarning qo'llab-quvvatlashi bilan u 1428-yilda \"O'zbek ulusi\" davlatiga asos soldi; poytaxt dastlab G'arbiy Sibirdagi Tura shahri edi. 1446-yilda u Sirdaryoning o'rta oqimidagi Sig'noq, Oqqo'rg'on, O'zgan, Suzoq shaharlarini egallab, poytaxtni Sig'noqqa ko'chirdi. 1451-yilda temuriy Abu Said Mirzoga Samarqand taxtini olishda yordam berdi; minnatdorlik belgisi sifatida Abu Said Ulug'bekning qizi Robiya Sultonbegimni unga nikohlab berdi. 1468-yilda Abulxayrxon vafot etgach, davlat parchalandi, uning qarindoshlari qirg'in qilindi.",
        "## Muhammad Shayboniy",
        "Omon qolganlar orasida Abulxayrxonning nabiralari — aka-uka Muhammad Shayboniy va Mahmud Sulton bor edi. 1451-yilda tug'ilgan Shayboniyning otasi Shohbudog' Sulton erta vafot etgani uchun bobosi ularning tarbiyasiga alohida e'tibor bergan. Qochqinlik yillarida aka-uka Turkiston va Buxoroda panoh topdi; Shayboniy Buxoro madrasalarida o'qidi va iste'dodli shoir sifatida tanildi. U yaxshi o'qitilgan yollanma qo'shin tuzib, haq evaziga temuriy shahzodalar va Mo'g'uliston xonlariga harbiy yordam ko'rsatdi — bu unga temuriylar davlatidagi vaziyatni yaxshi o'rganish imkonini berdi. XV asrning 80-yillarida u tarqoq qabilalarni birlashtirib, bobosi davlatini tikladi va Sirdaryo bo'yidagi qo'rg'onlarni egalladi; ular Movarounnahrga yurish uchun tayanch bo'ldi.",
    ],
    2: [
        "## Movarounnahrda temuriylar kurashi",
        "Shohrux davrida temuriylar saltanati amalda ikki davlatga — poytaxti Hirot bo'lgan Xuroson va poytaxti Samarqand bo'lgan Movarounnahrga bo'lingan edi. Ulug'bek o'limidan keyin taxt uchun kurash kuchaydi va 1451-yilda Mironshohning nabirasi Abu Said Mirzo Abulxayrxon yordamida g'olib chiqdi. 1458-yilda u Xurosonni ham egallab, saltanatni vaqtincha birlashtirdi. 1469-yilda Abu Said oqqo'yunlilarga qarshi kurashda halok bo'lgach, Movarounnahr uning o'g'illari o'rtasida uch qismga bo'lindi: Samarqandda Sulton Ahmad, Farg'onada Umarshayx Mirzo, Hisor, Xuttalon va Badaxshonda Sulton Mahmud hukmronlik qildi. Sulton Ahmad davrida aholi nisbatan tinch yashadi.",
        "## Samarqand uchun kurash",
        "Sulton Ahmaddan keyin taxtni Sulton Mahmud, 1495-yilda esa uning o'g'li Boysung'ur Mirzo egalladi. Kurashga Farg'ona hokimi yosh Bobur ham qo'shildi. 1497-yilda u Samarqandni qamal qildi; Boysung'ur Shayboniyxondan yordam so'radi. Shayboniy kelgan bo'lsa-da, Boysung'ur uni shaharga kiritmadi va xafa bo'lgan Shayboniy Turkistonga qaytib ketdi. Yetti oydan ortiq qamaldan so'ng Bobur Samarqandni egalladi. Ammo Farg'onada uning ukasi Jahongirni taxtga chiqarish uchun isyon ko'tarilgach, Bobur Andijonga qaytishga majbur bo'ldi va 1498-yilda Samarqandni Sulton Ali Mirzo egalladi. 1500-yilda aka-uka Bobur va Jahongir o'rtasida sulh tuzildi: Sirdaryoning shimoli Axsi bilan Jahongirga, janubi Andijon bilan Boburga qoldi.",
        "## Xurosondagi ahvol",
        "Shohrux 1447-yilda vafot etgach, Xuroson o'n bir qismga bo'linib ketdi. 1469-yilda Abu Said halok bo'lgach, Umarshayx Mirzoning avlodi Sulton Husayn Boyqaro Hirot taxtini egalladi va qariyb 40 yil hukmronlik qildi. Uning davrida, Alisher Navoiyning xizmatlari tufayli ham, Xurosonda xo'jalik va madaniyat yuksaldi, Movarounnahrga nisbatan barqarorlik bo'ldi. Biroq saroydagi fitnalar natijasida Badiuzzamonning yosh o'g'li Mo'min Mirzoning qatl etilishi ota va o'g'il o'rtasida urushga olib keldi. 1506-yilda Husayn Boyqaro vafot etgach, Badiuzzamon va Muzaffar Husayn bir vaqtda hukmdor deb e'lon qilindi — bu qo'shhokimiyatchilik davlatni yanada zaiflashtirdi va Shayboniyxon uchun qulay sharoit yaratdi.",
    ],
    3: [
        "## Boburning siyosat maydoniga chiqishi",
        "Zahiriddin Muhammad Bobur 1483-yil 14-fevralda Andijonda tug'ildi; u Abu Said Mirzoning nabirasi edi. Otasi Umarshayx Mirzo Farg'ona hokimi bo'lib, ichki kurashlar natijasida uning qo'lida faqat Farg'ona, Xo'jand va O'ratepa qolgan edi. 1494-yilda otasi baxtsiz hodisada halok bo'lgach, 12 yoshli Bobur taxtga o'tirdi; davlat ishlarida unga ishonchli beklar va oqila onasi Qutlug' Nigorxonim yordam berdi. Boburning orzusi buyuk bobosi Amir Temur poytaxti — Samarqand taxtini egallash edi.",
        "## Samarqand uchun hal qiluvchi kurash",
        "Shayboniyxonning maqsadi temuriylar saltanatiga butunlay barham berish edi. Movarounnahr hukmdori Sulton Ali Mirzoning kaltabinligi tufayli Shayboniyxon 1500-yilda Samarqandni jangsiz egalladi va Sulton Ali Mirzoni qatl ettirdi. Shayxulislom Abulmakorim boshchiligidagi nufuzli kishilar Boburni yordamga chaqirdi va u 1500-yil kuzida Samarqandni ikkinchi marta egalladi. Bobur Hirot, Hisor, Qashqar hukmdorlaridan yordam so'radi, ammo Sulton Husayn ham, Qashqardagi tog'asi Sulton Mahmudxon ham kuch yubormadi. 1501-yilda olti oylik qamaldan so'ng Bobur Shayboniyxon taklif qilgan og'ir sulhga rozi bo'lib, Samarqandni tark etdi. Qizi Gulbadanbegim \"Humoyunnoma\"da Bobur Xudoga tavakkal qilib Badaxshon va Kobul tomon yo'l olganini yozgan.",
        "## Kobul davri",
        "1504-yilda Bobur Kobulda o'z hokimiyatini o'rnatdi va mustaqil davlat tuzishga kirishdi: intizomli qo'shin tuzdi, qurilish va obodonchilikka e'tibor berdi, ko'plab bog'lar, jumladan mashhur Bog'i Boburni yaratdi, Bolo Hisor qal'asini qarorgoh qildi. Sulton Husayn shayboniylarga qarshi birgalikda kurashish uchun temuriylarni kengashga chaqirganda Boburni ham taklif qildi, bu uning nufuzi yuqori bo'lganini ko'rsatadi. Ammo 1506-yilda Husayn Boyqaro vafot etdi, temuriyzodalar ittifoq tuza olmadi va saltanat butunlay barham topdi. Bobur tarixda buyuk shoir va Movarounnahrni saqlab qolish uchun so'nggigacha kurashgan sarkarda sifatida qoldi.",
    ],
    4: [
        "## Shayboniyxon nega kuchaydi",
        "Dashti Qipchoqdagi o'zbek qabilalarining boshliqlari Abulxayrxon vafotidan keyingi qirg'inlar takrorlanishini istamas edi va Shayboniyxonni tartib o'rnata oladigan shaxs deb bildi. Qabilalar unumdor yerlarda o'troq hayotga o'tishni ham orzu qilardi. Shayboniyxonning Movarounnahrdagi vaziyatni yaxshi bilishi nufuzini oshirdi. Temuriyzodalarning tinimsiz urushlaridan charchagan Movarounnahr zodagonlari va aholisining bir qismi ham undan tinchlik kutdi. Ruhoniylar ham uni qo'llab-quvvatladi.",
        "## Movarounnahr va Xurosonning egallanishi",
        "Shayboniyxon janglarda dushman qanotlarini aylanib o'tib, qurshab zarba berish usuli — \"to'lg'ama\"ni qo'llagan. 1500-yilda Samarqandni egallab, Shayboniylar davlatiga asos soldi, 1501-yilda shaharni uzil-kesil bo'ysundirdi. 1503-yilda Toshkent va Shohruxiya, 1504-yilda Farg'ona egallandi. Shayboniyxon qarindoshlarini viloyatlarga hokim qildi: amakilari Ko'chkunchi Sultonni Turkistonga, Suyunchxo'ja Sultonni Toshkentga, ukasi Mahmud Sultonni Buxoroga, amakivachchasi Jonibek Sultonni Axsi va Andijonga. Poytaxt Samarqand bo'ldi. 1505-yilda Xorazm, 1506-yilda Balx, 1507-yilda Hirot egallandi. Shu tariqa Movarounnahr, Xorazm va Xuroson bir markaz — Samarqand atrofida birlashtirildi.",
        "## Etnik jarayonlar",
        "Movarounnahr va Xorazmda o'zbek xalqi IX–XII asrlarda shakllangan, ammo XVI asrgacha bu nom bilan atalmagan. Shayboniylar kelgach, Dashti Qipchoqdagi o'zbek qabilalari Movarounnahr va Xorazmga ko'chib kela boshladi. Ular iqtisodiy va madaniy jihatdan rivojlangan mahalliy qardoshlari bilan yaqinlashib, ularning turmush tarzini qabul qildi va asta-sekin ular tarkibiga singib ketdi. Natijada \"o'zbek\" nomi butun xalqning etnik nomiga aylandi.",
        "## Marv jangi",
        "Bu davrda Eronda Shoh Ismoil Safaviy kuchli davlat tuzgan edi; uning chegaralari Xuroson va Usmoniylar bilan tutashardi. Safaviylarning Xurosonga tazyiqi kuchayib, urush muqarrar bo'ldi. 1510-yilda Marv yaqinidagi jangda Eron qo'shini g'olib chiqdi, Shayboniyxon va uning safdoshlari halok bo'ldi, Shoh Ismoil butun Xurosonni egalladi.",
    ],
}

TOPICS = [
    topic(1, "Dashti Qipchoqdagi siyosiy vaziyat", TEXT[1], [
        tf("Abulxayrxon 1428-yilda O'zbek ulusi davlatiga asos solgan.", "T", "Dastlabki poytaxti Tura shahri edi."),
        tf("Ural (Yoyiq) daryosi Dashti Qipchoqni sharqiy va g'arbiy qismlarga ajratgan.", "T", "Sharqiy qism aholisi o'zbeklar deb atalgan."),
        tf("Muhammad Shayboniy Abulxayrxonning o'g'li bo'lgan.", "F", "U Abulxayrxonning nabirasi, Shohbudog' Sultonning o'g'li edi."),
        tf("Abulxayrxon vafotidan keyin uning davlati yanada kuchaygan.", "F", "1468-yilda davlat parchalanib ketgan."),
        mcq("Abulxayrxon 1446-yilda poytaxtni qaysi shaharga ko'chirgan?", ["Sig'noq", "Tura", "Samarqand", "Saroy"], "Sirdaryoning o'rta oqimidagi Sig'noq."),
        mcq("Abu Said Mirzo Abulxayrxonga kimni nikohlab bergan?", ["Robiya Sultonbegim", "Gavharshod begim", "Qutlug' Nigorxonim", "Gulbadanbegim"], "Ulug'bekning qizi."),
        mcq("Rus manbalarida Dashti Qipchoq qanday atalgan?", ["Poloveslar yeri", "Kumanlar yurti", "Turon", "Mo'g'uliston"], "Vizantiyada aholisi kumanlar deb atalgan."),
        mcq("Muhammad Shayboniy qachon tug'ilgan?", ["1451-yil", "1428-yil", "1468-yil", "1483-yil"], "1451-yilda."),
    ], terms=[
        ("Dashti Qipchoq", "Sirdaryodan Dneprgacha cho'zilgan dashtlar"),
        ("Ulus", "xonlikka qarashli yer va el"),
        ("Yollanma qo'shin", "haq evaziga xizmat qiluvchi qo'shin"),
    ], dates=[
        ("1428-yil", "O'zbek ulusi davlati tuzildi"),
        ("1446-yil", "Sig'noq poytaxt bo'ldi"),
        ("1451-yil", "Shayboniy tug'ildi"),
        ("1468-yil", "O'zbek ulusi parchalandi"),
    ], people=[
        ("Abulxayrxon", "O'zbek ulusi asoschisi"),
        ("Muhammad Shayboniy", "Abulxayrxonning nabirasi"),
        ("Botuxon", "Oltin O'rda asoschisi"),
    ]),

    topic(2, "Movarounnahr va Xurosondagi siyosiy vaziyat", TEXT[2], [
        tf("Abu Said Mirzo 1458-yilda temuriylar saltanatini vaqtincha birlashtirgan.", "T", "Xurosonni ham egallagan."),
        tf("Abu Said Mirzo oqqo'yunlilarga qarshi kurashda halok bo'lgan.", "T", "1469-yilda."),
        tf("Bobur Samarqandni birinchi marta egallaganda uni 20 yil boshqargan.", "F", "Farg'onadagi isyon tufayli tez orada Andijonga qaytgan."),
        tf("1506-yilda Xurosonda yakkahokimlik mustahkamlangan.", "F", "Badiuzzamon va Muzaffar Husayn bir vaqtda hukmdor bo'lgan — qo'shhokimiyatchilik."),
        mcq("1469-yildan keyin Samarqandda kim hukmronlik qilgan?", ["Sulton Ahmad", "Umarshayx Mirzo", "Sulton Mahmud", "Bobur"], "Abu Saidning o'g'li."),
        mcq("Bobur Samarqandni qaysi yili birinchi marta egallagan?", ["1497", "1494", "1500", "1504"], "Yetti oylik qamaldan so'ng."),
        mcq("Shohrux vafotidan keyin Xuroson nechta qismga bo'lingan?", ["O'n bir", "Ikki", "Uch", "Yetti"], "O'n bir qismga."),
        mcq("Badiuzzamonning qatl etilgan o'g'li kim?", ["Mo'min Mirzo", "Muzaffar Husayn", "Boysung'ur", "Jahongir"], "Bu voqea ota-o'g'il urushiga olib kelgan."),
    ], terms=[
        ("Qo'shhokimiyatchilik", "bir vaqtda ikki hukmdorning boshqaruvi"),
        ("Oqqo'yunlilar", "turkman sulolasi"),
    ], dates=[
        ("1447-yil", "Shohrux vafot etdi"),
        ("1458-yil", "Abu Said saltanatni birlashtirdi"),
        ("1497-yil", "Bobur Samarqandni egalladi"),
        ("1506-yil", "Husayn Boyqaro vafot etdi"),
    ], people=[
        ("Abu Said Mirzo", "temuriy hukmdor"),
        ("Sulton Ahmad", "Samarqand hukmdori"),
        ("Badiuzzamon", "Husayn Boyqaroning o'g'li"),
    ]),

    topic(3, "Zahiriddin Muhammad Bobur va Muhammad Shayboniyxon munosabatlari", TEXT[3], [
        tf("Bobur 1483-yilda Andijonda tug'ilgan.", "T", "14-fevralda."),
        tf("Bobur 12 yoshida Farg'ona taxtiga o'tirgan.", "T", "1494-yilda."),
        tf("Shayboniyxon Samarqandni 1500-yilda uzoq qamal bilan egallagan.", "F", "U Samarqandni jangsiz egallagan."),
        tf("Sulton Husayn Boyqaro Samarqanddagi Boburga katta qo'shin yuborgan.", "F", "Hech qayerdan yordam kelmagan."),
        mcq("Bobur 1504-yilda qayerda hokimiyat o'rnatgan?", ["Kobulda", "Hirotda", "Andijonda", "Dehlida"], "Kobulda."),
        mcq("Bobur kimning nabirasi bo'lgan?", ["Abu Said Mirzo", "Husayn Boyqaro", "Ulug'bek", "Shohrux"], "Otasi Umarshayx Abu Saidning o'g'li edi."),
        mcq("\"Humoyunnoma\" asarining muallifi kim?", ["Gulbadanbegim", "Bobur", "Qutlug' Nigorxonim", "Xondamir"], "Boburning qizi."),
        mcq("Bobur Kobulda qaysi qal'ani qarorgoh qilgan?", ["Bolo Hisor", "Ko'ksaroy", "Ark", "Qal'ai Ixtiyoriddin"], "Bolo Hisor."),
    ], terms=[
        ("Sulh", "tinchlik shartnomasi"),
        ("Shayxulislom", "oliy diniy mansab egasi"),
    ], dates=[
        ("1483-yil 14-fevral", "Bobur tug'ildi"),
        ("1494-yil", "Bobur Farg'ona taxtiga o'tirdi"),
        ("1500-yil", "Shayboniyxon Samarqandni egalladi"),
        ("1501-yil", "Bobur Samarqandni tark etdi"),
        ("1504-yil", "Bobur Kobulda hokimiyat o'rnatdi"),
    ], people=[
        ("Zahiriddin Muhammad Bobur", "temuriy hukmdor, shoir"),
        ("Qutlug' Nigorxonim", "Boburning onasi"),
        ("Sulton Ali Mirzo", "Samarqand hukmdori"),
    ]),

    topic(4, "Movarounnahr va Xurosonda shayboniylar hukmronligining o'rnatilishi", TEXT[4], [
        tf("Shayboniylar davlatiga 1500-yilda asos solingan.", "T", "Samarqand egallangan yili."),
        tf("\"To'lg'ama\" — dushmanni qanotlardan aylanib o'tib qurshash usuli.", "T", "Shayboniyxon uni keng qo'llagan."),
        tf("Shayboniyxon davlatining poytaxti Hirot bo'lgan.", "F", "Poytaxt Samarqand edi."),
        tf("Marv jangida Shayboniyxon g'alaba qozongan.", "F", "1510-yilda Shoh Ismoil g'olib chiqqan, Shayboniyxon halok bo'lgan."),
        mcq("Xorazm qaysi yili egallangan?", ["1505", "1503", "1507", "1510"], "1505-yilda."),
        mcq("Hirot qaysi yili egallangan?", ["1507", "1505", "1501", "1504"], "1507-yilda."),
        mcq("Shayboniyxon Toshkentga kimni hokim qilgan?", ["Suyunchxo'ja Sulton", "Ko'chkunchi Sulton", "Jonibek Sulton", "Mahmud Sulton"], "Ko'chkunchi — Turkistonga, Mahmud — Buxoroga."),
        mcq("Shayboniyxonni yenggan Eron hukmdori kim?", ["Shoh Ismoil Safaviy", "Shoh Abbos", "Nodirshoh", "Uzun Hasan"], "1510-yil, Marv yaqinida."),
    ], terms=[
        ("To'lg'ama", "dushmanni qanotlardan qurshab zarba berish"),
        ("Safaviylar", "Eron sulolasi"),
        ("O'troq hayot", "bir joyda doimiy yashash"),
    ], dates=[
        ("1500-yil", "Shayboniylar davlatiga asos solindi"),
        ("1503-yil", "Toshkent egallandi"),
        ("1504-yil", "Farg'ona egallandi"),
        ("1505-yil", "Xorazm egallandi"),
        ("1507-yil", "Hirot egallandi"),
        ("1510-yil", "Marv jangi"),
    ], people=[
        ("Muhammad Shayboniyxon", "Shayboniylar davlati asoschisi"),
        ("Shoh Ismoil Safaviy", "Eron shohi"),
        ("Jonibek Sulton", "Shayboniyxonning amakivachchasi"),
    ]),
]
