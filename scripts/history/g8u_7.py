"""8-sinf «O'zbekiston tarixi» (2023) — 14–16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi "jahon harbiy san'ati tarixida birinchi bo'lib qo'shinni yetti qismga bo'lgan" va
"bunday qism hech bir sarkardada bo'lmagan" kabi mutlaq da'volar yumshatildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    14: [
        "## Harbiy strategiya va xavfsizlik",
        "Amir Temur qo'shinida qat'iy tartib va intizom hukm surgan: har bir jang rejasini va qismlar uchun ko'rsatmalarni uning o'zi tuzgan, qo'mondonlik o'zagini barlos urug'i vakillari tashkil etgan. U askarlarga shahar va qishloqlarni talashga ruxsat bermagan va iloji boricha masalani tinchlik yo'li bilan hal qilishga uringan. Temur davlat xavfsizligi tizimini yaratdi: savdogar, shayx yoki darvish qiyofasidagi ayg'oqchilar xorijdan ma'lumot to'plagan, bu ma'lumotlar yopiq majlislarda muhokama qilingan. Saroy va devonni 12 ming askar to'rt tomondan qo'riqlagan, har kecha ming nafar qurolli soqchi navbatchilik qilgan.",
        "## Qo'shin tuzilishi",
        "Harbiy siyosatning maqsadi mamlakatni ichki va tashqi xavfdan himoya qilish va mintaqada barqarorlik o'rnatish edi. Qo'shin Chingizxon davridagidek o'nlik, yuzlik, minglik va tuman (o'n minglik)larga bo'lingan, bu boshqaruv va tez saflanishni osonlashtirgan. Jang maydonida qo'shin yetti qismga bo'lib joylashtirilgan: hirovul (oldingi qism), qalb (markaz), barong'or (o'ng qanot), javong'or (so'l qanot), qanbullar (qanot himoyachilari) va izofa (zaxira). Qo'shinga 313 nafar amir rahbarlik qilgan, har birining o'rinbosari bo'lib, amir halok bo'lsa, o'rnini darhol egallagan. Temur Turonda ilk bor qo'shinga o'tochar qurol — to'p (ra'd, arabcha \"momaqaldiroq\") kiritdi; manbalarga ko'ra, to'plar birinchi marta 1379-yilda Urganch qamalida ishlatilgan. Tog'li joylarda jang qiluvchi maxsus piyoda qismlar ham tuzilgan.",
        "## Yig'ilish, ta'minot va mukofotlar",
        "Yurish oldidan kengash o'tkazilib, tunkal (safarbarlik buyrug'i) e'lon qilingan; uni bosh qo'mondon yordamchisi — tavochi yetkazgan. Viloyat hokimlari va beklar belgilangan ro'yxat bo'yicha askar, ot, qurol va oziq-ovqat bilan o'z vaqtida yetib kelishi shart edi. Askarlar davlat maoshi — ulufa oluvchilar ro'yxatiga kiritilgan. Qahramonlik ko'rsatgan oddiy askar o'nboshi qilingan; mamlakat egallagan yoki dushmanni yenggan amirga faxriy nom, tug' va nog'ora berilib, u \"bahodir\" deb ulug'langan. Har bir askar darajasiga qarab qurol olib yurgan: oddiy jangchida ikki ot, kamon, o'qdon, qilich va mehnat asboblari, bahodirda temir sovut va dubulg'a, yuzboshida zirh va gurzi bo'lishi kerak edi.",
        "## Qo'shin tarkibi va jang usullari",
        "Qo'shinda turli xalqlar vakillari xizmat qilgan, asosiy qismini esa turkiy urug'lar tashkil etgan; ayollardan tuzilgan bo'linmalar ham bo'lgan. Qismlar kiyimi, bayrog'i va tug'i bilan farqlangan. Hal qiluvchi zarbani og'ir qurollangan otliqlar bergan; qamal mashinalari, ko'prik va kema quruvchi ustalar, fil va tuyalarni boshqaruvchi yordamchi qismlar ham bo'lgan. Temur dushman qanotini aylanib o'tib, orqadan zarba berishni, tunda yaqinlashib tong saharda qo'qqisdan hujum qilishni qo'llagan. Lashkargoh aravalar va xandaqlar bilan o'ralgan, har bir bo'linmaning o'z paroli (o'ron) bo'lgan. U o'zini zaif ko'rsatib dushmanni jangga chorlash va bir necha yo'nalishda yurish boshlagani haqida ovoza tarqatish kabi hiylalardan foydalangan. Samarqand atrofida qalin istehkom devorlari qurilgan, 1392-yilda Binokat o'rnida Shohruxiya qal'asi qayta tiklangan.",
    ],
    15: [
        "## Markaziy hokimiyat tamoyillari",
        "Amir Temur davlatni adolat va qonun ustuvorligiga tayanib boshqarishga intildi va o'tmishdagi boshqaruv tajribasidan keng foydalandi. Uning tamoyillari: davlatning siyosiy mustaqilligi va yaxlitligi, jamiyatni qonun va tartiblar asosida boshqarish, iqtisodiy hayotni davlat nazoratida tutish, fan va madaniyat ravnaqi haqida doimo qayg'urish, barcha ijtimoiy tabaqalar manfaatlarini ta'minlash. Saltanat Hindiston va Xitoy chegaralaridan Qora dengizgacha, Orol dengizidan Fors ko'rfazigacha cho'zilgan. Temur Bag'dod, Darband kabi shaharlarni qayta qurdirdi va Sharq bilan G'arbni bog'lovchi karvon yo'llarini tikladi. Muhim davlat ishlari oliy tabaqa vakillaridan iborat kengashda hal qilingan, saroyda o'tirish tartibi ham qat'iy belgilangan.",
        "## Devonxona va vazirlar",
        "Markaziy boshqaruvni devonbegi boshchiligidagi devonxona amalga oshirgan. Unda to'rt vazir bo'lgan: mamlakat va raiyat vaziri (xo'jalik, qurilish, aholi ahvoli), sipoh vaziri (askarlar maoshi va qo'shin holati), davlat daromadlarini saqlovchi vazir (egasiz mulklar, zakot va bojlar, chorva va yaylovlar) va saltanat ishlarini yurituvchi vazir (xazina kirim-chiqimi). Bulardan tashqari uch vazirdan iborat qo'shimcha hay'at ham tuzilgan.",
        "## Mahalliy boshqaruv",
        "Viloyatlarni voliylar, o'lkalarni beklar, shaharlarni hokimlar boshqargan; qishloqlar tepasida arboblar turgan. Har bir viloyat va shaharda moliya ishlarini uch vazir yuritgan: xirojni belgilab yig'uvchi, tushumni navkarlarga taqsimlovchi va egasiz mulklarni boshqaruvchi. Har bir hududda xabar yozuvchilar hokimlar, aholi va qo'shni davlatlar haqida markazga xabar yuborib turgan. Shahar va qishloqlarga kutvol (qal'a boshlig'i) tayinlanib, aholini o'g'rilikdan himoya qilgan; yo'llarda kuzatuvchilar savdogar va musofirlarni qo'riqlagan. Arzbegi aholining ariza va shikoyatlarini ko'rib chiqqan. \"Tuzuklar\"da Temur o'z saltanatida bola boshida bir lagan tilla ko'tarib o'tsa ham, bir donasiga zarar yetmaydigan tartib o'rnatganini yozadi.",
        "## Sud tizimi",
        "Sud ishlarini qozilar yuritgan; aholi, qo'shin, ruhoniylar va xizmatchilar uchun alohida qozilar bo'lgan. Diniy martabadagi kishilarni shayxulislom sud qilgan, fuqarolik va jinoyat ishlari bo'yicha xulosani muftiy bergan. Sud jarayonida tomonlar dalil va guvohlarni o'zlari keltirgan. Qozi hukmidan norozi bo'lgan kishi faqat amirga shikoyat qilishi mumkin edi. Butun saltanatda odil sudlovni qozikalon (oliy sudya) nazorat qilgan. Shariat qozisi bilan birga odat huquqi asosida ish ko'ruvchi ahdos qozisi ham bo'lgan. Mansabni suiiste'mol qilish bilan bog'liq ishlarni adolat devoni ko'rgan, muhtasiblar esa shariat va urf-odatlarga rioya qilinishini kuzatgan.",
    ],
    16: [
        "## Yevropa uchun ahamiyati",
        "Amir Temur Fransiya, Angliya va Kastiliya bilan bevosita savdo va diplomatik aloqalar o'rnatdi. Mamlakatda siyosiy tarqoqlikning tugatilishi mo'g'ullar davrida tanazzulga uchragan xo'jalikni tiklashga yo'l ochdi: yangi kanallar qazildi, hunarmandchilik va savdo rivojlandi, shaharlar obod bo'ldi. Rim papasi va Karl VI elchisi Ioann Grinlo 1401-yil avgustida Temur bilan uchrashgan va u haqida xotira yozgan birinchi yevropalik muallif bo'lgan. Anqarada Boyazid yengilgach, fransuzlar Temurning oltin haykalchasini quydirib, unga \"Yevropa xaloskoriga\" deb yozgani aytiladi. Rus tarixchilari B. D. Grekov va A. Y. Yakubovskiy Temurning To'xtamish ustidan g'alabasi Rus knyazliklarining birlashishi uchun ham katta ahamiyatga ega bo'lganini ta'kidlagan.",
        "## Yevropada Temur haqidagi asarlar",
        "Yevropa olimlarining Temurga qiziqishi XVI asrda boshlandi: 1553-yilda Florensiyada italiyalik Perondinoning Temur haqidagi asari bosildi, ispan tarixchisi Pero Meksiya ham asar yozdi, 1582-yilda Sevilyada Klavixoning kundaligi nashr etildi. Ingliz dramaturgi Kristofer Marlo \"Buyuk Temur\" sahna asarini yozdi, nemis kompozitori Georg Fridrix Hendel 1724-yilda \"Temur\" operasini yaratdi. Parijdagi Luvr muzeyida Temurning Karl VI ga yozgan maktubi va Ahmad Yassaviy maqbarasi uchun yasattirgan shamdonlardan biri saqlanadi.",
        "## Sharq manbalari",
        "Temur tarixi bo'yicha muhim manbalar — Nizomiddin Shomiy va Sharafuddin Ali Yazdiyning \"Zafarnoma\"lari, Ibn Arabshohning \"Amir Temur tarixi\", Hofizi Abru, Abdurazzoq Samarqandiy va Mirxondning asarlari. Ali Yazdiy Temurni ulug'lagan bo'lsa, Ibn Arabshoh uni salbiy tasvirlagan — shuning uchun manbalarni solishtirib o'qish muhim.",
        "## Mustaqil O'zbekistonda Temur xotirasi",
        "Mustaqillik yillarida Toshkent, Samarqand va Shahrisabzda Amir Temurga haykallar o'rnatildi. 1995-yilda Xalqaro Amir Temur jamg'armasi tuzildi, 1996-yilda Temuriylar tarixi davlat muzeyi ochildi va 26-aprelda \"Amir Temur\" ordeni ta'sis etildi. 1996-yilda YUNESKO bilan hamkorlikda Sohibqiron tavalludining 660 yilligi nishonlandi. Samarqand va Shahrisabz (1996), Termiz (2014) shaharlari \"Amir Temur\" ordeni bilan taqdirlangan. 2017-yilda harbiy-akademik litseylarga \"Temurbeklar maktabi\" nomi berildi. Hozir dunyoning 50 dan ortiq mamlakatida Temur haqida asarlar chop etilgan.",
    ],
}

TOPICS = [
    topic(14, "Amir Temur davlatida qo'shin tuzilishi", TEXT[14], [
        tf("Amir Temur qo'shini o'nlik, yuzlik, minglik va tumanlarga bo'lingan.", "T", "Bu boshqaruvni osonlashtirgan."),
        tf("Amir Temur o'z askarlariga shaharlarni talashga ruxsat bergan.", "F", "U talonchilikka izn bermagan."),
        tf("Amir Temur qo'shinida ayollardan tuzilgan bo'linmalar ham bo'lgan.", "T", "Ibn Arabshoh ham buni qayd etgan."),
        tf("Barong'or qo'shinning so'l qanoti edi.", "F", "Barong'or — o'ng, javong'or — so'l qanot."),
        mcq("\"Ra'd\" so'zi nimani anglatadi?", ["Momaqaldiroq", "Chaqmoq", "Qal'a", "Bayroq"], "Arabcha \"momaqaldiroq\" — to'p shunday atalgan."),
        mcq("Safarbarlik buyrug'i qanday atalgan?", ["Tunkal", "Ulufa", "O'ron", "Izofa"], "Uni tavochi yetkazgan."),
        mcq("Qo'shinning zaxira qismi qanday atalgan?", ["Izofa", "Hirovul", "Qalb", "Qanbul"], "Izofa — zaxira."),
        mcq("Qo'shinga necha nafar amir rahbarlik qilgan?", ["313", "100", "1000", "40"], "Har birining o'rinbosari bo'lgan."),
    ], terms=[
        ("Tunkal", "safarbarlik buyrug'i"),
        ("Tavochi", "bosh qo'mondon yordamchisi"),
        ("Ulufa", "askarlarning davlat maoshi"),
        ("Hirovul", "qo'shinning oldingi qismi"),
        ("Barong'or / javong'or", "o'ng va so'l qanot"),
        ("Ra'd", "to'p"),
        ("O'ron", "bo'linma paroli"),
    ], dates=[
        ("1379-yil", "to'plar Urganch qamalida ishlatildi"),
        ("1392-yil", "Shohruxiya qal'asi qayta qurildi"),
    ], people=[
        ("Ibn Arabshoh", "Temur haqida asar yozgan tarixchi"),
        ("M. Ivanin", "Temur qo'shinini o'rgangan rus harbiy tarixchisi"),
    ]),

    topic(15, "Amir Temur davlatining boshqaruvi", TEXT[15], [
        tf("Markaziy boshqaruvni devonbegi boshchiligidagi devonxona amalga oshirgan.", "T", "Unda to'rt asosiy vazir bo'lgan."),
        tf("Qozi hukmidan norozi kishi istalgan amaldorga shikoyat qila olgan.", "F", "Faqat amirga shikoyat qilish mumkin edi."),
        tf("Kutvol shahar va qishloqlarda soqchilikni ta'minlagan.", "T", "U qal'a boshlig'i edi."),
        tf("Amir Temur davlatida diniy martabadagi kishilarni harbiy qozi sud qilgan.", "F", "Ularni shayxulislom sud qilgan."),
        mcq("Butun saltanatda odil sudlovni kim nazorat qilgan?", ["Qozikalon", "Muhtasib", "Arzbegi", "Kutvol"], "Qozikalon — oliy sudya."),
        mcq("Aholining ariza va shikoyatlarini kim ko'rib chiqqan?", ["Arzbegi", "Tavochi", "Devonbegi", "Muftiy"], "Arzbegi mansabini Temur ta'sis etgan."),
        mcq("Odat huquqi asosida ish ko'ruvchi qozi qanday atalgan?", ["Ahdos qozisi", "Shariat qozisi", "Qozikalon", "Shayxulislom"], "Ahdos qozisi."),
        mcq("Mansabni suiiste'mol qilish ishlarini qaysi organ ko'rgan?", ["Adolat devoni", "Sipoh vazirligi", "Xolisa", "Qurultoy"], "Adolat devoni."),
    ], terms=[
        ("Devonbegi", "devonxona boshlig'i"),
        ("Voliy", "viloyat hokimi"),
        ("Kutvol", "qal'a boshlig'i"),
        ("Arzbegi", "ariza va shikoyatlarni ko'ruvchi amaldor"),
        ("Qozikalon", "oliy sudya"),
        ("Muhtasib", "shariat va odob qoidalariga rioyani kuzatuvchi"),
        ("Muftiy", "huquqiy xulosa beruvchi olim"),
    ], dates=[], people=[
        ("Amir Temur", "markazlashgan davlat asoschisi"),
    ]),

    topic(16, "Amir Temurning jahon tarixida tutgan o'rni", TEXT[16], [
        tf("Ioann Grinlo Temur bilan 1401-yilda uchrashgan.", "T", "U Rim papasi va Karl VI ning elchisi edi."),
        tf("\"Temur\" operasini Georg Fridrix Hendel yaratgan.", "T", "1724-yilda."),
        tf("Ibn Arabshoh Temurni faqat maqtab yozgan.", "F", "U Temurni salbiy tasvirlagan."),
        tf("\"Amir Temur\" ordeni 2017-yilda ta'sis etilgan.", "F", "U 1996-yil 26-aprelda ta'sis etilgan."),
        mcq("\"Buyuk Temur\" sahna asarini kim yozgan?", ["Kristofer Marlo", "Uilyam Shekspir", "Klavixo", "Perondino"], "Ingliz dramaturgi."),
        mcq("Temurning Karl VI ga maktubi qayerda saqlanadi?", ["Luvr muzeyida", "Ermitajda", "Britaniya muzeyida", "Prado muzeyida"], "Parijdagi Luvrda."),
        mcq("Yevropa olimlarining Temurga qiziqishi qaysi asrda boshlangan?", ["XVI asr", "XV asr", "XVIII asr", "XIX asr"], "1553-yilda Perondinoning asari bosilgan."),
        mcq("2014-yilda \"Amir Temur\" ordeni bilan qaysi shahar taqdirlangan?", ["Termiz", "Buxoro", "Xiva", "Qarshi"], "Termiz."),
    ], terms=[
        ("Opera", "musiqali sahna asari"),
        ("Libretto", "opera matni"),
        ("Bibliografiya", "asarlar ro'yxati"),
    ], dates=[
        ("1401-yil", "Grinlo Temur bilan uchrashdi"),
        ("1553-yil", "Perondinoning asari bosildi"),
        ("1724-yil", "Hendelning \"Temur\" operasi"),
        ("1996-yil", "\"Amir Temur\" ordeni, Temuriylar tarixi muzeyi"),
    ], people=[
        ("Ioann Grinlo", "Temur haqida yozgan birinchi yevropalik"),
        ("Sharafuddin Ali Yazdiy", "\"Zafarnoma\" muallifi"),
        ("Kristofer Marlo", "ingliz dramaturgi"),
        ("Georg Fridrix Hendel", "nemis kompozitori"),
    ]),
]
