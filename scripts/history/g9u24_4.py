"""9-sinf «O'zbekiston tarixi» (2024, yangi nashr) — II bob, 14–16-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yekaterina II yuborgan pul miqdori (darslikda 50 ming rubl) manbalarda turlicha — son berilmadi.
- Chor minor 1995-yilda alohida YUNESKO ro'yxatiga kiritilmagan (Buxoro tarixiy markazi — 1993-yil) — sana tuzatildi.
- «Amir» unvonini rasman birinchi bo'lib Shohmurod qo'llagani manbalarda ko'p uchraydi; savollarda bu unvon so'ralmaydi.
- Konolli va Stoddart 1842-yilda Buxoroda qatl etilgani qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "Mamlakatimiz tarixida ashtarxoniylar va mang'itlar sulolasi"

TEXT = {
    14: [
        "## Mang'itlarning yuksalishi",
        "XVIII asrda Farg'ona vodiysi ajralib chiqdi, Nodirshoh bosqini Buxoroni yanada zaiflashtirdi. Saroyda mang'itlar yetakchisi Muhammad Hakimbiy kuchaydi: u devonbegi, otaliq va bosh vazir bo'ldi. 1743-yilda vafot etgach, o'rnini o'g'li Muhammad Rahimbiy oldi. 1747-yilda Nodirshoh o'ldirilgani unga yo'l ochdi.",
        "## Buxoro amirligi",
        "Muhammad Rahimbiy 1756-yilda hokimiyatni to'liq egalladi. Mang'itlar Chingizxon avlodidan emas edi, shu bois davlat asta-sekin Buxoro amirligi deb atala boshladi. Sulola 1920-yilgacha hukm surdi. Rahimbiydan keyin davlatni amakisi Doniyolbiy boshqardi.",
        "## Shohmurod",
        "1785-yilgi qo'zg'olondan keyin taxtga Shohmurod chiqdi. U buxoroliklarni ko'p soliqlardan ozod etuvchi tarxon yorlig'ini berdi, bo'sh yerlarni aholiga tarqatdi, Marvni qaytarib oldi. Oddiy hayot kechirgani uchun xalq uni \"amiri ma'sum\", ya'ni begunoh amir deb atagan.",
        "## Amir Nasrulla",
        "Nasrulla qo'shinni qayta tuzdi va Shahrisabzni uzoq yurishlardan so'ng bo'ysundirdi. 1842-yilda Qo'qonni egalladi, ammo noibi Ibrohim parvonachining zulmi qo'zg'olonga sabab bo'ldi. Ikki oydan so'ng Sherali Qo'qonni qaytarib oldi.",
        "## Davlat boshqaruvi",
        "Amirdan keyingi ikkinchi shaxs qushbegi — bosh vazir edi, u Arkda o'tirgan. Devonbegi moliya va zakotga mas'ul bo'lib, quyi qushbegi deb ham atalgan. Qo'shinni to'pchiboshi boshqargan, xavfsizlikka ko'kaldosh, davlat bayrog'iga to'qsabo javob bergan. Dodxoh arzlarni amirga yetkazgan. Qozikalon muftiylarni tayinlagan.",
    ],
    15: [
        "## Aholi",
        "Aholining ko'pi vohalarda yashovchi o'troq dehqon, hunarmand va savdogarlar edi. Mang'it, qipchoq, nayman, kenagas, saroy kabi urug'lar alohida hududlarda joylashgan. Amirlikda arab, fors, turkman, qoraqalpoq, qozoq, yahudiy, hind, tatar va boshqa xalqlar ham yashagan.",
        "## Dehqonchilik",
        "Zarafshon vohasida eski ariqlar tozalandi, Darg'om arig'idagi to'g'on tiklandi. Suvli yerlardan yiliga ikki marta hosil olingan. Bug'doy, sholi, jo'xori, kunjut, tamaki va bo'yoq o'simliklari ekilgan. Rossiyada talab oshgani uchun paxta maydonlari kengaydi. 1832-yilda Buxoroga kelgan ingliz Aleksandr Byorns bu yerning qovunlariga tengi yo'q deb yozgan.",
        "## Shaharlar va savdo",
        "Mang'it amirlari Samarqandni qayta tikladi va unga aholi ko'chirdi. Buxoro, Qarshi va Shahrisabz ham savdo tufayli o'sdi. Ammo boyligi ortgan amaldor va savdogarlar foydani ishlab chiqarishga emas, yangi yer va do'konlar sotib olishga sarfladi. Bu iqtisodiy taraqqiyotni sekinlashtirdi.",
        "## Pul islohoti",
        "1785-yilda Shohmurod pul islohoti o'tkazdi. Kichik, dumaloq, sof kumushli tanga chiqarildi, eskilari muomaladan olindi.",
        "## Tashqi siyosat",
        "Usmoniylar Shohmuroddan Rossiyaga qarshi chiqishni so'radi, u esa qurol yuborilishini shart qildi. Amirlik Istanbuldan ustalar va kitoblar so'ragan, lekin faqat kitob olgan. XIX asrda inglizlar — Murkroft, Byorns, Konolli va Stoddart Buxoroga kelib, yo'llar va siyosiy ahvolni o'rgandi. Konolli bilan Stoddart 1842-yilda qatl etildi. Rossiya esa raqobatdan xavotirlanib, Turkistonni egallash rejasini tuza boshladi.",
    ],
    16: [
        "## Ilm-fan ahvoli",
        "Bu davrda madrasalar ishlab turdi, yangilari ham qurildi. Lekin Yevropada Nyuton va Leybnis kashfiyotlar qilgan paytda Buxoroda aniq fanlar deyarli rivojlanmadi, dunyo yangiliklaridan xabarsizlik kuchaydi.",
        "## Shohmurod va Samarqand",
        "Shohmurod davrida bo'shab qolgan Samarqand tiklandi: 24 ta mavze qurilib, sharqiy viloyatlardan oilalar ko'chirib keltirildi. Shahar markazida olti qirrali Chorsu barpo etildi. Uning oltita yo'lagi shahar darvozalari soniga mos kelgan. Bino hozir ko'rgazma zali sifatida ishlaydi.",
        "## Buxoro yodgorliklari",
        "Xalifa Xudoydod majmuasi masjid, madrasa va sardobadan iborat bo'lib, XVIII asr oxirida qurila boshlagan. Chor minor 1807-yilda Xalifa Niyozqul mablag'iga barpo etilgan. Uning to'rt minorali darvozaxonasi ichida kutubxona bo'lgan. Buxoroning tarixiy markazi 1993-yilda YUNESKO merosi ro'yxatiga kirdi.",
        "## Madrasalar",
        "XIX asr birinchi yarmida Buxoroda 360 ga yaqin masjid bo'lgan. Byorns shaharda 366 ta katta-kichik madrasa borligini yozgan. Turli mamlakatlardan kelgan talabalar yetti-sakkiz yil o'qigan. Amir Haydar Samarqandda madrasa qurdirdi. Qarshida esa sut sotuvchi ayol — Guli mablag'iga madrasa qurilgan.",
        "## Asarlar",
        "Tarix bo'yicha \"Tuhfat al-xoniy\", \"Tarixi amir Haydar\", \"Fathnomayi sultoniy\" kabi asarlar yozildi. Muhammad Sharif Buxoriyning tibbiyotga oid asariga sharhlar bitildi. Shunday qilib, ilm asosan tarix, adabiyot, din va an'anaviy tibbiyot doirasida qoldi, tabiiy fanlar esa orqada edi.",
    ],
}

TOPICS = [
    topic(14, "Mang'itlar boshqaruvi davri", TEXT[14], [
        tf("Mang'itlar sulolasi 1920-yilgacha hukm surgan.", "T", "Sulola hokimiyatni 1756-yilda to'liq egallagan."),
        tf("Shohmurod dabdabali hayotni yaxshi ko'rgan.", "F", "U juda oddiy yashagan, xalq uni \"amiri ma'sum\" degan."),
        tf("Amir Nasrulla 1842-yilda Qo'qonni egallagan.", "T", "Lekin Buxoro hokimiyati u yerda ikki oy turgan."),
        tf("Doniyolbiy Marvda tug'ilgan.", "N", "Uning tug'ilgan joyi matnda aytilmagan."),
        mcq("Mang'itlar davrida bosh vazir kim bo'lgan?", ["Qushbegi", "To'qsabo", "Dodxoh", "Inoq"], "Qushbegi amirdan keyingi ikkinchi shaxs edi."),
        mcq("Tarxon yorlig'i nima bergan?", ["Soliqlardan ozod qilgan", "Harbiy xizmatga chaqirgan", "Savdoni taqiqlagan", "Yangi soliq joriy etgan"], "Uni Shohmurod buxoroliklarga bergan."),
        mcq("Buxoroliklarga qarshi Qo'qonni kim qaytarib oldi?", ["Sherali", "Olloqulixon", "Ibrohim parvonachi", "Umarxon"], "Ibrohim parvonachi Buxoro noibi edi va xalqqa zulm qilgan."),
        mcq("Davlat bayrog'iga qaysi mansabdor javob bergan?", ["To'qsabo", "Ko'kaldosh", "Devonbegi", "Otaliq"], "To'qsabo bayroqdor deb ham atalgan."),
    ], terms=[("Tarxon yorlig'i", "soliqlardan ozod qiluvchi hujjat"), ("Qushbegi", "Buxoro amirligida bosh vazir"), ("Noib", "hukmdor o'rniga boshqaradigan vakil")],
       dates=[("1756-yil", "mang'itlar hokimiyatni to'liq egalladi"), ("1785–1800", "Shohmurod hukmronligi"), ("1842-yil", "Nasrullaning Qo'qonga yurishi")],
       people=[("Muhammad Rahimbiy", "mang'itlar sulolasining asoschisi"), ("Shohmurod", "\"amiri ma'sum\" nomini olgan hukmdor"), ("Amir Nasrulla", "Buxoro amiri")]),
    topic(15, "Mang'itlar davrida ijtimoiy-iqtisodiy hayot", TEXT[15], [
        tf("Suvli yerlardan yiliga ikki marta hosil olingan.", "T", "Suvli yerlar lalmi yerlardan ko'p bo'lgan."),
        tf("Boylar foydani asosan ishlab chiqarishga sarflagan.", "F", "Ular yangi yer va do'konlar sotib olgan."),
        tf("Rossiyada talab oshgani paxta maydonlarini kengaytirgan.", "T", "Paxta tashqi savdoda muhim tovar bo'lgan."),
        tf("Byorns Buxoroda qovun ekkan.", "N", "U qovunlarni maqtagan, ekkani haqida ma'lumot yo'q."),
        mcq("Shohmurod pul islohotini qachon o'tkazdi?", ["1785-yilda", "1708-yilda", "1756-yilda", "1842-yilda"], "Sof kumushli kichik tanga chiqarilgan."),
        mcq("Istanbul Buxoroning iltimosiga javoban nima yubordi?", ["Faqat kitoblar", "Zambaraklar", "Harbiy ustalar", "Qo'shin"], "Buxoro qurol va ustalar ham so'ragan edi."),
        mcq("Buxoroda qatl etilgan inglizlar kimlar?", ["Konolli va Stoddart", "Murkroft va Trebek", "Byorns va Jenkinson", "Nyuton va Leybnis"], "Bu 1842-yilda bo'lgan."),
        mcq("Amirlar qaysi shaharni qayta tiklab, aholi ko'chirgan?", ["Samarqandni", "Xivani", "Qo'qonni", "Toshkentni"], "Samarqand avval bo'shab qolgan edi."),
    ], terms=[("Suvli yer", "ariq suvi bilan sug'oriladigan yer"), ("Ro'yon", "qizil bo'yoq olinadigan o'simlik")],
       dates=[("1785-yil", "Shohmurodning pul islohoti"), ("1832-yil", "A. Byornsning Buxoroga kelishi")],
       people=[("Aleksandr Byorns", "Buxoroga kelgan ingliz elchisi"), ("Shohmurod", "pul islohotini o'tkazgan amir")]),
    topic(16, "Mang'itlar davrida ilm-fan va madaniyat", TEXT[16], [
        tf("Samarqanddagi olti qirrali Chorsu Shohmurod davrida qurilgan.", "T", "Olti yo'lak shahar darvozalari soniga mos."),
        tf("Bu davrda Buxoroda aniq fanlar Yevropadagidek rivojlangan.", "F", "Dunyo yangiliklaridan xabarsizlik kuchaygan edi."),
        tf("Chor minor 1807-yilda qurilgan.", "T", "U Xalifa Niyozqul mablag'iga barpo etilgan."),
        tf("Leybnis Buxoroga xat yozgan.", "N", "Matnda bu haqda aytilmagan."),
        mcq("Byorns Buxoroda nechta madrasa borligini yozgan?", ["366 ta", "100 ta", "24 ta", "39 ta"], "U katta va kichik madrasalarni birga sanagan."),
        mcq("Qarshidagi madrasalardan biri kimning mablag'iga qurilgan?", ["Sut sotuvchi Gulining", "Amir Nasrullaning", "Yalangto'sh Bahodirning", "Ingliz elchisining"], "Bu Amir Haydar davrida bo'lgan."),
        mcq("Buxoro tarixiy markazi YUNESKO ro'yxatiga qachon kirgan?", ["1993-yilda", "1807-yilda", "1920-yilda", "2015-yilda"], "Ro'yxatga Buxoroning butun tarixiy markazi kiritilgan."),
        mcq("Shohmurod Samarqandda nechta mavze qurdirgan?", ["24 ta", "6 ta", "12 ta", "360 ta"], "Bu yerga sharqiy viloyatlardan oilalar ko'chirilgan."),
    ], terms=[("Chorsu", "chorrahadagi usti yopiq bozor binosi"), ("Sardoba", "usti gumbazli suv ombori"), ("Mavze", "shahar dahasi, mahalla")],
       dates=[("1807-yil", "Chor minor qurildi"), ("1800–1826", "Amir Haydar hukmronligi")],
       people=[("Xalifa Xudoydod", "Buxorodagi majmua asoschisi"), ("Xalifa Niyozqul", "Chor minorni qurdirgan boy"), ("Amir Haydar", "Samarqandda madrasa qurdirgan amir")]),
]
