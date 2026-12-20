"""11-sinf «Jahon tarixi» (2025) — 27–29-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ozon qatlami ultrabinafsha nurlardan himoya qiladi (darslikda «radioaktiv nurlar»).
- BMTning 17 maqsadi 2015-yilda qabul qilingan (darslikda sana yo'q).
- Ba'zi bahsli baholar (aloqa antennalarining zarari, jamiyatlar haqidagi umumiy hukmlar) olinmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "5-bob. Jahon sivilizatsiyasi muammolari"

TEXT = {
    27: [
        "## Globallashuv",
        "Globallashuv mamlakatlarni iqtisodiy va madaniy jihatdan bir-biriga bog'laydi. Internet, aviatsiya va xalqaro savdo bu jarayonni tezlashtirdi. Uning foydasi ham, xavfi ham bor. Bir mamlakatdagi inqiroz tezda boshqalarga o'tadi. Ko'p xalqlar o'z tili va madaniyatini yo'qotib qo'yishdan xavotirda.",
        "## Harbiy va texnogen xavf",
        "Yadro quroli butun insoniyatni yo'q qila oladi. Unga ega davlatlar soni oshgan. Texnogen halokatlar ham katta zarar yetkazadi. 1984-yilda Hindistonning Bhopal shahridagi kimyo zavodidan zaharli gaz chiqdi. 1986-yilda Chernobil, 2011-yilda Fukusima atom elektr stansiyalarida halokat bo'ldi.",
        "## Ekstremizm va terrorizm",
        "Ekstremizm — maqsadga zo'ravonlik va qonunga zid yo'l bilan erishishni yoqlash. Terrorizm uning eng xavfli ko'rinishi bo'lib, aholini qo'rqitishga tayanadi. Terrorchilar ba'zan dinni niqob qiladi, ammo ularning ishi hech bir din mohiyatiga to'g'ri kelmaydi. Ular yoshlarni ijtimoiy tarmoqlar orqali yo'ldan urishga harakat qiladi. Shuning uchun internetdagi ma'lumotni tekshirish muhim.",
        "## Ekologiya",
        "Zavod, transport va elektr stansiyalari havoga issiqxona gazlarini chiqaradi. Yer iqlimi isib bormoqda, muzliklar erimoqda. Dengiz sathi ko'tarilsa, qirg'oqdagi shaharlar suv ostida qolishi mumkin. Ozon qatlamining yupqalashishi ham salomatlikka xavf tug'diradi.",
        "## Birgalikdagi yechim",
        "2015-yil dekabrda Parijda iqlim bo'yicha kelishuv qabul qilindi. Davlatlar isishni cheklash uchun zararli gazlarni kamaytirishga va'da berdi. Bunday muammolarni hech bir davlat yolg'iz hal qila olmaydi.",
    ],
    28: [
        "## Barqaror rivojlanish",
        "Barqaror rivojlanish bugungi ehtiyojni kelajak avlodga zarar yetkazmasdan qondirishni anglatadi. Bunda iqtisodiyot, jamiyat va tabiat birga hisobga olinadi. 1992-yilda Rio-de-Janeyro shahrida atrof-muhit va taraqqiyot haqida yirik xalqaro konferensiya bo'ldi. Davlatlar XXI asr uchun harakat dasturini qabul qildi.",
        "## BMTning 17 maqsadi",
        "2015-yilda BMT 2030-yilgacha mo'ljallangan 17 ta Barqaror rivojlanish maqsadini tasdiqladi. Ular orasida qashshoqlik va ochlikni tugatish, sifatli ta'lim, toza suv, erkak va ayollar tengligi, iqlimni asrash bor. O'zbekiston ham bu maqsadlarga qo'shilgan.",
        "## Irqchilikka qarshi kurash",
        "Irqchilik bir irqni boshqasidan ustun qo'yadigan noilmiy qarashdir. Ko'p davlatda kamsitishga qarshi qonunlar qabul qilindi. Barak Obama AQSH prezidenti, Rishi Sunak Buyuk Britaniya bosh vaziri bo'ldi. Sodiq Xon London meri etib saylandi. Bu ozchilik vakillarining siyosatdagi o'rni oshganini ko'rsatadi.",
        "## \"Qora tanlilar hayoti muhim\"",
        "2013-yilda AQSHda shu nomli harakat paydo bo'ldi. 2020-yil mayda Minneapolis shahrida Jorj Floyd politsiya qo'lida halok bo'ldi. Voqeadan keyin ko'p mamlakatlarda irqchilikka qarshi namoyishlar o'tdi.",
        "## Millatlararo munosabatlar",
        "Dunyodagi davlatlarning ko'pi ko'p millatli. Ba'zi joylarda til, yer va huquq masalasi to'qnashuvga olib keladi. SSSR parchalangach, Kavkazda shunday mojarolar bo'ldi. Migratsiya ham jamiyatlar oldiga yangi vazifalar qo'ymoqda. O'zbekistonda 130 dan ortiq millat vakillari tinch yashaydi. Teng huquq va o'zaro hurmat nizolarning oldini oladi.",
    ],
    29: [
        "## Ilmiy-texnik inqilob",
        "XX asrning ikkinchi yarmida mashina, robot va kompyuterlar ishlab chiqarishni o'zgartirdi. Rivojlangan davlatlar axborot va xizmatlar yetakchi bo'lgan jamiyatga o'tdi. Internet dunyoni bir tarmoqqa ulab qo'ydi. XXI asrda smartfon, sun'iy intellekt, yashil energiya va kosmik texnologiyalar tez rivojlandi.",
        "## Tibbiyot",
        "Vaksinalar ko'p yuqumli kasallikni yengdi. Chechak dunyoda butunlay yo'q qilindi. OITS va COVID-19 kabi yangi kasalliklar ham paydo bo'ldi. Olimlar koronavirusga qarshi vaksinani bir yildan kam vaqtda yaratdi.",
        "## Ta'lim",
        "Zamonaviy ta'lim mehnat bozoriga mos bilim berishi kerak. Ko'p maktabda kompyuter va malakali o'qituvchi yetishmaydi. Inklyuziv ta'limda imkoniyati cheklangan bolalar tengdoshlari bilan birga o'qiydi. O'quvchining ruhiy holatiga ham e'tibor kuchaymoqda.",
        "## Adabiyot",
        "Asli afg'onistonlik amerikalik yozuvchi Xolid Husayniy \"Shamol ortidan yugurib\" romani bilan tanildi. Unda do'stlik, xiyonat va Afg'oniston taqdiri tasvirlangan. Braziliyalik Paulo Koelyoning \"Alkimyogar\" asari orzu sari intilish haqida. Xitoylik Yuy Xua \"Yashamoq\" romanida bir oila orqali mamlakat tarixini ko'rsatgan.",
        "## Ommaviy madaniyat",
        "Kino, serial, musiqa va ijtimoiy tarmoqlar keng ommaga mo'ljallangan madaniyatni yaratdi. U odamlarni yaqinlashtiradi va ko'ngilni ochadi. Lekin hamma mahsulot ham yuqori badiiy qiymatga ega emas. Kompyuter grafikasi va videosan'at kabi yangi yo'nalishlar paydo bo'ldi. Har bir odam yaxshi asarni oddiy ko'ngilochar narsadan ajrata bilishi kerak.",
    ],
}

TOPICS = [
    topic(27, "Globallashuv muammolari, harbiy, ekstremistik va ekologik xavf-xatarlar", TEXT[27], [
        tf("Parij iqlim kelishuvi 2015-yilda qabul qilingan.", "T", "Dekabr oyida."),
        tf("Chernobil halokati 2011-yilda bo'lgan.", "F", "1986-yilda; 2011-yilda — Fukusima."),
        tf("Terrorizm aholini qo'rqitishga tayanadi.", "T", "Ekstremizmning eng xavfli shakli."),
        tf("Globallashuvning faqat foydasi bor.", "F", "Xavflari ham bor."),
        mcq("Iqlim isishining asosiy sababi nima?", ["Issiqxona gazlari", "Oyning harakati", "Shamollar", "Sho'r suv"], "Zavod, transport va stansiyalardan chiqadi."),
        mcq("Fukusima atom stansiyasi qaysi mamlakatda?", ["Yaponiya", "Ukraina", "Hindiston", "AQSH"], "2011-yilgi halokat."),
        mcq("Bhopalda nima bo'ldi?", ["Zaharli gaz chiqdi", "Vulqon otildi", "Kema cho'kdi", "Poyezd ag'darildi"], "1984-yil, kimyo zavodi."),
        mcq("Ekstremistlar yoshlarni ko'pincha qayerdan yollaydi?", ["Ijtimoiy tarmoqlardan", "Muzeylardan", "Sport zalidan", "Kutubxonadan"], "Ma'lumotni tekshirish kerak."),
    ], terms=[
        ("Ekstremizm", "maqsadga zo'ravonlik bilan erishishni yoqlash"),
        ("Texnogen halokat", "texnika yoki sanoat bilan bog'liq falokat"),
        ("Issiqxona gazlari", "Yer havosini isitadigan gazlar"),
    ], dates=[
        ("1986-yil", "Chernobil halokati"),
        ("2011-yil", "Fukusima halokati"),
        ("2015-yil", "Parij iqlim kelishuvi"),
    ]),

    topic(28, "Barqaror rivojlanish va etno-ijtimoiy muammolar", TEXT[28], [
        tf("BMT 17 ta Barqaror rivojlanish maqsadini belgilagan.", "T", "2030-yilgacha."),
        tf("Irqchilik ilmiy asoslangan nazariya.", "F", "Noilmiy qarash."),
        tf("Rio-de-Janeyro konferensiyasi 1992-yilda bo'lgan.", "T", "Atrof-muhit va taraqqiyot haqida."),
        tf("Dunyodagi hamma davlatlar bir millatli.", "F", "Ko'pi ko'p millatli."),
        mcq("Barqaror rivojlanish nimani anglatadi?", ["Kelajakka zarar yetkazmasdan rivojlanishni", "Faqat tez boyishni", "Zavodlarni yopishni", "Aholini kamaytirishni"], "Tabiat ham hisobga olinadi."),
        mcq("Jorj Floyd voqeasidan keyin nima bo'ldi?", ["Irqchilikka qarshi namoyishlar", "Yangi urush", "Olimpiada", "Soliq islohoti"], "2020-yil."),
        mcq("Rishi Sunak qaysi lavozimda ishlagan?", ["Buyuk Britaniya bosh vaziri", "AQSH prezidenti", "BMT Bosh kotibi", "London meri"], "Oilasi Hindistondan kelib chiqqan."),
        mcq("Qaysi biri BMTning 17 maqsadiga kiradi?", ["Sifatli ta'lim", "Yagona til", "Kosmosni bo'lish", "Pulni bekor qilish"], "Toza suv va tenglik ham."),
    ], terms=[
        ("Barqaror rivojlanish", "tabiat va kelajakni asrab rivojlanish"),
        ("Irqchilik", "irqlarni tengsiz deb bilish"),
        ("Gender tenglik", "erkak va ayollarning teng huquq va imkoniyati"),
    ], dates=[
        ("1992-yil", "Rio-de-Janeyro konferensiyasi"),
        ("2015-yil", "BMTning 17 maqsadi"),
        ("2020-yil", "irqchilikka qarshi namoyishlar"),
    ]),

    topic(29, "Ilmiy-texnik taraqqiyot: ilm-fan, adabiyot, san'at", TEXT[29], [
        tf("Chechak dunyoda butunlay yo'q qilingan.", "T", "Emlash yordamida."),
        tf("\"Alkimyogar\" romanini Xolid Husayniy yozgan.", "F", "Paulo Koelyo."),
        tf("Inklyuziv ta'limda barcha bolalar birga o'qiydi.", "T", "Imkoniyati cheklanganlar ham."),
        tf("Ommaviy madaniyat faqat olimlar uchun yaratiladi.", "F", "Keng omma uchun."),
        mcq("\"Shamol ortidan yugurib\" romani muallifi kim?", ["Xolid Husayniy", "Yuy Xua", "Paulo Koelyo", "Chingiz Aytmatov"], "Asli afg'onistonlik."),
        mcq("Vaksina nima uchun kerak?", ["Yuqumli kasallikdan himoyalanish uchun", "Uxlash uchun", "Ovqat pishirish uchun", "Suv tozalash uchun"], "Emlashda ishlatiladi."),
        mcq("Yuy Xuaning romani qaysi?", ["\"Yashamoq\"", "\"Alkimyogar\"", "\"Ming quyosh shu'lasi\"", "\"Yulduzli tunlar\""], "Xitoy tarixi bir oila orqali."),
        mcq("Axborot jamiyatida nima yetakchi?", ["Axborot va xizmatlar", "Ovchilik", "Faqat dehqonchilik", "Hunarmandchilik"], "Sanoat bosqichidan keyin keladi."),
    ], terms=[
        ("Ilmiy-texnik inqilob", "fan va texnikaning ishlab chiqarishni tubdan o'zgartirishi"),
        ("Inklyuziv ta'lim", "barcha bolalar birga o'qiydigan ta'lim"),
        ("Ommaviy madaniyat", "keng ommaga mo'ljallangan kino, musiqa va san'at"),
    ], people=[
        ("Xolid Husayniy", "amerikalik yozuvchi"),
        ("Paulo Koelyo", "braziliyalik yozuvchi"),
        ("Yuy Xua", "xitoylik yozuvchi"),
    ]),
]
