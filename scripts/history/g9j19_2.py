"""9-sinf «Jahon tarixi» (2019) — 3–7-mavzular (Fransiya). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Fransiya urushni 1870-yil 17-iyulda emas, 19-iyulda e'lon qilgan. Sedanda asir olinganlar — 100 mingga yaqin.
- Kommuna qurbonlari soni (darslikda 30 ming otilgan, 50 ming qamalgan) bahsli — "minglab" deyildi.
- Prezident Mak-Magon 1876-yilda emas, 1879-yilda iste'fo bergan.
- Dreyfusni hukm qilish yili (1894), avf etilishi (1899), Zolyaning ochiq xati (1898) qo'shildi.
- Fransiya temir rudasida AQSH va Germaniyadan o'zgani haqidagi da'vo tasdiqlanmaydi — tushirildi.
- 1904-yilgi ingliz-fransuz bitimi rasmiy harbiy ittifoq emas, mustamlakalar haqidagi kelishuv edi; Rossiya 1907-yilda
  Britaniya bilan alohida konvensiya tuzgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. G'arbiy Yevropa davlatlari XIX asr oxiri va XX asr boshlarida"

TEXT = {
    3: [
        "## Urush sabablari",
        "1860-yillar oxirida Fransiya iqtisodda Buyuk Britaniya va german davlatlaridan orqada qola boshladi, imperator Napoleon III ning obro'si tushdi. U g'alabali urush bilan hokimiyatini mustahkamlashni va Germaniyaning birlashishiga to'sqinlik qilishni o'yladi. Prussiya esa Fransiyani yengib, Germaniyani o'z atrofida birlashtirishni yakunlamoqchi edi.",
        "## Ems depeshasi",
        "Ispaniyada 1868-yilgi inqilobdan keyin taxt bo'sh qoldi. Unga german shahzodasining nomzodi qo'yilishi Fransiyani tashvishlantirdi. Qirol Vilgelm I nomzoddan voz kechishga rozi bo'ldi, biroq Fransiya bu kelajakda ham takrorlanmasligiga kafolat so'radi. Kansler Bismark qirolning elchi bilan suhbati haqidagi xabarni — Ems depeshasini — atayin qisqartirib, haqoratli ohangda matbuotga berdi.",
        "## Urushning borishi",
        "1870-yil 19-iyulda Fransiya urush e'lon qildi, ammo armiyasi tayyor emas edi. Prussiya qo'shini tez safarbar etildi va yaxshi qurollangan edi. 1–2-sentabrda Sedan yonida fransuz armiyasi qurshab olindi, Napoleon III qo'shini bilan asir tushdi. Yana bir yirik qo'shin Mets qal'asida qamalda qoldi.",
        "## Natija",
        "Sedan halokati Ikkinchi imperiyaning qulashiga olib keldi. Fransiya endi Germaniyaning birlashishiga to'sqinlik qila olmas edi. Mets garnizoni ham oktabr oyida taslim bo'ldi, german qo'shini Parij tomon yurdi.",
    ],
    4: [
        "## Uchinchi Respublika",
        "Sedandagi mag'lubiyat xabari Parijni oyoqqa turg'azdi. 1870-yil 4-sentabrda imperator hokimiyati ag'darilib, Fransiya tarixda uchinchi marta respublika deb e'lon qilindi. Prussiya qo'shini 19-sentabrda Parijni qamal qildi, 1871-yil yanvarida yarash bitimi tuzildi. Fevralda saylangan Milliy Majlis Tyer boshchiligida hukumat tuzdi.",
        "## 18-mart qo'zg'oloni",
        "Og'ir sulh shartlari, ishsizlik va qimmatchilik parijliklarni g'azablantirdi. 1871-yil 18-martda hukumat Milliy gvardiyaning to'plarini tortib olishga urindi. Qo'zg'olon ko'tarilib, Tyer hukumati Versalga qochdi.",
        "## Parij Kommunasi",
        "26-martda shahar kengashi — Kommuna saylandi. U cherkovni davlatdan ajratdi, bepul majburiy ta'limni joriy etdi, uy-joy haqini kechiktirdi, egasi tashlab ketgan korxonalarni ishchilarga berdi. Biroq Kommuna Versalga hujum qilmadi, bankni qo'lga olmadi, uning ichida birlik bo'lmadi, qishloq esa uni qo'llamadi.",
        "## Tor-mor etilishi",
        "Bismark fransuz asirlarini ozod qilib, Tyerga yordam berdi. 21–28-may janglarida Kommuna shafqatsiz bostirildi, minglab kishi otildi yoki qamaldi. U 72 kun yashadi.",
        "## Frankfurt sulhi",
        "10-mayda imzolangan sulhga ko'ra Fransiya Elzas va Lotaringiyaning bir qismini berdi, 5 milliard frank tovon to'lashni zimmasiga oldi. Bu yerlarni qaytarish istagi — revanshizm keyingi o'n yilliklarda fransuz siyosatiga kuchli ta'sir ko'rsatdi.",
    ],
    5: [
        "## Iqtisodning sekinlashuvi",
        "XIX asr oxirgi choragida Fransiya sanoat hajmi bo'yicha dunyoda ikkinchi o'rindan to'rtinchi o'ringa tushdi. Buning bir necha sababi bor edi: urush zarari va 5 milliard frank tovon, ko'mir kabi tabiiy boyliklarning kamligi, mayda korxonalarning ko'pligi va ichki bozorning torligi. Sarmoyadorlar pulini vatanidagi sanoatga emas, yuqori foiz evaziga chet elga berishni afzal ko'rardi.",
        "## Hokimiyat uchun kurash",
        "Urushdan keyin siyosatda monarxiya va respublika tarafdorlari kurashdi. Milliy Majlisda monarxiyachilar ko'pchilik edi, ammo ular o'zaro kelisha olmadi, xalqning katta qismi esa monarxiyani istamadi. 1873-yilda tovon to'lab bo'linib, german qo'shini mamlakatdan chiqib ketdi.",
        "## 1875-yil Konstitutsiyasi",
        "1875-yilda Uchinchi Respublikaning konstitutsion qonunlari qabul qilindi. Parlament Deputatlar palatasi va Senatdan iborat bo'ldi. Deputatlar 4 yilga saylanardi, ikki palata birgalikda prezidentni 7 yilga saylardi. Prezident vazirlarni tayinlar, sulh tuzar edi, lekin hukumat parlament oldida javob berardi.",
        "## Ramzlar va erkinliklar",
        "\"Marselyeza\" davlat madhiyasi, Bastiliya olingan 14-iyul milliy bayram bo'ldi. Matbuot va yig'ilish erkinligi kafolatlandi. Biroq ayollar saylov huquqini olmadi. Shunday bo'lsa-da, Uchinchi Respublika mustahkam bo'lib chiqdi va 1940-yilgacha yashadi.",
    ],
    6: [
        "## Islohotlar",
        "1881–1882-yillarda 13 yoshgacha bo'lgan bolalar uchun bepul, majburiy va dunyoviy ta'lim joriy etildi. Qizlar uchun litseylar ochildi. 1884-yilda kasaba uyushmalari va ish tashlash erkinligi qonunlashtirildi, mahalliy kengashlar o'z rahbarini saylaydigan bo'ldi.",
        "## Siyosiy kurash",
        "Respublikachilar saylovlarda ustun keldi va monarxiyachi prezident Mak-Magon 1879-yilda iste'fo berdi. Mamlakatda ko'ppartiyaviylik qaror topdi. Shu bilan birga Elzas va Lotaringiya uchun qasos olishni istagan millatchilar kuchaydi. Anarxistlar terror yo'lini tanladi: 1894-yilda prezident Sadi Karno o'ldirildi.",
        "## Dreyfus ishi",
        "1894-yilda bosh shtab kapitani, yahudiy Alfred Dreyfus Germaniya foydasiga josuslikda ayblanib, soxta hujjatlar asosida umrbod surgun qilindi. Haqiqiy josus mayor Estergazi ekani ma'lum bo'lsa ham, harbiylar xatoni tan olmadi. Yozuvchi Emil Zolya va demokratik kuchlar ishni qayta ko'rishni talab qildi. Dreyfus 1899-yilda ozod etildi, 1906-yilda to'la oqlandi. Bu ish Fransiyada adolat va millatchilik o'rtasidagi kurash ramziga aylandi.",
        "## Iqtisod va ijtimoiy qonunlar",
        "1890-yillardan elektrotexnika, avtomobil va kimyo sanoati o'sdi. Kapital chiqarishda Fransiya faqat Buyuk Britaniyadan keyin turardi. Ishchilar kurashi natijasida haftalik dam olish kuni va 1910-yilda 65 yoshdan pensiya joriy etildi.",
    ],
    7: [
        "## Xalqaro yakkalanish",
        "1871-yilgi mag'lubiyatdan keyin Fransiya Yevropadagi yetakchiligini yo'qotdi va Germaniyaning yangi hujumidan xavfsiradi. Germaniya va Avstriya-Vengriyaning 1879-yilgi ittifoqi vaziyatni og'irlashtirdi.",
        "## Mustamlaka imperiyasi",
        "Fransiya 1881-yilda Tunisni egalladi. Uni o'ziniki deb bilgan Italiya xafa bo'lib, 1882-yilda Germaniya va Avstriya-Vengriyaga qo'shildi — Uchlar ittifoqi tuzildi. Afrikada Senegal, Gvineya, Madagaskar, Osiyoda Vyetnam va Laos Fransiya qo'l ostiga o'tdi. 1912-yilda Marokash ustidan protektorat o'rnatildi.",
        "## Rossiya bilan ittifoq",
        "Rossiya ham Germaniya kuchayishidan xavotirda edi, Bolqonda esa Avstriya-Vengriya bilan raqobatlashardi. 1891-yilda ikki davlat yaqinlashdi, keyin harbiy bitim tuzildi: biriga hujum bo'lsa, ikkinchisi yordam berishi lozim edi.",
        "## Britaniya bilan kelishuv",
        "Germaniya Buyuk Britaniyaning ham asosiy raqibiga aylandi. 1904-yilda London va Parij mustamlaka nizolarini hal qilib, kelishuv tuzdi: Fransiya Misrda Britaniya ustunligini, Britaniya esa Marokashda Fransiya manfaatini tan oldi.",
        "## Antanta",
        "1907-yilda Rossiya va Britaniya ham kelishuv imzoladi. Shunday qilib, Antanta shakllandi va Yevropa ikki qarama-qarshi guruhga bo'lindi. Antanta so'zi fransuzcha \"kelishuv\" degan ma'noni anglatadi. Marokash uchun 1905 va 1911-yillarda yuz bergan inqirozlarda Britaniya Fransiyani qo'llab, Germaniyani chekinishga majbur qildi.",
    ],
}

TOPICS = [
    topic(3, "Fransiya–Prussiya urushi va uning yakunlari", TEXT[3], [
        tf("Urush Ispaniya taxti masalasi bahonasida boshlangan.", "T", "Asl sabab — Germaniyaning birlashishi edi."),
        tf("Fransiya urushga Prussiyadan yaxshiroq tayyor edi.", "F", "Uning armiyasi tayyor emas edi."),
        tf("Napoleon III Sedanda asir tushgan.", "T", "1870-yil sentabrida."),
        tf("Ems depeshasini Bismark o'zgarishsiz e'lon qilgan.", "F", "U matnni qisqartirib, haqoratli qilgan."),
        mcq("Fransiya urushni qachon e'lon qildi?", ["1870-yil iyul", "1868-yil sentabr", "1871-yil yanvar", "1871-yil may"], "19-iyulda."),
        mcq("Prussiya kansleri kim edi?", ["Bismark", "Tyer", "Vilgelm II", "Napoleon III"], "\"Temir kansler\"."),
        mcq("Sedan jangidan keyin nima quladi?", ["Ikkinchi imperiya", "Uchinchi Respublika", "Prussiya qirolligi", "Parij Kommunasi"], "Napoleon III hokimiyati tugadi."),
        mcq("Ikkinchi yirik fransuz qo'shini qayerda qurshovda qoldi?", ["Mets", "Versal", "Frankfurt", "Parij"], "Mets qal'asida."),
    ], terms=[
        ("Depesha", "shoshilinch xabar"),
        ("Kansler", "Germaniyada hukumat boshlig'i"),
    ], dates=[
        ("1870-yil 19-iyul", "urush boshlandi"),
        ("1870-yil 1–2-sentabr", "Sedan jangi"),
    ], people=[
        ("Napoleon III", "Fransiya imperatori"),
        ("Bismark", "Prussiya kansleri"),
        ("Vilgelm I", "Prussiya qiroli"),
    ]),

    topic(4, "Fransiyada Uchinchi Respublika va 1871-yil 18-mart voqealari", TEXT[4], [
        tf("Uchinchi Respublika 1870-yil 4-sentabrda e'lon qilingan.", "T", "Sedandan keyin."),
        tf("Parij Kommunasi 72 kun yashagan.", "T", "Marttan maygacha."),
        tf("Kommunani butun Fransiya qo'llab-quvvatlagan.", "F", "Qishloq uni qo'llamagan."),
        tf("Frankfurt sulhi Fransiyaga yangi yerlar bergan.", "F", "U Elzas va Lotaringiyani yo'qotgan."),
        mcq("Kommunaga qarshi hukumatga kim boshchilik qilgan?", ["Tyer", "Troshyu", "Mak-Magon", "Ferri"], "Hukumati Versalga ko'chgan."),
        mcq("Fransiya qancha tovon to'lashi kerak edi?", ["5 milliard frank", "1 milliard frank", "13 milliard frank", "20 million frank"], "Frankfurt sulhi bo'yicha."),
        mcq("Kommuna qaysi sohada islohot o'tkazgan?", ["Bepul majburiy ta'lim", "Kanal qurilishi", "Mustamlakalar", "Harbiy flot"], "Cherkov ham davlatdan ajratilgan."),
        mcq("Tyer hukumati qayerga ko'chdi?", ["Versalga", "Metsga", "Sedanga", "Lionga"], "18-mart qo'zg'olonidan keyin."),
    ], terms=[
        ("Parij Kommunasi", "1871-yilda Parijda saylangan hokimiyat"),
        ("Milliy gvardiya", "qurollangan shaharliklar qo'shini"),
    ], dates=[
        ("1870-yil 4-sentabr", "Uchinchi Respublika"),
        ("1871-yil 18-mart", "Parij qo'zg'oloni"),
        ("1871-yil 10-may", "Frankfurt sulhi"),
    ], people=[
        ("Tyer", "Fransiya hukumati boshlig'i"),
    ]),

    topic(5, "XIX asr oxiri – XX asr boshlarida Fransiyada iqtisodiy va siyosiy hayot", TEXT[5], [
        tf("Fransiya sanoat hajmi bo'yicha to'rtinchi o'ringa tushgan.", "T", "Ilgari ikkinchi edi."),
        tf("1875-yilda Fransiyada monarxiya tiklangan.", "F", "Respublika konstitutsiyasi qabul qilingan."),
        tf("Prezidentni parlament palatalari birgalikda saylagan.", "T", "7 yil muddatga."),
        tf("Ayollar 1875-yilda saylov huquqini olgan.", "F", "Bu huquq ularga berilmagan."),
        mcq("Deputatlar palatasi necha yilga saylangan?", ["4", "5", "7", "9"], "Prezident esa 7 yilga."),
        mcq("Fransiya madhiyasi nima?", ["Marselyeza", "Internatsional", "Oda Quvonchga", "Karmanyola"], "Inqilob davri qo'shig'i."),
        mcq("Germaniyaga tovon qachon to'lab bo'lindi?", ["1873-yil", "1871-yil", "1875-yil", "1881-yil"], "Shundan so'ng qo'shin chiqib ketdi."),
        mcq("14-iyul nega milliy bayram bo'lgan?", ["Bastiliya olingan kun", "Kommuna tashkil topgan", "Sedan jangi", "Konstitutsiya qabul qilingan"], "1789-yilgi inqilob boshlanishi."),
    ], terms=[
        ("Respublika", "oliy hokimiyat saylanadigan davlat"),
        ("Senat", "parlamentning yuqori palatasi"),
    ], dates=[
        ("1873-yil", "tovon to'lab bo'lindi"),
        ("1875-yil", "Uchinchi Respublika Konstitutsiyasi"),
    ]),

    topic(6, "Fransiyaning ichki siyosati", TEXT[6], [
        tf("1881–1882-yillarda bepul dunyoviy ta'lim joriy etilgan.", "T", "13 yoshgacha majburiy edi."),
        tf("Dreyfus haqiqatan ham josus bo'lgan.", "F", "Asl josus Estergazi edi."),
        tf("Dreyfus 1906-yilda to'la oqlangan.", "T", "Ish 12 yil davom etgan."),
        tf("1884-yilgi qonun kasaba uyushmalarini taqiqlagan.", "F", "Ularga erkin faoliyatga ruxsat bergan."),
        mcq("1894-yilda qaysi prezident o'ldirilgan?", ["Sadi Karno", "Mak-Magon", "Tyer", "Puankare"], "Anarxist tomonidan."),
        mcq("Dreyfusni himoya qilgan yozuvchi kim?", ["Emil Zolya", "Viktor Gyugo", "Jyul Vern", "Balzak"], "\"Ayblayman\" ochiq xati muallifi."),
        mcq("1910-yilgi qonunda pensiya yoshi nechada edi?", ["65", "60", "70", "55"], "Keyingi yillarda o'zgargan."),
        mcq("Shovinizm nima?", ["O'ta ketgan millatchilik", "Erkin savdo", "Davlatsizlik", "Ish tashlash"], "Milliy nizoni avj oldiradi."),
    ], terms=[
        ("Anarxizm", "har qanday davlat hokimiyatini rad etuvchi oqim"),
        ("Shovinizm", "o'ta ketgan millatchilik"),
    ], dates=[
        ("1881–1882-yillar", "ta'lim qonunlari"),
        ("1894-yil", "Dreyfus hukm qilindi"),
        ("1906-yil", "Dreyfus oqlandi"),
    ], people=[
        ("Alfred Dreyfus", "nohaq ayblangan kapitan"),
        ("Estergazi", "haqiqiy josus"),
        ("Emil Zolya", "Dreyfus himoyachisi, yozuvchi"),
    ]),

    topic(7, "Fransiyaning tashqi siyosati", TEXT[7], [
        tf("Tunis masalasi Italiyani Germaniyaga yaqinlashtirgan.", "T", "1882-yilda Uchlar ittifoqi tuzilgan."),
        tf("Fransiya Uchlar ittifoqiga a'zo bo'lgan.", "F", "Bu ittifoq unga qarshi edi."),
        tf("1904-yilda Britaniya va Fransiya kelishgan.", "T", "Misr va Marokash masalasida."),
        tf("Fransiya Germaniyadan xavfsiramagan.", "F", "Yangi hujumdan doim xavotirda edi."),
        mcq("Fransiya Tunisni qachon egalladi?", ["1881-yil", "1871-yil", "1904-yil", "1912-yil"], "Shimoliy Afrikadagi yangi qadam."),
        mcq("Uchlar ittifoqiga kimlar kirgan?", ["Germaniya, Avstriya-Vengriya, Italiya", "Fransiya, Rossiya, Britaniya", "Germaniya, Rossiya, Italiya", "AQSH, Britaniya, Yaponiya"], "1882-yilda shakllangan."),
        mcq("1912-yilda Fransiya qayerda protektorat o'rnatdi?", ["Marokashda", "Misrda", "Laosda", "Kongoda"], "Shimoliy Afrikada."),
        mcq("Antanta qachon uzil-kesil shakllandi?", ["1907-yil", "1882-yil", "1891-yil", "1914-yil"], "Rossiya–Britaniya kelishuvi bilan."),
    ], terms=[
        ("Antanta", "Fransiya, Britaniya va Rossiya guruhi"),
        ("Protektorat", "kuchli davlat himoyasidagi qaram davlat"),
    ], dates=[
        ("1881-yil", "Tunis egallandi"),
        ("1882-yil", "Uchlar ittifoqi"),
        ("1904-yil", "Britaniya–Fransiya kelishuvi"),
        ("1907-yil", "Antanta shakllandi"),
    ]),
]
