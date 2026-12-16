"""8-sinf «Jahon tarixi» (2024) — 4–7-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1215-yilda qo'zg'olonchilar qirol Ioanni "asir olmagan": ular Londonni egallab, qirolni Xartiyani imzolashga
  majbur qilgan. Ioann papaga yiliga 1000 marka to'lashga va'da bergan (darslikda "funt sterling").
- Birinchi jon solig'i 1377-yil boshida, Eduard III davrida joriy etilgan — sana yil bilan berildi.
- "40 graflikdan 25 tasi", "aholining 1/4 qismi qirildi", Venetsiyada 200 ming aholi, Shvabiya ittifoqida 90 shahar
  kabi raqamlar tasdiqlanmagan — tushirib qoldirildi.
- Gabsburglardan keyin taxt turli xonadonlar o'rtasida almashgan; Lyuksemburglar 1347–1437-yillarda hukm surgan.
  Gabsburglar 1438-yildan 1806-yilgacha (qisqa uzilish bilan). Yetti kurfyurst 1356-yilgi "Oltin bulla"da belgilangan.
- 1298-yilgi jangda doj emas, Venetsiya floti qo'mondoni va Marko Polo asirga tushgan; Marko Polo kitobini
  Genuya qamoqxonasida pizalik Rustikelloga aytib yozdirgan.
- Martin V 1417-yilda Konstans soborida saylangan (darslikda 1418).
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. XIII–XV asrlarda Yevropa davlatlari"

TEXT = {
    4: [
        "## Qirol hokimiyati uchun sharoit",
        "Angliya nomi \"angllar yeri\" degan ma'noni beradi. Normandiyalik Vilgelm I vorislari davrida yirik feodallar o'zaro urushlarga berildi, lekin Angliyada qirol hokimiyatini mustahkamlash uchun sharoit Fransiyadagidan qulayroq edi. Savdo rivojlanib, London Yevropaning muhim savdo markaziga aylandi; ko'p shaharlar qirol yerlarida joylashgani uchun shaharliklar qirolni qo'llab-quvvatlardi — ular yuzta xo'jayindan bittasini afzal ko'rardi. Feodallardan qochgan dehqonlar o'rmonlarda guruh bo'lib zodagonlar va amaldorlarga hujum qilardi, xalq ularni \"erkin merganlar\" deb atardi. Ular haqidagi balladalarning mashhur qahramoni — Shervud o'rmonidagi Robin Gud; uning tarixiy shaxs ekani isbotlanmagan.",
        "## Qirol Ioann va papa",
        "Genrix II davrida qirol ritsarlar va shaharliklar yordamida yirik feodallarni yengdi, ammo vorislari Richard I Sheryurak va Ioann davrida hokimiyat zaiflashdi. Ioann Kenterberi arxiyepiskopini saylash masalasida papa Innokentiy III bilan to'qnashdi. Papa qirolni cherkovdan chiqarib, butun Angliyada ibodatni taqiqladi (interdikt). Qirol taslim bo'lib, o'zini papa vassali deb tan oldi va har yili katta soliq to'lashga va'da berdi. Bu mag'lubiyat, soliqlar va Fransiyaga qarshi yangi urushga tayyorgarlik baronlar, ritsarlar va shaharliklarni qirolga qarshi qo'ydi.",
        "## Buyuk xartiya",
        "1215-yilda baronlar qo'zg'olon ko'tardi, London aholisi ularga darvozani ochib berdi va qirol Ioann \"Erkinlikning buyuk xartiyasi\"ni imzolashga majbur bo'ldi. Lotin tilidagi bu hujjat 63 moddadan iborat edi. Unga ko'ra qirol Buyuk kengash roziligisiz soliq yig'a olmas, erkin odam qonun va teng huquqlilar sudisiz qamalmas yoki mulkidan mahrum etilmas edi. Xartiya qirol ham qonunga bo'ysunishi, hokimiyat cheklangan bo'lishi kerakligi haqidagi g'oyalarga asos soldi.",
        "## Parlamentning paydo bo'lishi",
        "Ioann va uning vorisi Genrix III Xartiyaga amal qilmadi, soliqlarni oshirdi. Simon de Monfor boshchiligidagi qo'zg'olonda qirol va shahzoda Eduard asirga tushdi. 1265-yilda de Monfor baronlar, ruhoniylar, har bir graflikdan ikki ritsar va har bir shahardan ikki vakil qatnashgan majlis chaqirdi — bu parlament edi. Shahzoda Eduard qochib, qirol Eduard I bo'ldi; u otasining xatosini takrorlamadi va 1295-yildan parlamentni muntazam chaqirdi. 1297-yilda parlament soliqlarni tasdiqlash huquqini oldi. XIV asr o'rtalarida u ikki palataga bo'lindi: lordlar palatasi (yepiskoplar, abbatlar, yirik zodagonlar) va umumpalata (ritsarlar va shahar vakillari). Toifalar o'rtasida nizo kamroq bo'lgani uchun ingliz parlamenti Fransiya General shtatlaridan kuchliroq edi. XIII–XIV asrlarda Angliyada ham toifaviy monarxiya qaror topdi.",
    ],
    5: [
        "## Iqtisodiy o'zgarishlar",
        "XIV asrda Angliya shaharlari va qishloqlari rivojlandi, u Flandriya va Florensiyaga jun va movut sotardi. Shaharlar o'sishi qishloq xo'jaligi mahsulotlariga talabni oshirdi. Lordlar dehqonlarning ishlab berish majburiyatini pul to'loviga almashtirib, yerni ijaraga bera boshladi; qo'lida pul to'plangan qaram dehqonlar ozodlikka chiqa boshladi. Ammo Kent kabi graflikda yirik mulkdorlar yerlarni egallab olayotgan edi. Yevropaga tarqalgan qora o'lat (vabo) aholining katta qismini qirib, ishchi kuchini kamaytirdi.",
        "## Jon Viklif va Jon Boll",
        "1377-yilda parlament ilk bor jon solig'ini joriy qildi: 14 yoshdan katta har bir kishi, boy-kambag'alligidan qat'i nazar, uni to'lashi kerak edi; 1380-yilda soliq uch barobar oshirildi. Oksford professori Jon Viklif cherkovni isloh qilishni talab qilib, Angliyaning papaga soliq to'lashiga qarshi chiqdi va Injilni ingliz tiliga tarjima qilish g'oyasini ilgari surdi (tarjima uning tarafdorlari bilan amalga oshirilgan). Uning izdoshi, ruhoniy Jon Boll \"Odam Ato yer haydab, Momo Havo charx yigirganda kim zodagon edi?\" degan savol bilan tengsizlikni qoraladi va qamoqqa olindi.",
        "## Uot Tayler qo'zg'oloni",
        "1381-yilda Esseksda soliq yig'uvchilarga qarshi qo'zg'olon boshlandi, unga Yuz yillik urushda qatnashgan hunarmand Uot Tayler boshchilik qildi; qamoqdan ozod qilingan Jon Boll ham rahbarlardan biri bo'ldi. Qo'zg'olonchilar Londonga kirdi, yosh qirol Richard II Tauerga yashirindi. Mayl Endda qirol dehqonlar qaramligini bekor qilish, umumiy afv, erkin savdo va bir akr yerga 4 pens ijara haqi haqidagi talablarni qabul qildi; ko'p qo'zg'olonchilar uyga qaytdi. Smitfildda Tayler cherkov yerlarini bo'lib berish va toifalarni bekor qilishni talab qildi, ammo muzokara paytida o'ldirildi. Rahbarsiz qolgan qo'zg'olonchilar haydalib, shafqatsiz jazolandi.",
        "## Qo'zg'olon ahamiyati",
        "Qo'zg'olon aniq dasturi, qurol va harbiy tayyorgarlik yo'qligi, rahbarlarning va'dalarga ishonishi tufayli yengildi. Shunga qaramay, dehqonlarga qarshi qonunlar yumshatildi va XV asr davomida ingliz dehqonlarining ko'pchiligi ozodlikka chiqib, yer uchun aniq belgilangan haq to'laydigan erkin dehqonlarga aylandi.",
        "## Oq va qizil gullar urushi",
        "1399-yildan taxtda Lankasterlar sulolasi edi. Yorklar xonadoni hokimiyatni olishga urinib, feodallar ikki guruhga bo'lindi. 1455–1485-yillardagi bu urush Lankasterlarning qizil va Yorklarning oq atirgul ramzi tufayli \"Oq va qizil gullar urushi\" deb ataladi. Unda ko'plab yirik zodagonlar halok bo'ldi. 1485-yilda Bosvort jangida Yorklar yengildi va taxtga Genrix VII Tyudor chiqdi. U Yorklardan Eduard IV ning qiziga uylanib, gerbida ikki atirgulni birlashtirdi; Tyudorlar davri (1485–1603) boshlandi. 1403-yilda Lankasterlardan Genrix IV Amir Temurning maktubiga javob yozib, savdogarlar erkin qatnashini so'ragan.",
    ],
    6: [
        "## Fridrix II",
        "Shtaufenlar sulolasi davrida Janubiy Italiya va Sitsiliya Germaniya imperatorlari qo'liga o'tdi. Sulolaning eng mashhur vakili Fridrix II (1194–1250) 1212-yilda qirol, 1220-yilda imperator bo'ldi. U arab, yunon, lotin, italyan tillarini bilar, saroyida arab, vizantiyalik va yahudiy olimlar bor edi. U \"Qushlar bilan ov qilish san'ati\" kitobini yozgan va 1224-yilda Neapol universitetiga asos solgan — bu hukmdor tomonidan ochilgan ilk universitetlardan biri. Zamondoshlari uni \"Jahon hayrati\" deb atashgan.",
        "## Shtaufenlarning tugashi",
        "Fridrix II asosan Sitsiliyada yashab, uni markazlashgan monarxiyaga aylantirishga urindi, Germaniyada esa feodallarga yon berdi, shu bois u yerda hokimiyat amalda knyazlar qo'lida qoldi. Papalar Grigoriy IX va Innokentiy IV bilan munosabat keskinlashib, papa uni cherkovdan chiqardi va unga qarshi salib yurishi e'lon qildi. 1250-yilda imperator vafot etgach, papa vorislarini tan olmadi va Shtaufenlar hukmronligi tugadi. 1254–1273-yillarda Germaniyada umuman imperator saylanmadi.",
        "## Siyosiy tarqoqlik",
        "1273-yilda knyazlar Rudolf Gabsburgni sayladi. Keyin taxt turli xonadonlar o'rtasida almashdi; 1347–1437-yillarda Chexiya qiroli ham bo'lgan Lyuksemburglar hukmronlik qildi. 1356-yilgi \"Oltin bulla\" imperatorni yetti kurfyurst — to'rt dunyoviy knyaz va uch arxiyepiskop saylashini belgiladi. 1438-yildan taxt yana Gabsburglarga o'tib, 1806-yilgacha ularda qoldi. Gabsburglarning kuchi o'z meros yerlariga tayanardi, ular nikoh orqali Niderlandiya va Ispaniya tojini ham qo'lga kiritdi. Ammo imperatorda umumimperiya qo'shini, soliqlari va markaziy sudi yo'q edi — u \"tenglar ichida birinchi\" bo'lib qoldi. Tarqoqlik tufayli XV asrda Prussiya Polsha qiroliga qaram bo'ldi, Shlezvig-Golshteyn Daniyaga o'tdi, Shveytsariya amalda mustaqil bo'ldi.",
        "## Shaharlar va savdo ittifoqlari",
        "Daryo bo'ylari va savdo yo'llari kesishgan joylardagi nemis shaharlari urushlarga qaramay rivojlandi. XIV asr o'rtalarida Lyubek, Gamburg, Bremen va boshqa shimoliy shaharlar Ganza savdo ittifoqiga birlashdi; u Shimoliy va Boltiq dengizlarida Skandinaviya, Polsha, Angliya va Rus yerlari bilan savdo qilib, XV asrda 160 ga yaqin shaharni birlashtirdi. Ganza siyosiy kuch ham edi: 1370-yilda Daniyani yengib, unga o'z shartlarini qabul qildirdi. 1254-yilda Frankfurt, Mayns, Kyoln, Vorms, Strasburg kabi shaharlar Reyn ittifoqini tuzdi. Augsburg, Ulm, Nyurnberg kabi janubiy shaharlar Shvabiya ittifoqiga birlashib, gazlama, metall va qurol ishlab chiqarar va Venetsiya bilan savdo qilardi.",
    ],
    7: [
        "## Italiyaning tarqoqligi",
        "O'rta asrlarda Italiya yagona davlat emas edi. Shimolda Lombardiya va Toskaniya shaharlari — savdo markazlari Venetsiya va Genuya, sanoat markazlari Milan va Florensiya joylashgan. Markazda qoloqroq Papa davlati, janubda fransuz zodagonlari boshqargan Sitsiliya qirolligi bor edi. 1282-yilda sitsiliyaliklar qo'zg'olon ko'tarib, fransuzlarni qirib tashladi; qo'zg'olon oqshom qo'ng'irog'i bilan boshlangani uchun \"Sitsiliya oqshomi\" deb ataladi.",
        "## Venetsiya va Genuya",
        "\"Adriatika malikasi\" Venetsiya ulkan dengiz davlati edi: Adriatika sohillari, Krit va boshqa orollar, XV asr oxirida Kipr unga qarashli bo'lgan. U O'rta dengizning sharqidagi savdoni deyarli monopoliya qilib, Yevropa va Yaqin Sharq o'rtasida vositachilik qildi. Venetsiya movuti, ipagi, oynasi va qurollari mashhur edi, 1284-yildan zarb etilgan oltin dukat xalqaro pulga aylandi. Respublikani boy oilalardan saylanadigan doj va senat boshqargan — bu savdo-oligarxiya respublikasi edi. Raqibi — O'rta dengizning g'arbida hukmron Genuya (XI asr – 1797) edi; uning tarkibiga Korsika va boshqa orollar kirgan. 1298-yilgi dengiz jangida genuyaliklar g'olib bo'lib, venetsiyalik savdogar Marko Polo asirga tushdi va qamoqda o'z sayohatini aytib yozdirdi. 1380-yilda Venetsiya Genuya flotini yengdi.",
        "## Florensiya",
        "Arno daryosi bo'yidagi Florensiya \"Italiya Afinasi\" deb atalgan. 1330-yilda unda 90 mingga yaqin aholi bo'lib, asosiy boylik movut edi: XIV asrda 200 dan ortiq ustaxona chet eldan keltirilgan jundan movut to'qigan. Florensiya bank markazi ham bo'lib, papalar boyligini shu yerda saqlagan va cherkov soliqlarini yig'ishni florensiyalik bankirlarga topshirgan. 1252-yilda u oltin tanga zarb qildi. Hokimiyat boy oilalar qo'lida bo'lib, oliy organ sinyoriya, uning boshlig'i \"adolat bayroqdori\" edi. 1378-yilda yollanma ishchilar qo'zg'oloni bo'ldi. Florensiyada tug'ilgan gumanistik g'oyalar Uyg'onish davriga asos bo'ldi.",
        "## Dehqonlar ozodligi va \"Buyuk bo'linish\"",
        "Italiya dehqonlari feodalga shaxsan emas, yer orqali bog'langan bo'lib, xohlasa ketib qolishi mumkin edi. Shuning uchun qaramlik bu yerda erta va osonroq tugadi: shimolda XIII asrda, boshqa hududlarda XIV–XV asrlarda. Avinyon davri papalar nufuzini pasaytirgan edi. 1377-yilda papa Grigoriy XI Rimga qaytdi va 1378-yilda vafot etdi. Italiya va Fransiya kardinallari ikki papa — Rimda Urban VI ni, Avinyonda Kliment VII ni sayladi, Yevropa ham ikkiga bo'lindi. 1409-yilgi Piza sobori Aleksandr V ni saylagach, bir vaqtda uch papa bo'lib qoldi. Bu \"Buyuk bo'linish\" 1417-yilda Konstans soborida Martin V saylanishi bilan tugadi.",
    ],
}

TOPICS = [
    topic(4, "Angliyada markazlashgan davlatning tashkil topishi", TEXT[4], [
        tf("\"Erkinlikning buyuk xartiyasi\" 1215-yilda imzolangan.", "T", "Uni qirol Ioann imzolagan."),
        tf("1265-yilgi majlisni Simon de Monfor chaqirgan.", "T", "Bu ilk parlament hisoblanadi."),
        tf("Buyuk xartiyaga ko'ra qirol kengash roziligisiz soliq yig'ishi mumkin edi.", "F", "Xartiya buni taqiqlagan."),
        tf("Ingliz parlamenti Fransiya General shtatlaridan zaifroq bo'lgan.", "F", "U kuchliroq edi, chunki toifalar orasida nizo kam edi."),
        mcq("Qirol Ioann bilan to'qnashgan papa kim?", ["Innokentiy III", "Bonifatsiy VIII", "Grigoriy IX", "Urban VI"], "Papa Angliyada ibodatni taqiqlagan."),
        mcq("Parlament qachondan muntazam chaqirila boshlagan?", ["1295-yildan", "1215-yildan", "1066-yildan", "1381-yildan"], "Eduard I davrida."),
        mcq("Parlamentning quyi palatasi qanday atalgan?", ["Umumpalata", "Lordlar palatasi", "Senat", "Sinyoriya"], "Unda ritsar va shahar vakillari bo'lgan."),
        mcq("Ingliz balladalarining mashhur qahramoni kim?", ["Robin Gud", "Uot Tayler", "Karl Jasur", "Gilyom Kal"], "Shervud o'rmonida yashagan."),
    ], terms=[
        ("Xartiya", "huquqlarni ifodalovchi hujjat"),
        ("Parlament", "vakillik organi (fransuzcha \"gapirmoq\")"),
        ("Interdikt", "hududda ibodatni taqiqlash"),
    ], dates=[
        ("1215-yil", "Buyuk xartiya"),
        ("1265-yil", "Ilk parlament"),
        ("1295-yil", "Parlament muntazam chaqiriladi"),
    ], people=[
        ("Ioann", "Angliya qiroli"),
        ("Simon de Monfor", "qo'zg'olon rahbari"),
        ("Eduard I", "Angliya qiroli"),
    ]),

    topic(5, "XIV–XV asrlarda Angliya", TEXT[5], [
        tf("Uot Tayler qo'zg'oloni 1381-yilda bo'lgan.", "T", "Esseksda boshlangan."),
        tf("Oq va qizil gullar urushi 1485-yilda Bosvort jangi bilan tugagan.", "T", "Genrix VII Tyudor taxtga chiqqan."),
        tf("Jon Viklif papaga soliq to'lashni qo'llab-quvvatlagan.", "F", "U bunga qarshi chiqqan."),
        tf("Uot Tayler qo'zg'oloni g'alaba bilan tugagan.", "F", "Tayler o'ldirilib, qo'zg'olon bostirilgan."),
        mcq("Qo'zg'olonchilar bilan uchrashgan qirol kim?", ["Richard II", "Genrix IV", "Eduard III", "Genrix VII"], "U Tauerga yashiringan."),
        mcq("Lankasterlar sulolasining ramzi qaysi?", ["Qizil atirgul", "Oq atirgul", "Oq nilufar", "Burgut"], "Yorklarniki oq atirgul."),
        mcq("\"Odam Ato yer haydaganda kim zodagon edi?\" degan kim?", ["Jon Boll", "Jon Viklif", "Uot Tayler", "Simon de Monfor"], "Ruhoniy, Viklif izdoshi."),
        mcq("Tyudorlar sulolasi qaysi yillarda hukm surgan?", ["1485–1603", "1399–1485", "1455–1485", "1066–1154"], "Genrix VII dan boshlab."),
    ], terms=[
        ("Jon solig'i", "har bir kishidan olinadigan soliq"),
        ("Akr", "yer o'lchovi (taxminan 40 sotix)"),
        ("Pens", "ingliz mayda tangasi"),
    ], dates=[
        ("1377-yil", "Ilk jon solig'i"),
        ("1381-yil", "Uot Tayler qo'zg'oloni"),
        ("1455–1485-yillar", "Oq va qizil gullar urushi"),
        ("1485-yil", "Bosvort jangi"),
    ], people=[
        ("Uot Tayler", "qo'zg'olon rahbari"),
        ("Jon Viklif", "cherkov islohotchisi"),
        ("Genrix VII Tyudor", "Angliya qiroli"),
    ]),

    topic(6, "Germaniyada ijtimoiy-siyosiy va iqtisodiy hayot", TEXT[6], [
        tf("Fridrix II Neapol universitetiga asos solgan.", "T", "1224-yilda."),
        tf("1254–1273-yillarda Germaniyada imperator saylanmagan.", "T", "Bu davr imperatorsiz o'tgan."),
        tf("Germaniya imperatori kuchli umumimperiya qo'shiniga ega bo'lgan.", "F", "Unda umumiy qo'shin ham, soliq ham yo'q edi."),
        tf("Ganza ittifoqi Janubiy Germaniya shaharlaridan iborat bo'lgan.", "F", "U shimoliy port shaharlarini birlashtirgan."),
        mcq("1273-yilda imperator qilib saylangan kim?", ["Rudolf Gabsburg", "Fridrix II", "Otton I", "Karl IV"], "Gabsburglardan birinchisi."),
        mcq("Imperatorni saylovchi knyazlar qanday atalgan?", ["Kurfyurstlar", "Baronlar", "Dojlar", "Lordlar"], "Ular yetti kishi edi."),
        mcq("Ganza ittifoqining yetakchi shahri qaysi?", ["Lyubek", "Augsburg", "Kyoln", "Venetsiya"], "Gamburg va Bremen ham a'zo bo'lgan."),
        mcq("Gabsburglar Germaniyada qachongacha hukmronlik qilgan?", ["1806-yilgacha", "1437-yilgacha", "1648-yilgacha", "1918-yilgacha"], "Napoleon davrigacha."),
    ], terms=[
        ("Kurfyurst", "imperatorni saylovchi knyaz"),
        ("Ganza", "shimoliy nemis shaharlarining savdo ittifoqi"),
        ("Oltin bulla", "1356-yilgi imperator saylovi tartibi"),
    ], dates=[
        ("1250-yil", "Fridrix II vafoti"),
        ("1273-yil", "Rudolf Gabsburg saylandi"),
        ("1356-yil", "Oltin bulla"),
        ("1370-yil", "Ganza Daniyani yengdi"),
    ], people=[
        ("Fridrix II", "Shtaufenlar imperatori"),
        ("Rudolf Gabsburg", "imperator"),
    ]),

    topic(7, "Italiya: shahar-respublikalar va Rim papalari davlati", TEXT[7], [
        tf("Venetsiya dukati xalqaro pul vazifasini bajargan.", "T", "1284-yildan zarb etilgan."),
        tf("1380-yilda Venetsiya Genuya flotini yengan.", "T", "Genuyaning sharqdagi hukmronligi tugagan."),
        tf("Italiyada dehqonlar qaramligi boshqa mamlakatlardan kechroq bekor bo'lgan.", "F", "U erta va osonroq tugagan."),
        tf("\"Buyuk bo'linish\" davrida faqat bitta papa bo'lgan.", "F", "Bir vaqtda ikki, keyin uch papa bo'lgan."),
        mcq("1282-yilgi Sitsiliya qo'zg'oloni qanday ataladi?", ["Sitsiliya oqshomi", "Jakeriya", "Chompi", "Varfolomey kechasi"], "Oqshom qo'ng'irog'i bilan boshlangan."),
        mcq("Venetsiyani kim boshqargan?", ["Saylanadigan doj", "Qirol", "Papa", "Imperator"], "Doj va senat."),
        mcq("\"Italiya Afinasi\" deb qaysi shahar atalgan?", ["Florensiya", "Venetsiya", "Genuya", "Milan"], "Arno bo'yida joylashgan."),
        mcq("\"Buyuk bo'linish\"ni tugatgan papa kim?", ["Martin V", "Aleksandr V", "Urban VI", "Kliment VII"], "Konstans soborida saylangan."),
    ], terms=[
        ("Doj", "Venetsiya va Genuyaning saylanadigan rahbari"),
        ("Dukat", "Venetsiya oltin tangasi"),
        ("Sinyoriya", "Italiya shahar-davlatlaridagi boshqaruv organi"),
        ("Kardinal", "papadan keyingi oliy ruhoniy"),
    ], dates=[
        ("1252-yil", "Florensiya oltin tangasi"),
        ("1282-yil", "Sitsiliya oqshomi"),
        ("1378-yil", "Buyuk bo'linish boshlandi"),
        ("1417-yil", "Martin V saylandi"),
    ], people=[
        ("Marko Polo", "venetsiyalik sayyoh"),
        ("Urban VI", "Rim papasi"),
        ("Martin V", "Rim papasi"),
    ]),
]
