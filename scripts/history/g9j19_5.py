"""9-sinf «Jahon tarixi» (2019) — 17–18-mavzular (Lotin Amerikasi). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Lotin Amerikasining orqada qolishi "kelib chiqishi ispan/portugal" ekani bilan emas, yirik yer egaligi va tashqi qaramlik bilan tushuntirildi.
- Kubada qullik 1886-yilda butunlay bekor qilingan. Sapata 1919, Vilya 1923-yilda o'ldirilgan.
- Braziliyada respublika 1889-yil 19-noyabrda emas, 15-noyabrda e'lon qilingan.
- Argentina sotsialistik partiyasi 1896-yilda rasman tuzilgan; erkaklarga umumiy yashirin saylov 1912-yilda.
- Braziliyadagi "Bonifatsio respublikasi" haqidagi parcha manbalarda tasdiqlanmadi — tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XIX asr oxiri – XX asr boshlarida Amerika davlatlari"

TEXT = {
    17: [
        "## Mintaqaning umumiy ahvoli",
        "Meksikadan Argentinagacha cho'zilgan, ispan va portugal tillarida so'zlashadigan mamlakatlar Lotin Amerikasi deb ataladi. Ular siyosiy mustaqil bo'lsa-da, yirik yer egaligi (latifundiya) saqlanib qolgani uchun sekin rivojlandi. Buyuk Britaniya, keyinroq AQSH kapitali port, temiryo'l, kon va banklarni egallab, mamlakatlarni iqtisodiy jihatdan qaram qildi.",
        "## Kuba",
        "Kubaliklar 1868–1878-yillarda Ispaniyaga qarshi kurashdi, ammo mustaqillikka erisha olmadi. 1895-yilda shoir Xose Marti va Maksimo Gomes boshchiligida yangi qo'zg'olon ko'tarildi. 1898-yilgi AQSH–Ispaniya urushidan so'ng Kuba rasman mustaqil, amalda AQSHga qaram bo'ldi.",
        "## Meksikada Dias diktaturasi",
        "General Porfirio Dias 1876-yilda hokimiyatni egallab, 1911-yilgacha deyarli uzluksiz hukmronlik qildi. U chet el kapitaliga keng yo'l ochdi, hindular yeri latifundistlarga o'tdi.",
        "## Meksika inqilobi (1910–1917)",
        "1910-yilda saylov natijasi soxtalashtirilgach, Fransisko Madero xalqni qo'zg'olonga chaqirdi va Dias qochdi. Madero jiddiy yer islohotini o'tkaza olmadi. 1913-yilda general Uerta uni ag'darib, o'ldirtirdi, lekin bir yildan so'ng o'zi ham mag'lub bo'ldi. Dehqonlarga janubda Emiliano Sapata, shimolda Fransisko Vilya boshchilik qildi, ularning shiori \"Yer va ozodlik\" edi. 1917-yilda yer islohoti va ishchilar huquqini e'tirof etgan ilg'or konstitutsiya qabul qilindi.",
    ],
    18: [
        "## Braziliyada qullikning tugashi",
        "Braziliya qit'aning eng katta davlati edi va qullik unda boshqa joylardan uzoqroq saqlandi. Qullar shakarqamish va kofe plantatsiyalarida ishlardi. Abolitsionistlar harakati kuchayib, ayrim plantatorlar ham qullarini ozod qildi. 1888-yilda otasi Pedru II o'rniga davlatni boshqarib turgan malika Izabel \"Oltin qonun\"ga imzo chekdi va 750 mingga yaqin qul ozod bo'ldi.",
        "## Respublika",
        "1889-yil noyabrda harbiylar imperator Pedru II ni ag'darib, respublika e'lon qildi. 1891-yilgi konstitutsiya fuqarolarning qonun oldida tengligini mustahkamladi, saylov huquqi esa faqat savodli erkaklarga berildi.",
        "## Argentina",
        "Argentina immigratsiyani rag'batlantirdi: 1876-yilgi qonun ko'chmanchilarga yer berishni osonlashtirdi. Millionlab yevropalik ko'chib keldi, g'alla va go'sht eksporti o'sdi, shaharlar va maktablar ko'paydi. Ammo bu yerlarning bir qismi hindulardan tortib olingan edi. Ishchilar 8 soatlik ish kuni uchun kurashdi, Sotsialistik partiya tuzildi, 1912-yilda erkaklarga umumiy yashirin saylov huquqi berildi.",
        "## Markaziy Amerika",
        "1890-yillarda Gonduras, Salvador va Nikaragua birlashishga urindi, lekin bu ittifoq uzoq yashamadi. AQSH kompaniyalari va Panama kanalidagi harbiy kuchlar mintaqani uning ta'siri ostida ushlab turdi. Mahalliy hukumatlar ko'pincha shu kompaniyalarga bog'liq edi.",
    ],
}

TOPICS = [
    topic(17, "XIX asr oxiri va XX asr boshlarida Lotin Amerikasi davlatlari", TEXT[17], [
        tf("Meksika Lotin Amerikasiga kiradi.", "T", "Unda ispan tilida so'zlashiladi."),
        tf("Porfirio Dias Meksikada demokratiya o'rnatgan.", "F", "U diktator edi."),
        tf("Sapata dehqonlarga yer berishni talab qilgan.", "T", "\"Yer va ozodlik\" shiori."),
        tf("Kuba 1878-yilda Ispaniyadan mustaqil bo'lgan.", "F", "Birinchi urush mustaqillik keltirmagan."),
        mcq("1895-yilgi Kuba qo'zg'oloni rahbari kim?", ["Xose Marti", "Emiliano Sapata", "Madero", "Simon Bolivar"], "Kuba milliy qahramoni, shoir."),
        mcq("Meksika inqilobi qaysi yillarda bo'lgan?", ["1910–1917", "1868–1878", "1895–1898", "1876–1911"], "Yangi konstitutsiya bilan yakunlangan."),
        mcq("Maderoni kim ag'dardi?", ["Uerta", "Dias", "Vilya", "Gomes"], "1913-yilda."),
        mcq("Latifundiya nima?", ["Katta yer mulki", "Saylov okrugi", "Temiryo'l kompaniyasi", "Harbiy lager"], "Lotin Amerikasi qishlog'ida asosiy mulk shakli."),
    ], terms=[
        ("Diktatura", "qonun bilan cheklanmagan, zo'rlikka tayanuvchi hokimiyat"),
        ("Muxolifat", "hukumat siyosatiga qarshi kuchlar"),
    ], dates=[
        ("1895-yil", "Kuba qo'zg'oloni"),
        ("1910–1917-yillar", "Meksika inqilobi"),
        ("1917-yil", "Meksika konstitutsiyasi"),
    ], people=[
        ("Porfirio Dias", "Meksika diktatori"),
        ("Fransisko Madero", "inqilob rahbari, prezident"),
        ("Emiliano Sapata", "janub dehqonlari rahbari"),
        ("Fransisko Vilya", "shimol dehqonlari rahbari"),
    ]),

    topic(18, "Lotin Amerikasining boshqa davlatlari", TEXT[18], [
        tf("Braziliyada qullik 1888-yilda bekor qilingan.", "T", "\"Oltin qonun\" bilan."),
        tf("1889-yilda Braziliya respublika bo'lgan.", "T", "Imperator taxtdan tushirilgan."),
        tf("Argentina ko'chmanchilar kelishini taqiqlagan.", "F", "Immigratsiyani rag'batlantirgan."),
        tf("Braziliyada hamma, jumladan, savodsizlar ham ovoz bergan.", "F", "Savodlilik talab qilingan."),
        mcq("\"Oltin qonun\"ni kim imzolagan?", ["Malika Izabel", "Pedru II", "Antonio Predo", "Bonifatsio"], "Otasi o'rniga davlatni boshqarib turgan."),
        mcq("Argentina immigratsiya qonuni qachon qabul qilindi?", ["1876-yil", "1888-yil", "1891-yil", "1912-yil"], "Ko'chmanchilarga yer berildi."),
        mcq("Braziliyaning so'nggi imperatori kim?", ["Pedru II", "Porfirio Dias", "Izabel", "Maksimilian"], "1889-yilda ag'darilgan."),
        mcq("Markaziy Amerikada qaysi davlat ta'siri kuchli edi?", ["AQSH", "Rossiya", "Italiya", "Yaponiya"], "Panama kanali orqali ham."),
    ], terms=[
        ("Abolitsionizm", "qullikni bekor qilish harakati"),
        ("Plantatsiya", "yirik ekin xo'jaligi"),
    ], dates=[
        ("1876-yil", "Argentina immigratsiya qonuni"),
        ("1888-yil", "\"Oltin qonun\""),
        ("1889-yil", "Braziliya respublikasi"),
    ], people=[
        ("Izabel", "Braziliya malikasi"),
        ("Pedru II", "Braziliya imperatori"),
    ]),
]
