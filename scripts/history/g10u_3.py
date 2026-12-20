"""10-sinf «O'zbekiston tarixi» (2022) — 14–19-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar va qo'shimchalar:
- Nikolay II eski hisobda 2-mart, yangi hisobda 15-mart kuni taxtdan voz kechgan.
- Turkiston Muxtoriyati rahbarlari (M. Tinishboyev, M. Cho'qay) darslik matnida yo'q — qo'shildi.
- Sayid Abdulla Asfandiyorxonning akasi ekani bahsli — "qarindoshi" deb yozildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. 1917–1924-yillarda Turkiston, Buxoro va Xorazm"

TEXT = {
    14: [
        "## Fevral inqilobi",
        "1917-yil fevralda Petrogradda inqilob bo'lib, 15-martda (eski hisobda 2-mart) Nikolay II taxtdan voz kechdi. Hokimiyat Muvaqqat hukumatga o'tdi. Turkiston xalqi bundan tenglik va muxtoriyat kutdi.",
        "## Uch hokimiyat",
        "O'lkada uch kuch paydo bo'ldi: Muvaqqat hukumatning Turkiston komiteti, yevropalik ishchi va askarlarning Sovetlari hamda musulmon tashkilotlari birlashgan Milliy Markaz. Amalda hokimiyatlar bir-biri bilan raqobat qildi, aholining non va yer muammosi hal bo'lmadi.",
        "## Milliy tashkilotlar",
        "1917-yil martda Munavvarqori boshchiligida \"Sho'royi islomiya\" tuzildi. Iyunda undan ulamolarning \"Sho'royi ulamo\" jamiyati ajralib chiqdi, yozda \"Turk adami markaziyat\" — federalistlar partiyasi ham shakllandi. Aprelda Toshkentda o'tgan Butunturkiston musulmonlarining I qurultoyi mustamlakachilikni tugatish, tortib olingan yerlarni qaytarish haqida qaror qabul qildi. Unga 150 ga yaqin vakil keldi. Behbudiyning \"Haq olinur, berilmas!\" shiori harakatning chaqirig'iga aylandi. Kuzda o'tgan qurultoyda islomiy va ulamochi guruhlar o'rtasidagi kelishmovchilik esa milliy kuchlarni zaiflashtirdi.",
        "## Oktabr to'ntarishi",
        "Urush, ochlik va Muvaqqat hukumatning sustligidan foydalangan bolsheviklar 25-oktabrda Petrogradda hokimiyatni egalladi. 1-noyabrda ular Toshkentda ham g'alaba qildi. Yangi hukumat tarkibiga mahalliy aholi vakillari kiritilmadi. Fitrat bolshevizmni \"yangi balo\" deb atagan edi.",
    ],
    15: [
        "## Yosh buxoroliklar",
        "1910-yildan Buxoro jadidlari siyosiy tashkilotga birlasha boshladi. Abduvohid Burhonov, Usmon Xo'ja, Fitrat, Fayzulla Xo'jayev va Sadriddin Ayniy kabi yosh buxoroliklar mutlaq hokimiyatni konstitutsiya bilan cheklash, soliqlarni tartibga solish, maktab va milliy armiya tuzishni istadi. Ular yashirin maktab va \"Tarbiyai atfol\" jamiyati orqali yoshlarni tarbiyaladi.",
        "## 1917-yil farmoni va namoyish",
        "1910-yilda taxtga Sayid Olimxon o'tirdi. Fevral inqilobidan keyin u bosim ostida islohotlar farmonini e'lon qildi: adolatli sud, qat'iy soliq, amaldorlarga maosh va bosmaxona va'da qilindi. 8-aprelda jadidlar farmonni qo'llab namoyishga chiqdi, ammo amir sarbozlari uni tarqatdi, ko'plarni hibsga oldi. Omon qolganlar Turkistonga qochdi. 1918-yil martda yosh buxoroliklar Toshkentdagi Kolesov qo'shini bilan hujum qilib, muvaffaqiyatsizlikka uchradi. Shundan keyin jadidlarga qarshi qatag'on avj oldi.",
        "## Amirlikning ag'darilishi",
        "1920-yilda Fayzulla Xo'jayev boshchiligidagi so'l qanot bolsheviklar bilan birlashdi. Avgust oxirida Chorjo'yda qo'zg'olon uyushtirilib, \"yordam\" bahonasida Frunze boshchiligidagi qizil armiya Buxoroga hujum qildi. Shahar aviatsiya va to'plardan bombardimon qilindi, qadimiy obidalar yondi. 2-sentabrda Buxoro egallandi, amir avval Sharqiy Buxoroga, keyin Afg'onistonga ketdi.",
        "## BXSR",
        "1920-yil 6-oktabrda Buxoro Xalq Sovet Respublikasi e'lon qilindi. Hukumat — Xalq Nozirlar Kengashini Fayzulla Xo'jayev boshqardi.",
    ],
    16: [
        "## Yosh xivaliklar va manifest",
        "1910-yilda taxtga o'tirgan Asfandiyorxon davrida soliqlar va turkman-o'zbek nizolari kuchaydi. 1917-yil 5-aprelda Polvonniyoz Yusupov va Husaynbek Matmurodov boshchiligidagi yosh xivaliklar xonga manifestni imzolatdi. Xonlik konstitutsiyaviy monarxiya bo'lishi, xon hokimiyati Majlis bilan cheklanishi kerak edi. Bosh vazir Islomxo'ja bu vaqtga kelib, 1913-yilda, o'ldirilgan, islohotlar to'xtab qolgan edi.",
        "## To'ntarish",
        "26-aprelda ochilgan Majlisda o'zbek va turkman vakillari qatnashdi. Ikki oydan so'ng xon tarafdorlari Majlisni tarqatdi, jadidlarning bir qismi qamaldi, bir qismi o'ldirildi. Manifest matbuot va yig'ilish erkinligini, maktablar ochishni ham va'da qilgan edi.",
        "## Junaydxon hukmronligi",
        "Bolsheviklardan qo'rqqan Asfandiyorxon turkman sardori Junaydxonni qo'shin qo'mondoni qildi. 1918-yil kuzida Junaydxon xonni Nurullaboy saroyida o'ldirtirdi va taxtga uning qarindoshi Sayid Abdullani o'tqazdi. Amaldagi hokimiyat Junaydxonda edi. U Toshkentdagi sovet hukumati bilan ham bir necha bor to'qnashdi.",
        "## Xonlikning tugatilishi",
        "1920-yil boshida qizil armiya yosh xivaliklarni qo'llash bahonasida Xivaga kirdi. 2-fevralda Sayid Abdulla taxtdan voz kechdi. 27–30-aprelda Butunxorazm xalq qurultoyi Xorazm Xalq Sovet Respublikasi tuzilganini e'lon qildi, konstitutsiya qabul qilib, 15 kishilik hukumat sayladi. Uning raisi Polvonniyoz Yusupov bo'ldi. Respublika rasman mustaqil edi, amalda esa Moskva nazoratida qoldi.",
    ],
    17: [
        "## Qo'qon qurultoyi",
        "Toshkentdagi sovet hukumati mahalliy aholiga o'rin bermagach, 1917-yil 26–28-noyabrda Qo'qonda Butunturkiston musulmonlarining IV favqulodda qurultoyi to'plandi. 27-noyabrda o'lka Rossiya Federativ Respublikasi tarkibida hududiy muxtor deb e'lon qilindi va Turkiston Muxtoriyati deb nomlandi.",
        "## Hukumat",
        "Uni avval Muhammadjon Tinishboyev, keyin Mustafo Cho'qay boshqardi. Hokimiyat Ta'sis majlisi chaqirilguncha Muvaqqat kengash va Milliy majlisda edi. Yevropalik aholi uchun ham o'rinlar ajratildi. Bu Turkistondagi ilk demokratik hukumat edi. Muxtoriyat o'zining gazetasini chiqardi, 1918-yil mart oyiga Ta'sis majlisini chaqirishni rejalashtirdi.",
        "## Xalq munosabati",
        "Fitrat 27-noyabrni \"Milliy laylatulqadrimiz\" deb atadi, Behbudiy, Cho'lpon va Hamza muxtoriyatni olqishladi. Ko'p shaharda minglab kishilik namoyishlar bo'ldi.",
        "## Tor-mor etilishi",
        "Muxtoriyatning qo'shini va mablag'i kam edi. 1918-yil yanvarda Orenburg yo'li ochilib, Toshkentga qurol kelgach, bolsheviklar uni kuch bilan tugatishga qaror qildi. Fevralda qizil gvardiya va yollangan to'dalar Qo'qonni to'pga tutdi, shahar yondi, minglab tinch aholi qirildi. 22-fevralda bolsheviklar tayyorlagan \"tinchlik shartnomasi\" imzolandi. Hukumat a'zolarining bir qismi qamoqqa olindi, Mustafo Cho'qay esa qochib qutuldi va keyin muhojirlikda yashadi.",
        "## Ahamiyati",
        "72 kun yashagan muxtoriyat mustaqillik g'oyasini xalq xotirasida qoldirdi va qurolli kurashga turtki berdi.",
    ],
    18: [
        "## Turkiston ASSR",
        "1918-yil 30-aprelda Toshkentda Sovetlar syezdi RSFSR tarkibida Turkiston avtonom respublikasini e'lon qildi. Unga Buxoro va Xivadan tashqari butun o'lka kirdi. Markaziy Ijroiya Komiteti va Xalq Komissarlari Soveti tuzildi. Ammo asosiy qarorlar Moskvadan kelgan komissar Kobozev, so'ng Turkiston komissiyasi roziligi bilan qabul qilinardi. Respublikaning 1918-yil oktabrda konstitutsiyasi ham qabul qilindi.",
        "## \"Harbiy kommunizm\"",
        "1918–1920-yillarda barcha korxona, bank, temiryo'l va bosmaxonalar davlatga olindi, bozor taqiqlandi. Dehqonning ortiqcha hosili razvyorstka bo'yicha tortib olindi, aholi majburiy mehnatga jalb qilindi. O'lkada ochlik bo'lsa-da, oziq-ovqat Rossiyaga tashib ketildi. 1917–1919-yillardagi ocharchilikda yuz minglab odam nobud bo'ldi.",
        "## Yangi iqtisodiy siyosat",
        "1921-yilda hukumat chekinishga majbur bo'lib, NEP — yangi iqtisodiy siyosatni joriy etdi. Razvyorstka o'rniga oziq-ovqat solig'i belgilandi, dehqon ortiqchasini bozorda sota oladigan bo'ldi, mayda xususiy korxona va savdo tiklandi. Bu choralar xo'jalikni asta-sekin tikladi.",
        "## Yer-suv islohoti",
        "1921–1922-yillarda Yettisuv, Sirdaryo, Farg'ona va Samarqand viloyatlarida yirik yer egaligi cheklandi, yerning bir qismi kambag'al dehqonlarga berildi. Vaqf yerlari ham tugatila boshlandi. Lekin tortib olingan 1,7 million desyatinadan mahalliy aholiga faqat 600 ming desyatina yetib bordi.",
    ],
    19: [
        "## Kurashning boshlanishi",
        "Turkiston Muxtoriyati yo'q qilingach, 1918-yil fevral oxiridan Farg'ona vodiysida qurolli kurash boshlandi. Sovet hokimiyati qatnashchilarni \"bosmachi\" deb atadi, ular esa Turkiston mustaqilligi uchun jang qilardi. Harakat tanaffuslar bilan 1935-yilgacha davom etdi.",
        "## Farg'ona vodiysi",
        "Asosiy qo'rboshilar Katta Ergash, Madaminbek va Shermuhammadbek edi. 1919-yil oktabrda Madaminbek boshchiligida Farg'ona muvaqqat hukumati tuzildi, uning 30 mingga yaqin yigiti bor edi. 1920-yil martda u qizil armiya bilan yarash bitimini tuzdi, may oyida esa o'ldirildi. Shermuhammadbek esa kurashni davom ettirib, keyin Afg'onistonga o'tib ketdi.",
        "## Buxoro va Xorazm",
        "Sharqiy Buxoroda Ibrohimbek, g'arbda Mulla Abdulqahhor kurashdi. Buxoro hukumati rahbari Usmon Xo'ja ham ularga qo'shildi. Turk generali Anvar Posho kuchlarni birlashtirishga urindi, ammo 1922-yil avgustda Baljuvon yaqinida halok bo'ldi. Xorazmda kurashni Junaydxon boshqardi. Anvar Posho Dushanbeni egallab, bir muddat Sharqiy Buxoroning katta qismini nazorat qilgan edi.",
        "## Mag'lubiyat sabablari",
        "Qo'rboshilar yagona markazga birlasha olmadi, qurol va tajriba yetishmadi. Sovet josuslari ular orasiga nizo soldi. Ayrim jinoiy to'dalarning talonchiligi harakat obro'siga putur yetkazdi. Omon qolganlarning ko'pi chet elga ketdi. Qizil armiya qo'mondoni Frunze ham harakatga hokimiyatning xalqni mensimagani sabab bo'lganini tan olgan.",
    ],
}

TOPICS = [
    topic(14, "Turkiston o'lkasi 1917-yil fevral–oktyabr oralig'ida", TEXT[14], [
        tf("\"Sho'royi islomiya\"ga Munavvarqori rahbarlik qilgan.", "T", "1917-yil martda tuzilgan."),
        tf("Turkistonda ikki emas, uch hokimiyat paydo bo'lgan.", "T", "Komitet, Sovetlar va Milliy Markaz."),
        tf("Toshkentdagi sovet hukumatiga ko'p mahalliy vakil kirgan.", "F", "Ular kiritilmagan."),
        tf("\"Sho'royi ulamo\" bolsheviklar partiyasi edi.", "F", "Ulamolar jamiyati edi."),
        mcq("\"Haq olinur, berilmas!\" shiori kimniki?", ["Behbudiy", "Lenin", "Kobozev", "Frunze"], "Jadidlar yo'lboshchisi."),
        mcq("Toshkentda sovet hokimiyati qachon o'rnatildi?", ["1917-yil 1-noyabr", "1917-yil 25-oktabr", "1918-yil 30-aprel", "1917-yil 15-mart"], "Petrograddan bir hafta keyin."),
        mcq("I qurultoyga qancha vakil keldi?", ["150 ga yaqin", "30", "1000", "72"], "1917-yil aprelda."),
        mcq("Nikolay II dan keyin hokimiyat kimga o'tdi?", ["Muvaqqat hukumatga", "Bolsheviklarga", "Dumaga butunlay", "Kaufmanga"], "1917-yil mart."),
    ], terms=[
        ("Federalizm", "teng huquqli qismlardan iborat davlat g'oyasi"),
        ("Qurultoy", "vakillar yig'ini"),
        ("Bolsheviklar", "Lenin boshchiligidagi partiya"),
    ], dates=[
        ("1917-yil mart", "\"Sho'royi islomiya\" tuzildi"),
        ("1917-yil 1-noyabr", "Toshkentda sovet hokimiyati"),
    ], people=[("Munavvarqori Abdurashidxonov", "\"Sho'royi islomiya\" rahbari")]),

    topic(15, "Yosh buxoroliklar faoliyati va Buxoro amirligining tugatilishi", TEXT[15], [
        tf("Buxoro 1920-yil 2-sentabrda egallangan.", "T", "Qizil armiya hujumi natijasida."),
        tf("Amir 8-aprel namoyishini qo'llab-quvvatlagan.", "F", "Sarbozlari uni tarqatgan."),
        tf("BXSR hukumatini Fayzulla Xo'jayev boshqargan.", "T", "Xalq Nozirlar Kengashi raisi."),
        tf("Yosh buxoroliklar mutlaq monarxiyani himoya qilgan.", "F", "Uni cheklashni istagan."),
        mcq("Buxoroning so'nggi amiri kim?", ["Sayid Olimxon", "Abdulahad", "Muzaffar", "Nasrullo"], "1910–1920-yillar."),
        mcq("Buxoro hujumiga kim qo'mondonlik qildi?", ["Frunze", "Skobelev", "Kaufman", "Kobozev"], "Turkiston fronti qo'mondoni."),
        mcq("BXSR qachon e'lon qilindi?", ["1920-yil 6-oktabr", "1917-yil 8-aprel", "1924-yil 27-oktabr", "1918-yil 30-aprel"], "I qurultoyda."),
        mcq("Amir oxir-oqibat qayerga ketdi?", ["Afg'onistonga", "Eronga", "Turkiyaga", "Xitoyga"], "Avval Sharqiy Buxoroga chekingan."),
    ], terms=[
        ("Konstitutsiyaviy monarxiya", "hukmdor hokimiyati qonun bilan cheklangan tuzum"),
        ("Nozir", "vazir"),
    ], dates=[
        ("1917-yil 8-aprel", "jadidlar namoyishi"),
        ("1920-yil 2-sentabr", "Buxoro egallandi"),
        ("1920-yil 6-oktabr", "BXSR"),
    ], people=[
        ("Sayid Olimxon", "so'nggi amir"),
        ("Fayzulla Xo'jayev", "yosh buxorolik, BXSR rahbari"),
        ("Abdurauf Fitrat", "adib, yosh buxorolik"),
    ]),

    topic(16, "Xiva xonligining tugatilishi", TEXT[16], [
        tf("Asfandiyorxon 1917-yilda manifestni imzolagan.", "T", "Yosh xivaliklar talabi bilan."),
        tf("Junaydxon Asfandiyorxonni himoya qilib halok bo'lgan.", "F", "U xonni o'ldirtirgan."),
        tf("XXSR 1920-yilda tuzilgan.", "T", "Aprel qurultoyida."),
        tf("Majlis ko'p yil ishlagan.", "F", "Ikki oydan so'ng tarqatilgan."),
        mcq("XXSR hukumatining birinchi raisi kim?", ["Polvonniyoz Yusupov", "Junaydxon", "Islomxo'ja", "Sayid Abdulla"], "Yosh xivaliklar rahbari."),
        mcq("So'nggi Xiva xoni kim?", ["Sayid Abdulla", "Asfandiyorxon", "Muhammad Rahimxon II", "Sayid Olimxon"], "1920-yilda taxtdan voz kechgan."),
        mcq("Asfandiyorxon qaysi saroyda o'ldirilgan?", ["Nurullaboy", "Sitorai Mohi Xosa", "Tosh hovli", "Ark"], "1918-yilda."),
        mcq("Manifest Xivani qanday davlatga aylantirishi kerak edi?", ["Konstitutsiyaviy monarxiyaga", "Sovet respublikasiga", "Rossiya viloyatiga", "Mutlaq monarxiyaga"], "Majlis xonni cheklardi."),
    ], terms=[
        ("Manifest", "hukmdorning tantanali bayonoti"),
        ("Majlis", "vakillar palatasi"),
    ], dates=[
        ("1917-yil 5-aprel", "manifest imzolandi"),
        ("1920-yil 2-fevral", "xon taxtdan voz kechdi"),
        ("1920-yil 27–30-aprel", "XXSR tuzildi"),
    ], people=[
        ("Asfandiyorxon", "Xiva xoni, 1910–1918"),
        ("Junaydxon", "turkman sardori"),
        ("Polvonniyoz Yusupov", "yosh xivaliklar yetakchisi"),
    ]),

    topic(17, "Turkiston muxtoriyati", TEXT[17], [
        tf("Turkiston Muxtoriyati Qo'qonda e'lon qilingan.", "T", "1917-yil 27-noyabrda."),
        tf("Muxtoriyat faqat musulmonlarga o'rin bergan.", "F", "Yevropaliklar uchun ham o'rin ajratgan."),
        tf("U 72 kun yashagan.", "T", "Keyin qurol bilan tugatilgan."),
        tf("Muxtoriyat kuchli armiyaga ega edi.", "F", "Qo'shini va mablag'i kam edi."),
        mcq("Muxtoriyat hukumatini keyin kim boshqardi?", ["Mustafo Cho'qay", "Fayzulla Xo'jayev", "Ivan Tobolin", "Madaminbek"], "Birinchi rahbar — Tinishboyev."),
        mcq("Fitrat 27-noyabrni nima deb atadi?", ["Milliy laylatulqadrimiz", "Qora kun", "Yangi balo", "Ibratxona"], "Muxtoriyat e'lon qilingan tun."),
        mcq("Qo'qondagi qirg'in qachon bo'lgan?", ["1918-yil fevral", "1917-yil noyabr", "1920-yil sentabr", "1916-yil iyul"], "Qizil gvardiya hujumi."),
        mcq("Bolsheviklar nimadan so'ng kuchaydi?", ["Orenburg yo'li ochilgach", "Buxoro yordam bergach", "Ochlik tugagach", "Amir qo'shilgach"], "Toshkentga qurol keldi."),
    ], terms=[
        ("Muxtoriyat", "ichki ishlarda o'zini o'zi boshqarish"),
        ("Ta'sis majlisi", "davlat tuzumini belgilaydigan saylangan yig'in"),
    ], dates=[
        ("1917-yil 27-noyabr", "Turkiston Muxtoriyati e'lon qilindi"),
        ("1918-yil fevral", "Muxtoriyat tor-mor etildi"),
    ], people=[
        ("Muhammadjon Tinishboyev", "hukumatning birinchi rahbari"),
        ("Mustafo Cho'qay", "hukumat rahbari"),
    ]),

    topic(18, "Turkiston o'lkasida sovet hokimiyati boshqaruv tizimining o'rnatilishi", TEXT[18], [
        tf("Turkiston ASSR RSFSR tarkibida edi.", "T", "1918-yil 30-aprelda e'lon qilingan."),
        tf("\"Harbiy kommunizm\" davrida bozor erkin bo'lgan.", "F", "Xususiy savdo taqiqlangan."),
        tf("NEP davrida dehqon ortiqcha mahsulotini sota olgan.", "T", "Razvyorstka soliq bilan almashtirilgan."),
        tf("Turkiston ASSR barcha masalalarni mustaqil hal qilgan.", "F", "Moskva nazorati ostida edi."),
        mcq("\"Harbiy kommunizm\" qaysi yillarda bo'lgan?", ["1918–1920", "1921–1925", "1914–1916", "1929–1933"], "Undan keyin NEP joriy etildi."),
        mcq("Razvyorstka nima?", ["Ortiqcha hosilni majburan olish", "Yer taqsimlash", "Maktab ochish", "Bank krediti"], "Dehqonlarni qashshoqlashtirgan."),
        mcq("Moskva Turkistonga kimni favqulodda komissar qildi?", ["Kobozev", "Kaufman", "Madaminbek", "Cho'qay"], "1918-yilda."),
        mcq("NEP qachon boshlandi?", ["1921-yil", "1917-yil", "1918-yil", "1925-yil"], "Yangi iqtisodiy siyosat."),
    ], terms=[
        ("Razvyorstka", "oziq-ovqatni majburiy olish tartibi"),
        ("NEP", "bozorga qisman yo'l bergan yangi iqtisodiy siyosat"),
        ("Desyatina", "taxminan 1,09 gektar"),
    ], dates=[
        ("1918-yil 30-aprel", "Turkiston ASSR"),
        ("1921-yil", "NEP joriy etildi"),
    ]),

    topic(19, "Turkiston ASSR, BXSR va XXSRda sovet hokimiyatiga qarshi qurolli harakatlar", TEXT[19], [
        tf("Madaminbek Farg'ona muvaqqat hukumatini boshqargan.", "T", "1919-yil kuzida."),
        tf("Anvar Posho Baljuvon yaqinida halok bo'lgan.", "T", "1922-yil avgustda."),
        tf("Qo'rboshilar yagona markazga birlashgan edi.", "F", "Tarqoqlik mag'lubiyat sababi bo'lgan."),
        tf("Istiqlolchilar sovet hokimiyatini o'rnatish uchun kurashgan.", "F", "Unga qarshi, mustaqillik uchun."),
        mcq("Sharqiy Buxoroda kurashni kim boshqargan?", ["Ibrohimbek", "Katta Ergash", "Junaydxon", "Frunze"], "Uzoq yillar kurashgan."),
        mcq("Harakat qachongacha davom etgan?", ["1935-yilgacha", "1920-yilgacha", "1924-yilgacha", "1941-yilgacha"], "Tanaffuslar bilan."),
        mcq("Sovet hokimiyati istiqlolchilarni qanday atagan?", ["Bosmachilar", "Jadidlar", "Mardikorlar", "Federalistlar"], "Kamsituvchi nom."),
        mcq("Xorazmda kurashni kim boshqardi?", ["Junaydxon", "Madaminbek", "Usmon Xo'ja", "Mulla Abdulqahhor"], "Turkman sardori."),
    ], terms=[
        ("Qo'rboshi", "istiqlolchilar guruhi boshlig'i"),
        ("Muhojir", "vatanini tark etib chet elga ketgan odam"),
    ], dates=[
        ("1918-yil fevral", "qurolli kurash boshlandi"),
        ("1922-yil avgust", "Anvar Posho halok bo'ldi"),
        ("1935-yil", "harakat tugadi"),
    ], people=[
        ("Madaminbek", "Farg'ona qo'rboshisi"),
        ("Shermuhammadbek", "Farg'ona qo'rboshisi"),
        ("Ibrohimbek", "Sharqiy Buxoro qo'rboshisi"),
        ("Anvar Posho", "turk generali"),
    ]),
]
