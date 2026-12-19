"""9-sinf «Jahon tarixi» (2019) — 19–25-mavzular (Rossiya, Avstriya-Vengriya, Italiya, Bolqon). Matn o'z so'zlarimiz bilan.

Tuzatishlar:
- 1905-yil 9-yanvarda o'q uzishga Nikolay II shaxsan buyruq bergani isbotlanmagan (u shaharda bo'lmagan) — "qo'shin o'qqa tutdi".
  17-oktabr Manifesti sanasi qo'shildi. Lenin butun RSDRPga emas, 1903-yildan bolsheviklar oqimiga rahbar.
- Portsmut sulhi 1905-yil 23-avgust (eski hisob) = 5-sentabr.
- Frans Ferdinand 1914-yil 28-iyulda emas, 28-iyunda o'ldirilgan (28-iyul — urush e'loni).
- Rim 1870-yil 20-sentabrda egallangan, 1871-yildan poytaxt. Adua jangi 1896-yil 1-avgustda emas, 1-martda.
  "Fiat" 1906-yilda emas, 1899-yilda tashkil topgan.
- Levskiy 1873-yil fevralda qatl etilgan. Bolgariya (Tirnovo) konstitutsiyasi 1879-yilda. A. Battenberg Aleksandr II ning
  qaynisi emas, xotinining jiyani. Birlashuv 1885-yilda.
- Albaniyada "besh asr" — turk hukmronligi to'rt asrdan ortiq davom etgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. XIX asr oxiri – XX asr boshlarida Rossiya imperiyasi, Markaziy va Janubi-Sharqiy Yevropa davlatlari"

TEXT = {
    19: [
        "## Mutlaq hokimiyat",
        "Rossiyada imperator hokimiyati hech narsa bilan cheklanmagan edi. U yirik yer egalari — pomeshiklar va pravoslav cherkoviga tayanardi. Burjuaziya boyib borsa-da, siyosatda deyarli ishtirok etmasdi.",
        "## Iqtisodiyot",
        "Rossiya agrar-industrial davlat bo'lib, aholining ko'pchiligi qishloqda yashardi. Shunga qaramay metallurgiya, mashinasozlik, ko'mir va neft sanoati tez o'sdi. XIX–XX asrlar chegarasida neft qazishda Rossiya hatto qisqa muddat dunyoda birinchi bo'ldi. Metallurgiyada \"Prodamet\", ko'mirda \"Produgol\" monopoliyalari paydo bo'ldi. Sanoatga, ayniqsa, fransuz kapitali ko'p kiritildi, asosiy eksport g'alla edi.",
        "## Milliy siyosat",
        "Imperiyada yuzdan ortiq xalq yashar, hukumat esa ruslashtirish siyosatini yuritar, ozodlik harakatlarini bostirar edi. Og'ir hayot va Yaponiya bilan urush 1905-yilgi inqilobga olib keldi.",
        "## Stolipin islohoti",
        "1906-yildan bosh vazir Pyotr Stolipin agrar islohot o'tkazdi. Dehqonga jamoadan chiqib, yerni xususiy mulk qilib olish huquqi berildi, Dehqonlar banki yer sotib olishga qarz berdi, yersizlar Sibir va Turkistonga ko'chirildi. Badavlat dehqonlar mustahkamlandi, ammo pomeshik yerlariga tegilmadi. Turkistonda eng yaxshi yerlar ko'chmanchilarga berilib, mahalliy aholi siqib chiqarildi. 1911-yilda Stolipin otib o'ldirildi. Islohot oxiriga yetkazilmay qoldi.",
    ],
    20: [
        "## Quruqlikdagi imperiya",
        "Britaniya yoki Fransiyadan farqli ravishda Rossiya qo'shni yerlarni bosib olib, bevosita o'z tarkibiga qo'shardi. 1873-yilda Xiva xonligi qaram bo'ldi, 1885-yilga kelib turkman yerlarining bosib olinishi yakunlandi.",
        "## 1877–1878-yillardagi urush",
        "Bolqonda slavyan xalqlarining qo'zg'oloni shafqatsiz bostirilgach, Rossiya 1877-yil aprelda Usmonlilar davlatiga urush e'lon qildi va g'alaba qozondi. San-Stefano shartnomasiga ko'ra Serbiya, Chernogoriya va Ruminiya to'la mustaqil, Bolgariya esa katta muxtor davlat bo'ldi.",
        "## Berlin kongressi",
        "Britaniya va Avstriya-Vengriya Rossiyaning kuchayishidan cho'chib, 1878-yilda Berlinda kongress chaqirtirdi. Bolgariya bo'lindi, Bosniya va Gersegovina Avstriya-Vengriya, Kipr Britaniya nazoratiga o'tdi. Rossiya Kars, Ardahon va Botumini oldi.",
        "## O'rta Osiyo masalasi",
        "1873-yilgi bitim bilan Afg'oniston Rossiya ta'siridan tashqarida deb tan olindi. 1885-yilgi Kushka to'qnashuvidan keyin chegaralar belgilandi.",
        "## Rossiya–Yaponiya urushi",
        "Manjuriya va Koreya uchun raqobat 1904-yilda urushga aylandi. Yaponiya Port-Arturga to'satdan hujum qildi va uni egalladi, 1905-yil mayda Susimada rus flotini tor-mor etdi. Portsmut sulhiga ko'ra Rossiya Janubiy Saxalin va Port-Arturni berdi, Koreyani Yaponiya ta'sir doirasi deb tan oldi. Bu mag'lubiyat podsho hokimiyati obro'siga qattiq putur yetkazdi va mamlakatdagi inqilobni yanada kuchaytirdi.",
    ],
    21: [
        "## Ishchilar va partiyalar",
        "Korxonalarda ish kuni 12–14 soat davom etar, haq kam edi. 1883-yilda Plexanov \"Mehnatni ozod qilish\" guruhini tuzdi. 1898-yilda Rossiya sotsial-demokratik ishchi partiyasi tashkil topdi va 1903-yilda bolsheviklar hamda mensheviklarga bo'lindi. Bolsheviklar rahbari Lenin hokimiyatni qurolli qo'zg'olon bilan olish tarafdori edi.",
        "## \"Qonli yakshanba\"",
        "1905-yil 9-yanvarda Peterburg ishchilari podshoga iltimosnoma topshirish uchun tinch yurish qildi. Ular 8 soatlik ish kuni va erkinlik so'radi, ammo qo'shin ularni o'qqa tutdi. Bu voqea birinchi rus inqilobini boshlab berdi. Ish tashlashlar, dehqonlar qo'zg'oloni boshlandi, yozda \"Potyomkin\" kemasi matroslari isyon ko'tardi.",
        "## 17-oktabr Manifesti",
        "Nikolay II yon berishga majbur bo'ldi: Manifest so'z, matbuot, yig'ilish erkinligi va qonun chiqaruvchi Davlat dumasini va'da qildi.",
        "## Dumalar",
        "Birinchi (1906) va Ikkinchi (1907) Duma pomeshik yerlarini dehqonlarga bo'lib berishni talab qilgani uchun tarqatib yuborildi. 1907-yil 3-iyundagi yangi saylov qonuni yer egalariga katta ustunlik berdi: bitta pomeshik ovozi yuzlab ishchi ovoziga teng edi.",
        "## Natija",
        "Inqilob mag'lub bo'ldi, lekin Rossiyada parlament va qonuniy kasaba uyushmalari paydo bo'ldi, dehqonlarning yer uchun to'lovlari bekor qilindi.",
    ],
    22: [
        "## Ikki qismli monarxiya",
        "1867-yilda Avstriya imperatori va venger zodagonlari kelishib, Avstriya-Vengriya imperiyasini tuzdi. Umumiy hukmdor Gabsburglar sulolasidan bo'lib, tashqi ishlar, harbiy va moliya vazirligi ham umumiy edi. Qolgan ishlarda Avstriya va Vengriyaning o'z parlamenti va hukumati bor edi. Chexlar, slovaklar, xorvatlar, polyaklar va boshqa slavyan xalqlari esa teng huquqdan mahrum edi.",
        "## Iqtisodiyot",
        "Feodal qoldiqlar tufayli imperiya Yevropaning rivojlangan mamlakatlaridan orqada qoldi. Avstriya va Chexiyada sanoat, Vengriyada oziq-ovqat ishlab chiqarish rivojlandi. Germaniya va Fransiya kapitaliga qaramlik kuchli edi.",
        "## Ishchilar harakati",
        "1884-yilda ishchilarga qarshi favqulodda qonun joriy etildi, biroq 1889-yilga kelib sotsial-demokratik partiya shakllandi. Uzoq kurash natijasida 1907-yilda erkaklarga umumiy saylov huquqi berildi.",
        "## Milliy harakat",
        "Chexlar ona tilining teng bo'lishini talab qildi; Praga universiteti nemis va chex bo'limlariga ajraldi. Xorvatiya va Galitsiyada ham norozilik kuchaydi. Ba'zi siyosatchilar slavyan yerlarini uchinchi teng qism qilish — trializmni taklif etdi, lekin hukmron doiralar rad qildi. 1912-yilgi iqtisodiy inqiroz va Budapeshtdagi barrikada janglari imperiya inqirozi chuqurligini ko'rsatdi. Milliy masala hal etilmagani keyinchalik imperiyaning parchalanishiga olib keldi.",
    ],
    23: [
        "## Bolqonga intilish",
        "Germaniya birlashgach, Avstriya-Vengriya ta'sirini faqat Bolqonda kengaytira olardi. Bu yerda uning manfaati Rossiya va Usmonlilar davlati bilan to'qnashdi. 1879-yilda u Germaniya bilan ittifoq tuzdi.",
        "## Bosniya inqirozi",
        "Berlin kongressidan beri Bosniya va Gersegovina Avstriya-Vengriya boshqaruvida edi. 1908-yilda imperiya uni rasman qo'shib oldi. Serbiya va Rossiya norozi bo'ldi, ammo Germaniya tahdidi ularni chekinishga majbur qildi.",
        "## Birinchi Bolqon urushi",
        "1912-yilda Bolgariya, Serbiya, Gretsiya va Chernogoriya ittifoq tuzib, Usmonlilar davlatiga urush ochdi. Usmonlilar Yevropadagi yerlarining deyarli hammasini yo'qotdi.",
        "## Ikkinchi Bolqon urushi",
        "G'oliblar yerni bo'lishda kelisha olmadi. 1913-yilda Bolgariya Serbiya va Gretsiyaga hujum qildi, ammo Ruminiya va Usmonlilar ham unga qarshi chiqqach, mag'lub bo'ldi. Serbiya mintaqaning eng kuchli davlatiga aylandi.",
        "## Sarayevo voqeasi",
        "Avstriya-Vengriya kuchaygan Serbiyani yo'q qilishga intildi. 1914-yil 28-iyunda Sarayevoda serb millatchisi taxt vorisi Frans Ferdinandni o'ldirdi. Vena buni urush boshlash uchun bahona qildi va bir oydan so'ng Serbiyaga urush e'lon qildi. Ittifoqlar tizimi ishga tushib, bir necha kun ichida Yevropaning deyarli barcha yirik davlatlari mojaroga tortildi. Shuning uchun Bolqon o'sha davrda \"Yevropaning porox bochkasi\" deb atalgan edi.",
    ],
    24: [
        "## Birlashuvning yakuni",
        "Fransiya Prussiya bilan urushda yengilib, Rimdagi qo'shinini olib ketgach, 1870-yil sentabrda italyan qo'shini Rimni egalladi. 1871-yilda u qirollik poytaxti bo'ldi. Papa hokimiyati Vatikan bilan cheklandi. Italiya qirol Viktor Emmanuil II boshchiligidagi konstitutsiyaviy monarxiya edi.",
        "## Iqtisodiyot",
        "Italiya agrar davlat bo'lib qoldi. Janubda yirik yer egalari dehqonlarni og'ir shartda ijaraga oldirar, hosilning katta qismini tortib olardi. Davlat qarzi o'sdi. Shimolda esa sanoat rivojlandi: temiryo'llar, savdo floti, 1899-yilda tashkil topgan \"Fiat\" zavodi tez kengaydi. Millionlab italyanlar ish izlab chet elga ketdi.",
        "## Jolitti davri",
        "1898-yilda Milandagi qo'zg'olon qo'shin kuchi bilan bostirildi. 1903–1914-yillarda uzilishlar bilan bosh vazir bo'lgan Jolitti yon berish yo'lini tanladi: kasaba uyushmalari va ish tashlashga ruxsat berdi, ayol va bolalar tungi mehnatini chekladi, erkaklarning deyarli barchasiga saylov huquqini berdi.",
        "## Tashqi siyosat",
        "Millatchilar italyanlar yashaydigan qo'shni yerlarni qo'shib olishni — irredentizmni talab qildi. Tunis masalasida Fransiyadan xafa bo'lgan Italiya 1882-yilda Uchlar ittifoqiga qo'shildi. 1896-yilda Efiopiyada, Adua yonida og'ir mag'lub bo'ldi. 1911–1912-yillarda Usmonlilardan Liviyani tortib oldi. Natijada Uchlar ittifoqi bilan aloqasi asta-sekin zaiflashdi.",
    ],
    25: [
        "## Usmonlilar hukmronligi ostida",
        "1870-yillarda bolgarlar, makedonlar, bosniyaliklar va serblarning bir qismi hali Usmonlilar davlati tarkibida edi. Polyak, chex, slovak va xorvatlar esa boshqa imperiyalarga bo'ysunardi.",
        "## Bolgariya ozodligi",
        "Vasil Levskiy yashirin inqilobiy qo'mitalar tuzdi va 1873-yilda qatl etildi. 1876-yil aprel qo'zg'oloni shafqatsiz bostirildi, shoir Xristo Botev jangda halok bo'ldi. 1877–1878-yillardagi Rossiya–Usmonlilar urushidan so'ng Bolgariya davlati tiklandi, 1879-yilda konstitutsiya qabul qilindi.",
        "## Knyaz Battenberg",
        "Rossiya taklifi bilan knyaz bo'lgan Aleksandr Battenberg mustaqil siyosat yurita boshladi. 1885-yilda Shimoliy va Janubiy Bolgariya birlashdi. Rossiya norozi bo'lib zobitlarini chaqirib oldi, 1886-yilda knyaz taxtdan ketdi. Keyingi hukmdor Ferdinand Koburg 1908-yilda to'la mustaqillik e'lon qildi. Ikkinchi Bolqon urushidagi mag'lubiyat Bolgariyani Germaniya tomoniga burdi.",
        "## Serbiya va Albaniya",
        "Berlin kongressi Serbiya mustaqilligini tan oldi. U barcha serb yerlarini birlashtirishga intilib, Rossiyaga tayandi. Albaniyada 1909–1911-yillardagi qo'zg'olonlardan keyin, Birinchi Bolqon urushi vaqtida — 1912-yil 28-noyabrda mustaqillik e'lon qilindi. Ismoil Qamali boshchiligida muvaqqat hukumat tuzildi, 1913-yilda buyuk davlatlar Albaniya mustaqilligini tan oldi. Biroq albanlar yashaydigan Kosovo Serbiya tarkibida qoldi va bu keyingi nizolarga sabab bo'ldi.",
    ],
}

TOPICS = [
    topic(19, "XIX asr oxiri – XX asr boshlarida Rossiya imperiyasining ijtimoiy-siyosiy va iqtisodiy ahvoli", TEXT[19], [
        tf("Rossiyada imperator hokimiyati cheklanmagan edi.", "T", "1905-yilgacha parlament bo'lmagan."),
        tf("Rossiya sanoatiga eng ko'p fransuz kapitali kiritilgan.", "T", "Chet el kapitalining asosiy qismi."),
        tf("Stolipin islohoti pomeshik yerlarini dehqonlarga bo'lib bergan.", "F", "Pomeshik yerlariga tegilmagan."),
        tf("Imperiyada barcha xalqlar madaniyati teng rivojlantirilgan.", "F", "Ruslashtirish siyosati olib borilgan."),
        mcq("Stolipin islohoti qachon boshlangan?", ["1906-yil", "1861-yil", "1898-yil", "1911-yil"], "Birinchi rus inqilobi davrida."),
        mcq("Rossiyaning asosiy eksport mahsuloti nima edi?", ["G'alla", "Avtomobil", "Ko'mir", "Choy"], "Qishloq xo'jaligi yetakchi edi."),
        mcq("\"Produgol\" qaysi soha monopoliyasi?", ["Ko'mir", "Neft", "Metallurgiya", "Shakar"], "Nomi ham shundan olingan."),
        mcq("Ko'chmanchi dehqonlar qayerga yuborilgan?", ["Sibir va Turkistonga", "Polshaga", "Finlyandiyaga", "Kavkazortiga"], "Markazda yer yetishmagani uchun."),
    ], terms=[
        ("Samoderjaviye", "Rossiyadagi cheklanmagan monarxiya"),
        ("Pomeshik", "yirik yer egasi"),
        ("Agrar islohot", "yerga egalik tartibini o'zgartirish"),
    ], dates=[
        ("1906-yil", "Stolipin agrar islohoti"),
        ("1911-yil", "Stolipin o'ldirildi"),
    ], people=[
        ("Pyotr Stolipin", "bosh vazir, islohotchi"),
        ("Nikolay II", "so'nggi rus imperatori"),
    ]),

    topic(20, "Rossiya imperiyasining tashqi siyosati", TEXT[20], [
        tf("San-Stefano shartnomasi Rossiya g'alabasidan keyin tuzilgan.", "T", "1878-yil."),
        tf("Berlin kongressi Rossiya yutuqlarini kamaytirgan.", "T", "Bolgariya bo'lingan."),
        tf("Yaponiya bilan urushda Rossiya yengan.", "F", "Port-Artur va Susimada mag'lub bo'lgan."),
        tf("Rossiyaning okeanortida ko'p mustamlakasi bo'lgan.", "F", "U qo'shni yerlarni o'ziga qo'shgan."),
        mcq("Susima jangi qachon bo'lgan?", ["1905-yil", "1904-yil", "1878-yil", "1885-yil"], "Rus floti halok bo'lgan."),
        mcq("Berlin kongressida Kipr kimga berildi?", ["Britaniyaga", "Rossiyaga", "Gretsiyaga", "Avstriya-Vengriyaga"], "Boshqaruv huquqi."),
        mcq("Portsmut sulhida Rossiya nimani berdi?", ["Janubiy Saxalinni", "Botumini", "Xivani", "Karsni"], "Port-Artur ijarasi bilan."),
        mcq("1877-yilda Rossiya kimga urush e'lon qildi?", ["Usmonlilar davlatiga", "Yaponiyaga", "Afg'onistonga", "Britaniyaga"], "Bolqon xalqlarini himoya bahonasida."),
    ], terms=[
        ("Vassal", "kuchli davlatga qaram hukmdor yoki davlat"),
        ("Demobilizatsiya", "qo'shinni urush holatidan tinch holatga o'tkazish"),
    ], dates=[
        ("1877–1878-yillar", "Rossiya–Usmonlilar urushi"),
        ("1878-yil", "San-Stefano va Berlin"),
        ("1904–1905-yillar", "Rossiya–Yaponiya urushi"),
    ]),

    topic(21, "Rossiyada Davlat dumasining tashkil etilishi", TEXT[21], [
        tf("\"Qonli yakshanba\" 1905-yil 9-yanvarda bo'lgan.", "T", "Birinchi inqilobning boshlanishi."),
        tf("Birinchi Duma 5 yil to'liq ishlagan.", "F", "Bir necha oyda tarqatib yuborilgan."),
        tf("Bolsheviklarga Lenin rahbarlik qilgan.", "T", "1903-yilgi bo'linishdan keyin."),
        tf("1907-yilgi saylov qonuni hammaga teng ovoz bergan.", "F", "Pomeshiklarga katta ustunlik bergan."),
        mcq("Manifest qachon e'lon qilingan?", ["1905-yil 17-oktabr", "1905-yil 9-yanvar", "1907-yil 3-iyun", "1906-yil aprel"], "Duma va erkinliklar va'da qilingan."),
        mcq("Qaysi kemada qo'zg'olon ko'tarilgan?", ["Potyomkin", "Avrora", "Varyag", "Petropavlovsk"], "Qora dengiz flotida."),
        mcq("Dumalarda asosiy masala qaysi edi?", ["Yer masalasi", "Koloniyalar", "Maktab", "Flot"], "Dehqonlar yer talab qilgan."),
        mcq("\"Mehnatni ozod qilish\" guruhini kim tuzgan?", ["Plexanov", "Lenin", "Stolipin", "Nikolay II"], "1883-yilda."),
    ], terms=[
        ("Davlat dumasi", "Rossiya parlamenti quyi palatasi"),
        ("Manifest", "hukmdorning xalqqa tantanali murojaati"),
        ("Bolsheviklar", "qurolli inqilob tarafdori bo'lgan oqim"),
    ], dates=[
        ("1898-yil", "RSDRP tuzildi"),
        ("1905–1907-yillar", "birinchi rus inqilobi"),
        ("1906-yil", "Birinchi Duma"),
    ], people=[
        ("Georgiy Plexanov", "rus sotsial-demokrati"),
        ("Vladimir Lenin", "bolsheviklar rahbari"),
    ]),

    topic(22, "XIX asr oxiri – XX asr boshlarida Avstriya-Vengriya imperiyasi", TEXT[22], [
        tf("Avstriya-Vengriya 1867-yildagi kelishuv bilan tuzilgan.", "T", "Umumiy monarx bo'lgan."),
        tf("Imperiyadagi slavyan xalqlari vengerlar bilan teng huquqli edi.", "F", "Ular mustaqil boshqaruvga ega emas edi."),
        tf("Trializm g'oyasi amalga oshgan.", "F", "Hukmron doiralar rad etgan."),
        tf("1907-yilda erkaklarga umumiy saylov huquqi berilgan.", "T", "Ishchilar kurashi natijasida."),
        mcq("Imperiyani qaysi sulola boshqargan?", ["Gabsburglar", "Romanovlar", "Gogensollernlar", "Burbonlar"], "1918-yilgacha."),
        mcq("Umumiy vazirliklar qaysi edi?", ["Tashqi ishlar, harbiy, moliya", "Ta'lim, sog'liq, savdo", "Adliya, politsiya, pochta", "Dehqonchilik, yo'l, sanoat"], "Uchta umumiy vazirlik."),
        mcq("Trializm nima?", ["Slavyan yerlarini uchinchi teng qism qilish", "Uch partiya ittifoqi", "Uch tilda o'qitish", "Uchlar ittifoqi"], "Federatsiya g'oyasi."),
        mcq("Praga universitetida qaysi ikki til ishlatilgan?", ["Nemis va chex", "Venger va polyak", "Rus va chex", "Nemis va italyan"], "Chex harakati yutug'i."),
    ], terms=[
        ("Trializm", "imperiyani uch teng qismga aylantirish g'oyasi"),
        ("Federatsiya", "teng huquqli hududlardan iborat ittifoq davlat"),
    ], dates=[
        ("1867-yil", "Avstriya-Vengriya tuzildi"),
        ("1907-yil", "saylov islohoti"),
    ]),

    topic(23, "Avstriya-Vengriya imperiyasining tashqi siyosati", TEXT[23], [
        tf("1908-yilda Bosniya va Gersegovina rasman qo'shib olingan.", "T", "Rossiya norozi bo'lgan."),
        tf("Birinchi Bolqon urushi Usmonlilarga qarshi edi.", "T", "Bolqon ittifoqi g'alaba qozongan."),
        tf("Ikkinchi Bolqon urushida Bolgariya yutgan.", "F", "U mag'lub bo'lgan."),
        tf("Frans Ferdinand Venada o'ldirilgan.", "F", "Sarayevoda o'ldirilgan."),
        mcq("Frans Ferdinand qachon o'ldirildi?", ["1914-yil 28-iyun", "1914-yil 28-iyul", "1913-yil iyun", "1908-yil oktabr"], "Bir oydan keyin urush boshlandi."),
        mcq("Bolqon urushlaridan keyin qaysi davlat kuchaydi?", ["Serbiya", "Bolgariya", "Usmonlilar davlati", "Albaniya"], "Bu Venani tashvishga soldi."),
        mcq("Birinchi Bolqon urushi qachon boshlandi?", ["1912-yil", "1908-yil", "1913-yil", "1878-yil"], "Ikkinchisi 1913-yilda."),
        mcq("Avstriya-Vengriyaning asosiy ittifoqchisi kim?", ["Germaniya", "Rossiya", "Serbiya", "Fransiya"], "1879-yildan."),
    ], terms=[
        ("Bolqon ittifoqi", "Bolgariya, Serbiya, Gretsiya va Chernogoriya birligi"),
        ("Voris", "taxtga navbatdagi da'vogar"),
    ], dates=[
        ("1908-yil", "Bosniya inqirozi"),
        ("1912–1913-yillar", "Bolqon urushlari"),
        ("1914-yil 28-iyun", "Sarayevo suiqasdi"),
    ], people=[
        ("Frans Ferdinand", "Avstriya-Vengriya taxti vorisi"),
    ]),

    topic(24, "XIX asr oxiri – XX asr boshlarida Italiya", TEXT[24], [
        tf("Rim 1870-yilda italyan qo'shini tomonidan egallangan.", "T", "Fransuzlar chiqib ketgach."),
        tf("Jolitti kasaba uyushmalarini taqiqlagan.", "F", "Ularga va ish tashlashga ruxsat bergan."),
        tf("Italiya Aduada Efiopiyani yenggan.", "F", "Efiopiya g'alaba qozongan."),
        tf("1912-yilda Liviya Italiya qo'liga o'tgan.", "T", "Usmonlilardan tortib olingan."),
        mcq("Adua jangi qachon bo'lgan?", ["1896-yil", "1882-yil", "1911-yil", "1870-yil"], "Italiya uchun og'ir mag'lubiyat."),
        mcq("\"Fiat\" qaysi sohada mashhur?", ["Avtomobil", "Neft", "Choy", "Kema"], "Turin zavodi."),
        mcq("Irredentizm nima?", ["Italyanlar yashaydigan yerlarni qo'shib olish g'oyasi", "Qullikni bekor qilish", "Cherkov islohoti", "Erkin savdo siyosati"], "Millatchilar harakati."),
        mcq("Birlashgan Italiyaning birinchi qiroli kim?", ["Viktor Emmanuil II", "Piy IX", "Garibaldi", "Jolitti"], "Konstitutsiyaviy monarxiya."),
    ], terms=[
        ("Irredentizm", "qo'shni italyan yerlarini qo'shib olish harakati"),
        ("Vatikan", "Rim papasi davlati"),
    ], dates=[
        ("1871-yil", "Rim — Italiya poytaxti"),
        ("1896-yil", "Adua jangi"),
        ("1911–1912-yillar", "Italiya–Usmonlilar urushi"),
    ], people=[
        ("Jovanni Jolitti", "islohotchi bosh vazir"),
        ("Viktor Emmanuil II", "Italiya qiroli"),
    ]),

    topic(25, "XIX asr oxiri – XX asr boshlarida Bolqon davlatlari", TEXT[25], [
        tf("Xristo Botev Bolgariya ozodligi uchun kurashgan.", "T", "1876-yilda halok bo'lgan shoir."),
        tf("Bolgariya 1908-yilda to'la mustaqillik e'lon qilgan.", "T", "Ferdinand davrida."),
        tf("Albaniya Birinchi jahon urushidan keyin mustaqil bo'lgan.", "F", "1912-yil 28-noyabrda."),
        tf("Serbiya Rossiyaga dushman bo'lgan.", "F", "U Rossiyaga tayangan."),
        mcq("Yashirin inqilobiy qo'mitalarni kim tuzgan?", ["Vasil Levskiy", "Ferdinand Koburg", "Aleksandr Battenberg", "Xristo Botev"], "1873-yilda qatl etilgan."),
        mcq("Bolgariyaning ikki qismi qachon birlashdi?", ["1885-yil", "1878-yil", "1908-yil", "1912-yil"], "Battenberg davrida."),
        mcq("Aprel qo'zg'oloni qaysi yilda bo'lgan?", ["1876-yil", "1873-yil", "1879-yil", "1909-yil"], "Shafqatsiz bostirilgan."),
        mcq("Serbiya mustaqilligini nima tasdiqladi?", ["Berlin kongressi", "Parij sulhi", "Ikkinchi Bolqon urushi", "Antanta"], "1878-yilda."),
    ], terms=[
        ("Muxtoriyat", "ichki ishlarda o'zini o'zi boshqarish"),
    ], dates=[
        ("1876-yil", "Bolgariyada aprel qo'zg'oloni"),
        ("1885-yil", "Bolgariya birlashuvi"),
        ("1912-yil 28-noyabr", "Albaniya mustaqilligi"),
    ], people=[
        ("Vasil Levskiy", "bolgar inqilobchisi"),
        ("Xristo Botev", "shoir, qo'zg'olon qahramoni"),
        ("Aleksandr Battenberg", "Bolgariya knyazi"),
    ]),
]
