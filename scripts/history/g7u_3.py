"""7-sinf «O'zbekiston tarixi» (2022) — 12–17-mavzular. Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "IV–VII asrlar"

TEXT = {
    12: [
        "## Hokimliklar va xoqonlik",
        "V–VII asrlarda Turk xoqonligi hududida 15 dan ortiq mustaqil hokimlik tashkil topdi. Dastlab xoqonlik mahalliy boshqaruvga katta o'zgarish kiritmagan, chunki unda ko'plab mahalliy turkiylar ishtirok etgan. Xoqonlik ikkiga bo'lingach, G'arbiy Turk xoqonligi markaz bilan mahalliy boshqaruvni muvofiqlashtirishga e'tibor berdi. Mahalliy sulolalarni saqlab qolishdan maqsad o'troq o'lkalarda barqarorlikni ta'minlash, iqtisodiy rivojni to'xtatmaslik va ularga harbiy ko'mak berish edi; ko'plab mahalliy hukmdorlar xoqonlar bilan qarindoshlik aloqalarini o'rnatgan.",
        "## Toxariston",
        "Toxaristonda 27 ta tog' va tog'oldi viloyatidan iborat mustaqil hokimliklar bo'lib, poytaxti Balx edi. Bu tarixiy viloyat hozirgi Janubiy O'zbekiston, Janubiy Tojikiston va Shimoliy Afg'onistonni qamrab, shimolda Hisor tog'lari, janubda Hindiqush, g'arbda Murg'ob va Xerirud vodiysi, sharqda Pomir bilan chegaralangan. Aholi asosan o'troq dehqonchilik bilan shug'ullangan, qurolsozlik, shishasozlik va to'qimachilik yuksalgan. Toxariston Hindiston, Yaqin va Uzoq Sharq bilan savdo qilgan, ichki savdoda o'z chaqa tangalari yurgan.",
        "## Sug'd",
        "Mustaqil hokimliklarning eng yirigi Sug'd ixshidlari edi. Samarqand, Buxoro va Kesh viloyatining o'n bitta yirik mulki birlashgan bo'lib, har birining o'z hokimi, chokarlari va mis puli bor edi. Sug'diylar dehqonchilik va bog'dorchilik bilan shug'ullangan, hisori qo'ylari va tulporlari mashhur bo'lgan. Samarqandni poytaxt qilgan Sug'd Qang' davlati tanazzulidan keyin mustaqil bo'lgan. Sug'dda davlatni yirik dehqon, savdogar va amaldorlardan iborat Oqsoqollar Kengashi boshqargan; u ixshid hokimiyatini cheklagan va ixshid unga hisob bergan. Xoqon To'n yabg'u (618–630) islohotlari bu tartibni o'zgartirmay, tudun va tarxonlar orqali mustahkamladi.",
        "## Farg'ona",
        "Farg'ona hukmdorlari ham ixshid deb atalgan. Yerlari hosildor bo'lib, aholi paxta va sholi ekkan. Koson, Axsikat (Xushkat) va Quva (Qubo) kabi shaharlarda hunarmandchilik rivojlangan, qo'shni mamlakatlarga bo'yoq, rangli shisha buyumlar va dori-darmon chiqarilgan. Vodiyda chorvadorlar ham yashagan; Qurama va Qoramozor tog'lari yonbag'irlarida yilqichilik qilingan, Farg'ona tulporlarining dong'i jahonga ketgan.",
        "## Choch",
        "Choch (Toshkent vohasi) Chirchiq va Ohangaron havzalarida, dehqonlar va ko'chmanchi chorvadorlar yerlari kesishgan joyda, Ipak yo'lining shimoli-sharqiy yo'nalishida joylashgan. VI–VIII asr boshlarida vohada manzilgohlar soni keskin oshdi. VI asr ikkinchi yarmidan Chochda Turk xoqonligi hukmronligi o'rnatilib, turkiylar yetakchi kuchga aylandi; xoqon hokim etib Tegin Tyanchjini tayinladi va Teginlar sulolasi Xitoy bilan diplomatik aloqa o'rnatdi. To'n yabg'u qarorgohini Choch yaqinidagi Mingbuloqqa ko'chirgan. Turkiy hukmdorlar davlat ishlarida sug'd til va yozuvidan foydalanib, tangalarni ham sug'd yozuvida zarb qilgan — fanda ular turk-sug'd tangalari deyiladi. Arab alifbosida \"ch\" harfi bo'lmagani uchun arablar Chochni \"Shosh\" deb atagan.",
        "## Shahar va qishloqlar",
        "Chochdan Lashkarak kumushi, Tunkat va To'qkat metali, moviy feruza chetga chiqarilgan. Bu davrda ziroatkor yerlar kengayib, tog'oldi yerlariga suv chiqarildi. Qishloqlarda ko'shk, qasr, qo'rg'on deb atalgan istehkomli turar joylar qurildi; ular mudofaa inshooti, chokarlar yig'iladigan joy, ma'muriy markaz va ombor vazifasini bajargan. O'rta asr shaharlari ko'handiz, shahriston va rabod degan uch qismdan iborat bo'lib, har biri alohida devor bilan o'ralgan, devor bo'ylab oqqan anhor xandaq vazifasini o'tagan. X asr arab mualliflariga ko'ra, birgina Binkat (Toshkent)ning yigirma ikkita darvozasi bo'lgan.",
    ],
    14: [
        "## \"Turon\" atamasi",
        "\"Turon\" atamasi dastlab \"Avesto\"da tilga olingan. VI asrda O'rta Osiyo Turk xoqonligiga o'tgach, bu nom turklarga nisbatan ishlatiladigan bo'ldi. \"Turon\" yoki \"Turkiston\" deganda Amudaryo va Sirdaryodan shimolda, sharqda Buyuk Xitoy devorigacha bo'lgan turkiylar mamlakatlari tushunilgan. Ibn Arabshoh yozishicha, Jayhundan sharqdagi yerlar Turon, g'arbdagilar Eron deb atalgan.",
        "## Turkiylar — mohir jangchilar",
        "Jahon harbiy san'ati tarixida turkiy xalqlar alohida o'rin tutadi. Arab adibi Johiz \"Manoqib al-atrok\" asarida forslar davlat boshqaruvida, xitoyliklar hunarmandchilikda, yunonlar ilm-fanda, turklar esa harbiy ishda ustun ekanini yozgan. Turkiyalik olim Usmon Turon fikricha, turkiylar otdan birinchi bo'lib jang vositasi sifatida foydalangan, egar-jabduq, uzangi va tizginni kashf etgan, qo'shin bilan birga ko'chma hammom va kasalxonalarni olib yurgan.",
        "## Eftaliylar va xoqonlik qo'shini",
        "Eftaliylar qo'shinining aksariyati otliqlardan iborat bo'lib, jangda asosan gurzi, shuningdek kamon va shamshir ishlatilgan. Turk xoqonligi davrida harbiy san'at yanada rivojlandi. Ibodatxonalar qoshidagi ta'lim dargohlarida yigitlarga otda yurish, qilichbozlik, kamondan o'q otish, gurzi ishlatish, kurash va palaxmon otish o'rgatilgan, qizlarda ham chavandozlik va kamonbozlik ko'nikmalari shakllantirilgan. Sug'diyona, Toxariston, Farg'ona, Xorazm va Choch kabi hokimliklarning ham o'z qo'shini bor edi.",
        "## Qurol va tuzilma",
        "Xoqonlik qo'shini asosan otliqlar va qisman piyodalardan iborat edi. Jangchilar sovut kiyib, qalqon, uzun ingichka nayza, jangovar bolta va kamon bilan qurollangan; bu davrda qilich, dudama va uzun og'ir qilich — palash paydo bo'lgan. Har bir otliq o'zi bilan kamida ikki-uchta ot olib yurib, charchaganini almashtirgan, ot ham zirhli abzal bilan himoyalangan. Qo'shin o'nlik, yuzlik, minglik va o'n minglik — tumanlarga bo'lingan. Har bir tumanning tug'i bo'lib, uzun nayzaga bo'ri yoki boshqa hayvonning zarhal boshi va ot yoli o'rnatilgan. Turkiy suvoriylar kashf etgan uzangi otliqqa egarda mahkam o'tirish va og'ir aslaha bilan jang qilish imkonini bergan.",
        "## Jang usullari va mudofaa",
        "Turk jangchilari qat'iy intizomga bo'ysungan, hujumni kutilmaganda boshlagan, yolg'ondan chekinish usulini keng qo'llagan, himoyada aylana tuzilishda turgan va dushman kuchlarini bo'laklarga ajratib yenggan. Xitoylik sayyoh Samarqand jangchilarini jasur, o'limdan qo'rqmaydigan va barcha qurollarni mohirona ishlatadigan deb ta'riflagan. Sug'd jangchilarining asosiy ustunligi ikki tomoni o'tkir qilich bo'lgan, temir dubulg'a yelkapo'sh bilan birga yasalgan. Xorazm, Sug'd va Toxaristondagi dehqon qo'rg'onlarining burjli devorlari va o'q otish uchun shinaklari, kirish ro'parasida qo'riqlov minorasi bo'lgan. Suvli xandaqdan faqat ko'tarma ko'prik orqali o'tilgan, himoyachilar devordan tosh, qaynoq suv, nayza va o'q yog'dirgan.",
    ],
    16: [
        "## Ta'lim manbalari",
        "Yurtimizda ta'lim tarixi uzoq jarayon bo'lib, yozuv paydo bo'lgach jadallashgan. Tosh bitiklar, teri, sopol, yog'och va keyinchalik qog'ozga yozilgan ma'lumotlar ta'lim tarixining manbalaridir. Eng qadimgi yozma manba \"Avesto\"da diniy bilimlar bilan birga dunyoviy bilimlar, tarixiy voqealar va ma'naviy qarashlar jamlangan. Xorazmdagi Jonbosqal'a va Tuproqqal'adan topilgan ibodatxona xonalaridan teri va yog'ochga yozilgan hujjatlar va haykalchalar chiqqan; bu ibodatxona yonida ta'lim maskanlari va ma'muriy idoralar bo'lganini ko'rsatadi. Xorazmda o'g'il bolalarga o'qish, yozish, hisob bilan birga geografiya, zoologiya, botanika, astronomiya, muhandislik, tibbiyot va me'morchilik o'rgatilgan.",
        "## Ibodatxona maktablari",
        "Tangrichilik, zardushtiylik, buddaviylik, xristianlik kabi dinlar ibodatxonalarida maxsus maktablar bo'lib, din asoslari va savod o'rgatilgan. Buddaviylarning o'quv maskanlari — viharalarda rohiblar tayyorlangan, asosiy fan Daxarma, ya'ni diniy qonun-qoidalar edi. Ossuriya quvg'inlaridan qochgan yahudiylar Eron, Samarqand va Buxoroga ko'chib kelib, ibodatxonalari qoshida maktablar ochgan. V asrda Samarqand va Buxoroda xristianlik tarqalib, ibodatxonalarda maktablar tashkil etilgan; Sug'ddagi nestorianlar jamoalarining hujjatlari sug'd tilida yozilgan. Savdo yo'llarida eng qimmatbaho tovar yozuv materiallari va kitoblar hisoblangan.",
        "## Turkiy yozuv",
        "Turk xoqonligida o'ziga xos yozuv bor edi: turkiy run (ko'kturk) xati bir-biriga tutashmaydigan 38–40 harfdan iborat bo'lib, toshga va yog'ochga o'yib yozishga qulay edi. Kultegin va Bilga xoqon bitiklari singari ko'kturk yozuvlari Oltoy va Sharqiy Turkistondan tashqari Yettisuv, Farg'ona va Zarafshon vodiylaridagi qabrtoshlar, sopol va metall buyumlar, yog'och va tangalarda saqlangan. VIII asrga oid To'nyuquq bitiktoshida turk xalqining birlashishi va O'tukanga joylashishi hikoya qilinadi.",
        "## San'at",
        "Surxon vohasidagi Bolaliktepa, Zarafshon vodiysidagi Panjikent, Varaxsha va Afrosiyob, Farg'onadagi Quva xarobalaridan topilgan devoriy suratlar, haykallar va ganch naqshlar o'sha davr san'atining yuksak namunalaridir. Ular odamlarning hayoti, e'tiqodi va turmushi haqida hikoya qiladi. Haykaltaroshlikka buddaviylik ayniqsa kuchli ta'sir ko'rsatgan. Mug' tog'i va Afrosiyobdan sug'd yozuvlari ham topilgan.",
        "## Kiyim-kechak",
        "To'qimachilik yuqori darajaga yetgan: tog'li hududlarda jun, vodiylarda ipak va ip matolar ishlatilgan, zar qo'shib to'qilgan matolar ham bo'lgan. Naqshlarda asosan qizil, sariq, yashil, oq va qora ranglar qo'llangan, \"zandanachi\" kabi ko'k ipak matolar ishlab chiqarilgan. Erkaklar kiyimi otda yurishga qulay — kalta kaftan, ko'ylak va baland qo'njli etiklardan iborat edi. Ayollar ko'ylak, kaftan, yopinchiq, shleyfli uzun ko'ylak, kofta, yubka va po'stin kiygan; ustki kiyimlar tizzagacha bo'lib, yoqa va etak boshqa rangli hoshiya bilan bezatilgan. Erkak va ayollar zirak, bilaguzuk, marjon va kamar taqqan — taqinchoqlar ijtimoiy mavqeni ko'rsatgan. Toxaristonda faqat xizmatchilar belbog' taqqan, aslzoda ayollar belini bog'lamagan.",
    ],
}

TOPICS = [
    topic(12, "Mahalliy hokimliklarning tashkil topishi", TEXT[12], [
        tf("Toxariston poytaxti Balx bo'lgan.", "T", "Shunday."),
        tf("Sug'dda ixshid hech kimga hisob bermagan.", "F", "Ixshid Oqsoqollar Kengashi oldida hisob bergan."),
        tf("Arablar Chochni \"Shosh\" deb atagan.", "T", "Arab alifbosida \"ch\" harfi yo'q edi."),
        tf("Toxaristonda 100 ming aholi yashagan.", "N", "Aholi soni aytilmagan."),
        mcq("Sug'dda oliy boshqaruv organi qaysi edi?", ["Oqsoqollar Kengashi", "Qurultoy", "Divon", "Senat"], "Oqsoqollar Kengashi ixshid hokimiyatini cheklagan."),
        mcq("Toxaristonda nechta mustaqil hokimlik bo'lgan?", ["27", "11", "15", "7"], "27 ta tog' va tog'oldi viloyati."),
        mcq("O'rta asr shahrining uch qismi qaysi?", ["Ko'handiz, shahriston, rabod", "Ark, bozor, masjid", "Qasr, qo'rg'on, ko'shk", "Darvoza, devor, xandaq"], "Ko'handiz, shahriston va rabod."),
        mcq("Chochga xoqon tomonidan tayinlangan hokim kim?", ["Tegin Tyanchji", "Sheri Kishvar", "Abruy", "Kidar"], "Tegin Tyanchji; Teginlar sulolasi boshqargan."),
    ], terms=[
        ("Oqsoqollar Kengashi", "Sug'dda ixshid hokimiyatini cheklagan oliy organ"),
        ("Ko'handiz", "shahar arki"),
        ("Shahriston", "shaharning asosiy qismi"),
        ("Rabod", "shahar tashqarisidagi hunarmand va savdo qismi"),
        ("Tarxon", "xoqonlik amaldori"),
    ], dates=[
        ("618–630", "To'n yabg'u hukmronligi"),
        ("VI asr 2-yarmi", "Chochda Turk xoqonligi hukmronligi o'rnatildi"),
    ], people=[
        ("Tegin Tyanchji", "Choch hokimi"),
        ("To'n yabg'u", "G'arbiy Turk xoqoni"),
    ]),

    topic(14, "Turon xalqlarining harbiy san'ati", TEXT[14], [
        tf("\"Turon\" atamasi dastlab \"Avesto\"da tilga olingan.", "T", "Shunday."),
        tf("Eftaliylar jangda asosan nayzadan foydalangan.", "F", "Eftaliylar asosan gurzi ishlatgan."),
        tf("Qizlarga ham chavandozlik va kamonbozlik o'rgatilgan.", "T", "Shunday."),
        tf("Turk xoqonligi qo'shinida 200 ming askar bo'lgan.", "N", "Qo'shin soni aytilmagan."),
        mcq("\"Manoqib al-atrok\" asari muallifi kim?", ["Johiz", "Ibn Arabshoh", "Usmon Turon", "Narshaxiy"], "Arab adibi Johiz."),
        mcq("Uzun va og'ir qilich qanday atalgan?", ["Palash", "Dudama", "Gurzi", "Palaxmon"], "Palash."),
        mcq("O'n minglik qo'shin bo'linmasi qanday atalgan?", ["Tuman", "Yuzlik", "Shod", "Tug'"], "Tuman."),
        mcq("Turkiy suvoriylar kashf etgan, otda mahkam o'tirishga imkon bergan anjom qaysi?", ["Uzangi", "Qalqon", "Dubulg'a", "Sovut"], "Uzangi."),
    ], terms=[
        ("Gurzi", "boshi og'ir zarb quroli"),
        ("Palash", "uzun va og'ir qilich"),
        ("Tug'", "tuman nishoni"),
        ("Shinak", "devordagi o'q otish tuynugi"),
    ], people=[
        ("Johiz", "arab adibi, \"Manoqib al-atrok\" muallifi"),
        ("Usmon Turon", "turkiyalik olim"),
        ("Ibn Arabshoh", "tarixchi"),
    ]),

    topic(16, "VI–VII asrlarda Turon xalqlari madaniy hayoti", TEXT[16], [
        tf("Xorazmda o'g'il bolalarga astronomiya va tibbiyot ham o'rgatilgan.", "T", "Shunday."),
        tf("Turkiy run xati 25 harfdan iborat bo'lgan.", "F", "U 38–40 harfdan iborat edi; 25 harf — eftaliylar alifbosi."),
        tf("Haykaltaroshlikka buddaviylik kuchli ta'sir ko'rsatgan.", "T", "Shunday."),
        tf("Varaxsha devoriy suratlari 1950-yilda topilgan.", "N", "Topilgan yili aytilmagan."),
        mcq("Buddaviylarning o'quv maskanlari qanday atalgan?", ["Viharalar", "Madrasalar", "Mobadxonalar", "Rabodlar"], "Viharalar."),
        mcq("Ko'k rangli ipak mato qanday atalgan?", ["Zandanachi", "Palash", "Kaftan", "Shleyf"], "Zandanachi."),
        mcq("Sug'ddagi nestorianlar hujjatlari qaysi tilda yozilgan?", ["Sug'd", "Turkiy", "Arab", "Yunon"], "Sug'd tilida."),
        mcq("VIII asrga oid bitiktosh qaysi?", ["To'nyuquq bitiktoshi", "Behustun yozuvi", "Avesto", "Shohnoma"], "To'nyuquq bitiktoshi."),
    ], terms=[
        ("Vihara", "buddaviylik o'quv maskani"),
        ("Daxarma", "buddaviylikdagi diniy qonun-qoidalar"),
        ("Ko'kturk (run) yozuvi", "38–40 harfli turkiy yozuv"),
        ("Zandanachi", "ko'k rangli ipak mato"),
    ], dates=[
        ("V asr", "Samarqand va Buxoroda xristianlik tarqaldi"),
        ("VIII asr", "To'nyuquq bitiktoshi"),
    ], people=[
        ("To'nyuquq", "turk sarkardasi, bitiktosh egasi"),
    ]),
]
