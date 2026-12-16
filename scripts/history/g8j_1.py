"""8-sinf «Jahon tarixi» (2024) — 1–3-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Darslikda Filipp IV dan keyin (1314) darhol Filipp VI taxtga chiqqani aytiladi. Aslida avval Filipp IV ning
  uch o'g'li hukm surgan, Filipp VI Valua 1328-yilda taxtga chiqqan — shunday berildi.
- Filipp II ning "20 viloyatga bo'lish" islohoti raqami tasdiqlanmagan — raqamsiz berildi.
- 1360-yilgi sulhni (Bretinyi) asirdagi otasi o'rniga dofin Karl (keyinchalik Karl V) imzolagan; 1369-yildan
  urush qayta boshlangan — "bir jangda mag'lub" o'rniga shunday berildi.
- Karl Jasur 1477-yilda Nansi yonida shveytsar va lotaringiyaliklarga qarshi jangda halok bo'lgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. XIII–XV asrlarda Yevropa davlatlari"

TEXT = {
    1: [
        "## Feodal tarqoqlik",
        "843-yilgi Verden shartnomasidan keyin Buyuk Karl imperiyasi bo'linib ketdi. 987-yilda Karolinglarning so'nggi vakili vafot etgach, Fransiya taxtiga Kapetinglar sulolasi asoschisi Gugo Kapet chiqdi. Ammo qirolning kuchi juda zaif edi: mamlakat gersog va graflar boshqargan o'nlab mustaqil mulklarga bo'lingan, Burgundiya, Normandiya, Akvitaniya hukmdorlari ba'zan qiroldan ham boyroq edi. Ular qirolni faqat \"tenglarning birinchisi\" deb bilardi. X–XI asrlarda dehqonchilik, hunarmandchilik va savdo o'sib, mehnatning hududiy taqsimoti shakllandi: Flandriya to'qimachilikka, Normandiya temirchilik va chorvachilikka, Burgundiya va Shampan movut va vinochilikka ixtisoslashdi. Eng yirik markaz Sena bo'yidagi Parij edi. Viloyatlarning savdo orqali bog'lanishi birlashuvga zamin yaratdi.",
        "## Birlashtirishning boshlanishi",
        "Birlashtirish Lyudovik VI davrida boshlandi: u mahalliy feodallarga qarshi kurashdi va o'g'li Lyudovik VII ni Akvitaniya malikasi Eleonoraga uylantirdi. Filipp II Avgust davrida bu siyosat izchil davom etdi: inglizlardan Normandiya, Men, Anju, Tyuren va Puatyening bir qismi tortib olindi, Fransiya Atlantika va La Manshga chiqdi. Qirol yerlarida boshqaruv qirolga hisob beradigan amaldorlarga topshirildi. Aholi huquq va majburiyatlari meros bo'lgan uch toifaga bo'lindi: ruhoniylar, zodagonlar (ikkalasi soliqdan ozod) va uchinchi toifa — boy shaharliklar, hunarmandlar, dehqonlar.",
        "## Filipp IV va papa",
        "Filipp IV (1285–1314) Shampan, Navarra va Lion yerlarini qo'shib, mamlakatning katta qismini birlashtirdi. Urushlar xazinani bo'shatgach, u cherkovdan ham soliq talab qildi. Papa Bonifatsiy VIII bunga qarshi chiqib, qirolni cherkovdan chiqarishga tahdid qildi. Qirol vakili yollanma askarlar bilan papa qarorgohiga bostirib kirdi va haqoratlangan papa tez orada vafot etdi. Keyin fransuz arxiyepiskopi Kliment V nomi bilan papa saylandi va Avinyonga ko'chdi. 1309–1377-yillar \"papalarning Avinyon tutqunligi\" deb ataladi.",
        "## General shtatlar",
        "Papaga qarshi kurashda toifalarning qo'llab-quvvatlashiga erishish uchun Filipp IV 1302-yilda Parijda ruhoniylar, dvoryanlar va shaharliklar vakillaridan iborat General shtatlarni chaqirdi. Shundan boshlab qirollar yangi soliq kerak bo'lganda ularni chaqiradigan bo'ldi. General shtatlar uch palatadan iborat bo'lib, har bir palata alohida yig'ilgan; ular muntazam chaqirilmas, qonun qabul qilmas, faqat soliqqa rozilik berardi. Ruhoniylar va dvoryanlar ikki ovoz bilan uchinchi toifani yengib qo'yardi. 1357-yilda General shtatlar soliqlarni nazorat qilish huquqini talab qildi, ammo toifalar o'rtasidagi kelishmovchilik tufayli bu amalga oshmadi. Shunday qilib, XIV asrda Fransiyada qirol toifalar yig'iniga tayanadigan toifaviy monarxiya qaror topdi.",
    ],
    2: [
        "## Sabablar va bahona",
        "1337–1453-yillarda Angliya va Fransiya o'rtasida uzilishlar bilan davom etgan urush Yuz yillik urush deb ataladi. Fransiya o'z hududidagi Angliyaga qarashli boy Akvitaniyani (Gyen) qaytarib olmoqchi edi, Angliya esa vino, meva va otlar beradigan bu viloyatni bermaslikka va yo'qotgan yerlarini qaytarishga intilardi. Ingliz juniga bog'liq to'qimachilik markazi Flandriya ustidagi raqobat ham urushni yaqinlashtirdi. Bahona sulola masalasi bo'ldi: 1328-yilda Kapetinglarning to'g'ri erkak avlodi tugagach, taxtga Valua sulolasidan Filipp VI chiqdi. Filipp IV ning qizidan tug'ilgan nabirasi — ingliz qiroli Eduard III ham taxtga da'vo qildi, ammo fransuz huquqshunoslari \"Sali haqiqati\"ga tayanib, ayol tomonidan taxt meros bo'lmaydi, deb xulosa berdi.",
        "## Kresi va Puatye",
        "1340-yilda inglizlar fransuz flotini yengdi, 1346-yilda Kresi yonidagi jangda Eduard III to'la g'alaba qozondi. Fransuz ritsarlari intizomsiz, har biri shaxsiy shon izlab jang qilardi, inglizlarda esa erkin dehqonlar — yomenlardan iborat uzun kamonli kamonchilar safda tartibli harakat qilgan. Uzun kamon ritsarlarning ustunligini yo'qqa chiqarib, Yevropada urush uslubini o'zgartirdi. 1347-yilda inglizlar Kale portini egalladi. 1356-yilda Puatye jangida tarqoq hujum qilgan fransuzlar yana yengildi, qirol Ioann II (Saxiy) va uning o'g'li asirga tushdi.",
        "## Jakeriya va sulh",
        "Mag'lubiyat, bo'sh xazina va yangi soliqlar mamlakatni og'ir ahvolga soldi. 1358-yilda Bove viloyatida dehqonlar qo'zg'oloni boshlanib, tez orada qo'shni viloyatlarga tarqaldi. Zodagonlar dehqonni kamsitib \"Jak\" deb atagani uchun u Jakeriya nomini oldi. Qo'zg'olonga Gilyom Kal boshchilik qildi; qo'zg'olon uyushmagan va dasturi yo'q edi. Kal sulh bahonasida aldab asir olindi, qo'zg'olonchilar ritsarlar tomonidan shafqatsiz qirildi. 1360-yilda dofin Karl inglizlar bilan og'ir shartli sulh tuzdi. Karl V qirol bo'lgach, qo'shin va flotni isloh qildi va 1369-yildan qayta boshlangan urushda ko'p yerlarni qaytardi.",
        "## Janna d'Ark va urush yakuni",
        "Karl V vafotidan keyin vaziyat yomonlashdi: 1415-yilda Azenkurda fransuzlar qaqshatqich mag'lub bo'ldi, 1420-yilgi Trua shartnomasi bo'yicha Fransiya taxti ingliz qiroli avlodiga va'da qilindi. 1428-yilda inglizlar Orleanni qamal qildi. Shunda Domremi qishlog'idan dehqon qizi Janna d'Ark dofin Karl huzuriga kelib, qo'shin so'radi. 1429-yilda Orlean ozod qilindi — bu urushda burilish bo'ldi, xalq Jannani \"Orlean qizi\" deb atadi. Uning taklifi bilan Karl VII Reymsda toj kiydi. 1430-yilda Janna burgundlarga asir tushib, inglizlarga sotildi; cherkov sudi uni o'limga hukm qildi va u 1431-yil 30-mayda Ruanda gulxanda yoqildi. 1456-yilda hukm noqonuniy deb topildi. Xalq kurashi kuchayib, 1436-yilda Parij ozod qilindi, 1453-yilda inglizlar Bordoda taslim bo'ldi. Angliya qo'lida faqat Kale qoldi (1558-yilgacha).",
        "## Amir Temur va Fransiya",
        "Urushning qizg'in pallasida Fransiyada Karl VI, Movarounnahrda Amir Temur hukmronlik qilardi. 1403-yilda arxiyepiskop Ioann Parijga Temurning maktubini olib keldi; unda ikki tomon savdogarlari erkin borib-kelishi taklif qilingan edi. Karl VI o'sha yili do'stona javob maktubi yo'lladi.",
    ],
    3: [
        "## Urushdan keyingi Fransiya",
        "Yuz yillik urush shahar va qishloqlarni vayron qildi, savdo va hunarmandchilikni izdan chiqardi. Ammo dehqonlar tashlab ketilgan yerlarni tezda qayta ishga soldi, temir eritish va mato to'qish tiklandi. Viloyatlar o'rtasidagi ayirboshlash jonlandi: shimoldan janubga jun, temir, tuz, janubdan shimolga zaytun moyi va vino olib borildi. Markazlashuv iqtisodiyotning o'sishiga yordam berdi.",
        "## Lyudovik XI va Karl Jasur",
        "Urush yillarida o'zboshimcha zodagonlar mamlakat yerlarining katta qismini bo'lib olgan edi. Qirol Lyudovik XI (1461–1483) ularga qarshi kurashga hayotini bag'ishladi. U mohir, lekin hiylakor siyosatchi edi: tahdid, aldov va diplomatiyadan birdek foydalangan. Zodagonlar unga qarshi \"Jamiyat farovonligi uchun\" ittifoqini tuzdi, uning eng kuchli a'zosi Burgundiya gersogi Karl Jasur edi. Qirol avvaliga yengilib, og'ir sulhga rozi bo'ldi, keyin esa gersogning ittifoqchi va yaqinlarini o'z tomoniga og'dirdi. Karl Jasur 1477-yilda halok bo'lgach, uning yerlarining katta qismi qirolga o'tdi; Provans va Marsel ham qo'shildi. Mustaqil qolgan Bretan Lyudovik XI vorislari davrida qo'shib olindi va XV asr oxirida birlashish yakunlandi.",
        "## Markazlashgan davlat",
        "Lyudovik XI ritsarlar va yollanma askarlardan doimiy qo'shin tuzdi va uning uchun yillik soliq joriy qildi. Gersog va graflar yerlarini saqlab qolgan bo'lsa ham, siyosiy mustaqillikdan mahrum bo'ldi. Ichki va tashqi siyosatni, urush va sulhni qirolning o'zi hal qildi, maosh oladigan amaldorlar unga so'zsiz bo'ysundi. U General shtatlarni faqat bir marta chaqirgan. Shu tariqa Fransiya toifaviy monarxiyadan mutlaq monarxiyaga o'ta boshladi.",
        "## Birlashtirish natijalari",
        "Feodal tarqoqlik va o'zaro urushlarga barham berildi, savdogarlar butun mamlakatda xavfsiz savdo qila boshladi. Yagona pul, o'lchov va og'irlik birliklari joriy etildi, savdo floti tashkil qilindi. Italiyadan ipak to'quvchi ustalar olib kelinib, Lion ipakchilik markaziga aylandi. Shu bilan birga, kuchli qirol hokimiyati feodallarning dehqonlar ustidan hukmronligini ham mustahkamladi: dehqonlar va shaharliklar qirolga soliq to'lab, noroziliklar qo'shin bilan bostirilardi.",
    ],
}

TOPICS = [
    topic(1, "Fransiyada markazlashgan davlatning tashkil topishi. General shtatlar", TEXT[1], [
        tf("General shtatlar birinchi marta 1302-yilda chaqirilgan.", "T", "Filipp IV papaga qarshi kurashda toifalar madadini izlagan."),
        tf("1309–1377-yillar \"papalarning Avinyon tutqunligi\" deb ataladi.", "T", "Papalar Avinyonda yashagan."),
        tf("General shtatlar qonunlar qabul qilish huquqiga ega bo'lgan.", "F", "Ular faqat soliqlarga rozilik bergan."),
        tf("Fransiyada ruhoniylar va zodagonlar asosiy soliq to'lovchilar bo'lgan.", "F", "Bu ikki toifa soliqdan ozod edi."),
        mcq("Kapetinglar sulolasi asoschisi kim?", ["Gugo Kapet", "Filipp II Avgust", "Lyudovik VI", "Buyuk Karl"], "U 987-yilda taxtga chiqqan."),
        mcq("Filipp IV bilan to'qnashgan papa kim?", ["Bonifatsiy VIII", "Kliment V", "Urban II", "Grigoriy VII"], "Kliment V keyin Avinyonga ko'chgan."),
        mcq("Normandiya va Anjuni inglizlardan tortib olgan qirol kim?", ["Filipp II Avgust", "Gugo Kapet", "Lyudovik XI", "Karl VII"], "Fransiya Atlantikaga chiqdi."),
        mcq("XIV asrda Fransiyada qanday boshqaruv shakli qaror topdi?", ["Toifaviy monarxiya", "Respublika", "Mutlaq monarxiya", "Imperiya"], "Qirol toifalar yig'iniga tayangan."),
    ], terms=[
        ("General shtatlar", "Fransiyada toifalar vakillik muassasasi (1302–1789)"),
        ("Anafema", "cherkovdan chiqarish"),
        ("Toifaviy monarxiya", "qirol toifalar yig'iniga tayanadigan monarxiya"),
        ("Mehnatning hududiy taqsimoti", "hududlarning ma'lum sohaga ixtisoslashuvi"),
    ], dates=[
        ("843-yil", "Verden shartnomasi"),
        ("987-yil", "Gugo Kapet taxtga chiqdi"),
        ("1302-yil", "General shtatlar chaqirildi"),
        ("1309–1377-yillar", "Avinyon tutqunligi"),
    ], people=[
        ("Filipp II Avgust", "Fransiya qiroli"),
        ("Filipp IV", "Fransiya qiroli (1285–1314)"),
        ("Bonifatsiy VIII", "Rim papasi"),
    ]),

    topic(2, "Yuz yillik urush: sabablari, yakunlari va oqibatlari", TEXT[2], [
        tf("Yuz yillik urush 1337-yilda boshlangan.", "T", "1453-yilda tugagan."),
        tf("Janna d'Ark 1431-yilda Ruanda gulxanda yoqilgan.", "T", "1456-yilda oqlangan."),
        tf("Kresi jangida fransuz ritsarlari ingliz kamonchilarini yengan.", "F", "Inglizlar to'la g'alaba qozongan."),
        tf("Urushdan keyin Angliya Akvitaniyani saqlab qolgan.", "F", "Angliyada faqat Kale qolgan."),
        mcq("Jakeriya qo'zg'oloniga kim boshchilik qilgan?", ["Gilyom Kal", "Uot Tayler", "Jan Gus", "Etyen Marsel"], "U aldov bilan asir olingan."),
        mcq("Janna d'Ark qaysi shaharni qamaldan qutqargan?", ["Orlean", "Kale", "Bordo", "Ruan"], "1429-yilda."),
        mcq("Puatye jangida asirga tushgan fransuz qiroli kim?", ["Ioann II", "Karl V", "Filipp VI", "Karl VII"], "1356-yilda."),
        mcq("Ingliz qo'shinining g'alabasini nima ta'minlagan?", ["Intizomli kamonchilar", "To'plar", "Ritsar otliqlari", "Flot"], "Yomen kamonchilar uzun kamon bilan qurollangan."),
    ], terms=[
        ("Yomen", "Angliyadagi erkin kichik yer egasi"),
        ("Dofin", "Fransiya taxti vorisi"),
        ("Jakeriya", "1358-yilgi dehqonlar qo'zg'oloni"),
        ("Flot", "harbiy yoki savdo kemalari majmui"),
    ], dates=[
        ("1337–1453-yillar", "Yuz yillik urush"),
        ("1346-yil", "Kresi jangi"),
        ("1358-yil", "Jakeriya"),
        ("1429-yil", "Orlean ozod qilindi"),
    ], people=[
        ("Eduard III", "Angliya qiroli"),
        ("Janna d'Ark", "Fransiya xalq qahramoni"),
        ("Karl VII", "Fransiya qiroli"),
        ("Gilyom Kal", "Jakeriya rahbari"),
    ]),

    topic(3, "Fransiyani birlashtirishning tugallanishi va uning natijalari", TEXT[3], [
        tf("Lyudovik XI doimiy qo'shin tuzgan.", "T", "Uning uchun yillik soliq joriy qilingan."),
        tf("Italiyalik ustalar tufayli Lion ipakchilik markaziga aylangan.", "T", "Ular Lionga joylashtirilgan."),
        tf("Lyudovik XI General shtatlarni har yili chaqirgan.", "F", "U ularni faqat bir marta chaqirgan."),
        tf("Birlashuv dehqonlarni feodallarga qaramlikdan to'liq ozod qilgan.", "F", "Feodallar hukmronligi aksincha mustahkamlangan."),
        mcq("Lyudovik XI ning asosiy raqibi kim edi?", ["Karl Jasur", "Eduard III", "Filipp VI", "Gilyom Kal"], "Burgundiya gersogi."),
        mcq("Lyudovik XI qaysi yillarda hukmronlik qilgan?", ["1461–1483", "1285–1314", "1422–1461", "1337–1453"], "1461–1483."),
        mcq("Lyudovik XI davrida mustaqil qolib, keyin qo'shilgan hudud qaysi?", ["Bretan", "Burgundiya", "Provans", "Normandiya"], "Vorislari davrida qo'shilgan."),
        mcq("Birlashuv natijasida nima joriy etildi?", ["Yagona pul va o'lchovlar", "Respublika", "Ko'p partiyalilik", "Erkin saylov"], "Savdo osonlashdi."),
    ], terms=[
        ("Markazlashgan davlat", "yagona hokimiyat ostida birlashgan davlat"),
        ("Mutlaq monarxiya", "cheklanmagan yakka hukmronlik"),
        ("Feodal tarqoqlik", "davlatning mustaqil mulklarga bo'linib ketishi"),
    ], dates=[
        ("1471–1475-yillar", "Frank-Burgund to'qnashuvlari"),
        ("1477-yil", "Karl Jasur halok bo'ldi"),
        ("XV asr oxiri", "Fransiyani birlashtirish yakunlandi"),
    ], people=[
        ("Lyudovik XI", "Fransiya qiroli"),
        ("Karl Jasur", "Burgundiya gersogi"),
    ]),
]
