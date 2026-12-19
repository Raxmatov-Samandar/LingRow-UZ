"""9-sinf «Jahon tarixi» (2019) — 35–37-mavzular (Birinchi jahon urushi). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sarayevo suiqasdi 1914-yil 28-iyunda (darslikda 28-iyul — bu Serbiyaga urush e'lon qilingan kun).
- Verden jangi 1916-yil 21-fevral – 18-dekabr. Verden va Sommada 2 mln "halok" emas — o'lgan, yarador va asirlar jami.
- Brusilov hujumi 4-iyun (yangi hisob). Avstriya-Vengriyaning 1 mln yo'qotishi ham o'lgan, yarador, asirlar jami.
- Ognemyotni Germaniya 1915-yildan qo'llagan, 1917-yildan emas.
- 132 mlrd. oltin marka tovon 1921-yilda va faqat Germaniyaga belgilangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "VII bob. 1914–1918-yillardagi Birinchi jahon urushi"

TEXT = {
    35: [
        "## Sabab va bahona",
        "Urushning asosiy sababi ikki harbiy blok — Antanta va Uchlar ittifoqining mustamlaka, bozor va ta'sir uchun raqobati edi. 1914-yil 28-iyunda Sarayevoda Gavrilo Prinsip Avstriya-Vengriya taxti vorisi Frans Ferdinandni o'ldirdi. 28-iyulda Vena Serbiyaga urush e'lon qildi. Rossiya safarbarlik boshlagach, Germaniya 1-avgustda unga, 3-avgustda Fransiyaga urush ochdi. Betaraf Belgiyaga bostirib kirilgach, 4-avgustda Britaniya ham urushga qo'shildi.",
        "## Shliffen rejasining barbod bo'lishi",
        "Germaniya Belgiya orqali tez yurib, Fransiyani bir necha haftada yengmoqchi edi. Biroq Rossiya sharqda hujum boshladi, sentabrda esa Marna jangida fransuz-ingliz qo'shini nemislarni to'xtatdi. G'arbda uzoq xandaq urushi boshlandi.",
        "## Yangi ishtirokchilar",
        "1914-yil kuzida Usmonlilar davlati Germaniya tomonida urushga kirdi. 1915-yilda Italiya Antantaga o'tdi, Bolgariya esa Germaniyaga qo'shildi va To'rtlar ittifoqi tuzildi. Yaponiya Germaniyaning Osiyodagi mulklarini egalladi.",
        "## 1915-yil: \"Buyuk chekinish\"",
        "Germaniya zarbasi ostida rus qo'shini Polsha, Galitsiya va Boltiqbo'yining bir qismini tashlab chiqdi. G'arbda Ipr yonida nemislar keng miqyosda birinchi marta zaharli gaz qo'lladi. Nemis suvosti kemasi \"Luzitaniya\" yo'lovchi kemasini cho'ktirdi. Yuzlab begunoh yo'lovchi, jumladan, 128 amerikalik halok bo'ldi va bu AQSHda kuchli g'azab uyg'otdi.",
    ],
    36: [
        "## Verden",
        "1916-yil fevralda Germaniya Parij yo'lidagi Verden qal'asiga katta hujum boshladi. Fransuzlar qattiq qarshilik ko'rsatdi. Jang dekabrgacha davom etdi, ikki tomon yuz minglab odam yo'qotdi, front esa deyarli o'zgarmadi. Tarixda u \"Verden qirg'ini\" deb ataladi.",
        "## Somma jangi",
        "Verdenga bosimni kamaytirish uchun iyulda inglizlar va fransuzlar Somma daryosida hujumga o'tdi. Sentabrda ingliz qo'shini tarixda birinchi marta tank qo'lladi. Noyabrgacha davom etgan janglarda bir milliondan ortiq kishi o'ldi, yaralandi yoki asir tushdi.",
        "## Brusilov hujumi",
        "1916-yil iyunda general Brusilov boshchiligidagi rus armiyasi Galitsiyada Avstriya-Vengriya frontini yorib o'tdi. Avstriya-Vengriya juda katta talafot ko'rdi. Avgustda Ruminiya Antanta tomonida urushga kirdi, ammo tez yengildi.",
        "## AQSHning urushga kirishi",
        "Dastlab betaraf bo'lgan AQSH Antantaga qarz va qurol berib boyidi. 1917-yil fevralda Germaniya cheklanmagan suvosti urushini e'lon qildi va Amerika kemalari ham cho'ktirila boshladi. 1917-yil 6-aprelda AQSH Germaniyaga urush e'lon qildi. Yangi kuch va resurslar Antantaning g'alabasini tezlashtirdi. Ayni yili G'arbiy frontda fransuz generali Nevel boshlagan hujum katta qurbonlar bilan barbod bo'ldi, askarlar orasida isyonlar chiqdi. Har ikki tomon urushdan holdan toygan edi.",
    ],
    37: [
        "## Urushning jamiyatga ta'siri",
        "Iqtisod harbiy ehtiyojga bo'ysundirildi, oziq-ovqat kartochka bilan tarqatildi. Charchagan aholi va askarlar tinchlik talab qila boshladi.",
        "## Rossiyaning urushdan chiqishi",
        "1917-yil fevral inqilobi imperatorni taxtdan ketkazdi. Muvaqqat hukumat urushni davom ettirdi. Noyabrda bolsheviklar hokimiyatni egallab, sulh taklif qildi. 1918-yil 3-martda Brest sulhi imzolandi: Rossiya Boltiqbo'yi, Polsha va Ukrainadan voz kechdi.",
        "## So'nggi janglar",
        "1918-yil yanvarda AQSH prezidenti Vilson tinchlikning 14 bandini e'lon qildi. Bahorda Germaniya G'arbda so'nggi hujumini boshladi, ammo marshal Fosh boshchiligidagi ittifoqchilar qarshi hujumga o'tdi. Kuzda Bolgariya, Usmonlilar va Avstriya-Vengriya taslim bo'ldi.",
        "## Kompyen yarash bitimi",
        "9-noyabrda Germaniyada inqilob yuz berib, Vilgelm II taxtdan voz kechdi. 11-noyabrda Kompyen o'rmonida yarash bitimi imzolandi va urush tugadi.",
        "## Oqibatlar",
        "1919-yil 28-iyundagi Versal sulhi Germaniyani aybdor deb topdi: u yerlaridan, mustamlakalaridan va kuchli armiyasidan ayrildi, katta tovon to'laydigan bo'ldi. Urushda 38 davlat qatnashdi, 10 millionga yaqin askar halok bo'ldi, 20 milliondan ortig'i yaralandi. To'rt imperiya — Rossiya, Germaniya, Avstriya-Vengriya va Usmonlilar davlati yo'q bo'ldi. Ularning o'rnida Polsha, Chexoslovakiya, Finlyandiya kabi yangi davlatlar tuzildi yoki qayta tiklandi.",
    ],
}

TOPICS = [
    topic(35, "Birinchi jahon urushining boshlanishi va borishi", TEXT[35], [
        tf("Marna jangi Germaniyaning tez g'alaba rejasini buzgan.", "T", "1914-yil sentabrida."),
        tf("Britaniya Belgiyaga hujumdan so'ng urushga kirgan.", "T", "1914-yil 4-avgustda."),
        tf("Italiya urushda Germaniya tomonida jang qilgan.", "F", "1915-yilda Antantaga o'tgan."),
        tf("Zaharli gaz birinchi marta keng miqyosda Ipr yonida qo'llangan.", "T", "1915-yil aprelida."),
        mcq("Frans Ferdinandni kim o'ldirgan?", ["Gavrilo Prinsip", "Shliffen", "Anvar poshsho", "Brusilov"], "Sarayevoda."),
        mcq("Nemis rejasini kim ishlab chiqqan?", ["Shliffen", "Fosh", "Nevel", "Gindenburg"], "Belgiya orqali tez yurish rejasi."),
        mcq("To'rtlar ittifoqiga kim kirmagan?", ["Italiya", "Bolgariya", "Usmonlilar davlati", "Germaniya"], "U Antantaga o'tgan."),
        mcq("\"Buyuk chekinish\" qaysi qo'shinga tegishli?", ["Rus qo'shiniga", "Nemis qo'shiniga", "Ingliz qo'shiniga", "Yapon qo'shiniga"], "1915-yilda."),
    ], terms=[
        ("Ultimatum", "rad etilsa urush tahdidi bo'lgan qat'iy talab"),
        ("Antanta", "Fransiya, Rossiya va Britaniya bloki"),
        ("To'rtlar ittifoqi", "Germaniya, Avstriya-Vengriya, Usmonlilar, Bolgariya"),
    ], dates=[
        ("1914-yil 28-iyun", "Sarayevo suiqasdi"),
        ("1914-yil 28-iyul", "Serbiyaga urush e'lon qilindi"),
        ("1914-yil sentabr", "Marna jangi"),
        ("1915-yil", "Buyuk chekinish"),
    ], people=[
        ("Gavrilo Prinsip", "Sarayevo suiqasdini qilgan"),
        ("Shliffen", "nemis generali, reja muallifi"),
    ]),

    topic(36, "1916–1917-yillardagi urush harakatlari", TEXT[36], [
        tf("Tank birinchi marta Somma jangida qo'llangan.", "T", "Inglizlar tomonidan."),
        tf("Verden jangi bir haftada tugagan.", "F", "Fevraldan dekabrgacha davom etgan."),
        tf("AQSH 1917-yil aprelda urushga kirgan.", "T", "Suvosti urushi sabab."),
        tf("Ruminiya urushda tez g'alaba qozongan.", "F", "U tez mag'lub bo'lgan."),
        mcq("Verden jangi qachon boshlandi?", ["1916-yil fevral", "1914-yil avgust", "1915-yil aprel", "1917-yil iyun"], "21-fevralda."),
        mcq("Galitsiyada hujumga kim boshchilik qilgan?", ["Brusilov", "Fosh", "Petain", "Nevel"], "1916-yil yozida."),
        mcq("Somma qaysi frontda?", ["G'arbiy front", "Sharqiy front", "Kavkaz fronti", "Italiya fronti"], "Fransiyada."),
        mcq("AQSHni urushga nima undadi?", ["Cheklanmagan suvosti urushi", "Verden jangi", "Brest sulhi", "Kompyen bitimi"], "Amerika kemalari cho'ktirildi."),
    ], terms=[
        ("Betaraflik", "urushda qatnashmaslik"),
        ("Cheklanmagan suvosti urushi", "barcha kemalarni ogohlantirmay cho'ktirish"),
    ], dates=[
        ("1916-yil fevral–dekabr", "Verden jangi"),
        ("1916-yil iyul–noyabr", "Somma jangi"),
        ("1917-yil 6-aprel", "AQSH urushga kirdi"),
    ], people=[
        ("Aleksey Brusilov", "rus generali"),
    ]),

    topic(37, "Birinchi jahon urushining yakunlari va oqibatlari", TEXT[37], [
        tf("Sovet Rossiyasi Brest sulhi bilan urushdan chiqqan.", "T", "1918-yil 3-martda."),
        tf("Kompyen bitimi 1918-yil 11-noyabrda imzolangan.", "T", "Urush tugagan kun."),
        tf("Urushda To'rtlar ittifoqi g'alaba qozongan.", "F", "Antanta g'alaba qozongan."),
        tf("Versal sulhi Germaniya mustamlakalarini saqlab qolgan.", "F", "Ularning hammasi olib qo'yilgan."),
        mcq("Ittifoqchilarning yagona qo'mondoni kim edi?", ["Fosh", "Gindenburg", "Brusilov", "Ebert"], "Fransiya marshali."),
        mcq("Versal sulhi qachon imzolandi?", ["1919-yil 28-iyun", "1918-yil 11-noyabr", "1918-yil 3-mart", "1920-yil 10-yanvar"], "Suiqasddan roppa-rosa 5 yil o'tib."),
        mcq("14 bandlik dasturni kim e'lon qildi?", ["Vilson", "Lenin", "Fosh", "Lloyd-Jorj"], "AQSH prezidenti."),
        mcq("Qaysi imperiya urushdan keyin yo'qolmagan?", ["Britaniya", "Germaniya", "Avstriya-Vengriya", "Rossiya"], "Britaniya g'oliblar safida edi."),
    ], terms=[
        ("Reparatsiya", "yengilgan davlat to'laydigan tovon"),
        ("Dekret", "oliy hokimiyatning qonun kuchidagi qarori"),
        ("Separat sulh", "ittifoqchilarsiz alohida tuzilgan sulh"),
    ], dates=[
        ("1917-yil", "Rossiyada ikki to'ntarish"),
        ("1918-yil 3-mart", "Brest sulhi"),
        ("1918-yil 11-noyabr", "Kompyen yarash bitimi"),
        ("1919-yil 28-iyun", "Versal sulhi"),
    ], people=[
        ("Ferdinand Fosh", "ittifoqchilar qo'mondoni"),
        ("Vudro Vilson", "AQSH prezidenti"),
    ]),
]
