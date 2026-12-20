"""11-sinf «Jahon tarixi» (2018) — 21–26-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Falastinni bo'lish rezolyutsiyasini BMT Bosh Assambleyasi 1947-yil 29-noyabrda qabul qilgan (darslikda Xavfsizlik Kengashi).
- Yosir Arofat 2004-yilda vafot etgan (darslikda 2006); Falastinni ozod qilish tashkiloti va FATH bitta tashkilot emas, FATH uning eng yirik qismi.
- Binyamin Netanyaxu 1996-yilgi saylovdan keyin bosh vazir bo'lgan (darslikda 1995).
- Saddam Husayn 2003-yil dekabrda qo'lga olingan, 2006-yil dekabrda qatl etilgan.
- Suriyadagi noroziliklar 2011-yil martda Dar'a shahrida boshlangan (darslikda «Dar'ya»); Suriyadan ketgan qochoqlar 2017-yilda 5 millionga yaqin edi.
- Misrda Husni Muborak keng xalq namoyishlari bosimida ketgan (darslikda faqat «fundamentalistlar bosimi»); 2017-yil Sinay hujumida 300 dan ortiq odam o'lgan (darslikda 235).
- Afg'onistonda 2021-yilda tolibonlar hokimiyatga qaytgan, Suriyada 2024-yil dekabrda Asad hokimiyati qulagan — darslikdan keyingi voqealar.
- Janubiy Afrikada aparteidning tugashi (1994) va Janubiy Sudan mustaqilligi (2011) qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. 1991–2017-yillarda dunyo mamlakatlari"

TEXT = {
    21: [
        "## Islohotga urinish",
        "1979-yilgi inqilobdan keyin Eronda diniy rahbarlar hokimiyatni qo'lga oldi. 1990-yillarda iqtisodiyot biroz barqarorlashdi. 1997-yilda islohotchi Muhammad Hotamiy prezident etib saylandi. U demokratik o'zgarishlar va G'arb bilan yaxshi munosabat tarafdori edi. Mutaassib kuchlar bunga qarshilik qildi. Shunga qaramay, matbuot va madaniyat biroz erkinlashdi.",
        "## AQSh bilan ziddiyat",
        "2002-yilda AQSh prezidenti Jorj Bush Eronni \"yovuzlik o'qi\"ga kiradigan davlatlar qatorida sanadi. Vashington uni yashirin ravishda yadro quroli yaratishda aybladi. Eron dasturi tinch maqsadda ekanini aytdi. Atom stansiyasini qurishda unga Rossiya yordam berdi.",
        "## Ahmadinajod davri",
        "2005-yilda konservator Mahmud Ahmadinajod prezident bo'ldi va avvalgi ko'p islohotlarni to'xtatdi. 2009-yilda u yana g'olib deb e'lon qilindi. Muxolifat natijani tan olmadi, Tehronda katta namoyishlar bo'ldi va ular bostirildi.",
        "## Zamonaviy Eron",
        "Eron — sanoati va ilm-fani rivojlangan yirik mamlakat. 2009-yilda o'zi yasagan \"Umid\" sun'iy yo'ldoshini kosmosga chiqardi. Ishsizlik va narxlarning oshishi esa asosiy muammolardir. Aholining yarmiga yaqini yoshlar.",
        "## Yadro kelishuvi",
        "2013-yilda Hasan Ruhoniy prezident bo'ldi. 2015-yil iyulda Eron olti davlat bilan kelishuv imzoladi. U uran boyitishni chekladi, evaziga sanksiyalar yumshatildi. Keyin AQSh 2018-yilda bu kelishuvdan chiqdi.",
    ],
    22: [
        "## Pokiston siyosati",
        "1990-yillarda Pokistonni navbatma-navbat Benazir Bxutto va Navoz Sharif boshqardi. Ularning hukumatlari korrupsiyada ayblanib, iste'foga chiqarildi. 1999-yilda general Parvez Musharraf harbiy to'ntarish qildi. 2001-yildan u terrorga qarshi AQSh bilan hamkorlik qildi. Bundan ko'p odam norozi edi. 2008-yilda Musharraf ketdi, Asif Ali Zardariy prezident bo'ldi.",
        "## Pokiston iqtisodiyoti",
        "Aholining ko'p qismi dehqonchilik qiladi. Mamlakat mato, teri, gilam va sport buyumlarini eksport qiladi. 2017-yilda Pokiston Shanxay hamkorlik tashkilotiga a'zo bo'ldi. 2013-yilda Navoz Sharif yana bosh vazir bo'ldi.",
        "## Afg'onistonda mojaro",
        "1992-yilda Kobulni mujohidlar egalladi. Ular o'zaro urusha boshladi. 1994-yilda tolibonlar harakati paydo bo'ldi va 1996-yilda Kobulni oldi. Ular juda qattiq tartib o'rnatdi. 2001-yilda Bomiyondagi qadimiy ulkan Budda haykallarini portlatdi.",
        "## 2001-yildan keyin",
        "Tolibonlar Usoma bin Lodinni topshirishdan bosh tortdi. 11-sentabr hujumlaridan keyin AQSh va ittifoqchilari ularning hokimiyatini ag'dardi. Homid Karzay davlat rahbari bo'ldi. 2004-yil boshida yangi konstitutsiya qabul qilindi. U prezidentlik boshqaruvi va fuqarolar tengligini belgiladi.",
        "## Davom etgan beqarorlik",
        "2014-yilda Muhammad Ashraf G'ani prezident bo'ldi. Xalqaro yordamga qaramay, portlashlar davom etdi, narkotik savdosi to'xtamadi. 2021-yilda chet el qo'shinlari chiqib ketdi va tolibonlar hokimiyatga qaytdi.",
    ],
    23: [
        "## Asadlar Suriyasi",
        "Hafiz Asad 1970-yilda harbiy to'ntarish bilan hokimiyatga keldi va mamlakatni 2000-yilgacha boshqardi. Undan keyin o'g'li Bashar Asad prezident bo'ldi. U dastlab ba'zi islohotlarni boshladi va Livandan qo'shin chiqardi. Ammo qishloqlarda ishsizlik va qurg'oqchilik ahvolni og'irlashtirdi.",
        "## Fuqarolar urushi",
        "\"Arab bahori\" ta'sirida 2011-yilda Dar'a shahrida norozilik boshlandi. Tez orada u fuqarolar urushiga aylandi. Hukumat armiyasi, muxolifat, kurdlar va terrorchi guruhlar o'zaro jang qildi. 2014-yilda AQSh boshchiligidagi koalitsiya, 2015-yilda Rossiya aralashdi. Millionlab odam mamlakatdan qochdi.",
        "## Saddam Husayn",
        "Iroqda Saddam Husayn 1979-yilda prezident bo'ldi. 1980-yilda u Eron bilan uzoq urush boshladi. 1990-yilda Quvaytni bosib oldi. 1991-yilda xalqaro kuchlar \"Sahrodagi bo'ron\" operatsiyasi bilan Quvaytni ozod qildi.",
        "## 2003-yilgi urush",
        "AQSh va Britaniya Iroqda ommaviy qirg'in quroli bor deb, 2003-yilda bostirib kirdi. Bunday qurol topilmadi. Saddam Husayn qo'lga olindi va 2006-yilda qatl etildi. Ammo mamlakatga tinchlik kelmadi.",
        "## ISHID",
        "Sunniylar, shialar va kurdlar o'rtasida ishonch yo'qoldi. 2014-yilda ISHID terrorchi tashkiloti Iroq va Suriyaning katta qismini egalladi va begunoh odamlarni qirdi. 2017-yil oxiriga kelib u asosiy shaharlardan quvib chiqarildi.",
    ],
    24: [
        "## Muammoning boshlanishi",
        "1947-yilda BMT Falastin yerida ikki davlat — yahudiy va arab davlatini tuzishni taklif qildi. Arablar bu rejani adolatsiz deb rad etdi. 1948-yilda Isroil tuzildi va shu zahoti birinchi urush boshlandi. Falastin davlati esa tashkil topmadi. Yuz minglab falastinlik uyidan ayrildi.",
        "## Isroil iqtisodiyoti",
        "Qonunga ko'ra, har qanday yahudiy Isroilga ko'chib kelib, fuqaro bo'lishi mumkin. 1990-yillarda sobiq SSSRdan yuz minglab odam keldi. Ko'pi oliy ma'lumotli edi. Elektronika, mashinasozlik va harbiy sanoat tez rivojlandi. AQSh har yili katta yordam berdi.",
        "## Tinchlik jarayoni",
        "Falastinliklar kurashiga Yosir Arofat boshchilik qildi. Osloda maxfiy muzokaralar o'tdi. 1993-yilda Vashingtonda tomonlar bir-birini tan oldi va Falastin avtonomiyasini tuzishga kelishdi. G'azo sektori va Iordan daryosining G'arbiy sohilida falastinliklar boshqaruvi boshlandi.",
        "## To'siqlar",
        "Ikkala tomonda ham kelishuvga qarshilar bor edi. Radikal guruhlar hujum uyushtirdi. 1995-yil noyabrda Isroil bosh vaziri Isxak Rabinni yahudiy mutaassibi o'ldirdi. 1996-yilda qattiqqo'l Binyamin Netanyaxu bosh vazir bo'ldi.",
        "## Keyingi yillar",
        "Arofat 2004-yilda vafot etdi, uning o'rniga Mahmud Abbos keldi. 2012-yilda Falastin BMTda kuzatuvchi davlat maqomini oldi. 2017-yilga kelib uni 130 dan ortiq davlat tan olgan edi. Ammo yakuniy tinchlik o'rnatilmadi.",
    ],
    25: [
        "## Neoliberal islohotlar",
        "XX asr oxirida Lotin Amerikasi davlatlari iqtisodiyotni erkinlashtirdi. Davlat korxonalari sotildi, savdo chegaralari ochildi. Chilida bu yo'l yaxshi natija berdi. Boshqa ko'p joyda esa tashqi qarz va qashshoqlik oshdi.",
        "## Katta inqirozlar",
        "1994-yil dekabrda Meksikada moliyaviy inqiroz boshlandi. Peso qadrini yo'qotdi, minglab korxona yopildi. 2001-yilda Argentina tashqi qarzini to'lay olmasligini e'lon qildi. Bu defolt deyiladi. Odamlar ko'chaga chiqdi, hukumatlarga ishonch yo'qoldi.",
        "## Hindular harakati",
        "Mahalliy hindu xalqlari Boliviya, Peru, Ekvador va Meksikada aholining katta qismini tashkil qiladi. Ular yeri, tili va madaniyatini himoya qildi. 1994-yilda Meksika janubida hindular qo'zg'oloni bo'ldi.",
        "## Yangi hukumatlar",
        "XXI asr boshida deyarli hamma davlatda hukumat saylov orqali tanlandi. Braziliya, Venesuela va Ekvadorda yangi yetakchilar hokimiyatga keldi. Ba'zilari populist edi: xalqqa yoqadigan va'dalarni ko'p berardi. Kuba SSSR yordamidan ayrilib, og'ir yillarni boshdan kechirdi.",
        "## Yirik davlatlar",
        "Braziliya BRIKS a'zosi va mintaqa yetakchisi bo'lishga intiladi. Meksika 1994-yilda AQSh va Kanada bilan erkin savdo zonasiga kirdi. Uning eksportining asosiy qismini endi sanoat mahsulotlari tashkil qiladi. Braziliya, Meksika va Argentina G-20 ga ham kiradi.",
    ],
    26: [
        "## Misr",
        "2011-yilda ommaviy namoyishlardan keyin 30 yil hukmronlik qilgan Husni Muborak iste'foga chiqdi. 2012-yilda Muhammad Mursi saylandi. Bir yildan keyin uni harbiylar ag'dardi. 2014-yilda general Abdul Fattoh as-Sisi prezident bo'ldi. 2017-yilda Sinaydagi masjidga terrorchilar hujum qildi.",
        "## Liviya va Sudan",
        "Muammar Qaddafiy davrida Liviya neftdan boyigan edi. 2011-yilda qo'zg'olon boshlandi, NATO havodan zarba berdi va Qaddafiy o'ldirildi. Keyin mamlakatda qurolli guruhlar o'zaro urushdi. Sudan uzoq ichki urushdan keyin bo'lindi: 2011-yilda Janubiy Sudan mustaqil bo'ldi.",
        "## Sahroyi Kabirdan janubda",
        "\"Sovuq urush\" tugagach, ko'p davlatda bir partiyali tizim bekor qilindi. Janubiy Afrikada irqiy ajratish — aparteid tugadi, 1994-yilda Nelson Mandela prezident bo'ldi. Ammo Liberiya va Syerra-Leoneda fuqarolar urushlari bo'ldi.",
        "## Ruanda fojiasi",
        "1994-yilda Ruandada xutu ekstremistlari tutsi xalqini ommaviy qirdi. Bir necha oyda 800 mingga yaqin yoki undan ko'p odam halok bo'ldi. Kongoda 1997-yilda Mobutu diktaturasi ag'darildi, lekin urush to'xtamadi.",
        "## Hal bo'lmagan muammolar",
        "Qashshoqlik, korrupsiya, kasalliklar va ayollar huquqining buzilishi hali ham jiddiy masala. Ko'p bola majburiy mehnat qiladi. Aholi juda tez o'smoqda, shuning uchun ish, maktab va oziq-ovqat kerak. XXI asr boshidan ayrim davlatlarda iqtisodiy o'sish boshlandi.",
    ],
}

TOPICS = [
    topic(21, "1991–2017-yillarda Eron Islom Respublikasi", TEXT[21], [
        tf("Muhammad Hotamiy islohotlar tarafdori edi.", "T", "1997-yilda prezident bo'lgan."),
        tf("Mahmud Ahmadinajod islohotlarni tezlashtirgan.", "F", "U ko'p islohotlarni to'xtatgan."),
        tf("Eron 2009-yilda o'z sun'iy yo'ldoshini uchirgan.", "T", "Nomi — \"Umid\"."),
        tf("2015-yilgi kelishuvda Eronga qo'shimcha sanksiyalar kiritilgan.", "F", "Sanksiyalar yumshatilgan, dastur esa cheklangan."),
        mcq("2015-yilgi kelishuv nima haqida edi?", ["Yadro dasturi", "Neft narxi", "Chegara chizig'i", "Olimpiada"], "Olti davlat qatnashgan."),
        mcq("Eronni \"yovuzlik o'qi\" davlatlari qatorida kim tilga olgan?", ["Kichik Jorj Bush", "Bill Klinton", "Barak Obama", "Vladimir Putin"], "2002-yilda."),
        mcq("2009-yilda Tehronda nega namoyishlar bo'ldi?", ["Saylov natijasi tan olinmagani uchun", "Urush boshlangani uchun", "Maktablar yopilgani uchun", "Yo'ldosh uchirilgani uchun"], "Namoyishlar bostirilgan."),
        mcq("2013-yilda kim prezident bo'ldi?", ["Hasan Ruhoniy", "Muhammad Hotamiy", "Mir-Husayn Musaviy", "Mahmud Ahmadinajod"], "Yadro kelishuviga erishgan."),
    ], terms=[
        ("Teokratiya", "din rahbarlari boshqaradigan davlat tuzumi"),
        ("Sanksiya", "davlatga qarshi iqtisodiy yoki siyosiy cheklov"),
        ("Uran boyitish", "uranni yoqilg'i yoki qurol uchun tayyorlash jarayoni"),
    ], dates=[
        ("1997-yil", "Muhammad Hotamiy saylandi"),
        ("2005-yil", "Mahmud Ahmadinajod saylandi"),
        ("2015-yil iyul", "yadro dasturi bo'yicha kelishuv"),
    ], people=[
        ("Muhammad Hotamiy", "islohotchi prezident, 1997–2005"),
        ("Mahmud Ahmadinajod", "konservator prezident, 2005–2013"),
        ("Hasan Ruhoniy", "2013-yilda saylangan prezident"),
    ]),

    topic(22, "1991–2017-yillarda Pokiston va Afg'oniston", TEXT[22], [
        tf("Parvez Musharraf hokimiyatga harbiy to'ntarish bilan kelgan.", "T", "1999-yilda."),
        tf("Tolibonlar Kobulni 1996-yilda egallagan.", "T", "Harakat 1994-yilda paydo bo'lgan."),
        tf("Budda haykallari Bomiyonda tabiiy ofatdan qulagan.", "F", "Tolibonlar 2001-yilda portlatgan."),
        tf("Pokiston Shanxay hamkorlik tashkilotiga a'zo emas.", "F", "2017-yildan a'zo."),
        mcq("2001-yildan keyin Afg'onistonni kim boshqardi?", ["Homid Karzay", "Mulla Umar", "Navoz Sharif", "Benazir Bxutto"], "Keyingi prezident — Ashraf G'ani."),
        mcq("Benazir Bxutto qaysi davlat bosh vaziri edi?", ["Pokiston", "Afg'oniston", "Hindiston", "Eron"], "Navoz Sharif bilan navbatma-navbat boshqargan."),
        mcq("AQSh 2001-yilda nega Afg'onistonga hujum qildi?", ["Tolibonlar bin Lodinni topshirmagani uchun", "Neft uchun", "Chegara nizosi uchun", "Saylov natijasi uchun"], "11-sentabr hujumlaridan keyin."),
        mcq("Pokiston nimani ko'p eksport qiladi?", ["Mato va teri mahsulotlari", "Samolyot", "Robotlar", "Vino"], "Gilam va sport buyumlari ham."),
    ], terms=[
        ("Loyya jirga", "Afg'onistonda oqsoqollar va vakillarning umumiy yig'ini"),
        ("Mujohidlar", "sovet qo'shinlariga qarshi kurashgan qurolli guruhlar"),
        ("Harbiy to'ntarish", "armiyaning hokimiyatni kuch bilan egallashi"),
    ], dates=[
        ("1996-yil sentabr", "tolibonlar Kobulni egalladi"),
        ("1999-yil", "Pokistondagi harbiy to'ntarish"),
        ("2001-yil", "tolibonlar hokimiyati ag'darildi"),
        ("2014-yil", "Ashraf G'ani prezident bo'ldi"),
    ], people=[
        ("Benazir Bxutto", "Pokiston bosh vaziri"),
        ("Parvez Musharraf", "Pokistonni 1999–2008-yillarda boshqargan general"),
        ("Homid Karzay", "Afg'oniston prezidenti"),
    ]),

    topic(23, "1991–2017-yillarda Suriya va Iroq", TEXT[23], [
        tf("Bashar Asad otasidan keyin hokimiyatga kelgan.", "T", "2000-yilda."),
        tf("Iroqda 2003-yilda ommaviy qirg'in quroli topilgan.", "F", "Bunday qurol topilmagan."),
        tf("\"Sahrodagi bo'ron\" operatsiyasi Quvaytni ozod qilgan.", "T", "1991-yilda."),
        tf("Suriyadagi urushga hech qanday chet davlat aralashmagan.", "F", "AQSh, Rossiya, Turkiya, Eron va boshqalar aralashgan."),
        mcq("Suriyada norozilik qachon boshlandi?", ["2011-yil", "2000-yil", "2003-yil", "2015-yil"], "\"Arab bahori\" ta'sirida."),
        mcq("Iroq 1990-yilda qaysi davlatni bosib oldi?", ["Quvayt", "Eron", "Suriya", "Iordaniya"], "BMT qo'shinni olib chiqishni talab qilgan."),
        mcq("ISHID qanday tashkilot?", ["Terrorchi tashkilot", "Savdo ittifoqi", "Xayriya jamg'armasi", "Siyosiy partiya"], "Iroq va Suriyada begunoh odamlarni qirgan."),
        mcq("Iroq aholisining uch asosiy guruhi qaysi?", ["Sunniylar, shialar, kurdlar", "Turklar, forslar, yahudiylar", "Serblar, xorvatlar, albanlar", "Hindlar, sikxlar, tamillar"], "2005-yilgi konstitutsiya ularning kelishuviga tayandi."),
    ], terms=[
        ("Arab bahori", "2010–2011-yillarda arab mamlakatlarida boshlangan ommaviy noroziliklar"),
        ("Koalitsiya", "davlatlar yoki partiyalarning vaqtinchalik ittifoqi"),
        ("Diktator", "cheksiz hokimiyatga ega yakka hukmdor"),
    ], dates=[
        ("1980–1988-yillar", "Iroq–Eron urushi"),
        ("1991-yil", "\"Sahrodagi bo'ron\" operatsiyasi"),
        ("2003-yil", "AQSh va Britaniya Iroqqa kirdi"),
        ("2011-yil", "Suriyada urush boshlandi"),
    ], people=[
        ("Hafiz Asad", "Suriyani 1970–2000-yillarda boshqargan"),
        ("Bashar Asad", "2000-yildan Suriya prezidenti"),
        ("Saddam Husayn", "Iroq diktatori, 1979–2003"),
    ]),

    topic(24, "Isroil davlati va Falastin muammosi", TEXT[24], [
        tf("1947-yilda BMT ikki davlat tuzishni taklif qilgan.", "T", "Yahudiy va arab davlatlari."),
        tf("Isxak Rabinni falastinlik o'ldirgan.", "F", "Yahudiy mutaassibi o'ldirgan."),
        tf("1993-yilgi kelishuv Falastin avtonomiyasiga yo'l ochgan.", "T", "Oslo muzokaralari natijasi."),
        tf("Falastin 2012-yilda BMTning to'la huquqli a'zosi bo'lgan.", "F", "Kuzatuvchi davlat maqomini olgan."),
        mcq("Yosir Arofatdan keyin kim rahbar bo'ldi?", ["Mahmud Abbos", "Binyamin Netanyaxu", "Husni Muborak", "Bashar Asad"], "2005-yilda saylangan."),
        mcq("1993-yilgi kelishuv qaysi shaharda imzolandi?", ["Vashington", "Madrid", "Parij", "Quddus"], "Muzokaralar Osloda boshlangan edi."),
        mcq("1990-yillarda Isroilga ko'chib kelganlarning ko'pi qayerdan edi?", ["Sobiq SSSRdan", "Yaponiyadan", "Braziliyadan", "Avstraliyadan"], "Ko'pi oliy ma'lumotli edi."),
        mcq("Falastin boshqaruviga qaysi hudud berila boshladi?", ["G'azo sektori", "Sinay", "Jo'lon tepaliklari", "Kipr"], "Iordan daryosining G'arbiy sohili ham."),
    ], terms=[
        ("Repatriatsiya", "odamlarning o'z vataniga qaytishi"),
        ("Immigratsiya", "boshqa mamlakatga yashash uchun ko'chib kelish"),
        ("FATH", "Yosir Arofat tuzgan falastinliklar harakati"),
    ], dates=[
        ("1947-yil noyabr", "BMTning Falastinni bo'lish rejasi"),
        ("1993-yil", "Isroil va falastinliklar kelishuvi"),
        ("1995-yil noyabr", "Isxak Rabin o'ldirildi"),
        ("2012-yil", "Falastin — BMTda kuzatuvchi davlat"),
    ], people=[
        ("Yosir Arofat", "falastinliklar yetakchisi"),
        ("Isxak Rabin", "tinchlik tarafdori bo'lgan Isroil bosh vaziri"),
        ("Binyamin Netanyaxu", "Isroil bosh vaziri"),
    ]),

    topic(25, "1991–2017-yillarda Lotin Amerikasi", TEXT[25], [
        tf("Argentina 2001-yilda defolt e'lon qilgan.", "T", "Qarzini to'lay olmasligini bildirgan."),
        tf("Neoliberal islohotlar hamma davlatda muvaffaqiyatli bo'lgan.", "F", "Ko'p joyda inqirozga olib kelgan."),
        tf("Braziliya BRIKS a'zosi.", "T", "Rossiya, Hindiston, Xitoy va Janubiy Afrika bilan birga."),
        tf("Meksika eksportining asosiy qismi hozir ham neft.", "F", "Asosan sanoat mahsulotlari."),
        mcq("1994-yil dekabrda qaysi davlatda moliyaviy inqiroz boshlandi?", ["Meksika", "Chili", "Kuba", "Braziliya"], "Peso keskin qadrsizlandi."),
        mcq("Qaysi davlatda neoliberal islohotlar yaxshi natija berdi?", ["Chili", "Argentina", "Meksika", "Venesuela"], "Mintaqaning barqaror mamlakatlaridan biri."),
        mcq("SSSR tarqalgach qaysi davlat tashqi yordamdan ayrildi?", ["Kuba", "Chili", "Meksika", "Kolumbiya"], "1959-yildan sotsialistik tuzum bor edi."),
        mcq("Mahalliy hindular nimani talab qildi?", ["Yer va madaniyat huquqini", "Yangi poytaxtni", "Yevroni", "Harbiy ittifoqni"], "Meksika, Boliviya, Ekvador va Peruda."),
    ], terms=[
        ("Defolt", "davlat yoki korxonaning qarzini to'lay olmasligi"),
        ("Populizm", "xalqqa yoqadigan oson va'dalarga tayanadigan siyosat"),
        ("BRIKS", "Braziliya, Rossiya, Hindiston, Xitoy va Janubiy Afrika birlashmasi"),
    ], dates=[
        ("1994-yil", "Shimoliy Amerika erkin savdo zonasi; Meksika inqirozi"),
        ("2001-yil", "Argentina defolti"),
        ("2008-yil", "G-20 yetakchilarining birinchi sammiti"),
    ], people=[("Augusto Pinochet", "Chilini 1973–1990-yillarda boshqargan general")]),

    topic(26, "1991–2017-yillarda Afrika mamlakatlari", TEXT[26], [
        tf("Nelson Mandela 1994-yilda Janubiy Afrika prezidenti bo'lgan.", "T", "Aparteid tugagandan keyin."),
        tf("Husni Muborak 2017-yilda ham Misr prezidenti edi.", "F", "2011-yilda iste'foga chiqqan."),
        tf("Ruandada 1994-yilda genotsid bo'lgan.", "T", "Asosan tutsi xalqi qirilgan."),
        tf("Qaddafiy o'limidan keyin Liviyada darhol tinchlik o'rnatilgan.", "F", "Qurolli guruhlar urushi davom etgan."),
        mcq("2011-yilda Afrikada qaysi yangi davlat paydo bo'ldi?", ["Janubiy Sudan", "Namibiya", "Eritreya", "Angola"], "Sudandan ajralgan."),
        mcq("2014-yilda Misr prezidenti kim bo'ldi?", ["Abdul Fattoh as-Sisi", "Muhammad Mursi", "Husni Muborak", "Muammar Qaddafiy"], "Sobiq mudofaa vaziri."),
        mcq("Aparteid nima?", ["Irqiy ajratish siyosati", "Savdo ittifoqi", "Diniy bayram", "Qishloq xo'jaligi usuli"], "Janubiy Afrikada qo'llangan."),
        mcq("Kongoda 1997-yilda kimning diktaturasi ag'darildi?", ["Mobutu", "Mandela", "Mengistu", "Mursi"], "Keyin ham urush davom etdi."),
    ], terms=[
        ("Genotsid", "butun bir xalqni yoki guruhni ataylab qirish"),
        ("Gender tengsizligi", "ayol va erkak imkoniyatlarining teng emasligi"),
        ("Aparteid", "Janubiy Afrikadagi irqiy ajratish tizimi"),
    ], dates=[
        ("1994-yil", "Ruandadagi genotsid; Mandela prezident"),
        ("1997-yil", "Kongoda Mobutu ag'darildi"),
        ("2011-yil", "Misr va Liviyada hokimiyat almashdi"),
    ], people=[
        ("Husni Muborak", "Misr prezidenti, 1981–2011"),
        ("Muammar Qaddafiy", "Liviya rahbari, 1969–2011"),
        ("Nelson Mandela", "aparteidga qarshi kurashchi, prezident"),
    ]),
]
