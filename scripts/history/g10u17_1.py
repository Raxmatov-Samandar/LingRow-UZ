"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 1–9-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Qo'qon fojiasi qurbonlari soni «10 mingga yaqin» deb berildi (manbalarda farq qiladi).
- Farg'ona muvaqqat hukumati sanasi faqat «1919-yil oktabr» deb berildi (manbalarda kun har xil).
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bob. Turkistonda sovet hokimiyatining o'rnatilishi va mustaqillik uchun kurash (1917–1924)"

TEXT = {
    1: [
        "## Fevral inqilobi",
        "1917-yil fevralda Petrogradda ocharchilik va urushdan charchagan xalq qo'zg'oldi. 2-mart kuni podsho Nikolay II taxtdan voz kechdi. Hokimiyat Muvaqqat hukumatga o'tdi. Bu xabar Turkistonda ham ozodlik umidini uyg'otdi, jadidlar siyosiy faoliyatini kuchaytirdi. Mahmudxo'ja Behbudiy \"Haq olinur, berilmas!\" degan shiorni ilgari surdi.",
        "## Turkiston komiteti",
        "General-gubernator Kuropatkin lavozimidan chetlatildi. 7-aprelda o'lkani boshqarish uchun to'qqiz kishilik Turkiston komiteti tuzildi. Unda birorta ham o'zbek yo'q edi. Mustamlaka tartibi amalda saqlanib qoldi.",
        "## \"Sho'roi Islomiya\"",
        "1917-yil 14-martda Toshkentda taraqqiyparvarlarning \"Sho'roi Islomiya\" tashkiloti tuzildi. Unda Munavvarqori, Behbudiy, Mustafo Cho'qay va Ubaydulla Xo'jayev faol edi. 16–23-aprelda Butunturkiston musulmonlarining birinchi qurultoyi o'tdi. U Turkistonga muxtoriyat berilishini talab qildi va o'lka musulmonlari kengashini sayladi. Kengashga Mustafo Cho'qay rais bo'ldi.",
        "## \"Sho'roi Ulamo\"",
        "Iyun oyida bir guruh ulamo ajralib chiqib, \"Sho'roi Ulamo\"ni tuzdi. Ular shariat tartiblarini saqlashni asosiy vazifa deb bildi. Toshkent bo'limini Sherali Lapin boshqardi.",
        "## Uch kuch",
        "Shunday qilib, o'lkada bir paytda Turkiston komiteti, ishchi-soldat sovetlari va milliy tashkilotlar faoliyat ko'rsatdi. Jadidlar bilan ulamolar kelisha olmagani milliy kuchlarni zaiflashtirdi. Bundan bolsheviklar foydalandi.",
    ],
    2: [
        "## Oktabr to'ntarishi",
        "1917-yil 25-oktabrga o'tar kechasi bolsheviklar Petrograddagi Qishki saroyni egallab, Muvaqqat hukumatni ag'dardi. Lenin boshchiligida yangi hukumat — Xalq Komissarlari Soveti tuzildi.",
        "## Toshkentdagi janglar",
        "Xabar 27-oktabrda Toshkentga yetib keldi. Ertasi kuni bolsheviklar va so'l eserlar boshchiligidagi ishchi va soldatlar hokimiyat uchun jang boshladi. Muvaqqat hukumat vakili general Korovichenkoga sodiq qismlar to'rt kun qarshilik ko'rsatdi va yengildi. Mahalliy aholi bu to'qnashuvda deyarli qatnashmadi.",
        "## Yangi hukumat",
        "15–22-noyabrda sovetlarning uchinchi o'lka syezdi bo'ldi. U Turkiston Xalq Komissarlari Sovetini tuzdi, unga Fyodor Kolesov rais bo'ldi. Hukumatga tub aholidan birorta ham vakil kiritilmadi. Holbuki, o'lka aholisining aksariyati musulmonlar edi. Bu hokimiyat mahalliy xalqqa ishonmasligini ochiq ko'rsatdi.",
        "## Milliy kuchlar munosabati",
        "Ulamochilar bolsheviklarga o'rinlarining yarmi musulmonlarga beriladigan qo'shma hukumat tuzishni taklif qildi, ammo rad javobini oldi. \"Sho'roi Islomiya\" va o'lka musulmonlari kengashi esa bolsheviklar bilan hamkorlikdan bosh tortib, Qo'qonga ko'chdi.",
        "## Xulosa",
        "Turkistonda bolsheviklarning tarafdori kam edi. Ular hokimiyatni saylov bilan emas, qurol kuchi bilan oldi. Milliy kuchlar raqibini yetarli baholamadi va birlasha olmadi. Shu sababli o'lkada tez orada bolsheviklar diktaturasi o'rnatildi.",
    ],
    3: [
        "## Muxtoriyatning e'lon qilinishi",
        "1917-yil 26–28-noyabrda Qo'qonda o'lka musulmonlarining favqulodda to'rtinchi qurultoyi bo'ldi. 27-noyabr kechqurun Turkiston Rossiya federatsiyasi tarkibida muxtor deb e'lon qilindi. Ertasi kuni davlatga Turkiston Muxtoriyati nomi berildi.",
        "## Hukumat",
        "Bosh vazir etib Muhammadjon Tinishboyev saylandi, keyin uning o'rnini Mustafo Cho'qay egalladi. Harbiy ishlarni Ubaydulla Xo'jayev, oziq-ovqatni Obidjon Mahmudov boshqardi. Vazirlarning aksariyati oliy ma'lumotli edi. Hukumat barcha millatlarni hamjihatlikka chaqirdi.",
        "## Faoliyati",
        "Hukumat konstitutsiya loyihasini tayyorlay boshladi, o'zbek, qozoq va rus tillarida gazetalar chiqardi, ikki ming kishilik qo'shin tuzdi. Ochlikdan qiynalgan xalqqa g'alla keltirishga harakat qildi. Xalq uni shodlik bilan kutib oldi, Toshkentda oltmish ming kishilik miting bo'ldi. Fitrat muxtoriyat e'lon qilingan tunni \"Milliy laylatulqadrimiz\" deb atadi.",
        "## Tor-mor qilinishi",
        "Bolsheviklar 1918-yil yanvar oxirida Qo'qonga qo'shin yubordi. Hujumda arman dashnoqlarining qurolli drujinalari ham qatnashdi. Shahar to'pga tutildi va yondirildi, o'n mingga yaqin tinch aholi halok bo'ldi. 22-fevralda omon qolganlar sovet hokimiyatini tan olishga majbur qilindi.",
        "## Tarixiy ahamiyati",
        "Muxtoriyat atigi 72 kun yashadi. Shunga qaramay, u milliy va demokratik davlat tuzish mumkinligini ko'rsatdi. Uning fojiali taqdiri xalqning qurolli kurashiga turtki bo'ldi.",
    ],
    4: [
        "## Turkiston ASSR",
        "1918-yil 20-aprel – 1-mayda sovetlarning beshinchi o'lka syezdi bo'ldi. 30-aprelda Rossiya tarkibida Turkiston Avtonom Sovet Sotsialistik Respublikasi tuzildi. Iyun oyida Turkiston Kommunistik partiyasi shakllandi. Amalda barcha muhim masalani Moskva hal qilardi, uning irodasini Turkkomissiya va Turkbyuro o'tkazardi.",
        "## Musulmonlar byurosi",
        "1919-yil martda mahalliy kommunistlarni birlashtirgan Musulmonlar byurosi tuzildi. Uning raisi Turor Risqulov 1920-yil yanvarda respublikani Turk Respublikasi deb atash va milliy armiya tuzishni taklif qildi. Lenin va Frunze bunga qarshi chiqdi, Risqulov lavozimidan olindi.",
        "## Ocharchilik",
        "1917–1923-yillarda o'lkada dahshatli ocharchilik bo'ldi, uning qurbonlari soni bir milliondan oshdi. Shunga qaramay, 1921–1922-yillarda Turkistondan Rossiyaga 4,4 million pud g'alla olib ketildi.",
        "## \"Harbiy kommunizm\"",
        "1918–1920-yillarda zavodlar davlatga o'tkazildi, bozorlar yopildi, dehqonning ortiqcha hosili tortib olindi. Bu siyosat xo'jalikni inqirozga olib keldi.",
        "## NEP va yer-suv islohoti",
        "1921-yilda yangi iqtisodiy siyosat — NEP boshlandi. Hosilni tortib olish o'rniga oziq-ovqat solig'i joriy qilindi, savdoga ruxsat berildi. 1921–1922-yillarda yer-suv islohotining birinchi bosqichi o'tkazildi: yirik egalar va vaqflarning yerlari olinib, bir qismi kambag'al dehqonlarga berildi. Bu qishloqda kuchli qarshilik uyg'otdi.",
    ],
    5: [
        "## Harakatning sabablari",
        "Qo'qon fojiasidan keyin, 1918-yil fevral oxirida Farg'ona vodiysida qurolli kurash boshlandi. Unga hosilning tortib olinishi, bozor, masjid va qozixonalarning yopilishi hamda qizil askarlarning talonchiligi sabab bo'ldi. Sovet hokimiyati kurashchilarni \"bosmachi\" deb haqorat qildi. Aslida ular istiqlolchilar edi va Turkistonning mustaqilligi uchun kurashdi.",
        "## Ishtirokchilar",
        "Harakatda asosan dehqonlar, hunarmandlar va ziyolilar qatnashdi. Guruhlarni qo'rboshilar boshqardi. Kichik Ergash halok bo'lgach, kurashni Katta Ergash davom ettirdi. Marg'ilonda Madaminbek yirik kuch to'pladi.",
        "## Madaminbek",
        "1919-yil kuzida Madaminbek O'sh va Jalolobodni oldi, Andijonni qamal qildi. Oktabrda Farg'ona muvaqqat muxtoriyat hukumatini tuzdi. Uning o'ttiz mingga yaqin jangchisi bor edi. 1920-yil martda u sovet qo'mondonligi bilan yarash bitimini imzoladi, ammo may oyida sirli sharoitda o'ldirildi.",
        "## Kurashning davomi",
        "Keyin harakatga Shermuhammadbek bosh bo'ldi. Samarqand viloyatida Bahrombek va Ochilbek jang qildi. Qo'rboshilar o'ttizdan ortiq qurultoy o'tkazib, yagona qo'mondonlik tuzishga urindi. Ayollar orasidan ham qo'rboshilar chiqdi.",
        "## Birinchi davr yakuni",
        "Sovet hokimiyati Farg'onada harbiy diktatura o'rnatdi. Yetti yillik urush va ochlik xalqni holdan toydirdi. 1924-yil oxirida harakatning birinchi davri tugadi, lekin ayrim joylarda kurash yana o'n yil davom etdi.",
    ],
    6: [
        "## Yosh buxoroliklar",
        "Buxoroni amir Sayid Olimxon boshqarardi. Yosh buxoroliklar uning cheksiz hokimiyatini cheklab, islohot o'tkazishni istardi. Harakatda Fitrat, Fayzulla Xo'jayev, Sadriddin Ayniy yetakchi edi. Amir 1917-yil 7-aprelda islohot farmonini imzoladi, ammo ertasi kungi namoyishni tarqatib, bir haftadan keyin farmonni bekor qildi.",
        "## Kolesov voqeasi",
        "1918-yil mart boshida Turkiston hukumati rahbari Kolesov qo'shin bilan Buxoroga hujum qildi. Buxoroliklar shaharni himoya qildi, temiryo'l buzildi, Kolesov chekindi. 25-martda Qiziltepa bitimi imzolandi. Unga ko'ra amirlik katta tovon to'ladi.",
        "## Amirlikning ag'darilishi",
        "1920-yil 29-avgustda Frunze qo'mondonligidagi qizil armiya hujum boshladi. Shaharga o'n ikki ming snaryad tashlandi, o'n bitta samolyot bomba yog'dirdi. Masjidlar, do'konlar va minglab hovli yonib ketdi. 2-sentabrda Buxoro egallandi, amir Sharqiy Buxoroga chekindi. Xazina Moskvaga olib ketildi.",
        "## Buxoro Xalq Sovet Respublikasi",
        "6–8-oktabrda Buxoro Xalq Sovet Respublikasi tuzildi. Hukumatni Fayzulla Xo'jayev boshqardi, Markaziy inqilobiy qo'mitaga Abdulqodir Muhitdinov rais bo'ldi. 1921-yilda konstitutsiya qabul qilindi.",
        "## Mustaqillikning yo'qolishi",
        "Hukumat Germaniya bilan bevosita savdo shartnomasi tuzishga harakat qildi. Moskva bunga yo'l qo'ymadi. 1923-yilda Fitrat va boshqa vazirlar ishdan olinib, Buxorodan chiqarib yuborildi. 1924-yil sentabrda respublika sotsialistik deb e'lon qilindi va tez orada tugatildi.",
    ],
    7: [
        "## Yosh xivaliklar islohoti",
        "1917-yil 5-aprelda Xiva xoni Asfandiyorxon Yosh xivaliklar tayyorlagan manifestni imzoladi. Unda yangi maktablar, temiryo'l, pochta va xazina nazorati haqida so'z yuritilgan edi. Majlis va Nozirlar sho'rosi tuzildi. Ammo iyun oyida xon majlisni tarqatib, islohotchilarni qamadi va qatl etdi.",
        "## Junaidxon",
        "1918-yilda xonlik qo'shinlariga turkman sardori Junaidxon qo'mondon bo'ldi. Oktabrda Asfandiyorxon fitna oqibatida o'ldirildi, taxtga Said Abdullaxon o'tirdi. Haqiqiy hokimiyat Junaidxon qo'lida edi. U To'rtko'ldagi sovet kuchlariga qarshi jang qildi. 1919-yil 9-aprelda Taxta shartnomasi tuzildi va sovet hokimiyati xonlik mustaqilligini tan oldi.",
        "## Xonlikning tugatilishi",
        "Shunga qaramay, 1919-yil oxirida qizil armiya hujumga o'tdi. 1920-yil 1-fevralda Xiva egallandi, Said Abdullaxon taxtdan voz kechdi. Junaidxon Qoraqumga chekindi.",
        "## Xorazm Xalq Sovet Respublikasi",
        "26–30-aprelda Xorazm Xalq Sovet Respublikasi tuzildi, hukumatga Polvonniyoz Yusupov rais bo'ldi. Yangi maktablar, 1921-yilda Xiva xalq dorilfununi ochildi, yagona soliq joriy qilindi. Respublika qo'shni davlatlar bilan mustaqil aloqa o'rnatishga harakat qildi.",
        "## Moskvaning aralashuvi",
        "1921-yil 6-martda qizil askarlar hukumatni ag'dardi. Keyingi yillarda rahbarlar qayta-qayta almashtirildi. 1923-yil oktabrda Xorazm sotsialistik respublikaga aylantirildi, vaqf mulklari tortib olindi, qozixonalar yopildi. 1924-yilda esa respublika tugatildi.",
    ],
    8: [
        "## Buxorodagi kurash",
        "Qizil armiyaning talonchiligi Buxoroda ham xalq qo'zg'oloniga sabab bo'ldi. 1920-yil kuzidan amir Olimxon Sharqiy Buxoroda kuch to'pladi, ammo yengilib, 1921-yil martda Afg'onistonga o'tib ketdi.",
        "## Qo'rboshilar",
        "G'arbiy Buxoroda kurashni Mulla Abdulqahhor boshqardi, unga yigirma qo'rboshi bo'ysunardi. U 1924-yil oxirida Qizilqumdagi jangda halok bo'ldi. Sharqiy Buxoroda Ibrohimbek ko'p yillar qarshilik ko'rsatdi va o'z boshqaruvini o'rnatdi.",
        "## Anvar posho",
        "1921-yil oktabrda Buxoroga sobiq turk harbiy vaziri Anvar posho keldi. U qo'rboshilarni birlashtirib, qo'shinni Yevropa tartibida tuzdi. 1922-yil avgustda Baljuvon yaqinidagi jangda halok bo'ldi. Cho'lpon unga \"Baljuvon\" marsiyasini bag'ishladi. Buxoro rahbarlaridan Usmon Xo'ja ham kurashchilar tomoniga o'tdi.",
        "## Xorazm",
        "Xorazmda harakatga Junaidxon boshchilik qildi. Uning safida turkman, o'zbek, qozoq va qoraqalpoqlar bor edi. 1922-yilda qo'shini o'n besh ming kishiga yetdi. 1924-yilda u Afg'onistonga o'tdi, keyin qaytib, kurashni davom ettirdi.",
        "## Mag'lubiyat sabablari",
        "Harakat 1935-yilgacha davom etdi. Yagona markaz va umumiy dastur yo'qligi, qo'rboshilar orasidagi kelishmovchilik uni zaiflashtirdi. Sovet hokimiyati harbiy kuch va josuslar bilan birga yangi iqtisodiy siyosatdagi yengilliklardan ham foydalandi. Shunga qaramay, istiqlolchilar erk uchun kurash namunasini qoldirdi.",
    ],
    9: [
        "## Chegaralanish g'oyasi",
        "Turkiston, Buxoro va Xorazmda o'zbek, qozoq, qirg'iz, turkman, tojik va qoraqalpoqlar asrlar davomida yonma-yon yashagan. Yagona Turkiston sovet hokimiyatiga xavfli tuyulardi. Uni milliy respublikalarga bo'lib boshqarish osonroq edi. 1924-yil boshidan Moskva bu ishga jiddiy kirishdi.",
        "## E'tirozlar",
        "Turor Risqulov va Sultonbek Xo'janov Turkistonni bo'lishga qarshi edi. Fayzulla Xo'jayev dastlab rejani tanqid qildi. Xorazm rahbarlari ham respublikani chegaralanishga qo'shmaslikni so'radi. Moskva e'tirozlarni \"millatchilik\" deb rad etdi, qarshi chiqqan rahbarlarni almashtirdi.",
        "## Qarorlar",
        "1924-yil 12-iyunda Stalin taklifi bilan partiya Siyosiy byurosi chegaralanish haqida qaror qabul qildi. Kuzda uni uchala respublika qurultoylari ma'qulladi. 27-oktabrda SSSR Markaziy Ijroiya Qo'mitasi qarorni tasdiqladi.",
        "## Yangi xarita",
        "O'zbekiston va Turkmaniston ittifoqdosh respublika bo'ldi. O'zbekiston tarkibida Tojikiston avtonom respublikasi tuzildi. Qirg'iziston Rossiyaga, Qoraqalpog'iston Qozog'istonga qarashli muxtor viloyat bo'ldi. Qozog'iston avtonom respublika edi. 31-oktabrda Fayzulla Xo'jayev raisligida O'zbekistonning Muvaqqat inqilobiy qo'mitasi ish boshladi.",
        "## Oqibatlari",
        "Chegaralar chizilganda xo'jalik aloqalari va umumiy sug'orish tizimi yetarli hisobga olinmadi. O'zbeklar yashab kelgan ko'p yer qo'shni respublikalarda qoldi. Buxoro va Xorazm davlatchiligi tugadi. Shu bilan birga, zamonaviy O'zbekistonning hududi ham shu davrda shakllandi.",
    ],
}

