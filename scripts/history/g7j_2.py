"""7-sinf «Jahon tarixi» (2022) — 4, 5-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi aniq bo'lmagan sanalar (Kanut 1013, Genrix II 1014–1024, Shtaufenlar 1137) matnga kiritilmadi
yoki umumiyroq berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarda Yevropa xalqlari (V–XIII asrlar)"

TEXT = {
    4: [
        "## Britaniyaning tub aholisi",
        "Britaniya Yevropaning shimoli-g'arbida joylashgan. Miloddan avvalgi I ming yillikda bu yerda kelt qabilalari — brittlar yashagan, orolning shimolida (hozirgi Irlandiya va Shotlandiya) esa skott va pikt qabilalari bo'lgan. Milodiy 43-yildan rimliklar orolning katta qismini bosib olib, Janubiy Britaniyada qariyb 400 yil hukmronlik qildi. Ular Temza sohilida London shahrini barpo etgan va u to'rt asr davomida rimliklarning bosh shahri bo'lgan.",
        "## Anglosakslar bosqini",
        "407-yilda Rim legioni Italiyaga qaytib ketgach, rimlik aholi ham orolni tark etdi. Brittlar va keltlarning o'zaro urushlaridan foydalanib, shimoldan piktlar va skottlar hujum boshladi. Brittlar ulardan himoyalanish uchun Germaniyaning shimolidagi angl, saks, yut va friz qabilalaridan — umumiy nomi bilan anglosakslardan yordam so'radi. Germanlar avval uchta kemada kelgan, ammo mahalliy aholining zaifligini ko'rib, \"himoyachi\"dan \"istilochi\"ga aylandi va ortidan minglab qabiladoshlari kelib o'rnashdi.",
        "VI asr boshida so'nggi rimliklardan Amvrosiy Avrelian brittlarni birlashtirib, anglosakslarga qarshi qariyb yarim asr kurashdi. Kelt rivoyatlarida bu qahramon Artorius yoki Artur deb atalgan; qirol Artur va uning \"Dumaloq stol\" ritsarlari haqidagi afsonalar shundan kelib chiqqan. Afsonaga ko'ra, davra stoli hech kim yuqori o'rin talashmasligi va hamma o'zini teng his qilishi uchun o'ylab topilgan. Avreliandan keyin munosib yo'lboshchi topilmadi: V–VI asrlarda anglosakslar orolning katta qismini egallab, ilk feodal qirolliklarini tuzdi. Brittlarning bir qismi halok bo'ldi, bir qismi Armorikaga ko'chib, unga Bretan nomini berdi, qolganlari esa germanlar bilan aralashib ketdi. Orolda angllar tili ustun keldi, til ingliz, mamlakat esa Angliya nomini oldi.",
        "## Davlat boshqaruvi va birlashuv",
        "Anglosaks qirolliklarida qirol hokimiyati zaif bo'lgan: u zodagonlardan iborat \"Donolar kengashi\"ga qaram edi. Kengash qonunlarni tasdiqlagan, oliy sud vazifasini bajargan, hatto qirolni saylashi yoki taxtdan tushirishi mumkin edi. Grafliklarni qirol vakillari — sheriflar boshqargan, yirik yer egalari — lordlar paydo bo'lgan. Qirolliklar doim bir-biri bilan raqobatlashgan; 829-yilda Uesseks hukmdori Ekbert ularni yagona davlatga birlashtirib, o'zini qirol deb e'lon qildi va mamlakat Angliya deb atala boshladi.",
        "## Normannlarga qarshi kurash",
        "Vikinglar — VIII asr oxiri – XI asr o'rtalarida dengiz orqali savdo, qaroqchilik va bosqinchilik bilan shug'ullangan skandinaviyaliklar edi; G'arbiy Yevropada ularni normannlar, Rusda varyaglar deyishgan. Ekbert 838-yilda ularning bir hujumini qaytargan bo'lsa-da, 842-yilda normannlar Londonni talab yoqib yubordi, ko'plab daniyaliklar shimoli-sharqiy Angliyaga o'rnashdi. Qirol Buyuk Alfred (871-yildan) qal'alar qurdirib, harbiy flot tuzdi, xalq lashkarini yaxshi tayyorlangan jangchilar bilan almashtirdi va \"daniyaliklar puli\" deb atalgan ilk doimiy soliqni joriy qildi. 879-yilda u normannlarni o'z yerlari daxlsizligini tan olishga majbur etdi. Alfred ilmga homiylik qilgan: yepiskopliklar qoshida maktablar ochilgan, \"Anglosakson solnomasi\" boshlangan (u 250 yil davomida yozilgan), qadimgi qonunlar \"Alfred haqiqati\" to'plamiga jamlangan, lotin asarlari anglosaks tiliga tarjima qilingan.",
        "## Daniya hukmronligi va normand istilosi",
        "Alfred vorislari daniyaliklar o'rnashgan Denlo (\"Daniya qonunlari viloyati\")ni qaytarib oldi. Keyin ichki nizolar davlatni zaiflashtirdi va XI asr boshida Daniya qiroli Kanut Angliyani egallab, uning qiroli ham bo'ldi. Kanut vafotidan keyin uning davlati parchalandi, ingliz taxtiga Eduard chiqib, anglosakslar hukmronligini tikladi. 1066-yilda Normandiya gersogi Vilgelm I papa qo'llab-quvvatlashi bilan Angliyaga tushib, Gastings jangida anglosakslarni yengdi va qirol bo'ldi. Ko'plab anglosakslar yerlaridan ayrildi, hamma joyda yangi zodagonlarning tosh qal'alari qurildi, eng yaxshi yerlar va o'rmonlar qirol qo'riqxonasi deb e'lon qilindi. Vilgelm vorislari hokimiyatni mustahkamladi: Genrix I davrida qirollik sudi va moliya boshqarmasi kuchaydi. Genrix II (1154–1189) baronlarga harbiy xizmat o'rniga \"qalqon puli\" to'lashga ruxsat berdi va shu pulga muntazam yollanma qo'shin tuzdi.",
    ],
    5: [
        "## Germaniya qirolligi",
        "Sharqiy Frank qirolligida Karolinglar hukmronligi 911-yilda tugadi. 919-yilda zodagonlar eng qudratli gersog — Saksoniya gersogi Genrixni hukmdor etib sayladi; bu sana Germaniya qirolligining paydo bo'lgan yili hisoblanadi. O'sha paytda shimoldan normannlar, janubdan ko'chmanchi vengerlar hujum qilib turgan. Genrix I vengerlar bilan 9 yillik sulh tuzib, kuchli otliq qo'shin tayyorladi: har 9 xo'jalikdan bittadan kishi jangchi bo'lish uchun qal'alarga — burglarga ko'chirildi. Uning vorisi Otton I 955-yilda Lex daryosi bo'yidagi jangda vengerlarni yengdi. Shundan so'ng vengerlar o'troqlashib, xristianlikni qabul qildi.",
        "## Muqaddas Rim imperiyasining tashkil topishi",
        "Otton I qirollik unvoni bilan qanoatlanmay, 962-yilda Italiyaga yurish qildi va papa Ioann XII uni imperator deb e'lon qildi. Buyuk Karl kabi u ham o'z davlatini Rimning davomchisi deb hisoblagan; imperiya katolik cherkovi homiyligida bo'lgani uchun \"Muqaddas Rim imperiyasi\" deb ataldi va 962–1806-yillarda mavjud bo'ldi. Unga Germaniya va Shimoliy Italiya kirgan, lekin doimiy poytaxti bo'lmagan. Italiyada hokimiyat zaif bo'lgani uchun har bir yangi qirol Rimga yurish qilib, imperatorlik tojini kiyishi kerak edi.",
        "Otton I ning nabirasi Otton III butun xristian dunyosini birlashtirishni orzu qilgan, Rimni doimiy poytaxt qilmoqchi bo'lib, u yerda saroy qurdirgan. Ammo rimliklar isyon ko'tarib saroyni qamal qilgach, u Ravennaga ko'chib ketdi. Zamondoshlari unga \"dunyo mo'jizasi\" laqabini bergan; uning davrida toj, but shakli solingan oltin shar va saltanat hassasi kabi hokimiyat timsollari yaratilgan.",
        "## Madaniy yuksalish",
        "Otton I davrida Germaniyada \"Otton Uyg'onish davri\" deb ataluvchi madaniy yuksalish boshlandi: saroyda adabiy faoliyat jonlandi, qo'lyozma ustaxonalari — skriptoriyalar ochildi, lotin tili o'rganildi, o'g'il va qiz bolalar maktablari paydo bo'ldi. Otton II Vizantiya malikasiga uylanib, Vizantiya bilan madaniy aloqalarni kuchaytirdi. Bilimdon rohib Gerbert Otton III ga ustozlik qilgan; u arab Ispaniyasidagi Qurdoba va Ishbiliyada tahsil olgan, keyinchalik Silvester II nomi bilan Rim papasi bo'lgan.",
        "## Imperator va cherkov",
        "Imperatorlar nemis cherkoviga ko'plab yer va imtiyozlar berib, unga tayangan, ammo uni nazoratda ham tutgan: yepiskop va abbatlarni o'zlari tayinlagan, hatto papalarni tayinlab, chetlashtirgan. Otton I yoqmagan papani sud qilib lavozimidan olgan. Cherkovni davlat apparatiga aylantirishga urinish papalarning noroziligiga sabab bo'ldi va XI asrdan ular imperatorlarga qarshi kurash boshladi. Xristian dunyosi ustidan hukmronlik uchun bu uzoq kurash imperiyani zaiflashtirdi. Imperatorlarning Italiyaga tez-tez ketishi esa Germaniyadagi yirik feodallarning mustaqillikka intilishini kuchaytirdi.",
        "## Fridrix I Barbarossa",
        "XII asrda hokimiyatga Shtaufenlar sulolasi keldi; uning eng mashhur vakili Fridrix I Barbarossa (1152–1190) davrida imperiya eng katta qudratga erishdi. U Vengriya, Chexiya, Polsha va Daniya qirollariga ustunligini tan oldirishga intilgan, gersog va graflarning o'zaro urushlarini to'xtatgan. Salib yurishlari tufayli boyigan Italiya shaharlariga besh marta yurish qilgan, 1155-yilda Rimda toj kiygan, 1158-yilda Shimoliy Italiya shaharlarini bo'ysundirgan. Milan boshchiligidagi Lombardiya shaharlari qo'zg'olon ko'targanda Milanni vayron qilgan, biroq 1176-yilgi Lenyano jangida italiyaliklardan yengilib, shaharlar mustaqilligini tan olishga majbur bo'lgan. O'g'li Genrixni Sitsiliya malikasi Konstansiyaga uylantirib, Sitsiliya va Janubiy Italiyani qo'lga kiritgan; keyin vorislari Sitsiliyadan turib boshqargani Germaniyada gersoglarning o'zboshimchaligini kuchaytirdi.",
    ],
}

TOPICS = [
    topic(4, "Britaniyadan – Angliyaga", TEXT[4], [
        tf("Rimliklar Britaniyaning katta qismini milodiy 43-yildan bosib olgan.", "T", "Shundan qariyb 400 yillik hukmronlik boshlangan."),
        tf("Brittlar anglosakslarni orolga bosqinchi sifatida chaqirgan.", "F", "Ular piktlar va skottlardan himoya uchun yordam so'ragan; germanlar keyin istilochiga aylangan."),
        tf("Anglosaks qirolliklarida \"Donolar kengashi\" qirolni taxtdan tushirishi mumkin edi.", "T", "Kengash qirolni saylashi va taxtdan mahrum qilishi mumkin edi."),
        tf("Qirol Artur Rim legionlari qo'mondoni bo'lgan.", "N", "Matnda bunday ma'lumot yo'q; Artur nomi Amvrosiy Avrelian haqidagi kelt rivoyatlaridan kelib chiqqan."),
        mcq("829-yilda anglosaks qirolliklarini birlashtirgan hukmdor kim?", ["Ekbert", "Alfred", "Kanut", "Eduard"], "Uesseks hukmdori Ekbert."),
        mcq("Buyuk Alfred joriy qilgan ilk doimiy soliq qanday atalgan?", ["Daniyaliklar puli", "Qalqon puli", "Cherkov ushri", "Sali haqiqati"], "Daniyaliklarga qarshi kurash uchun yig'ilgan."),
        mcq("1066-yilda Angliyani egallagan Normandiya gersogi kim?", ["Vilgelm I", "Genrix I", "Genrix II", "Kanut"], "Vilgelm I Gastings jangida g'alaba qozongan."),
        mcq("Genrix II baronlarga harbiy xizmat o'rniga qanday soliq to'lashga ruxsat berdi?", ["Qalqon puli", "Daniyaliklar puli", "Jizya", "Ushr"], "Shu pulga yollanma qo'shin tuzilgan."),
    ], terms=[
        ("Anglosakslar", "angl, saks, yut va friz qabilalarining umumiy nomi"),
        ("Donolar kengashi", "anglosaks qirolliklaridagi zodagonlar kengashi"),
        ("Sherif", "graflikni boshqargan qirol vakili"),
        ("Vikinglar (normannlar)", "VIII–XI asrlarda dengiz yurishlari qilgan skandinaviyaliklar"),
        ("Denlo", "Angliyada daniyaliklar o'rnashgan viloyat"),
    ], dates=[
        ("43-yil", "Rimliklar Britaniyani bosib ola boshladi"),
        ("407-yil", "Rim legioni oroldan ketdi"),
        ("829-yil", "Ekbert Angliyani birlashtirdi"),
        ("842-yil", "Normannlar Londonni taladi"),
        ("879-yil", "Alfred normannlar bilan shartnoma tuzdi"),
        ("1066-yil", "Gastings jangi, normand istilosi"),
    ], people=[
        ("Amvrosiy Avrelian", "anglosakslarga qarshi kurashgan; qirol Artur afsonasining asosi"),
        ("Buyuk Alfred", "normannlarni qaytargan, ilmga homiy qirol"),
        ("Vilgelm I", "Normandiya gersogi, 1066-yildan Angliya qiroli"),
        ("Genrix II", "1154–1189-yillarda qirol, \"qalqon puli\"ni joriy qilgan"),
    ]),

    topic(5, "Muqaddas Rim imperiyasi", TEXT[5], [
        tf("919-yil Germaniya qirolligining paydo bo'lgan yili hisoblanadi.", "T", "O'shanda Saksoniya gersogi Genrix hukmdor etib saylangan."),
        tf("Muqaddas Rim imperiyasining doimiy poytaxti Rim bo'lgan.", "F", "Imperiyaning hech qachon doimiy poytaxti bo'lmagan."),
        tf("Rohib Gerbert keyinchalik Silvester II nomi bilan papa bo'lgan.", "T", "Otton III unga ko'maklashgan."),
        tf("Otton I Konstantinopolni egallagan.", "N", "Matnda bunday voqea yo'q."),
        mcq("Otton I vengerlarni qaysi yili Lex daryosi bo'yida yengdi?", ["955-yil", "919-yil", "962-yil", "911-yil"], "955-yilda."),
        mcq("Muqaddas Rim imperiyasi qaysi yillarda mavjud bo'lgan?", ["962–1806", "800–843", "911–1176", "1066–1806"], "962-yildan 1806-yilgacha."),
        mcq("1176-yilgi Lenyano jangida kim yengildi?", ["Fridrix I Barbarossa", "Otton I", "Genrix I", "Otton III"], "Imperator qo'shini Lombardiya shaharlaridan yengildi."),
        mcq("Zamondoshlari qaysi imperatorni \"dunyo mo'jizasi\" deb atagan?", ["Otton III", "Otton I", "Fridrix I", "Otton II"], "Otton III."),
    ], terms=[
        ("Burg", "qal'a; Genrix I davrida jangchilar ko'chirilgan joy"),
        ("Skriptoriya", "qo'lyozmalar ko'chiriladigan ustaxona"),
        ("Otton Uyg'onish davri", "Otton I davridagi madaniy yuksalish"),
        ("Muqaddas Rim imperiyasi", "katolik cherkovi homiyligidagi Germaniya va Shimoliy Italiya imperiyasi"),
    ], dates=[
        ("911-yil", "Sharqiy Frank qirolligida Karolinglar hukmronligi tugadi"),
        ("919-yil", "Germaniya qirolligi paydo bo'ldi"),
        ("955-yil", "Lex daryosi bo'yidagi jang"),
        ("962-yil", "Otton I imperator — Muqaddas Rim imperiyasi"),
        ("1176-yil", "Lenyano jangi"),
        ("1806-yil", "Muqaddas Rim imperiyasi tugadi"),
    ], people=[
        ("Genrix I", "Saksoniya gersogi, Germaniya qirolligi asoschisi"),
        ("Otton I", "vengerlarni yenggan, 962-yildan imperator"),
        ("Otton III", "\"dunyo mo'jizasi\", Rimni poytaxt qilmoqchi bo'lgan"),
        ("Gerbert (Silvester II)", "olim rohib, Otton III ning ustozi, keyin papa"),
        ("Fridrix I Barbarossa", "1152–1190-yillarda imperator"),
    ]),
]
