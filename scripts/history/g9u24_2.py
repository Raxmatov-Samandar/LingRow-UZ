"""9-sinf «O'zbekiston tarixi» (2024, yangi nashr) — I bob, 8–9-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Mir Arab madrasasi «to'rt qavatli» deyilgan — hovlisi ikki qavatli; qavatlar soni berilmadi.
- Baroqxon — Navro'z Ahmadxonning laqabi (qo'shildi).
"""
from helpers import mcq, tf, topic

CHAPTER = "XV asrning oxiri – XVI asrning boshlarida Turonda siyosiy vaziyat"

TEXT = {
    8: [
        "## Umumiy manzara",
        "Shayboniylar 1500–1601-yillarda temuriylar me'morchiligi an'analarini davom ettirdi. Buxoroning mudofaa devorlari mustahkamlandi, ko'chalarida mahobatli binolar paydo bo'ldi. Qurilishlarda Movarounnahr, Hirot va Balx ustalari ishladi.",
        "## Mir Arab va Abdullaxon madrasalari",
        "Mir Arab madrasasi Buxoroda Minorayi kalon qarshisida 1530-yillarda shayx Sayyid Abdulloh Yamaniy — xalq orasidagi nomi bilan Mir Arab tomonidan qurila boshladi. U 1536-yilda vafot etgach, ishni kuyovi Shayx Zakariyo tugatdi. Madrasada Ubaydullaxon ham dafn etilgan. Abdullaxon II esa onasiga atab Modarixon madrasasini, uning ro'parasida o'z nomidagi madrasani qurdirdi. Ikki bino \"qo'sh\" uslubining namunasidir.",
        "## Toqlar va hammomlar",
        "Toq — chorrahada qurilgan gumbazli savdo binosi. Toqi Zargaronda 36 ta zargarlik ustaxonasi va do'kon bo'lgan, bu yerga arab, hind, xitoy, rus savdogarlari kelgan. Hammomlar pol ostidagi kanallardan o'tgan issiq havo bilan isitilgan. Jenkinson Buxoro hammomlarining go'zalligiga qoyil qolgan. Bozori Kord hammomi hozir ham ishlaydi.",
        "## Toshkent yodgorliklari",
        "Ko'kaldosh madrasasi 1551–1575-yillar oralig'ida Chorsuda qurilgan, unda 38 ta hujra bo'lgan. Baroqxon madrasasini Toshkent hokimi Suyunchxo'janing o'g'li Navro'z Ahmadxon, ya'ni Baroqxon qurdirgan. U ikki maqbarani o'z ichiga olgan, ko'k gumbazi 22 metrga yetgan.",
        "## Qurilish uslubi",
        "Madrasalar baland peshtoqli bo'lib, kirishning ikki tomonida darsxona va masjid joylashgan. Ichki hovlini hujralar o'ragan. Devorlar sirkor parchin, girih va ganch naqshlar bilan bezatilgan.",
    ],
    9: [
        "## Xuroson uchun kurash",
        "XVI asrda mintaqada uch kuch — shayboniylar, Erondagi safaviylar va Hindistondagi boburiylar to'qnashdi. Asosiy bahs Xuroson ustida edi. Muhammad Shayboniyxon, Ubaydullaxon va Abdullaxon II davrida shayboniylar ustun keldi, boshqa vaqtlarda safaviylar g'olib bo'ldi.",
        "## Usmoniylar bilan aloqa",
        "Usmoniylar davlati ham safaviylarga raqib bo'lgani uchun shayboniylar u bilan ittifoqqa intildi. 1576-yildan keyin Eronda inqiroz boshlandi, sulton Murod III safaviylarga qarshi urush ochdi. Abdullaxon II bundan foydalanib, Mashhad, Nishopur va boshqa shaharlarni egalladi.",
        "## Boburiylar bilan munosabat",
        "Boburiylar safaviylarga qarshi kurashga faol qo'shilmadi. Abdullaxon II Badaxshonni olgach, Akbarshohga Mir Quraysh boshchiligida elchi yubordi. 1586-yilda Hindistondan Hakim Humom va Sadr Jahon elchiligi keldi — Akbarshoh munosabatni keskinlashtirmaslikni tanladi.",
        "## Qozoq va Sibir xonliklari",
        "Qozoq sultonlari Movarounnahrga hujum qilib turgan. 1509-yilda Shayboniyxon ularga zarba berib, Sig'noq, Yassi va Savronni oldi, Ahmad Yassaviy maqbarasini ta'mirlashni buyurdi. 1563-yilda Kuchumxon Abdullaxon II yordamida Sibir xoni bo'ldi. 1574-yilda u Buxorodan islomni yoyish uchun sayyid va shayxlar so'radi.",
        "## Moskva davlati",
        "Ivan Grozniy 1552-yilda Qozonni, 1556-yilda Ashtarxonni bosib oldi. 1581-yildan Yermak kazaklari Sibirga yurish qildi. Sibirdagi ruslar mol yetishmasligidan shikoyat qilgach, rus hukumati buxorolik savdogarlarni soliq va bojdan ozod etdi. Shu tariqa savdo va elchilik aloqalari kengaydi.",
    ],
}

