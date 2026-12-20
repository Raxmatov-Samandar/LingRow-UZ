"""8-sinf «Jahon tarixi» (2019) — I bob, 1–4-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Geliosentrik nazariyaga Kopernik asos solgan, Galiley uni kuzatishlar bilan tasdiqlagan (darslikda asoschi — Galiley).
- Kanar orollari portugallar kashfiyoti emas (avvaldan ma'lum bo'lgan) — ro'yxatga kiritilmadi.
- «Protestantlar» nomi 1529-yildagi reyxstagdan keyin paydo bo'lgan (sana qo'shildi).
- Magellan ekspeditsiyasi Ispaniya xizmatida bo'lgan; o'zi 1521-yilda halok bo'lgan (qo'shildi).
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. Yevropada yangi davrning shakllanishi"

TEXT = {
    1: [
        "## Sabablari",
        "XV–XVII asrlarda yevropaliklar yangi yerlar va dengiz yo'llarini ochgan jarayon Buyuk geografik kashfiyotlar deyiladi. Usmoniylar Vizantiyani qulatgach, O'rtayer dengizi orqali Sharqqa boradigan savdo yo'llari yopildi, ziravor va matolarni keltirish uchun yangi yo'l kerak bo'ldi. Okeanda suza oladigan karavella, takomillashgan kompas, usturlob va xaritalar uzoq safarlarga imkon berdi.",
        "## Portugallar",
        "Kashfiyotlarni Portugaliya boshladi, bunda shahzoda Genrix Dengizchining xizmati katta. XV asr oxirida Bartolomeu Diash Afrikaning janubiy burnini aylanib o'tdi, u Yaxshi Umid burni deb ataldi. Vasko da Gama 1497-yilda yo'lga chiqib, arab dengizchisi Ahmad ibn Majid yordamida 1498-yilda Hindistonga yetdi.",
        "## Amerikaning ochilishi",
        "Ispaniya xizmatidagi Xristofor Kolumb g'arbga suzib, 1492-yil 12-oktabrda Bagama orollaridan biriga yetib keldi. U bu yerni Hindiston deb o'yladi va aholisini hindular deb atadi. Amerigo Vespuchchi esa bu yangi materik ekanini ko'rsatdi, qit'a uning nomi bilan atala boshlandi.",
        "## Dunyo bo'ylab safar va Avstraliya",
        "1519–1522-yillarda Fernando Magellan boshlagan ispan ekspeditsiyasi Yer sharini aylanib chiqdi va uning dumaloqligini amalda isbotladi; Magellanning o'zi 1521-yilda halok bo'ldi. 1606-yilda gollandiyalik Villem Yanszon Avstraliya qirg'og'iga tushdi, keyinroq Abel Tasman Tasmaniya orolini ochdi.",
        "## Natijalari",
        "Asosiy savdo yo'llari O'rtayer dengizidan Atlantika okeaniga ko'chdi, yevropaliklarning dunyo haqidagi bilimi kengaydi. Ayni paytda mustamlaka tizimi shakllandi, Amerikaning qadimgi sivilizatsiyalari vayron qilindi, qul savdosi xalqaro tus oldi.",
    ],
    2: [
        "## Narx-navo inqilobi",
        "Amerikadan Yevropaga juda ko'p oltin va kumush keltirildi. Tangalar ko'paygani sari tovarlar narxi tez o'sdi, bu hodisa \"narx-navo inqilobi\" deb ataldi. Natural xo'jalik bilan yashash qiyinlashdi, ko'p oilalar mahsulotini bozorda sota boshladi.",
        "## Birja, bank va kompaniyalar",
        "Savdogarlar yirik shaharlardagi birjalarda ulgurji shartnoma tuzadigan bo'ldi. XV asrda Genuyada zamonaviy ko'rinishdagi ilk bank — Avliyo Georgiy banki paydo bo'ldi. Uzoq va xavfli savdo uchun aksionerlik kompaniyalari tuzildi: a'zolar mablag' qo'shib, foydadan ulush beradigan aksiyaga ega bo'lardi.",
        "## Manufaktura",
        "Raqobat mahsulotni tez, arzon va sifatli tayyorlashni talab qildi. Boy tadbirkorlar hunarmandlarni bitta binoga yig'ib, har biriga ishning bir qismini topshirdi. Mehnat taqsimotiga, lekin hali qo'l mehnatiga asoslangan bunday yirik korxona manufaktura deyiladi. Mahsulot egasiga tegishli bo'lib, ishchilar ish haqi olardi. Dehqonchilikda ham ko'p dalali ekishga o'tildi.",
        "## Yangi sinflar",
        "Tadbirkor savdogar, hunarmand va fermerlardan burjuaziya qatlami shakllandi. Zodagonlardan unvon sotib olgan va ular bilan quda bo'lgan boylar yangi zodagonlar deb ataldi. Yeri va mehnat quroli yo'q odamlar yollanma ishchi — proletariatga aylandi. Odamlar endi kelib chiqishiga emas, boyligiga qarab farqlandi: sinfiy jamiyat yuzaga keldi.",
        "## Shaharlar",
        "Yangi dengiz yo'llari avval Lissabon va Sevilyani boyitdi, Italiya shaharlari esa avvalgi mavqeyini yo'qotdi. XVI asrning ikkinchi yarmida savdo markazi Antverpenga, keyin Temza bo'yidagi Londonga ko'chdi.",
    ],
    3: [
        "## Norozilik sabablari",
        "O'rta asrlar oxirida Yevropada katolik cherkovidan norozilik kuchaydi. Ibodat oddiy odamlar tushunmaydigan lotin tilida o'tardi, cherkov boyligi va soliqlari xalqni bezdirdi. Ayniqsa indulgensiya — gunohlar kechirilgani haqidagi yorliqning pulga sotilishi qoralandi. Hukmdorlar ham papaning davlat ishlariga aralashishini istamasdi.",
        "## Martin Lyuter",
        "1517-yilda Vittenberg universiteti professori Martin Lyuter indulgensiyalarga qarshi \"95 tezis\"ini e'lon qildi. Shu bilan cherkovni isloh qilish harakati — Reformatsiya boshlandi. Lyuter Vormsda o'z fikridan qaytmadi, tarafdorlari lyuteranlar deb ataldi. 1529-yilda ular katoliklar qaroriga norozilik bildirgach, protestantlar degan nom paydo bo'ldi.",
        "## Dehqonlar urushi",
        "1524-yilda Germaniyada soliq va majburiyatlardan ezilgan dehqonlar qo'zg'oldi. Ularga ruhoniy Tomas Myunser boshchilik qildi. Harakat Buyuk dehqonlar urushi nomini oldi, ammo 1526-yil boshiga kelib bostirildi, Myunser qatl etildi.",
        "## Kalvinizm",
        "Jenevada fransuz Jan Kalvin yangi ta'limot yaratdi. Uning \"Duo o'qi va ishla!\" shiori tejamkor burjuaziyaga ma'qul keldi. Protestantlik mamlakatlarida milliy cherkovlar tuzildi, qirol hokimiyati kuchaydi, Injilni mustaqil o'qish ehtiyoji savodxonlikni oshirdi.",
        "## Kontrreformatsiya",
        "Katolik cherkovi qarshi kurash — kontrreformatsiyani boshladi. 1540-yilda Ignatiy Loyola asos solgan iyezuitlar ordeni tasdiqlandi, inkvizitsiya sudi dindan qaytganlarni jazoladi, taqiqlangan kitoblar ro'yxati tuzildi. G'arbiy Yevropa katolik va protestant qismlarga bo'lindi.",
    ],
    4: [
        "## Uyg'onish davri",
        "XIV asrda Italiyada antik madaniyatga qiziqish qayta jonlandi, bu davr Renessans — Uyg'onish deb ataldi. Lotin tili yonida italyan, ispan, fransuz kabi xalq tillarida ham adabiyot yaratila boshladi.",
        "## Gumanizm",
        "Olamga dunyoviy ko'z bilan qarab, insonni ulug'lagan mutafakkirlar gumanistlar deb ataldi. Ular har bir shaxsning qadri va noyobligini ta'kidladi. Ingliz siyosatchisi Tomas Mor (1478–1535) adolatli davlat haqida \"Utopiya\" asarini yozdi; bu so'z \"mavjud bo'lmagan joy\" ma'nosini beradi.",
        "## Adabiyot",
        "Ingliz dramaturgi Uilyam Shekspir (1564–1616) \"Hamlet\", \"Otello\", \"Qirol Lir\", \"Romeo va Juletta\" asarlarini yaratdi. Ispan yozuvchisi Migel de Servantes \"Don Kixot\"da adolatsizlikka qarshi otlangan xayolparast ritsarni tasvirladi.",
        "## San'at",
        "Leonardo da Vinchi (1452–1519) rassom, me'mor va ixtirochi bo'lib, \"Mona Liza\"ni chizdi. Rafael \"Sikstin madonnasi\" bilan, haykaltarosh Mikelanjelo \"David\" haykali bilan mashhur. XVII asrda golland rassomi Rembrandt \"Adashgan o'g'ilning qaytishi\" asarini yaratdi.",
        "## Fan",
        "Polyak astronomi Nikolay Kopernik Yer o'z o'qi va Quyosh atrofida aylanishini asoslab, geliosentrik nazariyani yaratdi. Jordano Bruno olam cheksiz degani uchun 1600-yilda gulxanda yoqildi. Galileo Galiley osmonni teleskop bilan kuzatib, Kopernik fikrini tasdiqladi. Isaak Nyuton butun olam tortishish qonunini ochdi. Jon Lokk insonning yashash, erkinlik va mulk huquqlari hamda hokimiyatni bo'lish haqidagi ta'limotni ilgari surdi.",
    ],
}

TOPICS = [
    topic(1, "Buyuk geografik kashfiyotlar va ularning tarixiy ahamiyati", TEXT[1], [
        tf("Vasko da Gama 1498-yilda dengiz orqali Hindistonga yetib bordi.", "T", "U 1497-yilda yo'lga chiqib, 1498-yilda Hindistonga yetdi."),
        tf("Kolumb yangi materik ochganini darhol tushungan.", "F", "U bu yerlarni Hindiston deb o'ylagan."),
        tf("Kashfiyotlardan keyin savdo yo'llari Atlantika okeanidan O'rtayer dengiziga ko'chdi.", "F", "Aksincha: O'rtayer dengizidan Atlantikaga ko'chdi."),
        tf("Kolumbning birinchi safarida 90 nafar dengizchi qatnashgan.", "N", "Matnda dengizchilar soni aytilmagan."),
        mcq("Kolumb Bagama orollariga qachon yetib kelgan?", ["1492-yil 12-oktabrda", "1497-yil 8-iyulda", "1519-yil 20-sentabrda", "1522-yil 6-sentabrda"], "1492-yil 12-oktabr — Amerika ochilgan kun."),
        mcq("Yer sharini birinchi bo'lib aylanib chiqqan ekspeditsiyani kim boshlagan?", ["Fernando Magellan", "Abel Tasman", "Bartolomeu Diash", "Villem Yanszon"], "Magellan ekspeditsiyasi 1519–1522-yillarda Yerni aylanib chiqdi."),
        mcq("Yaxshi Umid burnini kim birinchi bo'lib aylanib o'tgan?", ["Bartolomeu Diash", "Amerigo Vespuchchi", "Xristofor Kolumb", "Genrix Dengizchi"], "Diash XV asr oxirida Afrika janubini aylanib o'tdi."),
        mcq("Karavella nima?", ["okeanda suza oladigan yelkanli kema", "dengiz xaritasi", "yo'nalish ko'rsatuvchi asbob", "savdo kompaniyasi"], "Karavella — shamolga qarshi ham suza oladigan yelkanli kema."),
    ], terms=[("Karavella", "XV–XVII asrlarda keng tarqalgan yelkanli kema"), ("Ekspeditsiya", "maxsus maqsad bilan uyushtirilgan safar")],
        dates=[("1492", "Kolumb Amerikaga yetib keldi"), ("1498", "Vasko da Gama Hindistonga yetdi"), ("1519–1522", "dunyo bo'ylab birinchi safar"), ("1606", "Yanszon Avstraliya qirg'og'iga tushdi")],
        people=[("Xristofor Kolumb", "Ispaniya xizmatidagi dengizchi, Amerikani ochgan"), ("Vasko da Gama", "Hindistonga dengiz yo'lini ochgan portugal"), ("Fernando Magellan", "dunyo bo'ylab safarni boshlagan dengizchi"), ("Amerigo Vespuchchi", "Amerika yangi materik ekanini ko'rsatgan sayyoh")]),
    topic(2, "Yangi davr boshlarida G'arbiy Yevropa mamlakatlarida industrial jamiyatning shakllanishi", TEXT[2], [
        tf("\"Narx-navo inqilobi\"ga Amerikadan ko'p oltin va kumush kelishi sabab bo'ldi.", "T", "Tanga ko'paygani sari narxlar oshdi."),
        tf("Manufakturada ish asosan mashinalar yordamida bajarilgan.", "F", "Manufaktura qo'l mehnatiga asoslangan."),
        tf("Yangi dengiz yo'llari ochilgach, Italiya shaharlarining savdodagi mavqeyi oshdi.", "F", "Italiya shaharlari yangi yo'llardan chetda qoldi."),
        tf("Genuyadagi Avliyo Georgiy bankiga 100 nafar savdogar asos solgan.", "N", "Asoschilar soni matnda yo'q."),
        mcq("Aksiya egasiga nima beradi?", ["kompaniya foydasidan ulush", "zodagonlik unvoni", "soliqdan ozodlik", "yer mulki"], "Aksiya — foydadan ulush olish huquqini beruvchi qog'oz."),
        mcq("Zamonaviy ko'rinishdagi ilk bank qayerda paydo bo'lgan?", ["Genuyada", "Londonda", "Antverpenda", "Lissabonda"], "Avliyo Georgiy banki Genuyada ochilgan."),
        mcq("Mehnat quroli bo'lmagan yollanma ishchilar qanday ataladi?", ["proletariat", "burjuaziya", "yangi zodagonlar", "gildiya"], "Proletariat — yollanma ishchilar sinfi."),
        mcq("XVI asrning ikkinchi yarmida savdo markazi avval qaysi shaharga ko'chdi?", ["Antverpenga", "Venetsiyaga", "Parijga", "Sevilyaga"], "Avval Antverpen, keyin London asosiy markazga aylandi."),
    ], terms=[("Birja", "ulgurji savdo shartnomalari tuziladigan joy"), ("Manufaktura", "mehnat taqsimoti va qo'l mehnatiga asoslangan yirik korxona"), ("Burjuaziya", "ishlab chiqarish vositalariga ega tadbirkorlar sinfi"), ("Proletariat", "yollanma ishchilar sinfi")],
        dates=[("XV asr", "Genuyada Avliyo Georgiy banki"), ("XVI asr 2-yarmi", "savdo markazi Antverpenga ko'chdi")]),
    topic(3, "Yevropada Reformatsiya", TEXT[3], [
        tf("Reformatsiya 1517-yilda Germaniyada boshlangan.", "T", "Lyuterning \"95 tezis\"i bilan boshlangan."),
        tf("Dehqonlar urushi qo'zg'olonchilar g'alabasi bilan tugadi.", "F", "Qo'zg'olon bostirildi, Myunser qatl etildi."),
        tf("Iyezuitlar ordeni Reformatsiyani qo'llab-quvvatlash uchun tuzilgan.", "F", "U Reformatsiyaga qarshi kurashish uchun tuzilgan."),
        tf("Lyuter \"95 tezis\"ni yozishga bir yil sarflagan.", "N", "Matnda bu haqda ma'lumot yo'q."),
        mcq("Indulgensiya nima?", ["gunohlar kechirilgani haqidagi yorliq", "cherkov solig'i", "papa saylovi", "lotincha ibodat"], "Indulgensiya — papa nomidan sotilgan kechirim yorlig'i."),
        mcq("\"Duo o'qi va ishla!\" shiori kimning ta'limotiga tegishli?", ["Jan Kalvinning", "Martin Lyuterning", "Tomas Myunserning", "Ignatiy Loyolaning"], "Bu kalvinizm shiori."),
        mcq("Buyuk dehqonlar urushiga kim boshchilik qilgan?", ["Tomas Myunser", "Jan Kalvin", "Ignatiy Loyola", "Martin Lyuter"], "Ruhoniy Tomas Myunser."),
        mcq("Iyezuitlar ordeni qachon tasdiqlangan?", ["1540-yilda", "1517-yilda", "1524-yilda", "1529-yilda"], "1540-yilda papa tasdiqlagan."),
    ], terms=[("Reformatsiya", "cherkovni isloh qilish harakati"), ("Protestantlar", "katolik cherkovidan ajralgan mazhablar tarafdorlari"), ("Kontrreformatsiya", "Reformatsiyaga qarshi kurash"), ("Inkvizitsiya", "dindan qaytganlarni jazolagan cherkov sudi")],
        dates=[("1517", "\"95 tezis\""), ("1524–1526", "Germaniyada dehqonlar urushi"), ("1540", "iyezuitlar ordeni")],
        people=[("Martin Lyuter", "Reformatsiya boshlovchisi"), ("Jan Kalvin", "kalvinizm asoschisi"), ("Tomas Myunser", "dehqonlar urushi yo'lboshchisi"), ("Ignatiy Loyola", "iyezuitlar ordeni asoschisi")]),
    topic(4, "G'arbiy Yevropada yangi davr madaniyatining shakllanishi", TEXT[4], [
        tf("Gumanistlar insonning qadri va noyobligini ta'kidlagan.", "T", "Gumanizm inson shaxsini ulug'laydi."),
        tf("\"Don Kixot\" asarini Shekspir yozgan.", "F", "Uni Migel de Servantes yozgan."),
        tf("Kopernik Quyosh Yer atrofida aylanadi, deb isbotlagan.", "F", "Aksincha: Yer Quyosh atrofida aylanadi."),
        tf("Leonardo \"Mona Liza\"ni to'rt yil chizgan.", "N", "Matnda asar necha yil chizilgani aytilmagan."),
        mcq("\"Utopiya\" asarining muallifi kim?", ["Tomas Mor", "Jon Lokk", "Uilyam Shekspir", "Isaak Nyuton"], "Tomas Mor ideal davlatni tasvirlagan."),
        mcq("\"David\" haykalini kim yaratgan?", ["Mikelanjelo", "Rafael", "Rembrandt", "Leonardo da Vinchi"], "Mikelanjelo Buonarroti."),
        mcq("Butun olam tortishish qonunini kim ochgan?", ["Isaak Nyuton", "Galileo Galiley", "Jordano Bruno", "Nikolay Kopernik"], "Nyuton mexanika asoslarini yaratgan."),
        mcq("Insonning yashash, erkinlik va mulk huquqlari haqidagi ta'limot kimniki?", ["Jon Lokkniki", "Tomas Morniki", "Servantesniki", "Galileyniki"], "Jon Lokk tabiiy huquqlar ta'limotini yaratgan."),
    ], terms=[("Renessans", "Uyg'onish davri, antik madaniyatning qayta tiklanishi"), ("Gumanizm", "insonni eng oliy qadriyat deb biluvchi qarash"), ("Utopiya", "xayoldagi adolatli jamiyat"), ("Geliosentrik nazariya", "Yer va sayyoralar Quyosh atrofida aylanadi degan ta'limot")],
        dates=[("XIV asr", "Italiyada Uyg'onish davri boshlandi"), ("1600", "Jordano Bruno yoqildi")],
        people=[("Uilyam Shekspir", "ingliz dramaturgi"), ("Leonardo da Vinchi", "italiyalik rassom va ixtirochi"), ("Nikolay Kopernik", "polyak astronomi"), ("Isaak Nyuton", "ingliz fizigi va matematigi")]),
]
