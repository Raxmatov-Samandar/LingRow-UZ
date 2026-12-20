"""7-sinf «Jahon tarixi» (2017) — IV bob, 22–27-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Kresida inglizlar son jihatidan ustun emas, kam bo'lgan (darslikda teskarisi).
- Janna d'Ark 1429-yilda taxminan 17 yoshda edi (darslikda 16).
- «Qizil va oq gullar» urushida aholining 1/4 qismi qirilgani — mubolag'a, kiritilmadi.
- 1453-yilda tinchlik shartnomasi tuzilmagan, janglar Kastilyon jangidan keyin to'xtagan.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. Yevropada markazlashgan davlatlarning tashkil topishi"

TEXT = {
    22: [
        "## Zaif qirol",
        "XI asrda Fransiya o'nlab mustaqil yerlarga bo'lingan edi. Qirolning o'z yeri domen deb atalgan. U faqat Parij va Orlean atrofida edi. Normandiya yoki Burgundiya gersoglarining yeri qirolnikidan katta edi.",
        "## Tartib o'rnatish",
        "Qirol Lyudovik VI o'z domenidagi itoatsiz baronlarni yengdi va qal'alarini buzdirdi. U o'g'lini Akvitaniya merosxo'riga uylantirib, qirollik yerini kengaytirdi.",
        "## Xo'jalikning o'sishi",
        "XII asrdan hunarmandchilik va savdo rivojlandi. Dehqonlar soliqning bir qismini pul bilan to'ladi. Har viloyat bitta ishga ixtisoslashdi. Normandiya temir va tuz, Burgundiya vino, Flandriya jun mato yetkazgan. Savdo viloyatlarni bir-biriga bog'ladi. Parij mamlakatning eng katta savdo markazi bo'ldi.",
        "## Kimlar birlashishni istagan?",
        "Shaharliklar kuchli qirolni qo'llagan, chunki feodallar savdoga xalal bergan. Kichik feodallar ham qirolga suyangan. Faqat yirik feodallar bunga qarshi edi. Qirol Filipp II XIII asr boshida Normandiyani Angliya qirolidan tortib oldi. Keyin janubdagi Tuluza ham qo'shildi. Qirol mamlakatdagi eng kuchli yer egasiga aylandi.",
        "## Lyudovik IX islohotlari",
        "Lyudovik IX o'z yerlarida feodallarning o'zaro urushini taqiqladi. Qirol kengashi, oliy sud va moliya idorasi ishlay boshladi. Qirol zarb qilgan tanga butun mamlakatda o'tadigan bo'ldi. Feodallarning o'nlab xil puli asta-sekin yo'qoldi. Savdo osonlashdi. Shu tariqa Fransiya markazlashgan davlatga aylana bordi.",
    ],
    23: [
        "## Filipp IV",
        "Filipp IV (1285–1314) Shampan va Lionni qirol yerlariga qo'shib oldi. U boy Flandriyani ham egallamoqchi bo'ldi. Urushga pul kerak edi. Shuning uchun qirol cherkovdan ham soliq talab qildi.",
        "## Papa bilan nizo",
        "Papa Bonifatsiy VIII ruhoniylarga qirolga soliq to'lashni taqiqladi. U Filippni cherkovdan chiqarish bilan qo'rqitdi. Qirol esa xalqdan yordam izladi.",
        "## General shtatlar",
        "1302-yilda Filipp IV uch toifa vakillarini yig'di. Birinchi toifa ruhoniylar, ikkinchisi dvoryanlar, uchinchisi boy shaharliklar edi. Bu yig'in General shtatlar deb ataldi. Dastlabki ikki toifa soliq to'lamagan. Yig'in qirolni qo'lladi. Keyin qirollar yangi soliqlar uchun ham uni chaqirgan. Toifalar yig'iniga tayangan qirol hokimiyati toifaviy monarxiya deyiladi.",
        "## Avinon tutqunligi",
        "Filipp papa ustidan g'alaba qozondi. Yangi papa fransuz bo'ldi. Papa qarorgohi Rimdan Avinon shahriga ko'chdi. 1309–1377-yillarda papalar o'sha yerda yashadi. Ular Fransiya qirolining ta'siri ostida edi. Bu davr \"papalarning Avinon tutqunligi\" deb ataladi.",
        "## Tampliyerlar ishi",
        "Tampliyerlar ordeni juda boy edi. Filipp IV ularning mulkiga ko'z tikdi. 1307-yilda orden a'zolari hibsga olindi. Ularni qiynab, yolg'on aybnomalarni tan oldirishdi. Ko'plari gulxanda yoqildi. 1314-yilda buyuk magistr ham qatl etildi. Boyliklarining bir qismi qirol xazinasiga tushdi.",
    ],
    24: [
        "## Urush sabablari",
        "Yuz yillik urush Angliya va Fransiya o'rtasida 1337–1453-yillarda bo'ldi. Fransiyada Kapetinglar sulolasi tugab, taxtga Valualar keldi. Ingliz qiroli Eduard III esa Filipp IV ning nabirasi edi. U taxtni o'ziga talab qildi. Ikki davlat Akvitaniya va boy Flandriya uchun ham kurashgan.",
        "## Kresi jangi",
        "Inglizlar 1340-yilda fransuz flotini yengdi. 1346-yilda Kresi yonida katta jang bo'ldi. Inglizlar kam edi, lekin intizomli edi. Ularning dehqon kamonchilari uzoqqa otgan. Fransuz ritsarlari esa tartibsiz, har biri o'zicha jang qilgan. Fransiya yengildi.",
        "## Puate jangi",
        "1356-yilda Puate yonida fransuz qo'shini ingliz shahzodasini qurshab oldi. Shahzoda sulh so'radi, qirol rad etdi. Jangda fransuzlar yana yengildi. Qirol Ioann II va uning o'g'li asir tushdi.",
        "## Jakeriya",
        "Urush xarajatlari dehqonlar yelkasiga tushdi. Zodagonlar ularni kamsitib \"Sodda Jak\" deb atagan. 1358-yilda dehqonlar qo'zg'oldi. Shuning uchun qo'zg'olon Jakeriya deb ataladi. Unga Gilom Kal boshchilik qildi. Dehqonlar qasrlarni yoqdi va soliq daftarlarini yo'q qildi.",
        "## Qo'zg'olon natijasi",
        "Feodallar birlashib, qo'zg'olonni shafqatsiz bostirdi. Gilom Kal qo'lga olinib, qatl etildi. Lekin zodagonlar qattiq qo'rqib qoldi. Ular dehqonlarni pul evaziga qaramlikdan tezroq ozod qila boshladi. Qo'zg'olon mag'lub bo'lsa ham, dehqonlar hayotini o'zgartirdi.",
    ],
    25: [
        "## Karl V va yangi yo'qotishlar",
        "1360-yilgi sulhga ko'ra, Fransiyaning uchdan bir qismi inglizlarga o'tdi. Qirol Karl V qo'shinni isloh qildi va to'pchilar bo'linmasini tuzdi. Sarkarda Dyugeklan katta janglardan qochib, kichik hujumlar bilan yerlarni qaytardi. Lekin 1415-yilda Azenkurda fransuzlar yana yengildi. 1420-yilgi shartnomaga ko'ra, Fransiya taxti ingliz qiroli avlodiga o'tishi kerak edi.",
        "## Janna d'Ark",
        "Inglizlar Orleanni qamal qildi. Shunda dehqon qizi Janna d'Ark qirol merosxo'ri Karl huzuriga keldi. U taxminan 17 yoshda edi. Unga qo'shin berildi. 1429-yilda Janna Orleanni bir necha kunda qamaldan qutqardi. Xalq uni \"Orlean qizi\" deb atadi. Karl VII Reymsda toj kiydi.",
        "## Jannaning o'limi",
        "1430-yilda burgundlar Jannani asir olib, inglizlarga topshirdi. Qirol unga yordam bermadi. Cherkov sudi uni aybladi. 1431-yilda Janna Ruan shahrida gulxanda yoqildi.",
        "## Urushning tugashi",
        "Jannaning jasorati xalqni ruhlantirdi. Fransuzlar birin-ketin shaharlarni ozod qildi. 1453-yilda urush tugadi. Inglizlarda faqat Kale porti qoldi. Qirol doimiy qo'shin tuzdi va soliqlarni muntazam yig'a boshladi.",
        "## Mamlakatning birlashuvi",
        "Lyudovik XI (1461–1483) yirik feodallarga qarshi kurashdi. U Burgundiyaning bir qismini va Provansni qo'shib oldi. 1491-yilda Karl VIII Bretan merosxo'riga uylandi. Shu bilan Fransiya bitta kuchli qirol qo'lida birlashdi.",
    ],
    26: [
        "## Normandlar istilosi",
        "1066-yilda Normandiya gersogi Vilgelm Angliyaga bostirib kirdi. Gastings jangida uning otliq ritsarlari ingliz piyodalarini yengdi. Qirol Garold halok bo'ldi. Vilgelm I Angliya taxtini oldi.",
        "## Vilgelm siyosati",
        "U zodagonlarning yerini o'z ritsarlariga bo'lib berdi. Baronlarga yer turli joylardan berilgan. Shuning uchun ular qiroldan ajralib chiqolmagan. Hamma yer egasi to'g'ridan to'g'ri qirolga qasam ichgan. Mamlakatda ko'p qal'a qurildi. Eng mashhuri Londondagi Tauer.",
        "## Dahshatli sud kitobi",
        "1086-yilda butun mamlakatda yer, mol va aholi ro'yxatga olindi. Savollarga faqat rost javob berish kerak edi. Xalq bu ro'yxatni \"Dahshatli sud kitobi\" deb atadi. Har graflikda qirol vakili — sherif turgan. Xalq esa boylarga qarshi turgan Robin Gud haqida qo'shiqlar to'qigan.",
        "## Buyuk ozodlik xartiyasi",
        "Qirol Genrix II davrida baronlar urushga bormay, \"qalqon puli\" to'lashi mumkin bo'ldi. Qirol Ioann esa baronlarni talay boshladi. 1215-yilda baronlar isyon ko'tardi. London ularga darvozani ochdi. Qirol \"Buyuk ozodlik xartiyasi\"ga imzo chekdi. Unda 63 modda bor edi. Qirol endi odamlardan o'zboshimcha soliq ololmasdi va ularni sababsiz qamay olmasdi.",
        "## Parlament",
        "1265-yilda birinchi parlament yig'ildi. XIV asrda u ikki palataga bo'lindi. Lordlar palatasida zodagonlar va yepiskoplar, umumpalatada ritsarlar va shaharliklar o'tirgan. Parlament soliqlar va qonunlarni tasdiqlagan. Bu tashkilot Angliyada hozir ham ishlaydi.",
    ],
    27: [
        "## Og'ir soliqlar",
        "Yuz yillik urush Angliyani ham qiynadi. Hukumat jon boshiga soliq joriy qildi va 1380-yilda uni uch baravar oshirdi. Amaldorlar soliqni shafqatsiz yig'di. Voiz Jon Boll hamma odam teng ekanini aytib, xalqni uyg'otdi. Uni qamoqqa tashlashdi.",
        "## Uot Tayler qo'zg'oloni",
        "1381-yilda katta qo'zg'olon boshlandi. Dehqonlar Jon Bollni ozod qildi. Ularga tunukasoz Uot Tayler boshchilik qildi. Qo'zg'olonchilar Londonga kirdi. Yosh qirol Richard II ular bilan uchrashdi. U dehqonlar qaramligini bekor qilishga va'da berdi.",
        "## Qo'zg'olonning bostirilishi",
        "Ko'p dehqon uyiga qaytdi. Kambag'allar esa yana talab qo'ydi: cherkov yerlarini bo'lib berish va hammani teng qilish. Ikkinchi uchrashuvda Uot Tayler o'ldirildi. Qirol va'dasini buzdi, qo'shin dehqonlardan o'ch oldi. Shunga qaramay, XV asrda Angliyada qaramlik deyarli yo'qoldi.",
        "## Qizil va oq gullar",
        "1455–1485-yillarda ikki sulola taxt talashdi. Lankasterlar belgisi qizil gul, Yorklarniki oq gul bo'lgan. Shuning uchun urush \"Qizil va oq gullar urushi\" deb ataladi. Unda eski zodagonlarning ko'pi halok bo'ldi.",
        "## Tyudorlar",
        "1485-yilda Bosvort jangida Genrix Tyudor g'alaba qildi. U Genrix VII nomi bilan qirol bo'ldi (1485–1509). Yangi zodagonlar qirolga sodiq edi. Parlament ham uning qonun va soliqlarini tasdiqlagan. Qirol hokimiyati mustahkamlandi va mamlakatda tinchlik o'rnatildi.",
    ],
}

TOPICS = [
    topic(22, "Fransiyada markazlashgan davlatning tashkil topishi", TEXT[22], [
        tf("Domen — qirolning shaxsiy yeri.", "T", "Parij va Orlean atrofida edi."),
        tf("Yirik feodallar kuchli qirolni istagan.", "F", "Ular o'z mustaqilligini yo'qotishdan qo'rqqan."),
        tf("Normandiyani Filipp II qaytarib oldi.", "T", "XIII asr boshida."),
        tf("Lyudovik IX feodal urushlarini qo'llagan.", "F", "O'z yerlarida taqiqlagan."),
        mcq("Shaharliklar nega qirolni qo'llagan?", ["Feodallar savdoga xalal bergani uchun", "U rohib bo'lgani uchun", "Soliq olmagani uchun", "Urush istagani uchun"], "Ularga tartib kerak edi."),
        mcq("Flandriya nimaga ixtisoslashgan?", ["Jun matoga", "Vinoga", "Tuzga", "Otlarga"], "Savdo viloyatlarni bog'lagan."),
        mcq("Qirol tangasining foydasi nima?", ["Savdo osonlashdi", "Oltin yo'qoldi", "Shaharlar bo'shadi", "Cherkov boyidi"], "O'nlab xil pul yo'qoldi."),
        mcq("Qaysi yer janubda qo'shib olindi?", ["Tuluza", "Flandriya", "Normandiya", "Bretan"], "XIII asrda."),
    ], terms=[
        ("Domen", "hukmdorning shaxsiy yer-mulki"),
        ("Markazlashgan davlat", "bitta hokimiyatga bo'ysungan mamlakat"),
    ], dates=[("XIII asr boshi", "Normandiya qaytarildi")], people=[
        ("Filipp II", "Normandiyani qaytargan qirol"),
        ("Lyudovik IX", "islohotchi qirol"),
    ]),

    topic(23, "General shtatlar", TEXT[23], [
        tf("General shtatlar 1302-yilda chaqirildi.", "T", "Filipp IV davrida."),
        tf("Uchinchi toifa ruhoniylardan iborat edi.", "F", "Unga shaharliklar kirgan."),
        tf("Papalar 70 yilga yaqin Avinonda yashagan.", "T", "1309–1377-yillar."),
        tf("Filipp IV tampliyerlarni himoya qilgan.", "F", "Ularni hibsga olib, mulkini tortib olgan."),
        mcq("Qirol bilan qaysi papa nizolashdi?", ["Bonifatsiy VIII", "Urban II", "Lev III", "Grigoriy IX"], "Cherkov solig'i sabab bo'ldi."),
        mcq("Toifaviy monarxiya nima?", ["Toifalar yig'iniga tayangan qirol hokimiyati", "Qirolsiz davlat", "Papa boshqaruvi", "Harbiylar hokimiyati"], "Fransiyada XIV asrda shakllandi."),
        mcq("Filipp tampliyerlarni nega yo'q qildi?", ["Boyligi uchun", "Quddusni olgani uchun", "Kitob yozgani uchun", "Kambag'alligi uchun"], "Orden juda boy edi."),
        mcq("Soliq to'lagan toifa qaysi?", ["Uchinchi", "Birinchi", "Ikkinchi", "Hech qaysi"], "Ruhoniy va dvoryanlar to'lamagan."),
    ], terms=[
        ("General shtatlar", "Fransiyada uch toifa vakillari yig'ini"),
        ("Dvoryanlar", "imtiyozli zodagonlar"),
    ], dates=[
        ("1302-yil", "birinchi General shtatlar"),
        ("1309–1377-yillar", "papalarning Avinon tutqunligi"),
    ], people=[
        ("Filipp IV", "Fransiya qiroli"),
        ("Bonifatsiy VIII", "Rim papasi"),
    ]),

    topic(24, "Yuz yillik urushning boshlanishi va uning dastlabki davri", TEXT[24], [
        tf("Urush Angliya va Fransiya o'rtasida bo'lgan.", "T", "1337–1453-yillar."),
        tf("Kresida fransuzlar g'alaba qozondi.", "F", "Ingliz kamonchilari yengdi."),
        tf("Jakeriya — dehqonlar qo'zg'oloni.", "T", "1358-yilda."),
        tf("Eduard III Fransiya qiroli Filipp IV ning ukasi edi.", "F", "Nabirasi edi."),
        mcq("Puateda kim asir tushdi?", ["Fransiya qiroli Ioann II", "Eduard III", "Gilom Kal", "Papa"], "1356-yilda."),
        mcq("Jakeriyaga kim boshchilik qilgan?", ["Gilom Kal", "Uot Tayler", "Janna d'Ark", "Dyugeklan"], "Qatl etilgan."),
        mcq("Inglizlar nega yengdi?", ["Intizom va kamonchilar tufayli", "Soni ko'pligi uchun", "To'plari ko'pligi uchun", "Papa yordami bilan"], "Fransuz ritsarlari tartibsiz edi."),
        mcq("Jakeriyadan keyin nima o'zgardi?", ["Dehqonlar tezroq ozod qilina boshladi", "Urush tugadi", "Qirol ag'darildi", "Soliqlar yo'qoldi"], "Feodallar yangi qo'zg'olondan qo'rqqan."),
    ], terms=[
        ("Jakeriya", "1358-yilgi dehqonlar qo'zg'oloni"),
        ("Sulola", "bir oiladan chiqqan hukmdorlar"),
    ], dates=[
        ("1337-yil", "urush boshlandi"),
        ("1346-yil", "Kresi jangi"),
        ("1356-yil", "Puate jangi"),
        ("1358-yil", "Jakeriya"),
    ], people=[
        ("Eduard III", "Angliya qiroli"),
        ("Gilom Kal", "Jakeriya rahbari"),
    ]),

    topic(25, "Fransiyada mutlaq monarxiya", TEXT[25], [
        tf("Janna d'Ark Orleanni ozod qildi.", "T", "1429-yilda."),
        tf("Qirol Jannani qutqarib oldi.", "F", "U hech narsa qilmadi."),
        tf("Urushdan keyin inglizlarda faqat Kale qoldi.", "T", "1453-yilda."),
        tf("Azenkur jangida fransuzlar yengdi.", "F", "1415-yilda ular yengildi."),
        mcq("Janna qayerda qatl etildi?", ["Ruanda", "Parijda", "Reymsda", "Londonda"], "1431-yilda."),
        mcq("Dyugeklan qanday jang qilgan?", ["Kichik hujumlar bilan", "Faqat dengizda", "Katta janglar bilan", "Muzokara bilan"], "Shunday qilib yerlarni qaytargan."),
        mcq("Qirollar qaysi shaharda toj kiygan?", ["Reymsda", "Orleanda", "Marselda", "Avinonda"], "Karl VII ham shu yerda."),
        mcq("Fransiyaning birlashuvi qachon yakunlandi?", ["XV asr oxirida", "XII asrda", "1302-yilda", "1337-yilda"], "Bretan qo'shilgach."),
    ], terms=[
        ("Qamal", "shaharni qurshab, yo'lini to'sish"),
        ("Muntazam qo'shin", "doimiy xizmatdagi qo'shin"),
    ], dates=[
        ("1415-yil", "Azenkur jangi"),
        ("1429-yil", "Orlean ozod qilindi"),
        ("1453-yil", "Yuz yillik urush tugadi"),
    ], people=[
        ("Janna d'Ark", "Fransiyaning milliy qahramoni"),
        ("Karl VII", "Fransiya qiroli"),
        ("Lyudovik XI", "mamlakatni birlashtirgan qirol"),
    ]),

    topic(26, "Angliyada markazlashgan davlatning tashkil topishi", TEXT[26], [
        tf("Gastings jangi 1066-yilda bo'lgan.", "T", "Vilgelm g'alaba qildi."),
        tf("Xartiya qirol hokimiyatini cheksiz qildi.", "F", "U qirol hokimiyatini chekladi."),
        tf("Sherif — graflikdagi qirol vakili.", "T", "U qirol nomidan ish yuritgan."),
        tf("Parlamentda faqat bitta palata bo'lgan.", "F", "XIV asrda lordlar va umumpalatalarga bo'lindi."),
        mcq("Xartiyani qaysi qirol imzolagan?", ["Ioann", "Vilgelm I", "Genrix II", "Garold"], "1215-yilda."),
        mcq("Birinchi parlament qachon yig'ildi?", ["1265-yil", "1215-yil", "1086-yil", "1381-yil"], "Ritsar va shaharliklar ham qatnashgan."),
        mcq("\"Dahshatli sud kitobi\" nima?", ["Yer va aholi ro'yxati", "Diniy kitob", "Qonunlar to'plami", "Doston"], "1086-yilda tuzilgan."),
        mcq("Tauer nima?", ["Londondagi qal'a", "Daryo", "Cherkov", "Bozor"], "Normandlar qurdirgan."),
    ], terms=[
        ("Parlament", "qonun va soliqlarni tasdiqlaydigan yig'in"),
        ("Sherif", "graflikdagi qirol amaldori"),
        ("Qalqon puli", "harbiy xizmat o'rniga to'lanadigan pul"),
    ], dates=[
        ("1066-yil", "Gastings jangi"),
        ("1215-yil", "Buyuk ozodlik xartiyasi"),
        ("1265-yil", "birinchi parlament"),
    ], people=[
        ("Vilgelm I", "Angliyani istilo qilgan qirol"),
        ("Ioann", "xartiyani imzolagan qirol"),
        ("Robin Gud", "xalq qo'shiqlari qahramoni"),
    ]),

    topic(27, "Angliya o'rta asrlar so'ngida", TEXT[27], [
        tf("Uot Tayler qo'zg'oloni 1381-yilda bo'lgan.", "T", "Jon solig'i sabab bo'ldi."),
        tf("Jon Boll qirol sarkardasi edi.", "F", "U xalq voizi edi."),
        tf("Oq gul Yorklar belgisi bo'lgan.", "T", "Lankasterlarniki qizil gul."),
        tf("Richard II dehqonlarga bergan va'dasini bajardi.", "F", "Qo'shin ulardan o'ch oldi."),
        mcq("Bosvort jangida kim yengdi?", ["Genrix Tyudor", "Uot Tayler", "Richard II", "Eduard III"], "1485-yilda."),
        mcq("Qo'zg'olonchilar qaysi shaharga kirdi?", ["Londonga", "Parijga", "Oksfordga", "Kalega"], "Aholi darvozani ochgan."),
        mcq("\"Qizil va oq gullar\" urushi qachon bo'lgan?", ["1455–1485-yillar", "1337–1453-yillar", "1202–1204-yillar", "1066-yil"], "Lankaster va Yorklar o'rtasida."),
        mcq("Genrix VII davrida nima bo'ldi?", ["Qirol hokimiyati kuchaydi", "Parlament yopildi", "Fransiya olindi", "Cherkov bo'lindi"], "Yangi zodagonlar unga sodiq edi."),
    ], terms=[
        ("Jon solig'i", "har odam boshiga olinadigan soliq"),
        ("Voiz", "va'z aytuvchi"),
    ], dates=[
        ("1381-yil", "Uot Tayler qo'zg'oloni"),
        ("1455–1485-yillar", "Qizil va oq gullar urushi"),
    ], people=[
        ("Uot Tayler", "qo'zg'olon rahbari"),
        ("Jon Boll", "xalq voizi"),
        ("Genrix VII", "Tyudorlar sulolasi asoschisi"),
    ]),
]
