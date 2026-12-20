"""7-sinf «O'zbekiston tarixi» (2017) — III bob, 22–25-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Torobiy qo'zg'olonida mo'g'ullar birinchi jangda yengilgan, lekin rahbarlar ham halok bo'lgan — shunday berildi.
- «Turkiston» nomi VII asrdagi hujjatlarda uchraydi; hamma hududga nisbatan ishlatilishi keyinroq — ehtiyot bayon qilindi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Movarounnahrda mustaqil davlatlarning tashkil topishi"

TEXT = {
    22: [
        "## Nasaviy guvohligi",
        "Jaloliddin haqida eng ishonchli ma'lumotni uning kotibi Muhammad Nasaviy qoldirgan. U sultonning yurishlarida birga bo'lgan. 1241-yilda \"Sulton Jaloliddin Manguberdining hayoti\" haqidagi asarini yozgan. Uning yozishicha, sulton o'rta bo'yli, jiddiy va kamgap bo'lgan. U adolatni sevgan, lekin urush zamoni uni qattiqqo'l bo'lishga majbur qilgan.",
        "## Boshqa tarixchilar",
        "Arab tarixchisi Ibn al-Asir shu davr voqealarini \"al-Komil fit-tarix\" kitobida yozgan. Juvayniy \"Tarixi jahonkusho\" asarida Sind jangini tasvirlagan. Mirxond va Mirzo Ulug'bek ham uning jasoratini tilga olgan. Hatto dushman tomondagi mualliflar ham Jaloliddinni maqtagan.",
        "## Xalq xotirasi",
        "Xalq Jaloliddinni ozodlik uchun kurashgan botir deb biladi. Maqsud Shayxzoda 1944-yilda \"Jaloliddin Manguberdi\" dramasini yozgan. O'sha paytda Ikkinchi jahon urushi ketayotgan edi. Asar odamlarda vatanparvarlik tuyg'usini kuchaytirgan.",
        "## Mustaqillik yillari",
        "1999-yilda Jaloliddin tavalludining 800 yilligi nishonlandi. Urganchda unga haykal o'rnatildi. 2000-yilda \"Jaloliddin Manguberdi\" ordeni ta'sis etildi. U yurt himoyasida jasorat ko'rsatgan harbiylarga beriladi. Ko'chalar va maktablarga ham uning nomi qo'yilgan.",
        "## Tarix sabog'i",
        "Jaloliddin hayoti bizga bir necha saboq beradi. Birinchisi — yurtni sevish va uni oxirigacha himoya qilish. Ikkinchisi — birlikning qadri. Sarkardalar o'lja talashgani va qo'shnilar yordam bermagani uchun g'alaba qo'ldan ketdi. Uchinchisi — xiyonat eng kuchli qo'shinni ham yengishi mumkin.",
    ],
    23: [
        "## Ulusning tuzilishi",
        "Chingizxon bosib olgan yerlarini o'g'illariga bo'lib berdi. Movarounnahr, Yettisuv va Sharqiy Turkiston Chig'atoyga tegdi. Bu yerlar Chig'atoy ulusi deb ataldi. Xon qarorgohi Ili daryosi bo'yida edi.",
        "## Mahmud Yalavoch",
        "Movarounnahrni xon nomidan xorazmlik savdogar Mahmud Yalavoch boshqardi. U Xo'jandda turgan. Harbiy ishlar va soliqlar mo'g'ul amaldorlari qo'lida edi. Dorug'achi aholini ro'yxatga olgan. Bosqoqlar esa viloyatlarda tartibni nazorat qilgan.",
        "## Soliqlar",
        "Dehqonlar hosilning o'ndan birini \"kalon\" sifatida bergan. Chorvadorlar \"qopchur\" solig'ini to'lagan. Hunarmand va savdogarlardan \"targ'u\" olingan, u mahsulotning o'ttizdan biriga teng edi. Shulen degan oziq-ovqat solig'i ham bo'lgan. Bundan tashqari tuz, jun va kumush yig'ilgan. Soliq yig'ish huquqi ko'pincha ijaraga berilgan. Ijarachi esa belgilanganidan ko'p undirgan.",
        "## Mahmud Torobiy qo'zg'oloni",
        "1238-yilda Buxoro yaqinidagi Torob qishlog'ida xalq qo'zg'oldi. Uni g'alvir yasovchi usta Mahmud boshqardi. Olim Shamsiddin Mahbubiy unga yordam berdi. Qo'zg'olonchilar Buxoroni oldi. Boylar va mo'g'ul amaldorlari qochib ketdi. Karmana yaqinidagi jangda mo'g'ullar yengildi, lekin Mahmud va Mahbubiy ham halok bo'ldi.",
        "## Oqibati",
        "Mahmudning ukalari Muhammad va Ali kurashni davom ettirdi. Bir hafta o'tmay katta mo'g'ul qo'shini keldi va qo'zg'olonni bostirdi. Shunga qaramay, Chig'atoy Mahmud Yalavochni ishdan oldi. Uning o'rniga o'g'li Ma'sudbek noib bo'ldi. Yalavoch esa Pekinga hokim qilib yuborildi.",
    ],
    24: [
        "## Tartib o'rnatish",
        "XIII asr o'rtalarida ba'zi mo'g'ul xonlari shaharlarni vayron qilish foyda bermasligini tushundi. Ulug' xoqon Munke maxsus farmon chiqardi. Yomlarda, ya'ni yo'l bekatlarida olinadigan otlar soni belgilandi. Elchilarga xalqdan ortiqcha ovqat va ot so'rash taqiqlandi.",
        "## Pul islohotlari",
        "1271-yilda noib Ma'sudbek pul islohoti o'tkazdi. O'n olti shaharda bir xil vaznli sof kumush tanga chiqarildi. Keyin Kebekxon (1318–1326) ham yagona pul joriy qildi. Katta kumush tanga dinor, kichigi dirham deyilgan. Xalq ularni \"kepaki\" deb atagan.",
        "## Qarshi shahri",
        "Kebekxon qarorgohini Movarounnahrga ko'chirgan birinchi Chig'atoy xoni edi. U Nasaf yaqinida saroy qurdirdi. Mo'g'ulcha saroy \"qarshi\" deyilgan. Asta-sekin butun shahar Qarshi deb atala boshladi. Savdo va hunarmandchilik ham jonlandi. Urganch, Buxoro va Samarqand qayta tiklandi.",
        "## Yer egaligi",
        "Mo'g'ullar davrida yer to'rt turga bo'lingan. Mulki devon — davlat yeri, mulki inju — xonlar yeri, mulki vaqf — masjid va madrasa yeri, mulk — xususiy yer. Xizmat uchun suyurg'ol yerlari berilgan. Ular soliqdan ozod bo'lgan va meros qolgan.",
        "## Ulusning bo'linishi",
        "Mo'g'ullarning bir qismi o'troq hayot va islomni qabul qilishni xohladi. Boshqalari eski ko'chmanchi odatlarini saqladi. Ular bir-birini \"qoraunas\" va \"jete\" deb haqorat qilardi. XIV asrning 40-yillarida ulus ikkiga bo'lindi. Sharqi Mo'g'uliston deb ataldi, 1348-yilda u yerda Tug'luq Temur xon bo'ldi. G'arbida Movarounnahr alohida qoldi.",
    ],
    25: [
        "## Xalq qanday shakllanadi?",
        "Hech bir xalq bir kunda paydo bo'lmaydi. Turli qabilalar asrlar davomida yonma-yon yashaydi, savdo qiladi, quda bo'ladi. Ularning tili va odatlari yaqinlashadi. Bu jarayon etnik jarayon deb ataladi. O'zbek xalqi ham shunday shakllangan.",
        "## Asosiy ildizlar",
        "O'zbek xalqining asosini qadimgi mahalliy aholi tashkil etadi. Bular so'g'diylar, baqtriylar, xorazmiylar, farg'onaliklar va shoshliklardir. Ularga sak va massagetlar ham qo'shilgan. Ular sug'orma dehqonchilik, hunarmandchilik va chorvachilik bilan shug'ullangan. Yurtimizda qadimdan turkiy va sharqiy eroniy tillar birga ishlatilgan.",
        "## Qang' davri",
        "Qang' davlatida turkiy aholi ko'paydi. Uning madaniyatini olimlar \"Qovunchi madaniyati\" deb ataydi. Shu davrda hozirgi o'zbek va vohalardagi tojiklarga xos tashqi qiyofa shakllana boshladi. Keyin kushonlar, xioniylar, kidariylar va eftallar ham aholiga qo'shildi.",
        "## Turk xoqonligi va undan keyin",
        "VI–VII asrlarda ko'p turkiy qabilalar vohalarga kelib o'troqlashdi. Ular mahalliy odamlardan dehqonchilikni o'rgandi. Mahalliylar esa turkiy tilni o'zlashtirdi. O'lkamizga nisbatan \"Turkiston\" nomi ham ishlatila boshladi. Arablar davrida islom umumiy dinga aylanib, odamlarni yaqinlashtirdi.",
        "## Yakuniy bosqich",
        "IX–XII asrlarda o'zbek xalqining shakllanishi asosan yakunlandi. Qoraxoniylar davrida hokimiyat turkiy sulolalar qo'liga o'tdi. Turkiy til keng yoyildi va umumiy tilga aylandi. \"O'zbek\" nomi esa xalqqa nisbatan ancha keyin qo'llanila boshladi. Demak, xalqning yoshi uning nomidan katta bo'ladi.",
    ],
}

TOPICS = [
    topic(22, "Jaloliddin Manguberdi — Vatan qahramoni", TEXT[22], [
        tf("Nasaviy Jaloliddinning kotibi bo'lgan.", "T", "Shuning uchun uning asari qimmatli."),
        tf("Jaloliddin tavalludining 800 yilligi 1991-yilda nishonlangan.", "F", "1999-yilda nishonlangan."),
        tf("\"Jaloliddin Manguberdi\" ordeni harbiylarga beriladi.", "T", "U 2000-yilda ta'sis etilgan."),
        tf("Jaloliddin haqida faqat o'zbek mualliflari yozgan.", "F", "Arab va fors tarixchilari ham yozgan."),
        mcq("1944-yilda Jaloliddin haqida drama yozgan shoir kim?", ["Maqsud Shayxzoda", "Alisher Navoiy", "Hamid Olimjon", "Firdavsiy"], "Urush yillarida yozilgan."),
        mcq("\"Tarixi jahonkusho\" muallifi kim?", ["Juvayniy", "Nasaviy", "Mirxond", "Ibn Sino"], "U mo'g'ullar davri tarixchisi."),
        mcq("Nasaviy asarini qachon yozgan?", ["1241-yil", "1221-yil", "1341-yil", "1999-yil"], "Sultonning o'limidan o'n yil keyin."),
        mcq("Jaloliddin taqdiridan asosiy saboq qaysi?", ["Birlik bo'lmasa, jasorat yetarli emas", "Urushda faqat boylik muhim", "Elchi kerak emas", "Qal'a hamma narsani hal qiladi"], "Sarkardalar va qo'shnilar birlasha olmagan."),
    ], terms=[
        ("Kotib", "hukmdorning yozuv ishlarini yurituvchi"),
        ("Orden", "davlat mukofoti"),
    ], dates=[
        ("1241-yil", "Nasaviy asari yozildi"),
        ("1944-yil", "Maqsud Shayxzoda dramasi"),
        ("1999-yil", "800 yillik yubiley"),
        ("2000-yil", "\"Jaloliddin Manguberdi\" ordeni"),
    ], people=[
        ("Shahobiddin Muhammad Nasaviy", "Jaloliddinning kotibi va tarixchisi"),
        ("Maqsud Shayxzoda", "shoir va dramaturg"),
    ]),

    topic(23, "Chig'atoy ulusining tashkil topishi", TEXT[23], [
        tf("Mahmud Yalavoch Xo'jandda turib boshqargan.", "T", "U Movarounnahr noibi edi."),
        tf("Torobiy qo'zg'oloni Samarqandda boshlangan.", "F", "Buxoro yaqinidagi Torobda boshlangan."),
        tf("Kalon — dehqonlardan olingan soliq.", "T", "Hosilning o'ndan biri."),
        tf("Mahmud Torobiy boy savdogar edi.", "F", "U g'alvir yasovchi hunarmand edi."),
        mcq("Savdo va hunardan olingan soliq qaysi?", ["Targ'u", "Qopchur", "Kalon", "Shulen"], "O'ttizdan bir miqdorida."),
        mcq("Yalavoch o'rniga kim noib bo'ldi?", ["Ma'sudbek", "Kebekxon", "Shamsiddin Mahbubiy", "Munke"], "U Yalavochning o'g'li edi."),
        mcq("Torobiy qo'zg'oloni qachon bo'ldi?", ["1238-yil", "1221-yil", "1348-yil", "1271-yil"], "Og'ir soliqlar sabab bo'lgan."),
        mcq("Soliqni ijaraga berish xalqqa qanday ta'sir qildi?", ["Yig'im ko'payib, zulm oshdi", "Soliq yo'q bo'ldi", "Hunarmandlar boyidi", "Yer tekin berildi"], "Ijarachi ortiqcha undirgan."),
    ], terms=[
        ("Ulus", "xonzodaga berilgan yer va xalq"),
        ("Qopchur", "chorvadan olinadigan soliq"),
        ("Dorug'achi", "mo'g'ullarning nazoratchi amaldori"),
        ("Barot", "soliqni ijaraga berish tartibi"),
    ], dates=[
        ("1224-yil", "Chig'atoy ulusi tuzildi"),
        ("1238-yil", "Mahmud Torobiy qo'zg'oloni"),
    ], people=[
        ("Mahmud Yalavoch", "Movarounnahr noibi"),
        ("Mahmud Torobiy", "qo'zg'olon rahbari, hunarmand"),
        ("Shamsiddin Mahbubiy", "Torobiyning safdoshi, olim"),
    ]),

    topic(24, "Chig'atoy ulusida ijtimoiy-iqtisodiy va madaniy hayot", TEXT[24], [
        tf("\"Qarshi\" mo'g'ulcha \"saroy\" degani.", "T", "Shahar nomi shundan."),
        tf("Suyurg'ol yerlaridan eng ko'p soliq olingan.", "F", "Ular soliqdan ozod edi."),
        tf("Ma'sudbek islohoti 1271-yilda o'tkazilgan.", "T", "16 shaharda tanga zarb qilingan."),
        tf("Chig'atoy ulusi hech qachon bo'linmagan.", "F", "XIV asr 40-yillarida bo'lingan."),
        mcq("Kebekxon tangasi qanday atalgan?", ["Kepaki", "Fals", "Shulen", "Barot"], "Xon nomidan olingan."),
        mcq("Mulki inju nima?", ["Hukmdor va noiblar yeri", "Masjid yeri", "Davlat yeri", "Xususiy yer"], "To'rt yer turidan biri."),
        mcq("Mo'g'uliston xoni kim bo'ldi?", ["Tug'luq Temur", "Kebekxon", "Ma'sudbek", "Torobiy"], "1348-yilda."),
        mcq("Mo'g'ullar nega ikki guruhga bo'lindi?", ["O'troq hayotga munosabati har xil edi", "Tili har xil edi", "Poytaxti yo'q edi", "Zilzila bo'lgani uchun"], "Biri shaharni, ikkinchisi ko'chishni afzal ko'rgan."),
    ], terms=[
        ("Yom", "ot almashtiriladigan yo'l bekati"),
        ("Suyurg'ol", "xizmat uchun berilgan, soliqsiz, merosiy yer"),
        ("Mulki devon", "davlat yeri"),
    ], dates=[
        ("1271-yil", "Ma'sudbek pul islohoti"),
        ("1318–1326-yillar", "Kebekxon hukmronligi"),
        ("1348-yil", "Tug'luq Temur Mo'g'uliston xoni"),
    ], people=[
        ("Ma'sudbek", "noib, pul islohotchisi"),
        ("Kebekxon", "poytaxtni Movarounnahrga ko'chirgan xon"),
    ]),

    topic(25, "Etnik jarayonlar va o'zbek xalqining shakllanishi", TEXT[25], [
        tf("O'zbek xalqi asosini mahalliy qadimgi aholi tashkil etadi.", "T", "So'g'diylar, baqtriylar, xorazmiylar va boshqalar."),
        tf("Xalq bir yilda shakllanadi.", "F", "Bu asrlar davom etadi."),
        tf("\"Qovunchi madaniyati\" Qang' davri bilan bog'liq.", "T", "Arxeologlar shunday atagan."),
        tf("Yurtimizda qadimda faqat bitta til bo'lgan.", "F", "Turkiy va sharqiy eroniy tillar birga ishlatilgan."),
        mcq("O'zbek xalqi asosan qachon shakllanib bo'ldi?", ["IX–XII asrlarda", "I asrda", "XIX asrda", "XVII asrda"], "Yakuniy bosqich Qoraxoniylar davriga to'g'ri keladi."),
        mcq("Etnik jarayon nima?", ["Qabila va xalqlarning asta-sekin qo'shilishi", "Soliq turi", "Urush usuli", "Qurilish uslubi"], "Til va odatlar yaqinlashadi."),
        mcq("\"Turkiston\" nimani bildiradi?", ["Turkiy aholi yashaydigan o'lka", "Katta cho'l", "Arab viloyati", "Daryo bo'yi"], "Nom VII asrdan uchraydi."),
        mcq("Qaysi davrda hokimiyat turkiy sulolaga o'tib, til yoyildi?", ["Qoraxoniylar", "Afrig'iylar", "Umaviylar", "Somoniylar"], "Umumiy til shakllangan."),
    ], terms=[
        ("Etnik jarayon", "qabila va xalqlarning asrlar davomida qo'shilishi"),
        ("Etnogenez", "xalqning kelib chiqishi"),
        ("Antropologiya", "odam tuzilishi va qiyofasini o'rganuvchi fan"),
    ], dates=[("IX–XII asrlar", "o'zbek xalqi shakllanishining yakuniy bosqichi")]),
]
