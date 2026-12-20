"""11-sinf «Jahon tarixi» (2018) — 27–29-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- London meri Sodiq Xonning ota-onasi Pokistondan ko'chib kelgan (darslikda «belujlardan»).
- Xolid Husayniyning romani 2003-yilda chiqqan, voqealar 1970-yillarda boshlanadi (darslikda faqat tolibonlar davri deyilgan).
- «Yadro qurolining 1 foizi sivilizatsiyani yo'q qiladi» degan aniq raqam manbasiz — matnga kiritilmadi.
- Ozon qatlami 1987-yilgi Monreal bayonnomasidan keyin asta-sekin tiklanmoqda — qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bob. Yangi mingyillik boshlarida jahon sivilizatsiyasi muammolari"

TEXT = {
    27: [
        "## Globallashuv",
        "Globallashuv — dunyo mamlakatlarining iqtisodiy, siyosiy va madaniy yaqinlashishi. Internet, savdo va sayohat odamlarni bog'ladi. Pul bir zumda boshqa davlatga o'tadi. Shu sabab bir joydagi inqiroz tezda hammaga tarqaladi.",
        "## Madaniyatga ta'siri",
        "Kinolar, kitoblar va musiqa chegaradan oson o'tadi. Lekin sifati past \"ommaviy madaniyat\" milliy an'analarni siqib chiqarishi mumkin. Har bir xalq dunyoga ochiq bo'lish bilan birga o'zligini saqlashga harakat qiladi.",
        "## Harbiy xavf",
        "Yadro quroli butun insoniyatni yo'q qila oladi. Uni yaratadigan davlatlar soni ham ko'paymoqda. Kimyoviy va bakteriologik qurol nisbatan arzon va uni nazorat qilish qiyin. Shuning uchun yirik davlatlar o'rtasidagi ishonch juda muhim.",
        "## Ekstremizm va terrorizm",
        "Ekstremizm — maqsadga qonunga zid, zo'ravon yo'l bilan erishishni oqlaydigan qarash. Uning eng xavfli shakli — terrorizm. Terrorchilar odamlarni qo'rqitish uchun portlash va qotillik uyushtiradi. \"Al-Qoida\" va ISHID dinni niqob qilib oldi. Ular internet orqali ayniqsa yoshlarni aldaydi.",
        "## Ekologik xavf",
        "Zavod va mashinalardan chiqqan gazlar iqlimni isitmoqda. Muzlar eriydi, dengiz sathi ko'tariladi. Ozon qatlami yemirilgan edi, xalqaro kelishuvdan keyin u asta-sekin tiklanmoqda. O'zbekiston uchun eng og'ir muammo — Orol dengizining qurishi. Dengizning 90 foizga yaqini yo'qoldi, tuz va chang aholi sog'lig'iga zarar yetkazadi.",
    ],
    28: [
        "## Barqaror rivojlanish nima?",
        "Barqaror rivojlanish — bugungi ehtiyojni kelajak avlodga zarar yetkazmasdan qondirish. Buning uchun iqtisodiyot, jamiyat va tabiat o'rtasida muvozanat kerak. Yangi texnologiyalar kamroq yoqilg'i va xomashyo bilan ko'proq mahsulot olishga yordam beradi.",
        "## Rio konferensiyasi",
        "1992-yilda Rio-de-Janeyroda atrof-muhit va taraqqiyot bo'yicha katta konferensiya o'tdi. Davlatlar XXI asr uchun harakat dasturini qabul qildi. Ozonni yemiradigan moddalarni kamaytirish va atom stansiyalari xavfsizligini ta'minlash bo'yicha ham hamkorlik bor.",
        "## Irqchilikka qarshi kurash",
        "Irqchilik bir irqni boshqasidan ustun qo'yadigan, ilmga zid qarashdir. Ko'p davlatlarda kamsitishga qarshi qonunlar qabul qilindi. Devid Dinkins Nyu-Yorkning birinchi qora tanli meri, Barak Obama AQShning birinchi qora tanli prezidenti bo'ldi. Sodiq Xon 2016-yilda London meri etib saylandi. Ammo AQShda politsiya zo'ravonligi bilan bog'liq muammolar saqlanib qoldi.",
        "## Millatlararo mojarolar",
        "Dunyodagi davlatlarning ko'pi ko'p millatli. Bu o'z-o'zidan urushga olib kelmaydi: O'zbekistonda turli xalqlar tinch yashaydi. SSSR tarqalgach, Kavkaz va boshqa hududlarda mojarolar chiqdi. Chegaralar chizilganda millatlar joylashuvi yetarli hisobga olinmagan edi.",
        "## Migratsiya",
        "2000-yillardan ko'p odam ish izlab boshqa davlatlarga, jumladan, Rossiyaga ketdi. Yangi joyda til, uy va huquq bilan bog'liq qiyinchiliklar paydo bo'ldi. Ijtimoiy tengsizlik ham jamiyatda keskinlik tug'diradi.",
    ],
    29: [
        "## Axborot jamiyati",
        "XX asrning ikkinchi yarmida ilmiy-texnik inqilob ishlab chiqarishni o'zgartirdi. Robotlar va avtomat zavodlar paydo bo'ldi. Keyin kompyuter va internet keng tarqaldi. Rivojlangan mamlakatlarda ko'pchilik endi bilim va axborot bilan ishlaydi. Olimlar buni \"axborot jamiyati\" deb ataydi.",
        "## Tibbiyot va aholi",
        "Ilgari yuqumli kasalliklar odamlar o'limining asosiy sababi edi. Vaksinalar va yangi dorilar vaziyatni o'zgartirdi. Endi yurak-qon tomir kasalliklari va saraton birinchi o'ringa chiqdi. Aholi soni asr boshidagi bir yarim milliarddan asr oxirida olti milliardga yetdi.",
        "## Ommaviy madaniyat",
        "Televideniye va internet millionlab odamga birdaniga ta'sir qiladi. Kino, musiqa va sport yulduzlari yoshlarga namuna bo'ldi. Ammo tez foyda uchun yaratilgan sayoz asarlar odamni fikrlashdan uzoqlashtirishi mumkin.",
        "## Adabiyot",
        "Joan Roulingning \"Garri Potter\" haqidagi yetti kitobi dunyoda juda mashhur bo'ldi. Paulo Koelyoning \"Alkimyogar\" romani orzuga intilish haqida. Kobulda tug'ilgan Xolid Husayniyning \"Shamol ortidan yugurib\" romani ikki bolaning do'stligini hikoya qiladi.",
        "## San'at",
        "Rassomlar odatdagi bo'yoq va matodan tashqari yangi vositalarni sinab ko'rdi. Kompyuter grafikasi va videokliplar san'atning yangi turlariga aylandi. San'at endi hayotni faqat aks ettirmaydi, balki odamlar fikriga ham kuchli ta'sir qiladi.",
    ],
}

TOPICS = [
    topic(27, "Globallashuv, harbiy, ekstremistik va ekologik xavf-xatarlar", TEXT[27], [
        tf("Globallashuv sharoitida bir davlatdagi inqiroz boshqalarga ham tarqaladi.", "T", "Iqtisodiyotlar bir-biriga bog'langan."),
        tf("Terrorizm ekstremizmning eng xavfsiz shakli.", "F", "Eng xavfli shakli."),
        tf("Orol dengizining katta qismi qurigan.", "T", "90 foizga yaqini yo'qolgan."),
        tf("Kimyoviy qurolni nazorat qilish juda oson.", "F", "U arzon va nazorati qiyin."),
        mcq("Iqlim isishining asosiy sababi nima?", ["Havoga chiqadigan gazlar", "Daryolar ko'payishi", "Quyosh tutilishi", "Dengiz suvi sho'rligi"], "Zavod, transport va elektr stansiyalaridan."),
        mcq("Terrorchilar yoshlarni ko'pincha qanday aldaydi?", ["Internet orqali", "Sport musobaqalarida", "Maktab darsliklari orqali", "Bank kreditlari bilan"], "Dinni niqob qilib oladi."),
        mcq("\"Ommaviy madaniyat\"ning xavfi nimada?", ["Milliy an'analarni siqib chiqarishi", "Kitoblarni qimmatlashtirishi", "Savdoni to'xtatishi", "Yo'llarni buzishi"], "Sifati past asarlar tarqaladi."),
        mcq("Muzlar erisa nima bo'ladi?", ["Dengiz sathi ko'tariladi", "Dengizlar quriydi", "Havo soviydi", "Ozon ko'payadi"], "Qirg'oq bo'yidagi shaharlar xavf ostida."),
    ], terms=[
        ("Globallashuv", "dunyo mamlakatlarining har tomonlama yaqinlashishi"),
        ("Ekstremizm", "maqsadga qonunga zid zo'ravon yo'l bilan erishishni oqlash"),
        ("Biosfera", "Yerning tirik organizmlar yashaydigan qobig'i"),
    ], dates=[
        ("1987-yil", "ozon qatlamini himoya qilish bo'yicha Monreal bayonnomasi"),
        ("2001-yil 11-sentabr", "AQShdagi terrorchilik hujumlari"),
    ]),

    topic(28, "Barqaror rivojlanish va etno-ijtimoiy muammolar", TEXT[28], [
        tf("Barqaror rivojlanish kelajak avlod manfaatini ham hisobga oladi.", "T", "Tabiat boyliklari tejaladi."),
        tf("Irqchilik ilmiy asoslangan nazariya.", "F", "U ilmga zid qarash."),
        tf("Rio-de-Janeyro konferensiyasi 1992-yilda o'tgan.", "T", "Atrof-muhit va taraqqiyot haqida."),
        tf("Ko'p millatli davlatda urush muqarrar.", "F", "Masalan, O'zbekistonda xalqlar tinch yashaydi."),
        mcq("AQShning birinchi qora tanli prezidenti kim?", ["Barak Obama", "Devid Dinkins", "Sodiq Xon", "Bill Klinton"], "2008-yilda saylangan."),
        mcq("Sobiq SSSR hududidagi ba'zi mojarolarga nima sabab bo'ldi?", ["Chegarada millatlar joylashuvi hisobga olinmagani", "Yagona valuta", "Ko'p maktab ochilgani", "Dengizning yo'qligi"], "Chegaralar 1920-yillarda chizilgan."),
        mcq("Migratsiya nima?", ["Odamlarning boshqa joyga ko'chishi", "Yangi texnologiya", "Daryo toshqini", "Saylov usuli"], "Ko'pincha ish izlab."),
        mcq("Sodiq Xon qaysi shahar meri etib saylangan?", ["London", "Nyu-York", "Parij", "Berlin"], "2016-yilda."),
    ], terms=[
        ("Barqaror rivojlanish", "kelajakka zarar yetkazmaydigan taraqqiyot"),
        ("Irqchilik", "irqlarni teng emas deb hisoblaydigan noto'g'ri nazariya"),
        ("Etnik ozchilik", "mamlakatda soni kam bo'lgan xalq"),
    ], dates=[
        ("1992-yil", "Rio-de-Janeyrodagi konferensiya"),
        ("2008-yil", "Barak Obama AQSh prezidenti etib saylandi"),
        ("2016-yil", "Sodiq Xon London meri etib saylandi"),
    ], people=[
        ("Devid Dinkins", "Nyu-Yorkning birinchi qora tanli meri"),
        ("Sodiq Xon", "London meri"),
    ]),

    topic(29, "Ilmiy-texnik taraqqiyot. Ilm-fan, adabiyot, san'at", TEXT[29], [
        tf("XX asr oxirida Yer aholisi olti milliardga yetgan.", "T", "Asr boshida bir yarim milliard edi."),
        tf("Hozir ham odamlar asosan yuqumli kasalliklardan vafot etadi.", "F", "Yurak-qon tomir kasalliklari va saraton birinchi o'rinda."),
        tf("\"Garri Potter\" kitoblarini Joan Rouling yozgan.", "T", "Ingliz yozuvchisi."),
        tf("\"Alkimyogar\" romani muallifi — Xolid Husayniy.", "F", "Muallifi Paulo Koelyo."),
        mcq("\"Axborot jamiyati\"da asosiy boylik nima?", ["Bilim va axborot", "Yer", "Ko'mir", "Oltin"], "Industrial jamiyatdan keyingi bosqich."),
        mcq("Yuqumli kasalliklarni kamaytirishga nima yordam berdi?", ["Vaksinalar", "Robotlar", "Televideniye", "Reklama"], "Yangi dorilar bilan birga."),
        mcq("San'atning yangi turi qaysi?", ["Kompyuter grafikasi", "Haykaltaroshlik", "Naqqoshlik", "Xattotlik"], "Videokliplar ham shu qatorda."),
        mcq("Xolid Husayniy qayerda tug'ilgan?", ["Kobul", "London", "Rio-de-Janeyro", "Tehron"], "Romani ikki do'st haqida."),
    ], terms=[
        ("Ilmiy-texnik inqilob", "fan va texnikadagi tub burilish, ishlab chiqarishning yangilanishi"),
        ("Vaksina", "kasallikka qarshi emlash vositasi"),
        ("Ommaviy madaniyat", "keng ommaga mo'ljallangan ko'ngilochar madaniyat"),
    ], dates=[
        ("1997-yil", "\"Garri Potter\"ning birinchi kitobi"),
        ("2003-yil", "Xolid Husayniyning birinchi romani"),
    ], people=[
        ("Joan Rouling", "ingliz yozuvchisi"),
        ("Paulo Koelyo", "braziliyalik yozuvchi"),
        ("Xolid Husayniy", "afg'onistonlik-amerikalik yozuvchi"),
    ]),
]
