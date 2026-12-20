"""7-sinf «O'zbekiston tarixi» (2017) — VI bob, 39–42-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ulug'bek yili hisobidagi farq: darslikda 1 daqiqa 2 soniya, boshqa manbalarda 58 soniya — «bir daqiqacha» deb berildi.
- Rasadxonadagi asosiy asbob ko'zguli sekstant emas, yerga o'rnatilgan ulkan yoy (kvadrant/sekstant) bo'lgan.
- «Yusuf va Zulayho» muallifi haqida olimlar bahslashadi — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VI bob. XIV–XV asrlarda fan va madaniyat"

TEXT = {
    39: [
        "## Madrasa — oliy maktab",
        "Temuriylar davrida madrasa oliy ta'lim beradigan joy edi. Uni davlat yoki boy odamlar qurdirgan. Xarajatlar vaqf mulklari hisobidan qoplangan. Hirot atrofining o'zida 36 ta madrasa bo'lgan. 1404-yilda Temurning xotini Saroymulkxonim ham Samarqandda katta madrasa qurdirgan.",
        "## Nimalar o'qitilgan?",
        "Talabalar faqat dinni emas, dunyoviy fanlarni ham o'rgangan. Ular matematika, geometriya, astronomiya, tibbiyot, tarix, geografiya, mantiq va huquqni o'qigan. Arab tili va she'r qoidalari ham dasturga kirgan. O'qituvchi mudarris deb atalgan va maosh olgan.",
        "## Tanlov",
        "O'qish oson bo'lmagan. Hirotda har oy bilim sinovi o'tkazilgan. Zaif talabalar chetlatilgan, kuchlilari davom ettirgan. To'liq o'qish 15–16 yilgacha cho'zilgan. Imtihonlardan o'tganlarga sanad, ya'ni diplom berilgan.",
        "## Ulug'bek madrasalari",
        "Ulug'bek uchta mashhur madrasa qurdirdi: 1417-yilda Buxoroda, 1420-yilda Samarqandda, 1433-yilda G'ijduvonda. Buxorodagi madrasa eshigida ilm olish har bir musulmon erkak va ayolning burchi ekani yozilgan. Samarqand madrasasi ikki qavatli bo'lib, ellikta hujrasi bor edi. Birinchi darsni Muhammad Xavofiy o'qidi, uni to'qson talaba tingladi. Qozizoda Rumiy astronomiyadan dars bergan. Ulug'bekning o'zi ham talabalarga ma'ruza o'qigan.",
        "## Kutubxonalar",
        "Samarqandda Temur va Ulug'bekning boy kutubxonasi bo'lgan. Hirotda Shohrux, Boysung'ur va Navoiy ham kitoblar yig'gan. Ularda yunon, arab va fors olimlarining asarlari saqlangan. Olim va talabalar bu kitoblardan foydalangan.",
    ],
    40: [
        "## Olim hukmdor",
        "XV asrda Samarqand va Hirot ilm markazi edi. Mirzo Ulug'bek bolaligidan matematika va astronomiyaga qiziqqan. U Xorazmiy, Farg'oniy, Beruniy va yunon olimlari asarlarini o'qigan. Atrofiga yuzdan ortiq olimni to'plagan. Ular Samarqand ilmiy maktabini yaratdi.",
        "## Rasadxona",
        "1424–1429-yillarda Samarqand yaqinidagi Obirahmat arig'i bo'yida rasadxona qurildi. Bino balandligi 31 metrga yetgan. Ichida osmon jismlarini o'lchaydigan ulkan yoy shaklidagi asbob bor edi. Uning bir qismi tepalik ichiga o'yib tushirilgan. Asbob katta bo'lgani uchun o'lchovlar juda aniq chiqqan. Rasadxona yonida o'n besh ming kitobli kutubxona ham bo'lgan.",
        "## Olimlar",
        "Rasadxonada Qozizoda Rumiy, G'iyosiddin Jamshid Koshoniy va Ali Qushchi ishlagan. Qozizodani zamondoshlari \"zamonning Aflotuni\" deb atagan. Ali Qushchi esa \"o'z davrining Ptolemeyi\" deb ulug'langan. Ular yillar davomida yulduzlarni kuzatgan.",
        "## Yulduzlar jadvali",
        "Kuzatishlar natijasida \"Ziji jadidi Ko'ragoniy\" kitobi yozildi. Unda 1018 ta yulduzning o'rni ko'rsatilgan. Ulug'bek yil uzunligini hozirgi hisobdan bir daqiqachagina farq bilan topgan. Teleskopsiz davr uchun bu hayratli aniqlik edi.",
        "## Dunyodagi shuhrati",
        "Ulug'bek \"To'rt ulus tarixi\" asarini va musiqa haqida risolalar ham yozgan. Uning jadvali Yevropada ham nashr qilingan. Fransuz faylasufi Volter Samarqandda akademiya bo'lganini yozib, Ulug'bekni hurmat bilan tilga olgan. Uning o'limidan keyin rasadxona tashlab qo'yildi. Ali Qushchi esa yulduzlar jadvalini saqlab qolib, uni chet ellarga tanitdi.",
    ],
    41: [
        "## Turkiy adabiyotning gullashi",
        "XV asrda turkiy va fors tillarida ajoyib asarlar yozildi. Toshkentlik Atoiy g'azallari bilan mashhur bo'ldi. Lutfiy (1366–1465) Navoiygacha bo'lgan eng katta turkiy shoir edi. U adolat, mehr va san'atni kuylagan. Lutfiy yosh Navoiyning iste'dodini ham yuqori baholagan.",
        "## Alisher Navoiy",
        "Alisher Navoiy (1441–1501) Hirotda tug'ilgan. U shoir, olim va davlat arbobi edi. Besh dostondan iborat \"Xamsa\"ni yaratdi. \"Xazoyin ul-maoniy\", \"Lison ut-tayr\" va \"Mahbub ul-qulub\" ham uning asarlari. Navoiy turkiy tilda forschadan qolishmaydigan buyuk asar yozish mumkinligini isbotladi. Shuning uchun u o'zbek mumtoz adabiyotining eng buyuk vakili hisoblanadi.",
        "## Jomiy bilan do'stlik",
        "Abdurahmon Jomiy (1414–1492) fors tilida yozgan buyuk shoir edi. U Navoiyning ustozi va yaqin do'sti bo'lgan. Ularning do'stligi turli tilda so'zlashuvchi xalqlar hamkorligining ramzi bo'lib qoldi.",
        "## Mirxond",
        "Mirxond (taxminan 1433–1498) mashhur tarixchi edi. Navoiy unga homiylik qilgan va kutubxonasini bergan. Mirxond \"Ravzat us-safo\" asarini yozdi. Unda qadimgi davrdan XV asrgacha bo'lgan voqealar bayon qilingan. Bu kitob keyin Yevropada ham o'rganilgan.",
        "## Xondamir",
        "Xondamir (1475–1535) Mirxondning nabirasi edi. Navoiy kutubxonasiga boshchilik qilgan. U bobosi tugatolmagan asarni yozib tamomladi. Uning \"Habib us-siyar\" kitobi XV asr oxiri va XVI asr boshi tarixi uchun muhim manba. Olim temuriylarning so'nggi yillarini o'z ko'zi bilan ko'rgan.",
    ],
    42: [
        "## Kitob qanday tayyorlangan?",
        "XV asrda kitob qo'lda yaratilgan. Xattot matnni ko'chirgan. Lavvoh sahifalarni naqsh bilan bezagan. Musavvir rasm chizgan. Sahhof esa varaqlarni yig'ib, muqovalagan. Bitta kitobga oylab, ba'zan yillab vaqt ketgan. Shuning uchun kitob juda qimmat turgan.",
        "## Xattotlar",
        "Mirali Tabriziy nasta'liq degan yangi nafis xat uslubini yaratgan. Sultonali Mashhadiy (1432–1520) uni eng yuqori darajaga olib chiqqan. Zamondoshlari uni \"Xattotlar sultoni\" deb atagan. U ko'chirgan ellikdan ortiq kitob bizgacha yetib kelgan.",
        "## Saroy kutubxonasi",
        "Hirotda shahzoda Boysung'ur katta kutubxona ochdi. Unda qirqta xattot va ko'p rassom ishlagan. 1429-yilda bu yerda Firdavsiyning \"Shohnoma\" dostoni ko'chirilib, 20 ta rangli rasm bilan bezatildi. Husayn Boyqaro va Navoiy ham kitob san'atiga homiylik qilgan.",
        "## Kamoliddin Behzod",
        "Behzod (1455–1536) eng mashhur musavvir edi. U \"Hirot maktabi\"ni yuqori cho'qqiga olib chiqdi. Uni \"Ikkinchi Moniy\" deb atashgan. Behzod miniatura, ya'ni mayda va nafis rasmlar chizgan. Uning asarlarida jang, saroy va oddiy odamlar hayoti tasvirlangan. Husayn Boyqaro va Shayboniyxon portretlari ham mashhur.",
        "## Portret san'ati",
        "Rassomlar odamning nafaqat yuzini, balki ichki holatini ham ko'rsatishga intilgan. Mahmud Muzahhib Navoiyni hassaga tayangan holda chizgan. Rasmda shoirning charchagani ham, ulug'vorligi ham seziladi. 1997-yilda O'zbekistonda Kamoliddin Behzod nomidagi davlat mukofoti ta'sis etildi. Toshkentda rassom nomida institut va bog' bor.",
    ],
}

TOPICS = [
    topic(39, "Ta'lim tizimi", TEXT[39], [
        tf("Madrasada matematika ham o'qitilgan.", "T", "Dunyoviy fanlar dasturda bo'lgan."),
        tf("Samarqanddagi Ulug'bek madrasasi 1404-yilda ochilgan.", "F", "U 1420-yilda ochilgan."),
        tf("Madrasani bitirganlarga sanad berilgan.", "T", "Bu diplom vazifasini bajargan."),
        tf("Hirotda hamma talaba sinovsiz o'qigan.", "F", "Har oy bilim sinovi bo'lgan."),
        mcq("Ulug'bekning birinchi madrasasi qayerda?", ["Buxoroda", "G'ijduvonda", "Samarqandda", "Toshkentda"], "1417-yilda."),
        mcq("Madrasa o'qituvchisi kim deyilgan?", ["Mudarris", "Sahhof", "Kutvol", "Tavochi"], "Unga maosh to'langan."),
        mcq("Samarqand madrasasida nechta hujra bo'lgan?", ["50", "36", "15", "90"], "Bino ikki qavatli edi."),
        mcq("Buxoro madrasasi eshigida nima yozilgan?", ["Ilm olish erkak va ayolning burchi ekani", "Soliq miqdori", "Jang tarixi", "Shahar xaritasi"], "Ilmga da'vat."),
    ], terms=[
        ("Mudarris", "madrasa o'qituvchisi"),
        ("Hujra", "talaba yashaydigan xona"),
        ("Sanad", "o'qishni bitirganlik hujjati"),
    ], dates=[
        ("1417-yil", "Buxorodagi Ulug'bek madrasasi"),
        ("1420-yil", "Samarqanddagi Ulug'bek madrasasi"),
        ("1433-yil", "G'ijduvondagi Ulug'bek madrasasi"),
    ], people=[
        ("Saroymulkxonim", "Amir Temurning xotini, madrasa qurdirgan"),
        ("Qozizoda Rumiy", "astronomiya mudarrisi"),
    ]),

    topic(40, "Aniq fanlarning rivojlanishi", TEXT[40], [
        tf("Ulug'bek jadvalida 1018 ta yulduz bor.", "T", "\"Ziji jadidi Ko'ragoniy\"da."),
        tf("Ulug'bek teleskopdan foydalangan.", "F", "Teleskop hali yaratilmagan edi."),
        tf("Rasadxona Samarqand yaqinida qurilgan.", "T", "Obirahmat arig'i bo'yida."),
        tf("Ali Qushchi sarkarda edi.", "F", "U astronom olim edi."),
        mcq("Rasadxona qachon qurildi?", ["1424–1429-yillarda", "1370–1375-yillarda", "1449–1452-yillarda", "1500–1505-yillarda"], "Besh yil davomida."),
        mcq("Nega o'lchovlar aniq chiqqan?", ["O'lchov asbobi juda katta bo'lgani uchun", "Osmon yorug'ligi uchun", "Kompyuter borligi uchun", "Tasodifan"], "Katta yoyda mayda bo'linmalar aniq ko'ringan."),
        mcq("\"To'rt ulus tarixi\" muallifi kim?", ["Ulug'bek", "Mirxond", "Volter", "Koshoniy"], "U tarix bilan ham shug'ullangan."),
        mcq("Kim \"o'z davrining Ptolemeyi\" deyilgan?", ["Ali Qushchi", "Lutfiy", "Behzod", "Jomiy"], "Ulug'bekning shogirdi."),
    ], terms=[
        ("Rasadxona", "osmon jismlari kuzatiladigan joy"),
        ("Zij", "yulduzlar jadvali"),
        ("Akademiya", "oliy ilmiy tashkilot"),
    ], dates=[("1424–1429-yillar", "Ulug'bek rasadxonasi qurildi")], people=[
        ("G'iyosiddin Jamshid Koshoniy", "matematik va astronom"),
        ("Ali Qushchi", "astronom, Ulug'bek shogirdi"),
    ]),

    topic(41, "Adabiyot", TEXT[41], [
        tf("Navoiy \"Xamsa\" muallifi.", "T", "U besh dostondan iborat."),
        tf("Jomiy asosan turkiy tilda yozgan.", "F", "U fors tilida yozgan."),
        tf("Xondamir Mirxondning nabirasi.", "T", "U bobosining asarini tugatgan."),
        tf("Lutfiy Navoiydan keyin tug'ilgan.", "F", "Lutfiy 1366-yilda tug'ilgan."),
        mcq("\"Ravzat us-safo\" muallifi kim?", ["Mirxond", "Navoiy", "Atoiy", "Behzod"], "Tarixiy asar."),
        mcq("Navoiyning adabiyotdagi xizmati nima?", ["Turkiy tilda buyuk asar yozish mumkinligini isbotladi", "Bosmaxona ochdi", "Nasta'liqni yaratdi", "Rasadxona qurdi"], "U turkiy tilni yuksaltirdi."),
        mcq("Navoiyning ustozi va do'sti kim?", ["Abdurahmon Jomiy", "Firdavsiy", "Ibn Arabshoh", "Klavixo"], "Fors-tojik shoiri."),
        mcq("\"Habib us-siyar\" nima haqida?", ["Tarix haqida", "Tibbiyot haqida", "Yulduzlar haqida", "Musiqa haqida"], "Muallifi Xondamir."),
    ], terms=[
        ("Xamsa", "besh dostondan iborat asar"),
        ("G'azal", "qisqa lirik she'r"),
        ("Mumtoz adabiyot", "eng yuksak, namunali adabiyot"),
    ], dates=[
        ("1441–1501-yillar", "Alisher Navoiy hayoti"),
        ("1414–1492-yillar", "Abdurahmon Jomiy hayoti"),
    ], people=[
        ("Lutfiy", "turkiy shoir (1366–1465)"),
        ("Alisher Navoiy", "\"Xamsa\" muallifi"),
        ("Mirxond", "tarixchi"),
        ("Xondamir", "tarixchi, Navoiy shogirdi"),
    ]),

    topic(42, "Tasviriy san'at", TEXT[42], [
        tf("Behzodni \"Ikkinchi Moniy\" deb atashgan.", "T", "Moniy afsonaviy rassom hisoblangan."),
        tf("Sahhof she'r yozgan.", "F", "U kitobni muqovalagan."),
        tf("Nasta'liq — xat uslubi.", "T", "Uni Mirali Tabriziy yaratgan."),
        tf("XV asrda Hirotda bosmaxona ishlagan.", "F", "Kitoblar qo'lda ko'chirilgan."),
        mcq("1429-yilda Hirotda qaysi asar bezatildi?", ["\"Shohnoma\"", "\"Xamsa\"", "\"Hidoya\"", "\"Tib qonunlari\""], "20 ta rasm ishlangan."),
        mcq("\"Xattotlar sultoni\" kim?", ["Sultonali Mashhadiy", "Boysung'ur", "Behzod", "Mahmud Muzahhib"], "50 dan ortiq kitobi saqlangan."),
        mcq("Miniatura nima?", ["Kichik, nafis rasm", "Katta haykal", "Xat uslubi", "Bino turi"], "Ko'pincha kitoblarda ishlangan."),
        mcq("Navoiyni hassaga tayangan holda kim chizgan?", ["Mahmud Muzahhib", "Mirali Tabriziy", "Xondamir", "Lutfiy"], "Mashhur portret."),
    ], terms=[
        ("Musavvir", "rassom"),
        ("Lavvoh", "sahifani naqsh bilan bezovchi"),
        ("Sahhof", "kitob muqovalovchi"),
        ("Miniatura", "kichik nafis rasm"),
    ], dates=[
        ("1429-yil", "bezatilgan \"Shohnoma\" nusxasi"),
        ("1455–1536-yillar", "Kamoliddin Behzod hayoti"),
    ], people=[
        ("Kamoliddin Behzod", "Hirot miniatura maktabi ustasi"),
        ("Sultonali Mashhadiy", "mashhur xattot"),
        ("Boysung'ur", "shahzoda, kitob san'ati homiysi"),
    ]),
]
