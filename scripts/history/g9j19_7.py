"""9-sinf «Jahon tarixi» (2019) — 26–32-mavzular (Osiyo). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Simonoseki sulhidan keyin Yaponiya buyuk davlatlar bosimi bilan Lyaodunni qaytargani qo'shildi.
- Ixetuanlar qo'zg'oloni uchun tovon 33 mln emas, 450 mln lyan (taxminan 333 mln dollar).
- "Sinxay" — "yil" degani emas, 1911-yilning Xitoy taqvimidagi nomi. Xitoy Respublikasi 1912-yil 1-yanvarda e'lon qilingan.
- Musulmonlar ligasi 1906-yilda tuzilgan (HMK bilan bir paytda emas). Tilak 1908-yilda 6 yilga qamalgan (darslikda 1,5 yil — 1897).
- Eron Majlisi Tabrizda emas, Tehronda ochilgan. 1872-yilgi Reyter konsessiyasi keyin bekor qilingan.
- Ikkinchi ingliz-afg'on urushi "Britaniya mag'lubiyati" bilan tugadi deyish noaniq: qo'shin chiqib ketdi, lekin tashqi siyosat
  nazorati Britaniyada qoldi. Dyurand bitimi 1893-yilda; Habibulloxon bilan shartnoma 1905-yilda.
- Usmonlilar davlati 1875-yilda qisman bankrot. Abdulazizdan keyin avval Murod V taxtga chiqqan.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. XIX asr oxiri – XX asr boshlarida Osiyo davlatlari"

TEXT = {
    26: [
        "## Meydzi islohotlari",
        "1868-yildan imperator Musuxito davrida Yaponiya G'arb tajribasi asosida yangilana boshladi, lekin milliy an'analarini saqladi. Yagona pul — iyena joriy etildi, ichki bojxonalar olib tashlandi, tabaqalar rasman tenglashtirildi, umumiy harbiy xizmat kiritildi. Yer erkin sotiladigan bo'ldi, soliq pul bilan olindi.",
        "## Sanoatlashish",
        "Davlat Yevropadan tayyor texnika sotib olib, zavodlar qurdi va keyin ularni arzon narxda xususiy kompaniyalarga sotdi. Avval to'qimachilik, so'ng og'ir sanoat rivojlandi, yirik monopoliyalar paydo bo'ldi. Ammo ishchilar kam haq olar, yer solig'ini to'lay olmagan dehqonlar ijarachiga aylanardi.",
        "## 1889-yil konstitutsiyasi",
        "Prussiya namunasidagi konstitutsiya ikki palatali parlament tuzdi. Biroq asosiy hokimiyat imperatorda qoldi, saylov huquqi mulk bilan cheklandi.",
        "## Bosqinchilik siyosati",
        "Yaponiya 1876-yilda Koreyaga teng bo'lmagan shartnomani qabul qildirdi, 1894–1895-yillardagi urushda Xitoyni yengib, Tayvanni oldi. Lyaodun yarimorolini esa Rossiya, Germaniya va Fransiya bosimi ostida qaytarishga majbur bo'ldi. 1904–1905-yillarda Rossiyani ham mag'lub etdi va 1910-yilda Koreyani bosib oldi. Shu tariqa Yaponiya Sharqdagi yagona mustamlakachi davlatga aylandi. U G'arb davlatlari bilan ilgari tuzilgan teng bo'lmagan shartnomalarni ham bekor qilishga erishdi.",
    ],
    27: [
        "## Yarimmustamlaka",
        "XIX asr oxirida Sin imperiyasi qoloq agrar davlat bo'lib, yer asosan zamindorlar qo'lida edi. Kompradorlar — chet el firmalari bilan ishlaydigan savdogarlar boyidi. 1894–1895-yillarda Yaponiyaga yutqazgandan so'ng buyuk davlatlar Xitoyni ta'sir doiralariga bo'lib oldi: Germaniya Shandunda, Rossiya Port-Arturda, Britaniya Yanszi vodiysida, Fransiya janubda o'rnashdi. 1884–1885-yillarda Xitoy Vyetnamdan ham voz kechgan edi.",
        "## Islohot g'oyasi",
        "Milliy ziyolilar mamlakatni yangilashga chaqirdi. Sun Yatsen 1894-yilda \"Xitoy uyg'onish jamiyati\"ni tuzib, manjur Sin sulolasini ag'darishni maqsad qildi.",
        "## Ixetuanlar qo'zg'oloni",
        "1899-yilda \"Adolat va totuvlik musht\" yashirin jamiyati a'zolari — ixetuanlar chet elliklar va missionerlarga qarshi qo'zg'oldi. 1900-yilda ular Pekinga kirib, elchixonalarni qamal qildi. Malika Sisi ham ularni qo'lladi. Sakkiz davlat — Germaniya, Yaponiya, Italiya, Britaniya, AQSH, Fransiya, Rossiya va Avstriya-Vengriya qo'shin yuborib, Pekinni egalladi va taladi.",
        "## 1901-yilgi shartnoma",
        "Xitoy juda katta tovon to'lashga, chet el qo'shinlarini poytaxt yo'lida saqlashga rozi bo'ldi. Imperiya yanada qaram bo'ldi, ammo qo'zg'olon mustamlakachilarni Xitoyni ochiqdan-ochiq bo'lib olishdan tiyib turdi. Mag'lubiyat ko'pchilikni Sin sulolasi bilan mamlakatni qutqarib bo'lmaydi degan xulosaga olib keldi.",
    ],
    28: [
        "## Inqiroz kuchayishi",
        "XX asr boshida Sin hukumati kechikib islohotlar boshladi, lekin manjur sulolasiga ishonch qolmagan edi. Chet el qarzi o'sib, temiryo'llar xorijiylar qo'liga o'tdi.",
        "## Sun Yatsen",
        "Shifokor va inqilobchi Sun Yatsen 1905-yilda turli guruhlarni \"Birlashgan ittifoq\"qa (Tunmenxoy) jamladi. Uning dasturi uch tamoyilga asoslandi: milliy mustaqillik, respublika boshqaruvi va xalq farovonligi, ya'ni yerga teng huquq.",
        "## Sinxay inqilobi",
        "1911-yil oktabrda Uchan shahrida askarlar qo'zg'olon ko'tardi, ko'plab viloyatlar Sin hokimiyatidan ajraldi. 1912-yil 1-yanvarda Nankinda Xitoy Respublikasi e'lon qilindi, Sun Yatsen vaqtincha prezident bo'ldi. Fevralda so'nggi imperator taxtdan voz kechdi. 1644-yildan hukmronlik qilgan Sin sulolasi va ming yillar davom etgan imperatorlik tuzumi tugadi.",
        "## Yuan Shikay diktaturasi",
        "Fuqarolar urushi va chet el aralashuvidan qochish uchun Sun Yatsen prezidentlikni general Yuan Shikayga topshirdi. Yuan erkinliklarni bekor qilib, parlamentni tarqatdi. Demokratlar Gomindan partiyasini tuzdi, 1913-yilda \"ikkinchi inqilob\" boshlandi, biroq chet el yordamiga tayangan hukumat uni bostirdi. 1914-yilda harbiy diktatura o'rnatildi. Yuan hatto o'zini imperator deb e'lon qilishga urindi, ammo qattiq qarshilikka uchrab, 1916-yilda vafot etdi. Shundan keyin mamlakat harbiy hokimlar o'rtasida bo'linib ketdi.",
    ],
    29: [
        "## Mustamlaka iqtisodi",
        "Hindistonni ingliz vitse-qiroli boshqarardi. Temiryo'llar, port shaharlaridagi fabrikalar asosan xomashyoni olib chiqish uchun qurildi. Viloyatlar bitta ekinga ixtisoslashtirildi: Bengaliya kanop, Assam choy, Bombay atrofi paxta yetishtirdi. Og'ir soliqlar va ocharchilikdan millionlab odam nobud bo'ldi.",
        "## Hindiston Milliy Kongressi",
        "1885-yilda Bombayda Hindiston Milliy Kongressi tuzildi. Dastlab u faqat yumshoq islohotlar so'radi. Radikal qanotga Bal Tilak boshchilik qildi: u hindlarning milliy g'ururini uyg'otdi, ingliz mollariga boykot e'lon qilishga chaqirdi. 1906-yilda Musulmonlar ligasi ham tashkil topdi.",
        "## Bengaliyaning bo'linishi",
        "1905-yilda vitse-qirol Bengaliyani ikkiga bo'ldi. Norozilik butun mamlakatga yoyildi: \"svaraj\" — o'z boshqaruvi, \"svadeshi\" — o'z mahsuloti shiorlari tarqaldi. 1907-yilda Kongress mo'tadillar va radikallarga bo'linib ketdi, Tilak esa olti yilga qamaldi.",
        "## Yon berishlar",
        "1909-yilgi qonun hindlarning juda oz qismiga, hindu va musulmonlar uchun alohida saylov huquqini berdi; bu diniy bo'linishni kuchaytirdi. 1911-yilda Bengaliya qayta birlashtirildi, poytaxt Kalkuttadan Dehliga ko'chirildi. Bu ozodlik harakatining birinchi katta yutug'i edi, lekin asosiy maqsad — mustaqillik hali oldinda turardi. Mustamlaka hokimiyati yon berish bilan birga matbuotni cheklab, faollarni qamashda davom etdi.",
    ],
    30: [
        "## Ikki imperiya orasida",
        "XIX asr oxirida qojarlar Eroni Britaniya va Rossiyaga qaram bo'ldi. Chet elliklar konsessiyalar oldi: inglizlarning \"Shahanshoh banki\" pul chiqarish huquqiga ega edi, Rossiya shimolda ta'sirini o'tkazdi. Mamlakat qarzga botdi, dehqon va hunarmandlar qashshoqlashdi.",
        "## Inqilobning boshlanishi",
        "1905-yilda Tehronda savdogar va ruhoniylar noroziligi boshlandi. Odamlar masjid va maqbaralarda \"best\"da o'tirib, adolat va qonunli boshqaruv talab qildi. 1906-yilda shoh Muzaffariddin konstitutsiya haqida farmon chiqardi va Tehronda birinchi Majlis — parlament yig'ildi. Konstitutsiya shoh hokimiyatini chekladi, fuqarolar tengligi va shaxs daxlsizligini e'lon qildi.",
        "## Aksilinqilob",
        "Yangi shoh Muhammad Ali 1908-yilda rus zobitlari boshqargan kazak brigadasi bilan Majlisni to'pga tutdi. Kurash markazi Tabrizga ko'chdi. 1909-yilda inqilobchilar Tehronni egallab, shohni taxtdan tushirdi va yosh Ahmadshohni qo'ydi.",
        "## Inqilobning bostirilishi",
        "1907-yilda Britaniya va Rossiya Eronni shimoliy rus, janubiy ingliz va betaraf mintaqalarga bo'lib olgan edi. 1911-yilda rus qo'shini kirib, Majlis tarqatildi va inqilob tugadi. U Eronda konstitutsiyaviy boshqaruvga yo'l ochgan muhim voqea bo'ldi. Shundan keyin mamlakat amalda chet davlatlar nazoratida qoldi, Birinchi jahon urushida esa jang maydoniga aylandi.",
    ],
    31: [
        "## Ikkinchi ingliz–afg'on urushi",
        "Rossiya Kobulga elchilar yuborgach, Britaniya ham o'z missiyasini qabul qilishni talab qildi. Amir Sheralixon rad etgach, 1878-yilda urush boshlandi. 1879-yilda uning o'g'li Yoqubxon Gandamak bitimini imzolab, tashqi siyosatni inglizlarga topshirdi. Tez orada Kobulda qo'zg'olon ko'tarilib, ingliz vakili o'ldirildi. 1880-yilda Ayubxon Mayvandda ingliz qo'shinini tor-mor etdi.",
        "## Amir Abdurahmon",
        "Inglizlar qo'shinini olib chiqib, taxtni Abdurahmonga qoldirdi, lekin tashqi siyosat nazoratini saqlab qoldi. Abdurahmon (1880–1901) qattiqqo'l usullar bilan mamlakatni birlashtirdi, qaroqchilikni tugatdi, yagona pul va o'lchovlarni joriy etdi, yevropaliklar kirishini chekladi.",
        "## Dyurand chizig'i",
        "Rossiya bilan shimoliy chegara 1880-yillarda belgilandi. 1893-yilda ingliz vakili Dyurand bilan bitim tuzildi: janubdagi ko'plab pushtun qabilalari Britaniya Hindistoni tomonida qoldi. Bu chegara hanuz bahsli.",
        "## Habibulloxon va yosh afg'onlar",
        "1901-yilda taxtga o'tirgan Habibulloxon otasining siyosatini davom ettirdi. 1907-yilgi ingliz-rus bitimi Afg'onistonni Britaniya ta'sir doirasi deb tan oldi. Mahmud Tarziy rahbarligidagi \"Yosh afg'onlar\" gazeta chiqarib, maktab, fan va konstitutsiyani targ'ib qildi. Ularga shahzoda Omonulloxon xayrixoh edi. U 1919-yilda taxtga chiqib, uchinchi ingliz–afg'on urushidan so'ng mamlakatning to'la mustaqilligiga erishdi va islohotlar boshladi.",
    ],
    32: [
        "## Qarz va qaramlik",
        "Usmonlilar davlati asosan agrar bo'lib, sanoati zaif edi. Hukumat chet eldan ko'p qarz oldi va 1875-yilda uni to'lashga qurbi yetmay qoldi. Moliya Yevropa nazoratiga o'tdi. Germaniya imperiya yerlariga da'vo qilmagani uchun ittifoqchi deb ko'rildi va Bag'dod temiryo'li huquqini oldi.",
        "## Birinchi konstitutsiya",
        "\"Yangi usmonlilar\" konstitutsiya uchun kurashdi. 1876-yilda sulton Abdulaziz ag'darildi, yil oxirida Abdulhamid II konstitutsiyani e'lon qildi. Ammo 1878-yilda u parlamentni tarqatib, uzoq davom etgan mustabid boshqaruvni o'rnatdi. Bu yillar xalq xotirasida \"zulm davri\" bo'lib qoldi.",
        "## Yosh turklar",
        "1889-yilda Istanbul harbiy tibbiyot maktabida \"Birlik va taraqqiyot\" yashirin tashkiloti tuzildi. Uning a'zolari va maslakdoshlari \"Yosh turklar\" deb ataldi. 1908-yil iyulda Makedoniyadagi zobitlar qo'zg'olonidan so'ng sulton konstitutsiyani tikladi.",
        "## Taxt almashuvi va \"Uchlik\"",
        "1909-yilda eski tuzum tarafdorlarining isyoni bostirilib, Abdulhamid II taxtdan tushirildi. Imperiya Liviyadan va Bolqon urushlarida Yevropadagi yerlarining deyarli hammasidan ajraldi. 1913-yilda hokimiyat Anvar, Tal'at va Jamol poshsholar \"uchligi\"ga o'tdi. 1914-yil 2-avgustda ular Germaniya bilan maxfiy ittifoq tuzdi. Bu qadam davlatni Birinchi jahon urushiga tortdi va oxir-oqibat imperiyaning qulashiga olib keldi.",
    ],
}

TOPICS = [
    topic(26, "XIX asrning oxiri va XX asr boshlarida Yaponiya", TEXT[26], [
        tf("1889-yilda Yaponiyada konstitutsiya qabul qilingan.", "T", "Prussiya namunasi asosida."),
        tf("Yaponiyada hokimiyat to'liq parlamentga o'tgan.", "F", "Asosiy vakolatlar imperatorda qolgan."),
        tf("Davlat qurgan zavodlarni xususiy kompaniyalarga sotgan.", "T", "Arzon narxda."),
        tf("Yaponiya Koreyani 1910-yilda mustaqil deb e'lon qilgan.", "F", "Uni o'ziga qo'shib olgan."),
        mcq("Yaponiya Xitoydan qaysi orolni oldi?", ["Tayvan", "Saxalin", "Gonkong", "Filippin"], "1895-yilgi Simonoseki sulhi."),
        mcq("Yapon–Xitoy urushi qachon bo'lgan?", ["1894–1895", "1904–1905", "1877–1878", "1911–1912"], "Koreya uchun raqobat."),
        mcq("Konstitutsiyaga qaysi davlat namuna bo'lgan?", ["Prussiya", "AQSH", "Fransiya", "Shveytsariya"], "Kuchli monarx hokimiyati tufayli."),
        mcq("Yaponiya 1905-yilda kimni yengdi?", ["Rossiyani", "Germaniyani", "Britaniyani", "AQSHni"], "Port-Artur va Susimada."),
    ], terms=[
        ("Anneksiya", "boshqa davlat yerini zo'rlik bilan qo'shib olish"),
        ("Tovon", "yengilgan davlat to'laydigan haq"),
    ], dates=[
        ("1889-yil", "Yaponiya konstitutsiyasi"),
        ("1894–1895-yillar", "yapon–xitoy urushi"),
        ("1910-yil", "Koreya bosib olindi"),
    ], people=[
        ("Musuxito", "Meydzi davri imperatori"),
    ]),

    topic(27, "XIX asrning oxirida Xitoy", TEXT[27], [
        tf("Ixetuanlar chet elliklarga qarshi qo'zg'olgan.", "T", "1899-yilda boshlangan."),
        tf("Ixetuanlarga qarshi sakkiz davlat qo'shin yuborgan.", "T", "Pekin egallangan."),
        tf("1901-yilgi shartnoma Xitoyga mustaqillik bergan.", "F", "U og'ir tovon va qaramlik keltirgan."),
        tf("Xitoy hech qaysi davlatga ta'sir doirasi bermagan.", "F", "U bir necha davlat o'rtasida bo'lingan."),
        mcq("Komprador kim?", ["Chet el firmalari vositachisi", "Dehqon", "Manjur askari", "Missioner"], "Xorijiy savdoga xizmat qilgan."),
        mcq("Shandunda qaysi davlat ta'sirini o'rnatdi?", ["Germaniya", "Italiya", "Yaponiya", "AQSH"], "1897-yildan."),
        mcq("\"Xitoy uyg'onish jamiyati\"ni kim tuzgan?", ["Sun Yatsen", "Sisi", "Yuan Shikay", "Lin Szesyuy"], "1894-yilda."),
        mcq("Pekin qachon chet el qo'shini tomonidan egallandi?", ["1900-yil", "1895-yil", "1911-yil", "1884-yil"], "Sakkiz davlat aralashuvi."),
    ], terms=[
        ("Komprador", "chet el kapitali vositachisi"),
        ("Intervensiya", "boshqa davlat ishiga qurol bilan aralashish"),
        ("Ta'sir doirasi", "kuchli davlat manfaati ustun hudud"),
    ], dates=[
        ("1899–1901-yillar", "ixetuanlar qo'zg'oloni"),
    ], people=[
        ("Sun Yatsen", "xitoy inqilobchisi"),
        ("Sisi", "Sin saroyidagi hukmron malika"),
    ]),

    topic(28, "XX asr boshlarida Xitoyning ijtimoiy-iqtisodiy va siyosiy ahvoli", TEXT[28], [
        tf("Sin sulolasi 1912-yilda taxtdan tushgan.", "T", "Imperatorlik tuzumi tugagan."),
        tf("Sun Yatsen Xitoyning birinchi vaqtincha prezidenti bo'lgan.", "T", "1912-yil 1-yanvardan."),
        tf("Yuan Shikay parlament huquqlarini kengaytirgan.", "F", "U parlamentni tarqatgan."),
        tf("Sinxay inqilobi Pekinda dehqonlar qo'zg'oloni bilan boshlangan.", "F", "Uchanda askarlar boshlagan."),
        mcq("Qo'zg'olon 1911-yilda qaysi shaharda boshlangan?", ["Uchan", "Shanxay", "Pekin", "Gonkong"], "Oktabr oyida."),
        mcq("1912-yilda qaysi partiya tuzilgan?", ["Gomindan", "Ixetuan", "Svaraj", "Majlis"], "Milliy partiya."),
        mcq("Sun Yatsen hokimiyatni kimga topshirdi?", ["Yuan Shikayga", "Sisiga", "Lin Szesyuyga", "Musuxitoga"], "Urushdan qochish uchun."),
        mcq("Sin sulolasi qachondan hukmron edi?", ["1644-yildan", "1368-yildan", "1800-yildan", "1840-yildan"], "Manjurlar sulolasi."),
    ], terms=[
        ("Sinxay inqilobi", "1911–1912-yillarda Sinni ag'dargan inqilob"),
        ("Gomindan", "1912-yilda tuzilgan Milliy partiya"),
    ], dates=[
        ("1905-yil", "\"Birlashgan ittifoq\" tuzildi"),
        ("1911-yil oktabr", "Uchan qo'zg'oloni"),
        ("1912-yil 1-yanvar", "Xitoy Respublikasi"),
    ], people=[
        ("Sun Yatsen", "respublika asoschisi"),
        ("Yuan Shikay", "general, diktator"),
    ]),

    topic(29, "XIX asr oxiri – XX asr boshlarida Hindiston", TEXT[29], [
        tf("Hindiston Milliy Kongressi 1885-yilda tuzilgan.", "T", "Bombayda."),
        tf("Bengaliyaning bo'linishi noroziliklarni tinchitgan.", "F", "Ularni kuchaytirgan."),
        tf("\"Svaraj\" o'zini o'zi boshqarish degani.", "T", "Kongress shiori."),
        tf("1909-yilgi qonun barcha hindlarga saylov huquqi bergan.", "F", "Juda oz qismiga bergan."),
        mcq("Kongressning radikal qanotiga kim boshchilik qilgan?", ["Tilak", "Dafferin", "Tagor", "Dyurand"], "Boykot tarafdori."),
        mcq("Poytaxt 1911-yilda qayerga ko'chirildi?", ["Dehliga", "Bombayga", "Madrasga", "Panjobga"], "Kalkuttadan."),
        mcq("\"Svadeshi\" nima?", ["O'z mahsulotimiz", "O'z hokimiyatimiz", "Yer solig'i", "Harbiy xizmat"], "Ingliz mollaridan voz kechish."),
        mcq("Musulmonlar ligasi qachon tuzilgan?", ["1906-yil", "1885-yil", "1857-yil", "1911-yil"], "Kongressdan keyin."),
    ], terms=[
        ("Svaraj", "o'z boshqaruvimiz"),
        ("Svadeshi", "o'z mahsulotimiz"),
        ("Monokultura", "faqat bitta ekin yetishtirish"),
    ], dates=[
        ("1885-yil", "Hindiston Milliy Kongressi"),
        ("1905–1911-yillar", "Bengaliyaning bo'linishi"),
    ], people=[
        ("Bal Gangadhar Tilak", "radikal oqim yetakchisi"),
    ]),

    topic(30, "XIX asr oxiri – XX asr boshlarida Eron", TEXT[30], [
        tf("Eron inqilobi 1905–1911-yillarda bo'lgan.", "T", "Konstitutsiyaviy inqilob."),
        tf("1907-yilda Eron Britaniya va Rossiya ta'sir doiralariga bo'lingan.", "T", "O'rtasi betaraf edi."),
        tf("Shoh Muhammad Ali Majlis tarafdori edi.", "F", "U 1908-yilda Majlisni to'pga tutgan."),
        tf("Inqilob butunlay natijasiz qolgan.", "F", "Konstitutsiya va parlament paydo bo'lgan."),
        mcq("Birinchi Majlis qayerda ochilgan?", ["Tehronda", "Tabrizda", "Isfahonda", "Sherozda"], "1906-yilda."),
        mcq("\"Best\" nima?", ["Muqaddas joyda o'tirib norozilik bildirish", "Soliq turi", "Harbiy qism", "Yer islohoti"], "Unda jazolash mumkin emas edi."),
        mcq("Inqilobni bostirgan qo'shin qaysi davlatniki edi?", ["Rossiyaniki", "Yaponiyaniki", "AQSHniki", "Usmonlilarniki"], "1911-yilda kirgan."),
        mcq("Konstitutsiya farmonini qaysi shoh chiqardi?", ["Muzaffariddin", "Ahmadshoh", "Muhammad Ali", "Nosiriddin"], "1906-yilda."),
    ], terms=[
        ("Best", "muqaddas joyda o'tirib norozilik bildirish"),
        ("Konsessiya", "chet elga boylikdan foydalanish huquqini berish"),
        ("Majlis", "Eron parlamenti"),
    ], dates=[
        ("1905–1911-yillar", "Eron inqilobi"),
        ("1907-yil", "Britaniya–Rossiya bitimi"),
    ], people=[
        ("Muzaffariddin", "konstitutsiyaga rozi bo'lgan shoh"),
        ("Muhammad Ali", "aksilinqilobchi shoh"),
    ]),

    topic(31, "XIX asr oxiri – XX asr boshlarida Afg'oniston", TEXT[31], [
        tf("Gandamak bitimi Afg'onistonni inglizlarga qaram qilgan.", "T", "1879-yilda imzolangan."),
        tf("Dyurand chizig'i Rossiya bilan chegara edi.", "F", "U Britaniya Hindistoni bilan chegara."),
        tf("Abdurahmon mamlakatni birlashtirishga intilgan.", "T", "Yagona pul va o'lchov joriy etgan."),
        tf("Yosh afg'onlar maktab va fanni targ'ib qilgan.", "T", "Mahmud Tarziy gazetasi orqali."),
        mcq("Ikkinchi ingliz–afg'on urushi qachon boshlandi?", ["1878-yil", "1838-yil", "1893-yil", "1907-yil"], "1880-yilgacha davom etgan."),
        mcq("Dyurand bitimi qachon tuzildi?", ["1893-yil", "1879-yil", "1885-yil", "1901-yil"], "Abdurahmon davrida."),
        mcq("Yosh afg'onlar rahbari kim?", ["Mahmud Tarziy", "Ayubxon", "Sheralixon", "Yoqubxon"], "Gazeta muharriri."),
        mcq("1901-yilda taxtga kim chiqdi?", ["Habibulloxon", "Omonulloxon", "Do'st Muhammad", "Ayubxon"], "Abdurahmonning o'g'li."),
    ], terms=[
        ("Missiya", "elchilar vakilligi"),
        ("Dyurand chizig'i", "Afg'oniston va Britaniya Hindistoni chegarasi"),
    ], dates=[
        ("1878–1880-yillar", "ikkinchi ingliz–afg'on urushi"),
        ("1893-yil", "Dyurand bitimi"),
    ], people=[
        ("Abdurahmon", "afg'on amiri, 1880–1901"),
        ("Habibulloxon", "afg'on amiri"),
        ("Mahmud Tarziy", "ma'rifatparvar"),
    ]),

    topic(32, "XIX asr oxiri – XX asr boshlarida Usmonli davlati", TEXT[32], [
        tf("Birinchi usmonli konstitutsiyasi 1876-yilda e'lon qilingan.", "T", "Dekabr oyida."),
        tf("Abdulhamid II parlamentni tarqatib yuborgan.", "T", "Mustabid boshqaruv o'rnatgan."),
        tf("Yosh turklar konstitutsiyani bekor qilishni talab qilgan.", "F", "Uni tiklashni talab qilgan."),
        tf("1914-yilda Usmonlilar Antanta bilan ittifoq tuzgan.", "F", "Germaniya bilan tuzgan."),
        mcq("Konstitutsiya qachon tiklandi?", ["1908-yil", "1889-yil", "1909-yil", "1913-yil"], "Zobitlar qo'zg'olonidan keyin."),
        mcq("\"Uchlik\" a'zosi kim?", ["Anvar poshsho", "Abdulaziz", "Namiq Kemal", "Mahmud II"], "Tal'at va Jamol bilan birga."),
        mcq("Yashirin tashkilot nomi nima edi?", ["Birlik va taraqqiyot", "Hurriyat va birdamlik", "Xalq majlisi", "Vatan partiyasi"], "1889-yilda tuzilgan."),
        mcq("1909-yilda kim taxtdan tushirildi?", ["Abdulhamid II", "Abdulaziz", "Murod V", "Mahmud II"], "Isyon bostirilgandan so'ng."),
    ], terms=[
        ("Yosh turklar", "konstitutsiya tarafdorlari harakati"),
        ("Zulm davri", "Abdulhamid II mustabidligi davri"),
    ], dates=[
        ("1876-yil", "birinchi konstitutsiya"),
        ("1908-yil", "Yosh turklar inqilobi"),
        ("1914-yil 2-avgust", "Germaniya bilan maxfiy ittifoq"),
    ], people=[
        ("Abdulhamid II", "sulton, 1876–1909"),
        ("Anvar poshsho", "Yosh turklar yetakchisi"),
    ]),
]
