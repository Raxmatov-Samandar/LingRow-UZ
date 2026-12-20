"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 20–22-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Chorjo'y–Qo'ng'irot temiryo'li «1947-yildan qurildi» deb berildi (qurilish bir necha yil davom etgan).
"""
from helpers import mcq, tf, topic

CHAPTER = "4-bob. O'zbekistonning ijtimoiy-iqtisodiy ahvoli va rivojlanish muammolari (1945–1959)"

TEXT = {
    20: [
        "## Tinch hayotga qaytish",
        "Urushdan keyin O'zbekistonda yoqilg'i, elektr energiyasi va malakali ishchi yetishmasdi. Zavodlar harbiy mahsulotdan qishloq xo'jaligi mashinalariga o'tdi. Yangi neft konlari ochildi, Farg'onada neftni qayta ishlash zavodi ishga tushdi. 1947-yil dekabrda kartochka tizimi bekor qilindi, ammo xalq hali ham qiyin yashardi.",
        "## Markaz rejalari",
        "Xo'jalik rejalari Moskvada tuzilardi. Ularda O'zbekistonga xomashyo yetkazib beruvchi o'lka sifatida qaraldi. Xomashyoni tayyor mahsulotga aylantiradigan korxona kam edi.",
        "## Paxta yakkahokimligi",
        "1946-yil 5-fevralda paxtachilikni tiklash haqida qaror qabul qilindi. Don, sabzavot va bog'lar o'rniga ham paxta ekila boshladi. 1945-yilda 850 ming tonna paxta yetishtirilgan bo'lsa, 1950-yilda bu raqam 2,2 million tonnadan oshdi. Dehqonga esa juda kam haq to'lanardi. Oziq-ovqat kamaydi, yer holdan toydi, odamlar sog'lig'i yomonlashdi.",
        "## Mashinalar va hunarmandlar",
        "1948-yilda Toshkentda paxta terish mashinalarining birinchi partiyasi chiqdi. Hunarmandlarning yakka tartibda ishlashi taqiqlandi, ular artellarga birlashtirildi. Natijada ko'p qadimiy hunar susaydi.",
        "## Mirzacho'l",
        "1956-yil avgustda Mirzacho'lni keng o'zlashtirish haqida qaror chiqdi. 1955–1959-yillarda respublikada 160 ming gektardan ortiq yangi yer ochildi. Mirzacho'l shaharchasi 1961-yilda Guliston shahriga aylandi. Ayni paytda sug'orishga juda ko'p suv ketdi, buning zarari keyin Orol dengizida sezildi.",
    ],
    21: [
        "## Yangi qatag'on to'lqini",
        "Urush tugagach, ziyolilarga qarshi qatag'on yana kuchaydi. 1950-yil sentabrda Fanlar akademiyasi olimlari Abdusamad Boboxo'jayev, Vohid Zohidov, Olim Aminov va boshqalar nohaq qoralandi. 1952-yil fevralda partiya yig'ilishida bir guruh adib va olim millatchilikda ayblandi. \"Alpomish\" dostonini o'qish taqiqlandi.",
        "## Qamalgan adiblar",
        "1951-yilda Said Ahmad, Shukrullo, Shuhrat, Maqsud Shayxzoda va Mirzakalon Ismoiliy kabi ijodkorlar qamoqqa olindi. Ular 25 yilgacha ozodlikdan mahrum qilindi. Oybek ham tazyiqqa uchradi. Qamalganlar Stalin vafotidan keyin, 1955-yildan oqlanib, uyiga qaytdi.",
        "## Stalinning o'limi",
        "1953-yil 5-martda Stalin vafot etdi. 1956-yil 25-fevralda partiyaning XX syezdida Nikita Xrushchev uning shaxsiga sig'inishni qoraladi. Bu ma'ruza butun dunyoni hayratga soldi.",
        "## Oqlash",
        "Shundan keyin qatag'on qurbonlarini oqlash boshlandi. O'zbekistonda 40 mingga yaqin kishining nomi tiklandi. Ammo bu ish to'liq bo'lmadi: hokimiyatga yoqmagan ko'p arboblar, jumladan jadidlarning ba'zilari oqlanmay qoldi.",
        "## Rahbarlar almashuvi",
        "1950-yilda Usmon Yusupov Moskvaga ishga o'tkazildi. O'rniga Amin Niyozov keldi. 1955–1957-yillarda respublikaga Nuriddin Muhitdinov rahbarlik qildi. U ziyolilarni oqlashga va paxta narxini oshirishga erishdi. Undan keyingi rahbar Sobir Kamolov mahalliy kadrlarni ko'paytirdi, shu sababli Moskva uni 1959-yilda lavozimidan oldi.",
    ],
    22: [
        "## Og'ir sanoat ustunligi",
        "1946–1955-yillarda sanoatga katta mablag' ajratildi, ammo uning aksariyati og'ir sanoatga sarflandi. Zavodlar ko'proq paxtachilik uchun mashina va o'g'it chiqarardi. Yengil sanoat orqada qoldi. Aholi kiyim-kechak va uy-ro'zg'or buyumlari bilan boshqa respublikalarga qaraganda yomon ta'minlanardi.",
        "## Kimyo korxonalari",
        "Yirik kimyo zavodlari Chirchiq, Navoiy va Yangiyo'l kabi aholi zich joylarda qurildi. Ular havo va suvni ifloslantirdi, odamlarning sog'lig'iga zarar yetkazdi.",
        "## Transport",
        "1947-yildan Chorjo'y–Qo'ng'irot temiryo'li qurildi. Keyin u Beynov stansiyasigacha uzaytirilib, Markazga ikkinchi yo'l ochdi. 1947-yilda Toshkentda trolleybus qatnay boshladi. 1950-yillar o'rtasida reaktiv yo'lovchi samolyotlari paydo bo'ldi. Temiryo'llar qo'shni respublikalar orqali o'tgani uchun mustaqillikdan keyin muammo tug'ildi.",
        "## Kadrlar siyosati",
        "Respublikaga rasman o'zbek rahbar boshchilik qilardi. Ammo ikkinchi kotiblar va xavfsizlik idorasi boshliqlari Moskvadan yuborilardi va muhim masalani ular hal qilardi. 1959-yilda aholining 62 foizi o'zbek edi, ishchilar orasida esa ularning ulushi 43 foiz edi.",
        "## Tengsizlik",
        "Moskvaga bo'ysunadigan yirik korxonalarga ishchilar chetdan taklif qilindi. Ular mahalliy zavodlardagidan ikki-uch baravar ko'p maosh olardi. Ruslashtirish siyosati va bunday adolatsizlik millatlar orasidagi munosabatni murakkablashtirdi.",
    ],
}

TOPICS = [
    topic(20, "O'zbekiston xalq xo'jaligining urushdan keyingi ahvoli", TEXT[20], [
        tf("Kartochka tizimi 1947-yilda bekor qilingan.", "T", "Dekabr oyida."),
        tf("Paxta maydonlari boshqa ekinlar hisobiga kengaytirilgan.", "T", "Don va sabzavot kamaygan."),
        tf("Hunarmandlarga yakka tartibda ishlashga keng ruxsat berilgan.", "F", "Taqiqlangan, artellarga birlashtirilgan."),
        tf("Rejalar respublika manfaatiga qarab tuzilgan.", "F", "Markaz manfaatiga qarab."),
        mcq("Paxta yakkahokimligi nima?", ["Faqat paxtani muttasil ekish", "Paxtani taqiqlash", "Paxtani bepul tarqatish", "Paxtani chetdan olish"], "Monokultura."),
        mcq("Mirzacho'l shaharchasi qaysi shaharga aylandi?", ["Guliston", "Navoiy", "Zarafshon", "Angren"], "1961-yilda."),
        mcq("1950-yilda qancha paxta yetishtirildi?", ["2,2 million tonnadan ko'p", "850 ming tonna", "6 million tonna", "100 ming tonna"], "1945-yildan 2,5 baravar ko'p."),
        mcq("Mirzacho'l haqidagi qaror qachon chiqdi?", ["1956-yil", "1946-yil", "1939-yil", "1966-yil"], "6-avgustda."),
    ], terms=[
        ("Monokultura", "bir yerda yillar davomida bir xil ekin ekish"),
        ("Qo'riq yer", "ilgari haydalmagan yer"),
        ("MTS", "mashina-traktor stansiyasi"),
    ], dates=[
        ("1946-yil 5-fevral", "paxtachilik haqidagi qaror"),
        ("1947-yil dekabr", "kartochka bekor qilindi"),
        ("1956-yil 6-avgust", "Mirzacho'lni o'zlashtirish qarori"),
    ]),

    topic(21, "Ziyolilarning qatag'on qilinishi va shaxsga sig'inishning fosh qilinishi", TEXT[21], [
        tf("\"Alpomish\" dostoni bir paytlar taqiqlangan.", "T", "1950-yillar boshida."),
        tf("Stalin 1956-yilda vafot etgan.", "F", "1953-yil 5-martda."),
        tf("Xrushchev shaxsga sig'inishni qoralagan.", "T", "XX syezdda."),
        tf("Barcha qatag'on qurbonlari 1950-yillarda to'liq oqlangan.", "F", "Oqlash chala bo'lgan."),
        mcq("1955–1957-yillarda O'zbekistonga kim rahbarlik qildi?", ["Nuriddin Muhitdinov", "Amin Niyozov", "Sobir Kamolov", "Usmon Yusupov"], "Ziyolilarni oqlashga yordam bergan."),
        mcq("1951-yilda qaysi adib qamalgan?", ["Said Ahmad", "Hamza", "Fitrat", "Hamid Olimjon"], "Shukrullo va Shayxzoda ham."),
        mcq("Sobir Kamolov nega ishdan olindi?", ["Mahalliy kadrlarni ko'paytirgani uchun", "Paxta kamaygani uchun", "Kasalligi uchun", "Urush boshlagani uchun"], "Moskvaga yoqmagan."),
        mcq("XX syezd qachon bo'ldi?", ["1956-yil", "1953-yil", "1961-yil", "1945-yil"], "Fevral oyida."),
    ], terms=[
        ("Shaxsga sig'inish", "bir rahbarni haddan tashqari ulug'lash"),
        ("Plenum", "tashkilot rahbar organining umumiy majlisi"),
        ("Mafkura", "jamiyatga singdiriladigan g'oyalar tizimi"),
    ], dates=[
        ("1951-yil", "adiblar qamoqqa olindi"),
        ("1953-yil 5-mart", "Stalin vafot etdi"),
        ("1956-yil 25-fevral", "Xrushchev ma'ruzasi"),
    ], people=[
        ("Said Ahmad", "yozuvchi"),
        ("Shukrullo", "shoir, \"Kafansiz ko'milganlar\" muallifi"),
        ("Nuriddin Muhitdinov", "davlat arbobi"),
        ("Nikita Xrushchev", "SSSR rahbari"),
    ]),

    topic(22, "O'zbekistonda sanoatning bir tomonlama rivojlanishi", TEXT[22], [
        tf("Toshkentda trolleybus 1947-yilda qatnay boshlagan.", "T", "Shahar transporti."),
        tf("Yengil sanoatga eng ko'p mablag' ajratilgan.", "F", "Og'ir sanoatga."),
        tf("Ikkinchi kotiblar odatda Moskvadan yuborilgan.", "T", "Ular amalda nazorat qilgan."),
        tf("1959-yilda ishchilarning ko'pchiligi o'zbek edi.", "F", "43 foiz."),
        mcq("Kimyo zavodlarining asosiy zarari nima edi?", ["Atrof-muhitni ifloslantirish", "Suvni ko'paytirish", "Yo'llarni band qilish", "Paxtani kamaytirish"], "Aholi zich joylarda qurilgan."),
        mcq("Qo'ng'irot–Beynov yo'li nimani bog'ladi?", ["Qoraqalpog'istonni Qozog'iston bilan", "Toshkentni Samarqand bilan", "Farg'onani O'sh bilan", "Termizni Dushanbe bilan"], "Markazga ikkinchi temiryo'l."),
        mcq("1959-yilda aholining necha foizi o'zbek edi?", ["62", "43", "90", "30"], "Aholi ro'yxati bo'yicha."),
        mcq("Muhim qarorlar qayerda qabul qilinardi?", ["Moskvada", "Toshkentda", "Samarqandda", "Nukusda"], "Respublika qaram edi."),
    ], terms=[
        ("Og'ir sanoat", "metall, mashina, kimyo va yoqilg'i tarmoqlari"),
        ("Yengil sanoat", "kiyim, mato, poyabzal ishlab chiqarish"),
        ("Ruslashtirish", "rus tili va madaniyatini majburan yoyish"),
    ], dates=[
        ("1946–1950-yillar", "to'rtinchi besh yillik"),
        ("1947-yil", "Toshkentda trolleybus"),
        ("1951–1955-yillar", "beshinchi besh yillik"),
    ]),
]
