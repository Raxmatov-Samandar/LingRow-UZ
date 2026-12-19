"""9-sinf «Jahon tarixi» (2024) — 1–4-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Usmoniylar 1453-yilda Sharq savdosini butunlay "yopib qo'ymagan", uni nazoratga olib, qimmatlashtirgan.
- Vasko da Gamaga Hind okeanida aynan Ahmad ibn Majid yo'l ko'rsatgani isbotlanmagan — "tajribali lotsman" deyildi.
- Panama (1519) Amerikadagi birinchi yevropacha shahar emas (Santo-Domingo 1496–1498) — Tinch okeani sohilidagi birinchisi.
- L. Torres Avstraliyani kashf etmagan: 1606-yilda u Yangi Gvineya bilan Avstraliya orasidagi bo'g'ozdan o'tgan.
- Antverpen Gollandiyada emas, Janubiy Niderlandda (hozirgi Belgiya); undan keyin Amsterdam yuksalgan.
- Geliotsentrik nazariyaga Galiley emas, Kopernik asos solgan. "Globus" teatri 1613-yilda yongan.
- Vorms yig'ini (1521) papa sudi emas, imperator Karl V chaqirgan reyxstag edi. "Protestant" nomi 1529-yildan.
- Iso jamiyati 1534-yilda tuzilib, 1540-yilda papa tomonidan tasdiqlangan.
- Ispaniya 1609-yilda faqat 12 yillik yarash tuzgan; Gollandiyani rasman 1648-yilda tan olgan.
  Filipp II 1581-yilda taxtdan mahrum deb e'lon qilingan.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. Yevropada Yangi davrning boshlanishi"

TEXT = {
    1: [
        "## Sabablari",
        "XV asrda Hind okeani gavjum savdo maydoni edi: Gujarot savdogarlari Adan va Malakka orasida mato, ziravor va chinni tashir, xitoyliklar Okinava orqali Yaponiya, Koreya va Janubi-Sharqiy Osiyo bilan savdo qilardi. 1453-yilda Usmoniylar Konstantinopolni olgach, Sharq tovarlari yo'li ularning nazoratiga o'tdi va yevropaliklar uchun ziravor, qand, bo'yoq qimmatlashdi. Kompas, usturlob, yaxshiroq xaritalar va yelkanli karavellalar uzoq suzish imkonini berdi. Yevropaliklar Hindistonga yangi dengiz yo'lini izlay boshladi.",
        "## Kolumb va Vasko da Gama",
        "Ispaniya xizmatidagi Xristofor Kolumb 1492-yil 3-avgustda uch kema — \"Santa-Mariya\", \"Pinta\" va \"Ninya\" bilan yo'lga chiqib, 12-oktabrda San Salvador oroliga yetdi, keyin Kuba va Gaitini ochdi. U yerni Hindiston deb o'ylagani uchun aholini hindular deb atadi. Portugaliyalik Vasko da Gama Ezgu umid burnini aylanib o'tib, 1498-yilda tajribali lotsman yordamida Hindistonning Kalikut portiga yetdi. Amerigo Vespuchchi Kolumb ochgan yerlar yangi qit'a ekanini aytdi va qit'a uning nomi bilan ataldi.",
        "## Dunyo bo'ylab birinchi sayohat",
        "1519-yilda Fernando Magellan Ispaniya bayrog'i ostida yo'lga chiqdi, Janubiy Amerika janubidagi bo'g'ozdan o'tib, ulkan okeanga chiqdi va uni Tinch deb atadi. O'zi 1521-yilda Filippinda jangda halok bo'ldi, 1522-yilda Ispaniyaga 18 kishi qaytdi. Yerning sharsimonligi amalda isbotlandi. 1606-yilda gollandiyalik Villem Yanszon Avstraliya qirg'og'iga yetdi, 1642-yilda Abel Tasman uning alohida qit'a ekanini ko'rsatib, Yangi Zelandiyani ochdi.",
        "## Oqibatlari",
        "Amerikaning bosib olinishi konkista deb ataladi. Uning oltin va kumush konlari Yevropaga oqib keldi, tub aholi esa urush, og'ir mehnat va kasalliklardan qirildi. Savdo yo'llari O'rtayer dengizidan Atlantikaga ko'chdi, jahon bozori va mustamlaka tizimi shakllandi, kapitalning dastlabki jamg'arilishi tezlashdi.",
    ],
    2: [
        "## Narx-navo inqilobi",
        "Amerikadan kelgan oltin va kumush Yevropada pulni ko'paytirdi, tovar esa unchalik ko'paymadi. Natijada asrlar davomida deyarli o'zgarmagan narxlar keskin oshdi. Bu jarayon narx-navo inqilobi deb ataldi. Oilalar natural xo'jalik bilan kun ko'ra olmay, bozor uchun mahsulot ishlab chiqarishga o'tdi.",
        "## Birja, bank va aksiya",
        "Angliya, Niderland va Fransiyada savdogarlar yarmarkalar o'rniga birjalarda ulgurji shartnoma tuza boshladi. Genuyadagi Avliyo Georgiy banki zamonaviy banklarning ilk namunalaridan bo'ldi. Uzoq va xavfli savdo uchun savdogarlar aksionerlik kompaniyalariga birlashdi: har bir a'zo mablag' qo'shib, foydadan ulush beradigan aksiya olardi.",
        "## Manufaktura",
        "Raqobat mahsulotni tez, arzon va sifatli tayyorlashni talab qildi. Dehqonlar ko'p dalali ekishga o'tdi, suv charxpalagi va shamol tegirmoni keng ishlatildi. Boy savdogar ustaxonasini yo'qotgan hunarmandlarni bir bino ostiga yig'ib, har biriga ishning bir qismini topshirdi. Mehnat taqsimotiga va qo'l hunariga asoslangan bunday korxona manufaktura deb ataladi. Mahsulot va foyda egasiga, ish haqi esa yollanma ishchiga tegardi — kapitalistik munosabatlar shunday shakllandi.",
        "## Yangi jamiyat",
        "Jamiyatda tadbirkorlar — burjuaziya va mol-mulksiz yollanma ishchilar — proletariat paydo bo'ldi. Boyigan tadbirkorlar zodagonlar bilan qarindosh tutinib, yangi zodagonlarga aylandi. Odamlar endi tabaqaga emas, kapitali va daromadiga qarab ajraladigan sinfiy jamiyatga o'tdi.",
        "## Shaharlar",
        "Okean savdosi avval Lissabon va Sevilyani boyitdi, Italiya shaharlari esa ahamiyatini yo'qotdi. XVI asrda savdo markazi Antverpenga, keyin Amsterdam va Londonga ko'chdi. Parij markazlashgan Fransiyaning poytaxti sifatida o'sdi, ammo diniy urushlar va vabo uning rivojini sekinlashtirdi.",
    ],
    3: [
        "## Gumanizm",
        "Yangi davr boshida Yevropa madaniyati misli ko'rilmagan darajada yuksaldi. Ijodkorlar antik davr merosiga murojaat qildi, lotin tili yonida italyan, ispan, fransuz tillarida asarlar yozildi. Insonni olamning markaziga qo'ygan, uning qadri va noyobligini ulug'lagan oqim gumanizm deb ataldi. U XIV–XV asrlarda Italiyada paydo bo'ldi. Ingliz davlat arbobi Tomas Mor \"Utopiya\" asarida adolatli jamiyatni tasvirladi; shundan beri ro'yobga chiqmaydigan orzu utopiya deyiladi.",
        "## Adabiyot",
        "Uilyam Shekspir (1564–1616) \"Hamlet\", \"Otello\", \"Qirol Lir\" va \"Romeo va Julyetta\" asarlarini yozdi; ular Londonning \"Globus\" teatrida qo'yilgan. Ispan yozuvchisi Migel de Servantes \"Don Kixot\"da adolatsizlikka qarshi kurashgan so'nggi oliyjanob ritsar obrazini yaratdi.",
        "## San'at",
        "Leonardo da Vinchi (1452–1519) rassom, muhandis va olim edi, uning \"Mona Liza\"si dunyoga mashhur. Rafael Santi \"Sikstin madonnasi\"ni, gollandiyalik Rembrandt \"Adashgan o'g'ilning qaytishi\"ni chizdi. Mikelanjelo Buonarroti yaxlit marmardan balandligi 5 metrdan oshiq \"David\" haykalini yo'ndi.",
        "## Fan inqilobi",
        "Polyak astronomi Nikolay Kopernik Yer Quyosh atrofida va o'z o'qi atrofida aylanishini isbotlab, geliotsentrik ta'limotga asos soldi. Jordano Bruno olamning cheksizligi haqidagi fikri uchun 1600-yilda gulxanda yoqildi. Galileo Galiley osmonni teleskopda kuzatib, Kopernikni tasdiqladi. Isaak Nyuton butun olam tortishish qonunini kashf etdi. Faylasuf Jon Lokk insonning yashash, erkinlik va mulkka bo'lgan tabiiy huquqlari hamda hokimiyatni bo'lish g'oyasini ilgari surdi.",
    ],
    4: [
        "## Sabablari",
        "XVI asr boshida yevropaliklar katolik cherkovidan norozi edi. Ibodat tushunarsiz lotin tilida o'tar, ruhoniylar hashamatda yashar, cherkov soliqlar va gunohni kechirish yorlig'i — indulgensiya sotib boyirdi. Hukmdorlarga papaning davlat ishlariga aralashuvi yoqmasdi. Cherkovni isloh qilish harakati Reformatsiya deb ataldi.",
        "## Martin Lyuter",
        "1517-yilda Vittenberg universiteti professori Martin Lyuter indulgensiyalarga qarshi 95 tezisini e'lon qildi. Nemischaga tarjima qilingan tezislar butun Germaniyaga tarqaldi. 1521-yilda Vormsdagi reyxstagda u fikridan qaytishdan bosh tortdi. 1524-yilda Tomas Myunser qatnashgan Buyuk dehqonlar urushi boshlandi; qo'zg'olon bostirilib, Myunser qatl etildi. 1529-yilda katoliklar cheklovlariga norozilik bildirgan lyuteranlar protestantlar deb atala boshladi.",
        "## Kalvinizm va kontrreformatsiya",
        "Jenevada Jan Kalvin mehnat va tejamkorlikni ulug'laydigan ta'limot yaratdi, u tadbirkorlarga ma'qul keldi. Protestantlar Injilni o'zi o'qishi kerak bo'lgani uchun savodxonlik oshdi. Katolik cherkovi qarshi kurash — kontrreformatsiya boshladi: Ignatiy Loyola tuzgan Iso jamiyati (iyezuitlar) 1540-yilda tasdiqlandi, inkvizitsiya kuchaydi, taqiqlangan kitoblar ro'yxati tuzildi. G'arbiy Yevropa katolik va protestant qismlariga bo'lindi.",
        "## Niderland inqilobi",
        "Ispaniyaga qaram Niderlandda kalvinistlar ta'qib qilinar, soliqlar og'ir edi. Filipp II siyosatiga qarshi qo'zg'olonga Villem van Oranye boshchilik qildi, kurashchilar o'zini gyozlar deb atadi. 1579-yilda shimoliy viloyatlar Utrext uniyasini tuzdi, 1581-yilda Filipp II hokimiyatidan voz kechdi. Gollandiya Respublikasi bilan Ispaniya 1609-yilda yarash tuzdi, 1648-yilda uning mustaqilligini rasman tan oldi. U Yevropadagi birinchi burjua respublikasi bo'ldi.",
    ],
}

TOPICS = [
    topic(1, "Buyuk geografik kashfiyotlar. Mustamlaka tizimining shakllanishi", TEXT[1], [
        tf("Kolumb 1492-yilda uchta kema bilan yo'lga chiqqan.", "T", "\"Santa-Mariya\", \"Pinta\" va \"Ninya\"."),
        tf("Magellan dunyo aylanib, Ispaniyaga o'zi qaytib kelgan.", "F", "U 1521-yilda Filippinda halok bo'lgan."),
        tf("Kashfiyotlardan keyin savdo yo'llari Atlantika okeaniga ko'chgan.", "T", "O'rtayer dengizi ahamiyati pasaydi."),
        tf("Kolumb o'zi ochgan yerlarni yangi qit'a deb e'lon qilgan.", "F", "U Hindistonga yetdim deb o'ylagan."),
        mcq("Hindistonga dengiz yo'lini kim ochgan?", ["Vasko da Gama", "Amerigo Vespuchchi", "Abel Tasman", "Villem Yanszon"], "1498-yilda Kalikutga yetgan."),
        mcq("Tinch okeaniga nom bergan dengizchi kim?", ["Fernando Magellan", "Xristofor Kolumb", "Vasko da Gama", "Luis Torres"], "Suzish davrida bo'ron bo'lmagan."),
        mcq("Amerikaning ispanlar tomonidan bosib olinishi qanday ataladi?", ["Konkista", "Rekonkista", "Reformatsiya", "Uniya"], "Ispancha \"bosib olish\"."),
        mcq("Avstraliyaning alohida qit'a ekanini kim ko'rsatgan?", ["Abel Tasman", "Fernando Magellan", "Ahmad ibn Majid", "Amerigo Vespuchchi"], "1642-yilda."),
    ], terms=[
        ("Karavella", "XV–XVII asrlardagi yelkanli kema"),
        ("Konkista", "Amerikaning ispanlar tomonidan bosib olinishi"),
        ("Metis", "yevropalik va hindu nikohidan tug'ilgan kishi"),
    ], dates=[
        ("1492-yil 12-oktabr", "Kolumb Amerikaga yetdi"),
        ("1498-yil", "Vasko da Gama Hindistonda"),
        ("1519–1522-yillar", "dunyo bo'ylab birinchi sayohat"),
        ("1642-yil", "Tasman sayohati"),
    ], people=[
        ("Xristofor Kolumb", "Amerikani ochgan dengizchi"),
        ("Vasko da Gama", "Hindistonga dengiz yo'lini ochgan"),
        ("Fernando Magellan", "dunyo bo'ylab ekspeditsiya boshlig'i"),
    ]),

    topic(2, "G'arbiy Yevropa mamlakatlarida industrial jamiyat asoslarining yaratilishi", TEXT[2], [
        tf("Narx-navo inqilobiga Amerikadan kelgan oltin va kumush sabab bo'lgan.", "T", "Pul ko'payib, uning qadri tushgan."),
        tf("Manufakturada mehnat taqsimoti bo'lgan.", "T", "Har kim ishning bir qismini bajargan."),
        tf("Manufaktura mashinalarga asoslangan korxona edi.", "F", "U qo'l hunariga asoslangan."),
        tf("Okean savdosi Italiya shaharlarining ahamiyatini oshirdi.", "F", "Aksincha, ular chetda qoldi."),
        mcq("Aksiya nima?", ["Foydadan ulush beruvchi qimmatbaho qog'oz", "Savdo kemasi", "Soliq turi", "Hunarmandlar uyushmasi"], "Aksionerlik kompaniyasi chiqaradi."),
        mcq("Yollanma ishchilar sinfi qanday ataladi?", ["Proletariat", "Burjuaziya", "Yangi zodagonlar", "Gildiya"], "Ular faqat mehnatini sotadi."),
        mcq("Antverpendan keyin savdo markazi qaysi shaharlarga ko'chdi?", ["Amsterdam va London", "Venetsiya va Genuya", "Lissabon va Sevilya", "Parij va Vena"], "Shimoliy dengiz bo'yidagi markazlar."),
        mcq("Avliyo Georgiy banki qaysi shaharda bo'lgan?", ["Genuya", "London", "Antverpen", "Sevilya"], "XV asrda paydo bo'lgan."),
    ], terms=[
        ("Kapital", "foyda keltiradigan mulk va mablag'"),
        ("Birja", "ulgurji savdo va qimmatli qog'ozlar maydoni"),
        ("Manufaktura", "mehnat taqsimoti bor qo'l mehnati korxonasi"),
        ("Burjuaziya", "kapital egalari sinfi"),
    ], dates=[
        ("XV asr", "Avliyo Georgiy banki"),
        ("XVI asr", "narx-navo inqilobi"),
    ]),

    topic(3, "Gumanizm: G'arbiy Yevropada Yangi davr madaniyati va fani", TEXT[3], [
        tf("Gumanizm dastlab Italiyada paydo bo'lgan.", "T", "XIV–XV asrlarda."),
        tf("\"Don Kixot\" muallifi Shekspir.", "F", "Uni Servantes yozgan."),
        tf("Jordano Bruno gulxanda yoqilgan.", "T", "Olam cheksiz degan fikri uchun."),
        tf("Rembrandt italiyalik haykaltarosh edi.", "F", "U gollandiyalik rassom."),
        mcq("\"Utopiya\" asarini kim yozgan?", ["Tomas Mor", "Jon Lokk", "Isaak Nyuton", "Migel de Servantes"], "Ideal davlat tasvirlangan."),
        mcq("Geliotsentrik ta'limotga kim asos solgan?", ["Nikolay Kopernik", "Leonardo da Vinchi", "Isaak Nyuton", "Rafael Santi"], "Yer Quyosh atrofida aylanadi."),
        mcq("\"David\" haykalining muallifi kim?", ["Mikelanjelo", "Rafael", "Leonardo da Vinchi", "Rembrandt"], "Yaxlit marmardan yo'nilgan."),
        mcq("Tabiiy huquqlar ta'limotini kim ilgari surgan?", ["Jon Lokk", "Galileo Galiley", "Nikolay Kopernik", "Uilyam Shekspir"], "Yashash, erkinlik, mulk huquqi."),
    ], terms=[
        ("Gumanizm", "insonni oliy qadriyat deb biluvchi qarash"),
        ("Utopiya", "ro'yobga chiqmaydigan orzu"),
        ("Geliotsentrizm", "Quyosh markazda degan ta'limot"),
    ], dates=[
        ("1452–1519-yillar", "Leonardo da Vinchi"),
        ("1564–1616-yillar", "Uilyam Shekspir"),
        ("1600-yil", "Jordano Bruno qatl etildi"),
    ], people=[
        ("Tomas Mor", "ingliz gumanisti, \"Utopiya\" muallifi"),
        ("Galileo Galiley", "osmonni teleskopda kuzatgan olim"),
        ("Isaak Nyuton", "tortishish qonunini kashf etgan"),
        ("Jon Lokk", "tabiiy huquqlar faylasufi"),
    ]),

    topic(4, "Yevropada Reformatsiya: Yangi davr qadriyatlarining shakllanishi", TEXT[4], [
        tf("Lyuter 95 tezisini indulgensiyalarga qarshi yozgan.", "T", "1517-yilda Vittenbergda."),
        tf("Iyezuitlar Reformatsiyani qo'llab-quvvatlagan.", "F", "Ular katolik cherkovini himoya qilgan."),
        tf("Niderland Ispaniyaga qarshi kurashgan.", "T", "Natijada Gollandiya Respublikasi tuzildi."),
        tf("Dehqonlar urushi Tomas Myunser g'alabasi bilan tugagan.", "F", "Qo'zg'olon bostirilib, u qatl etilgan."),
        mcq("Kalvinizmga qaysi shaharda asos solingan?", ["Jeneva", "Vittenberg", "Vorms", "Rim"], "Jan Kalvin ta'limoti."),
        mcq("Iso jamiyatining asoschisi kim?", ["Ignatiy Loyola", "Filipp II", "Martin Lyuter", "Villem van Oranye"], "Ispan zodagoni."),
        mcq("Utrext uniyasi qachon tuzilgan?", ["1579-yil", "1517-yil", "1540-yil", "1648-yil"], "Shimoliy viloyatlar ittifoqi."),
        mcq("Indulgensiya nima?", ["Gunohni kechirish yorlig'i", "Cherkov sudi", "Ibodat kitobi", "Harbiy ittifoq"], "Cherkov uni pulga sotgan."),
    ], terms=[
        ("Reformatsiya", "katolik cherkovini isloh qilish harakati"),
        ("Kontrreformatsiya", "katolik cherkovining Reformatsiyaga qarshi kurashi"),
        ("Inkvizitsiya", "cherkov sudi"),
        ("Gyozlar", "Niderlandda ispanlarga qarshi kurashchilar"),
    ], dates=[
        ("1517-yil", "Lyuterning 95 tezisi"),
        ("1524–1526-yillar", "Germaniyada dehqonlar urushi"),
        ("1579-yil", "Utrext uniyasi"),
        ("1648-yil", "Ispaniya Gollandiyani tan oldi"),
    ], people=[
        ("Martin Lyuter", "nemis Reformatsiyasi asoschisi"),
        ("Jan Kalvin", "kalvinizm asoschisi"),
        ("Villem van Oranye", "Niderland inqilobi yetakchisi"),
    ]),
]