TOPICS = [
    topic(1, "Turkiston o'lkasi 1917-yil fevral–oktabr oralig'ida", TEXT[1], [
        tf("Nikolay II 1917-yil martda taxtdan voz kechgan.", "T", "2-mart kuni."),
        tf("Turkiston komitetida o'zbeklar ko'pchilik edi.", "F", "Birorta ham o'zbek yo'q edi."),
        tf("\"Sho'roi Islomiya\" Toshkentda tuzilgan.", "T", "1917-yil 14-martda."),
        tf("Jadidlar va ulamolar to'liq kelishib ishlagan.", "F", "Ular orasida bo'linish bo'lgan."),
        mcq("\"Haq olinur, berilmas!\" shiori kimniki?", ["Behbudiyniki", "Fitratniki", "Lapinniki", "Kuropatkinniki"], "Mahmudxo'ja Behbudiy."),
        mcq("O'lka musulmonlari kengashiga kim rais bo'ldi?", ["Mustafo Cho'qay", "Sherali Lapin", "Kerenskiy", "Munavvarqori"], "Birinchi qurultoyda saylangan."),
        mcq("\"Sho'roi Ulamo\" Toshkent bo'limini kim boshqargan?", ["Sherali Lapin", "Behbudiy", "Ubaydulla Xo'jayev", "Cho'lpon"], "1917-yil iyunida ajralgan."),
        mcq("Birinchi qurultoy nimani talab qildi?", ["Muxtoriyatni", "Podshoni qaytarishni", "Urushni davom ettirishni", "Sovet hokimiyatini"], "1917-yil aprel."),
    ], terms=[
        ("Muxtoriyat", "hududning o'zini o'zi boshqarish huquqi"),
        ("Muvaqqat hukumat", "Fevral inqilobidan keyingi vaqtli hukumat"),
        ("Ulamo", "diniy olimlar"),
    ], dates=[
        ("1917-yil 14-mart", "\"Sho'roi Islomiya\" tuzildi"),
        ("1917-yil 7-aprel", "Turkiston komiteti"),
        ("1917-yil 16–23-aprel", "musulmonlarning birinchi qurultoyi"),
    ], people=[
        ("Mahmudxo'ja Behbudiy", "jadidlar yetakchisi"),
        ("Munavvarqori Abdurashidxonov", "Toshkent jadidlari rahbari"),
        ("Mustafo Cho'qay", "huquqshunos, siyosatchi"),
    ]),

    topic(2, "Turkistonda sovet hokimiyatining majburiy o'rnatilishi va bolsheviklar diktaturasi", TEXT[2], [
        tf("Toshkentdagi jang to'rt kun davom etgan.", "T", "28-oktabrdan."),
        tf("Kolesov hukumatida tub aholi vakillari ko'p edi.", "F", "Birortasi ham bo'lmagan."),
        tf("Ulamochilarning qo'shma hukumat taklifi rad etilgan.", "T", "Bolsheviklar rozi bo'lmagan."),
        tf("\"Sho'roi Islomiya\" bolsheviklarni qo'llagan.", "F", "Hamkorlikdan bosh tortgan."),
        mcq("Turkiston Xalq Komissarlari Soveti raisi kim edi?", ["Kolesov", "Lenin", "Korovichenko", "Frunze"], "1917-yil noyabrdan."),
        mcq("Milliy tashkilotlar qaysi shaharga ko'chdi?", ["Qo'qonga", "Buxoroga", "Xivaga", "Samarqandga"], "Noyabr boshida."),
        mcq("Petrogradda bolsheviklar nimani egalladi?", ["Qishki saroyni", "Kremlni", "Birjani", "Universitetni"], "25-oktabrga o'tar kechasi."),
        mcq("Muvaqqat hukumatning Turkistondagi vakili kim edi?", ["Korovichenko", "Kolesov", "Perfilev", "Tobolin"], "Bosh komissar."),
    ], terms=[
        ("Diktatura", "kuchga tayangan cheklanmagan hokimiyat"),
        ("Koalitsion hukumat", "bir necha kuch birga tuzgan hukumat"),
        ("Dekret", "sovet hokimiyatining qonun kuchidagi qarori"),
    ], dates=[
        ("1917-yil 25-oktabr", "Petrograddagi to'ntarish"),
        ("1917-yil 15–22-noyabr", "Turkiston hukumati tuzildi"),
    ], people=[
        ("Vladimir Lenin", "bolsheviklar rahbari"),
        ("Fyodor Kolesov", "Turkiston hukumati raisi"),
    ]),

    topic(3, "Turkiston Muxtoriyati – tub yerli xalqlar davlatchiligi tarixida yangi bosqich", TEXT[3], [
        tf("Muxtoriyat Qo'qonda e'lon qilingan.", "T", "1917-yil 27-noyabrda."),
        tf("Muxtoriyat ikki yil yashagan.", "F", "72 kun."),
        tf("Vazirlarning aksariyati oliy ma'lumotli edi.", "T", "Ko'pchiligi huquqshunos."),
        tf("Qo'qonga hujumda faqat mahalliy kuchlar qatnashgan.", "F", "Qizil gvardiya va dashnoqlar hujum qilgan."),
        mcq("Muxtoriyatning birinchi bosh vaziri kim?", ["Muhammadjon Tinishboyev", "Mustafo Cho'qay", "Obidjon Mahmudov", "Fitrat"], "Keyin Cho'qay almashtirdi."),
        mcq("\"Milliy laylatulqadrimiz\" deb kim yozgan?", ["Fitrat", "Cho'lpon", "Hamza", "Avloniy"], "27-noyabr tuni haqida."),
        mcq("Harbiy vazir kim edi?", ["Ubaydulla Xo'jayev", "Tinishboyev", "Shoahmedov", "Agayev"], "Milliy qo'shin tuzgan."),
        mcq("Muxtoriyat qachon tugatildi?", ["1918-yil fevralda", "1917-yil dekabrda", "1920-yil sentabrda", "1924-yil oktabrda"], "Qo'qon vayron qilindi."),
    ], terms=[
        ("Dashnoqlar", "arman \"Dashnoqsutyun\" partiyasi a'zolari"),
        ("Qurultoy", "xalq vakillarining yig'ilishi"),
        ("Qizil gvardiya", "bolsheviklarning qurolli otryadlari"),
    ], dates=[
        ("1917-yil 27-noyabr", "Muxtoriyat e'lon qilindi"),
        ("1918-yil 22-fevral", "qo'qonliklarga majburiy bitim"),
    ], people=[
        ("Muhammadjon Tinishboyev", "birinchi bosh vazir"),
        ("Mustafo Cho'qay", "ikkinchi bosh vazir"),
        ("Ubaydulla Xo'jayev", "harbiy vazir"),
    ]),

    topic(4, "Turkiston o'lkasida sovet boshqaruv tizimi va iqtisodiyotdagi o'zgarishlar", TEXT[4], [
        tf("Turkiston ASSR 1918-yilda tuzilgan.", "T", "30-aprelda."),
        tf("Risqulov taklifini Lenin ma'qullagan.", "F", "Qarshi chiqqan."),
        tf("NEP bozor savdosiga yo'l ochgan.", "T", "1921-yildan."),
        tf("Ocharchilik paytida Turkistondan g'alla olib chiqilmagan.", "F", "4,4 million pud jo'natilgan."),
        mcq("Musulmonlar byurosi raisi kim edi?", ["Turor Risqulov", "Kobozev", "Frunze", "Tobolin"], "1919-yil martdan."),
        mcq("NEP nima?", ["Yangi iqtisodiy siyosat", "Harbiy ittifoq", "Partiya", "Besh yillik reja"], "Oziq-ovqat solig'i joriy qilingan."),
        mcq("Yer-suv islohotining birinchi bosqichi qachon bo'lgan?", ["1921–1922", "1917–1918", "1925–1929", "1930–1933"], "Turkiston ASSRda."),
        mcq("\"Harbiy kommunizm\"ning belgisi qaysi?", ["Hosilni tortib olish", "Erkin savdo", "Xususiy zavodlar", "Past soliq"], "1918–1920-yillar."),
    ], terms=[
        ("Razvyorstka", "dehqon hosilini majburiy tortib olish"),
        ("NEP", "1921-yildan boshlangan yangi iqtisodiy siyosat"),
        ("Pud", "16,38 kg ga teng og'irlik o'lchovi"),
    ], dates=[
        ("1918-yil 30-aprel", "Turkiston ASSR tuzildi"),
        ("1919-yil mart", "Musulmonlar byurosi"),
        ("1921-yil", "NEP boshlandi"),
    ], people=[("Turor Risqulov", "milliy kommunistlar yetakchisi")]),

    topic(5, "Turkiston ASSRda sovet hokimiyatiga qarshi qurolli harakatlar", TEXT[5], [
        tf("Harakat Qo'qon fojiasidan keyin boshlangan.", "T", "1918-yil fevral oxirida."),
        tf("\"Bosmachi\" so'zini istiqlolchilar o'zlariga bergan.", "F", "Sovet hokimiyati haqorat uchun ishlatgan."),
        tf("Madaminbek 1920-yilda o'ldirilgan.", "T", "May oyida."),
        tf("Harakatda faqat boylar qatnashgan.", "F", "Asosan dehqon va hunarmandlar."),
        mcq("Farg'ona muvaqqat hukumatini kim tuzdi?", ["Madaminbek", "Kichik Ergash", "Bahrombek", "Ochilbek"], "1919-yil oktabrda."),
        mcq("Madaminbekdan keyin kim bosh bo'ldi?", ["Shermuhammadbek", "Ibrohimbek", "Junaidxon", "Anvar posho"], "1920-yil mayidan."),
        mcq("Samarqand viloyati qo'rboshisi kim?", ["Bahrombek", "Katta Ergash", "Madaminbek", "Islom Polvon"], "Ochilbek ham."),
        mcq("Birinchi davr qachon tugadi?", ["1924-yil", "1920-yil", "1918-yil", "1935-yil"], "Ikkinchi davr 1935-yilgacha."),
    ], terms=[
        ("Istiqlolchi", "mustaqillik uchun kurashchi"),
        ("Qo'rboshi", "qurolli guruh rahbari"),
        ("Qamal", "shaharni o'rab olib turish"),
    ], dates=[
        ("1918-yil fevral", "harakat boshlandi"),
        ("1920-yil 6-mart", "Madaminbekning yarash bitimi"),
        ("1924-yil", "birinchi davr tugadi"),
    ], people=[
        ("Katta Ergash", "Farg'ona qo'rboshisi"),
        ("Madaminbek", "harakatning yirik sarkardasi"),
        ("Shermuhammadbek", "harakatning keyingi rahbari"),
    ]),

    topic(6, "Buxoro amirligining ag'darilishi. BXSRning tashkil topishi va faoliyati", TEXT[6], [
        tf("Kolesov Buxoroni egallay olgan.", "F", "Chekinishga majbur bo'lgan."),
        tf("Buxoro 1920-yil 2-sentabrda egallangan.", "T", "Qizil armiya tomonidan."),
        tf("BXSR hukumatini Fayzulla Xo'jayev boshqargan.", "T", "Nozirlar sho'rosi raisi."),
        tf("Amir islohot farmonini oxirigacha bajargan.", "F", "Bir haftada bekor qilgan."),
        mcq("Buxoroga hujumga kim qo'mondonlik qildi?", ["Frunze", "Kolesov", "Kuropatkin", "Anvar posho"], "1920-yil avgust."),
        mcq("Qiziltepa bitimi qachon tuzilgan?", ["1918-yil 25-mart", "1917-yil 7-aprel", "1920-yil 2-sentabr", "1921-yil 23-sentabr"], "Kolesov voqeasidan so'ng."),
        mcq("Buxoroning oxirgi amiri kim?", ["Sayid Olimxon", "Muzaffar", "Abdulahadxon", "Asfandiyorxon"], "1920-yilda ag'darilgan."),
        mcq("BXSR konstitutsiyasi qachon qabul qilindi?", ["1921-yil", "1918-yil", "1924-yil", "1917-yil"], "Ikkinchi qurultoyda."),
    ], terms=[
        ("Yosh buxoroliklar", "Buxorodagi islohotchilar partiyasi"),
        ("Nozir", "vazir"),
        ("Tovon", "zarar uchun to'lov"),
    ], dates=[
        ("1918-yil mart", "Kolesov voqeasi"),
        ("1920-yil 2-sentabr", "amirlik ag'darildi"),
        ("1920-yil 6–8-oktabr", "BXSR tuzildi"),
    ], people=[
        ("Sayid Olimxon", "Buxoroning oxirgi amiri"),
        ("Fayzulla Xo'jayev", "BXSR hukumati raisi"),
        ("Abdurauf Fitrat", "olim, yozuvchi, vazir"),
    ]),

    topic(7, "Xiva xonligining ag'darilishi. XXSRning tuzilishi va islohotlar", TEXT[7], [
        tf("Taxta shartnomasida Xiva mustaqilligi tan olingan.", "T", "1919-yil aprelda."),
        tf("XXSR 1918-yilda tuzilgan.", "F", "1920-yil aprelda."),
        tf("Polvonniyoz Yusupov hukumatga rais bo'lgan.", "T", "Yosh xivaliklar rahbari."),
        tf("Sovet Rossiyasi Xorazm ishlariga aralashmagan.", "F", "Hukumatlarni almashtirib turgan."),
        mcq("Xiva qachon egallandi?", ["1920-yil 1-fevral", "1920-yil 2-sentabr", "1919-yil 9-aprel", "1921-yil 6-mart"], "Qizil armiya tomonidan."),
        mcq("Xivaning oxirgi xoni kim?", ["Said Abdullaxon", "Asfandiyorxon", "Junaidxon", "Feruz"], "Taxtdan voz kechgan."),
        mcq("1918-yilda qo'shin qo'mondoni kim edi?", ["Junaidxon", "Bobooxun Salimov", "Yusupov", "Frunze"], "Turkman sardori."),
        mcq("Xivada 1921-yilda nima ochildi?", ["Xalq dorilfununi", "Temiryo'l", "Aeroport", "Bank"], "Madaniy hayotdagi voqea."),
    ], terms=[
        ("Yosh xivaliklar", "Xivadagi islohotchilar partiyasi"),
        ("Dorilfunun", "universitet"),
        ("Manifest", "hukmdorning xalqqa tantanali murojaati"),
    ], dates=[
        ("1917-yil 5-aprel", "islohot manifesti"),
        ("1920-yil 1-fevral", "Xiva egallandi"),
        ("1920-yil 26–30-aprel", "XXSR tuzildi"),
    ], people=[
        ("Asfandiyorxon", "Xiva xoni, 1910–1918"),
        ("Junaidxon", "turkman sarkardasi"),
        ("Polvonniyoz Yusupov", "XXSR hukumati raisi"),
    ]),

    topic(8, "BXSR va XXSRda qizil armiyaga qarshi kurash", TEXT[8], [
        tf("Anvar posho 1922-yilda halok bo'lgan.", "T", "Baljuvon yaqinida."),
        tf("Ibrohimbek Xorazmda kurashgan.", "F", "Sharqiy Buxoroda."),
        tf("Harakatning yagona umumiy markazi bo'lgan.", "F", "Yo'qligi zaiflik edi."),
        tf("Amir Olimxon Afg'onistonga ketgan.", "T", "1921-yil martda."),
        mcq("G'arbiy Buxoroda harakatni kim boshqargan?", ["Mulla Abdulqahhor", "Junaidxon", "Madaminbek", "Bahrombek"], "1924-yilda halok bo'lgan."),
        mcq("\"Baljuvon\" marsiyasi muallifi kim?", ["Cho'lpon", "Fitrat", "Oybek", "Qodiriy"], "Anvar posho xotirasiga."),
        mcq("Xorazmdagi harakat rahbari kim?", ["Junaidxon", "Ibrohimbek", "Usmon Xo'ja", "Anvar posho"], "15 ming jangchisi bo'lgan."),
        mcq("Istiqlolchilik harakati qachon to'liq tugadi?", ["1935-yil", "1924-yil", "1920-yil", "1941-yil"], "Ikkinchi davr oxiri."),
    ], terms=[
        ("Marsiya", "o'lim munosabati bilan yozilgan she'r"),
        ("Sharqiy Buxoro", "hozirgi Janubiy Tojikiston va Surxon hududi"),
        ("Muhojir", "o'z yurtidan ketishga majbur bo'lgan kishi"),
    ], dates=[
        ("1921-yil oktabr", "Anvar posho Buxoroga keldi"),
        ("1922-yil avgust", "Anvar posho halok bo'ldi"),
        ("1924-yil", "Mulla Abdulqahhor halok bo'ldi"),
    ], people=[
        ("Mulla Abdulqahhor", "G'arbiy Buxoro qo'rboshisi"),
        ("Ibrohimbek", "Sharqiy Buxoro qo'rboshisi"),
        ("Anvar posho", "sobiq turk harbiy vaziri"),
    ]),

    topic(9, "O'rta Osiyo respublikalarida o'tkazilgan milliy-hududiy chegaralanish va uning oqibatlari", TEXT[9], [
        tf("Chegaralanish 1924-yilda o'tkazilgan.", "T", "27-oktabrda tasdiqlangan."),
        tf("Tojikiston avvaliga O'zbekiston tarkibida bo'lgan.", "T", "Avtonom respublika sifatida."),
        tf("Xorazm rahbarlari chegaralanishni birinchi bo'lib taklif qilgan.", "F", "Qo'shmaslikni so'ragan."),
        tf("Chegaralarda sug'orish tizimi to'liq hisobga olingan.", "F", "Yetarli hisobga olinmagan."),
        mcq("Muvaqqat inqilobiy qo'mita raisi kim?", ["Fayzulla Xo'jayev", "Akmal Ikromov", "Risqulov", "Rudzutak"], "1924-yil 31-oktabr."),
        mcq("Qoraqalpog'iston 1924-yilda qaysi respublikaga qaradi?", ["Qozog'istonga", "O'zbekistonga", "Turkmanistonga", "Tojikistonga"], "1936-yildan O'zbekistonda."),
        mcq("Turkistonni bo'lishga kim qarshi edi?", ["Sultonbek Xo'janov", "Stalin", "Rudzutak", "Kalinin"], "Risqulov ham."),
        mcq("Siyosiy byuro qarori qachon qabul qilindi?", ["1924-yil 12-iyun", "1925-yil 13-fevral", "1920-yil 10-mart", "1922-yil 30-dekabr"], "Stalin taklifi bilan."),
    ], terms=[
        ("Milliy-hududiy chegaralanish", "hududni millatlar bo'yicha respublikalarga bo'lish"),
        ("Ittifoqdosh respublika", "SSSR tarkibiga bevosita kirgan respublika"),
        ("Avtonom respublika", "ittifoqdosh respublika ichidagi muxtor tuzilma"),
    ], dates=[
        ("1924-yil 12-iyun", "Siyosiy byuro qarori"),
        ("1924-yil 27-oktabr", "chegaralanish tasdiqlandi"),
        ("1924-yil 31-oktabr", "Muvaqqat inqilobiy qo'mita"),
    ], people=[
        ("Fayzulla Xo'jayev", "O'zbekiston davlat arbobi"),
        ("Sultonbek Xo'janov", "yagona Turkiston tarafdori"),
    ]),
]