TOPICS = [
    topic(8, "Shayboniylar davri me'morchiligi", TEXT[8], [
        tf("Modarixon madrasasi Abdullaxon II ning onasiga atab qurilgan.", "T", "U Abdullaxon madrasasining ro'parasida joylashgan."),
        tf("Mir Arab madrasasi Toshkentda joylashgan.", "F", "U Buxoroda, Minorayi kalon qarshisida."),
        tf("Buxoro hammomlari pol ostidan issiq havo bilan isitilgan.", "T", "Issiq havo maxsus kanallardan o'tgan."),
        tf("Toqi Zargaronni o'n yil davomida qurishgan.", "N", "Qurilish muddati matnda aytilmagan."),
        mcq("Toshkentdagi Ko'kaldosh madrasasi qachon qurilgan?", ["1551–1575-yillarda", "1500–1510-yillarda", "1530–1536-yillarda", "1595–1601-yillarda"], "Madrasa Chorsu maydonida joylashgan."),
        mcq("Toqi Zargaron nima uchun qurilgan?", ["Savdo va zargarlik uchun", "Dars berish uchun", "Askarlar yashashi uchun", "Suv saqlash uchun"], "Unda 36 ta ustaxona va do'kon bo'lgan."),
        mcq("Mir Arabning asl ismi nima?", ["Sayyid Abdulloh Yamaniy", "Shayx Zakariyo", "Navro'z Ahmad", "Hasanxo'ja Nisoriy"], "Shayx Zakariyo uning kuyovi bo'lib, qurilishni tugatgan."),
        mcq("Baroqxon kimning o'g'li edi?", ["Suyunchxo'janing", "Abdullaxon II ning", "Ubaydullaxonning", "Ko'chkunchixonning"], "Suyunchxo'ja Toshkent hokimi bo'lgan."),
    ], terms=[("Toq", "chorrahada qurilgan gumbazli savdo binosi"), ("Peshtoq", "binoning kirish qismidagi baland ravoqli old tomoni"), ("Hujra", "madrasa talabasi yashaydigan xona"), ("Girih", "geometrik naqsh")],
       dates=[("1536-yil", "Mir Arabning vafoti"), ("1551–1575", "Ko'kaldosh madrasasi qurilishi")],
       people=[("Mir Arab", "shayx, Buxorodagi madrasa asoschisi"), ("Baroqxon (Navro'z Ahmadxon)", "Toshkentdagi madrasani qurdirgan shayboniy hukmdor")]),
    topic(9, "Shayboniylarning tashqi siyosati", TEXT[9], [
        tf("Shayboniylar va safaviylar Xuroson uchun kurashgan.", "T", "Bu hudud siyosiy va iqtisodiy jihatdan muhim edi."),
        tf("Boburiylar safaviylarga qarshi shayboniylar bilan birga faol jang qilgan.", "F", "Ular bu kurashga aralashmaslikni afzal ko'rgan."),
        tf("Kuchumxon Sibirda hokimiyatga Abdullaxon II yordami bilan kelgan.", "T", "Bu 1563-yilda bo'lgan."),
        tf("Mir Quraysh Hindistonda uch yil qolgan.", "N", "Elchi u yerda qancha turgani aytilmagan."),
        mcq("Ivan Grozniy Ashtarxon xonligini qachon bosib oldi?", ["1556-yilda", "1552-yilda", "1563-yilda", "1581-yilda"], "1552-yilda esa Qozon xonligi olingan."),
        mcq("Kuchumxon 1574-yilda Abdullaxon II dan nimani so'radi?", ["Islomni yoyish uchun shayxlar", "Oltin va kumush", "Zambaraklar", "Savdo kemalari"], "Xon bu iltimosni bajargan."),
        mcq("1586-yilda Buxoroga elchi yuborgan hukmdor kim?", ["Akbarshoh", "Murod III", "Shoh Ismoil", "Ivan Grozniy"], "Elchilikka Hakim Humom va Sadr Jahon boshchilik qilgan."),
        mcq("Rus hukumati nega buxorolik savdogarlarga imtiyoz berdi?", ["Sibirda mol yetishmagani uchun", "Usmoniylar talab qilgani uchun", "Buxoro urushda yutgani uchun", "Eron bilan savdoni to'xtatish uchun"], "Sibirdagi ruslar savdogarlar kelishini so'ragan."),
    ], terms=[("Safaviylar", "XVI–XVIII asrlarda Eronni boshqargan sulola"), ("Boj", "chegaradan o'tgan mol uchun olinadigan to'lov")],
       dates=[("1509-yil", "Shayboniyxonning qozoq sultonlariga zarbasi"), ("1552-yil", "Qozonning bosib olinishi"), ("1586-yil", "Akbarshoh elchilari Buxoroda")],
       people=[("Kuchumxon", "Sibir xoni"), ("Akbarshoh", "boburiy hukmdor"), ("Murod III", "usmoniylar sultoni"), ("Yermak", "Sibirga yurish qilgan kazaklar boshlig'i")]),
]
