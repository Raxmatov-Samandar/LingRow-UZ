"""7-sinf «Jahon tarixi» (2022) — 21, 22, 23-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikda Beruniy "Quyosh koinot markazi ekanini aniqlagan" deyilgan — u bu fikrni ehtimol sifatida muhokama qilgan;
matnda shunday berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. O'rta asr xalqlarining ijtimoiy-iqtisodiy va madaniy hayotidagi o'zgarishlar"

TEXT = {
    21: [
        "## Karolinglar uyg'onishi",
        "Ulkan imperiyani boshqarish uchun Buyuk Karlga savodli amaldor, soliqchi va sudyalar kerak edi. Rim imperiyasini tiklashni orzu qilgan Karl antik ilmlarni qayta tiklash zarurligini angladi va uning davrida \"Karolinglar uyg'onishi\" deb ataluvchi madaniy yuksalish boshlandi. U saroyiga Italiya, Ispaniya, Angliya va Irlandiyadan bilimdonlarni taklif qildi, yirik mansabdorlarga \"xalq maktablari\" ochishni buyurdi va maktablarni anglosaks rohibi Alkuinga topshirdi; Alkuin ilk darsliklarni ham yozgan. Axendagi saroyda \"Akademiya\" tuzilib, unda hukmdor, uning oilasi va saroy ahli cherkov va antik mualliflar asarlarini muhokama qilgan. Karl hayoti haqidagi ma'lumotlarni tarixchi Eyngard asaridan bilamiz; tirishqoqligi uchun zamondoshlari uni \"mehnatsevar chumoli\" deyishgan. Karl lotin va yunon tillarini bilgan, ammo yozishni o'zlashtira olmagan. Uning davrida qurilgan tosh binolardan faqat Axendagi saroy kapellasi saqlanib qolgan.",
        "## Vizantiya madaniyati",
        "Vizantiya o'z daxlsizligini saqlagani uchun uning madaniyati G'arbdagidek inqirozni boshdan kechirmadi va o'rta asrlarning ko'p qismida Yevropaning eng ilg'or mamlakati bo'lib qoldi. Xristianlik ta'sirida antik falsafa o'rnini ilohiyot egalladi. Konstantinopolda IX asrda Magnavr oliy maktabi, XI asr o'rtasida huquq va falsafa fakultetlari bo'lgan universitet ochilgan, oliy tibbiyot maktabi ishlagan. Vizantiyaliklar xaritalar chizgan, Kesariyalik Prokopiy (VI asr) va Lev Diakon (X asr) kabi tarixchilar asarlar yozgan. VII asrda ixtiro qilingan \"yunon olovi\" dengiz janglarida uzoq yillar ustunlik bergan. Tasviriy san'atda mozaika, freska (nam suvoqqa chizilgan rasm) va ikonalar yuksak darajaga yetgan. Yustinian I davrida 532–537-yillarda qurilgan Ayo Sofiya ibodatxonasining diametri 31,5 metrlik gumbazi 40 ta deraza bilan o'ralgan bo'lib, havoda muallaq turgandek tuyulgan. Rivoyatga ko'ra, Kiyev knyazi Vladimirning elchilari shu ibodatxona go'zalligidan hayratga tushgani Rusning xristianlikni Vizantiyadan qabul qilishiga ta'sir qilgan.",
        "## Maktablar",
        "G'arbiy Yevropada monastir, yepiskoplik va cherkov maktablari hamda dunyoviy maktablar bo'lib, ularda zodagon, shaharlik, ruhoniy va boy dehqon bolalari o'qigan. \"Yetti erkin san'at\" — grammatika, ritorika, dialektika, arifmetika, geometriya, astronomiya va musiqa o'qitilgan. Ta'lim lotin tilida va diniy qarashlar asosida olib borilgan, faqat XIV asrdan milliy tillarda o'qitiladigan maktablar ochila boshlagan. Turli yoshdagilar bir sinfda o'qigan, intizom juda qattiq bo'lib, itoatsizlar xivich bilan jazolangan.",
        "## Universitetlar",
        "Markazlashgan davlatlarga malakali amaldor va huquqshunoslar, shaharliklarga matematika, astronomiya va tibbiyot bilimlari kerak edi. Shu sababli XI–XII asrlarda ilk universitetlar — o'qituvchi va talabalar jamoalari paydo bo'ldi; ular davlatga ham, mahalliy cherkovga ham emas, faqat Rim papasiga bo'ysungan. Dastlabkilari Italiyadagi Boloniya va Fransiyadagi Parij universitetlari, keyin Oksford, Kembrij, Neapol va boshqalar ochilgan. Universitet odatda san'at, tibbiyot, huquqshunoslik va ilohiyot fakultetlaridan iborat bo'lib, ularni dekanlar, butun jamoani rektor yoki kansler boshqargan. Professor lotincha kitoblarni ovoz chiqarib o'qib, tushuntirgan. Talabalar kollegiya yotoqxonalarida yashagan, keyinchalik ular kollejlarga asos bo'lgan.",
    ],
    22: [
        "## Ilm-fanning yuksalishi",
        "Arablar bosib olingan mamlakatlarning ilm-fan yutuqlarini o'zlashtirib, ularni islom va arab tili asosida birlashtirdi va yangi cho'qqiga olib chiqdi. Arab tili ta'lim, fan va madaniyat tiliga aylandi. Aristotel, Gippokrat va Yevklid asarlari arab tiliga tarjima qilindi; qadimgi yunon mualliflarining ko'p asarlari bizgacha faqat arabcha tarjimada yetib kelgan. Arablar Xitoydan choy, qog'oz, porox va kompasni, hindlardan raqamlar, shakar olish, apelsin va limon yetishtirishni o'rgangan. VIII asrda Tunisda Zaytuna, IX asrda Fesda Qaroviyun, X asrda Qohirada Al-Azhar ilm dargohlari ochilgan. Xalifa Horun ar-Rashid va Ma'mun davrida Bag'dodda \"Bayt ul-hikma\" — \"Donishmandlik uyi\" tashkil topdi; uning kutubxonasida hind, yunon, arab va fors tillarida 400 ming jild qo'lyozma bo'lgan.",
        "## Vatandosh allomalar",
        "Muhammad al-Xorazmiy (783–850) algebraga asos solgan va hind raqamlariga asoslangan hisob tizimining keng tarqalishiga hissa qo'shgan. Ahmad al-Farg'oniy (797–865) Bag'dod va Damashq rasadxonalarida ishlab, yangi zij (astronomik jadval) tuzishga rahbarlik qilgan, joylarning geografik koordinatalarini aniqlagan va Misrda Nil suvini o'lchaydigan inshoot qurgan. Abu Rayhon Beruniy (973–1048) Yerning dumaloqligini asoslab, Yer Quyosh atrofida aylanishi mumkinligi haqidagi fikrni muhokama qilgan, meridian yoyi uzunligini hisoblab Yer aylanasini o'lchagan va tog' balandligini trigonometriya bilan aniqlagan. Yevropada Avitsenna nomi bilan mashhur Abu Ali ibn Sino (980–1037) antik, hind va o'rta osiyolik tabiblar tajribasini umumlashtirib, \"Al-qonun fit-tib\" asarini yaratgan. Al-Ma'sudiy, ibn Fadlan va ibn Battuta kabi sayyohlar ko'plab mamlakatlar haqida ma'lumot qoldirgan.",
        "## Adabiyot va me'morchilik",
        "Musulmon adabiyoti avval arab tilida yaratilib, X asrdan fors tilida ham yozila boshladi. Islomdan oldingi arab she'riyati jasorat, sadoqat va saxiylikni madh etgan bo'lsa, endi shoirlarni ezgulik va yovuzlik, hayot va o'lim, muhabbat kabi abadiy mavzular ilhomlantirdi. Savdogarlar va sayyohlar olib kelgan turli xalqlar ertak va rivoyatlari asosida mashhur \"Ming bir kecha\" yaratildi. San'at sohalari ichida me'morchilik eng yuksak taraqqiy etgan: Granadadagi Al-Hamro saroyi, Kordova masjidi, Qohiradagi Hasan masjidi, Buxorodagi Ismoil Somoniy maqbarasi shu davr durdonalaridir. Har bir musulmon shahrida madrasalar qurilgan. Islom jonzotlar tasvirini taqiqlagani uchun binolar Qur'on oyatlari yozilgan chiroyli arab xatlari bilan bezatilgan.",
        "## Turmush tarzi",
        "Xalifalik boyligi, ayniqsa badavlatlar uchun yangi qulayliklar yaratdi. Arablar Vizantiya va forslarning ko'p an'analarini o'zlashtirgan; nafis matolar va shisha idishlar ishlab chiqarilgan, saroy va bog'lar bezatilgan. VIII asrda qog'oz yasash o'zlashtirilgach, kitoblar arzonlashdi; X asrda Qurdoba xalifasi kutubxonasida ham 400 ming qo'lyozma saqlangan. Dasturxon odobi, ovqatdan oldin va keyin qo'l yuvish, tish tozalash tartiblari joriy qilingan.",
    ],
    23: [
        "## Xitoyliklarning turmushi",
        "Xitoyliklar bo'yralar ustida o'tirib, ovqatlanib, uxlagan; hovli kichik qal'aga o'xshagan, unga ruxsatsiz kirish taqiqlangan. Kiyimlar oddiy va bir xil bo'lgan. III–IV asrlarda choy bilan tanishgan xitoyliklar uni juda sevib qolgan, shoirlar choyni madh etgan, XIV asrgacha choy suyuq taom kabi pishirilgan. Eng katta bayram — Yangi yil bo'lib, do'mbira va bong ovozlari ostida niqobli odamlar sovg'a so'rab yurgan; shahar fonuslar bilan bezatilgan \"fonuslar bayrami\" ham nishonlangan. Hosil bayrami ham tantanali o'tgan. O'n kishilik jamoalarning koptok o'yini zamonaviy futbolning uzoq ajdodi hisoblanadi, chovgon ham sevimli o'yin bo'lgan.",
        "## Xitoy ilmi va dini",
        "I ming yillik o'rtalaridan yuqori tabaqa orasida buddaviylik tarqaldi, oddiy xalq esa tenglikka chaqiruvchi daosizmni yoqlagan; konfutsiylikning nufuzi ham o'sgan. Konfutsiylik rahmdillik va kattalarni, ayniqsa ota-onani hurmat qilishni talab qilgan. Davlat ta'limga g'amxo'rlik qilgan: ma'lumotli odam o'qish, yozish, hisobdan tashqari kamondan otish, jang aravasini boshqarish va musiqani bilishi kerak edi; ayrim monastirlarda \"u-shu\" jang san'ati o'rgatilgan. Xitoyliklar porox, kompas va seysmografni ixtiro qilgan, IX asrda ilk bosma kitob va ilk gazeta chiqargan, 11 ming tomlik ulkan ensiklopediyalar tuzgan.",
        "## Koreya madaniyati",
        "Koreyslar qadimda tabiat kuchlari va ruhlarga sig'ingan. Konfutsiylik uch qirollik davrida — III asrda Koguryoda, IV asrda Pekcheda, VI asrda Sillada tarqaldi. Buddaviylik IV asr oxirida kirib keldi; u O'rta Osiyodan, jumladan Surxondaryo vohasidan Xitoy orqali Koreyaga yetib kelgan. Sillada bosh buddaviy rohib qirol maslahatchisi bo'lgan va saroy orqali \"Besh farmoyish\" (do'stlikka sadoqat, jangdan qochmaslik, sababsiz qon to'kmaslik, qirolga va ota-onaga sadoqat) kabi axloq qoidalari tarqatilgan. Mo'g'ullar bosqinidan keyin saroy mag'lubiyatni buddaviylikda ko'rib, ibodatxonalarni qo'llab-quvvatlashdan to'xtadi va rohiblar tog'larga ko'chdi. VII–X asrlarda arab savdogarlari Koreyaga dori-darmon, mis va uzum olib kelib, oltin va kumushga almashtirgan; koreyslar uchun eng qimmatlisi Quyosh va Oy tutilishini aniqlovchi musulmon taqvimi bo'lgan. Arablarning Koreya haqidagi yozuvlari yevropaliklarnikidan to'rt-besh asr oldin bitilgan.",
        "## Yaponiya madaniyati",
        "Xitoydan kelgan buddaviylik yapon urf-odatlari va axloqiga katta ta'sir ko'rsatgan, ilm ahli asosan rohiblar edi. VIII asrdan zodagon bolalari uchun maktablar ochilgan, ba'zi yoshlar qonun va adabiyotni o'rganish uchun Xitoyga borgan. Avval xitoy iyerogliflari bilan yozilgan bo'lsa, IX asr o'rtasida ularga asoslangan, ammo qulayroq yapon alifbosi yaratildi. She'r yozish va musiqa chalish o'qimishli odam uchun zarur hisoblangan, shoirlar musobaqalari o'tkazilgan.",
        "## Hind madaniyati",
        "Hindlar hozir \"arab raqamlari\" deb ataladigan o'nlik hisob tizimini yaratgan, shaxmatni kashf etgan, shifobaxsh o'simliklar bilan davolash usullari hozir ham o'rganiladi. Sanskrit tilidagi adabiyot rivojlangan, buyuk dramaturg Kalidasa asarlari ko'p tillarga tarjima qilingan; musulmonlar davrida fors tilidagi adabiyot ham paydo bo'lgan. Eng mashhur inshoot — qoyalarga o'yib ishlangan, 29 xonali Ajanta buddaviy ibodatxonasi bo'lib, u to'qqiz asr davomida qurilgan. Dehli sultonligida 70 metrlik Qutb Minor minorali masjid qad ko'targan. Hindlar raqs orqali ilohlar va qahramonlar haqida hikoya qilgan, har bir imo-ishora ma'noga ega bo'lgan. Ayollar sari kiygan; ko'pchilik sut va o'simlik taomlarini iste'mol qilib, din taqiqlagani uchun mol go'shti va spirtli ichimlikdan tiyilgan.",
    ],
}

TOPICS = [
    topic(21, "Yevropaning o'rta asrlar madaniyati", TEXT[21], [
        tf("Buyuk Karl xalq maktablarini rohib Alkuinga topshirgan.", "T", "Alkuin ilk darsliklarni ham yozgan."),
        tf("Buyuk Karl yozishni mukammal o'zlashtirgan.", "F", "U lotin va yunon tillarini bilgan, ammo yozishni o'zlashtira olmagan."),
        tf("Ilk universitetlar faqat Rim papasiga bo'ysungan.", "T", "Davlatga ham, mahalliy cherkovga ham bo'ysunmagan."),
        tf("Oksford universiteti Yevropaning eng birinchi universiteti bo'lgan.", "F", "Dastlabkilari Boloniya va Parij universitetlari."),
        mcq("Zamondoshlari \"mehnatsevar chumoli\" deb atagan tarixchi kim?", ["Eyngard", "Alkuin", "Prokopiy", "Lev Diakon"], "Eyngard Buyuk Karl haqida yozgan."),
        mcq("Ayo Sofiya ibodatxonasi qaysi imperator davrida qurilgan?", ["Yustinian I", "Aleksey I", "Konstantin", "Lev III"], "532–537-yillarda."),
        mcq("Quyidagilardan qaysi biri \"yetti erkin san'at\"ga kirmagan?", ["Tibbiyot", "Grammatika", "Ritorika", "Astronomiya"], "Tibbiyot universitet fakulteti bo'lgan."),
        mcq("Konstantinopolda IX asrda ochilgan oliy maktab qanday atalgan?", ["Magnavr", "Bayt ul-hikma", "Al-Azhar", "Sorbonna"], "Magnavr oliy maktabi."),
    ], terms=[
        ("Karolinglar uyg'onishi", "Buyuk Karl davridagi madaniy yuksalish"),
        ("Freska", "nam suvoq ustiga chizilgan rangli tasvir"),
        ("Mozaika", "rangli tosh va shisha bo'laklaridan ishlangan tasvir"),
        ("Ikona", "muqaddas siymolar tasviri"),
        ("Universitet", "o'qituvchi va talabalar jamoasi, oliy o'quv yurti"),
        ("Yetti erkin san'at", "o'rta asr maktablarida o'qitilgan fanlar"),
    ], dates=[
        ("532–537-yillar", "Ayo Sofiya qurildi"),
        ("VII asr", "\"yunon olovi\" ixtiro qilindi"),
        ("IX asr", "Magnavr oliy maktabi"),
        ("XI–XII asrlar", "ilk universitetlar"),
    ], people=[
        ("Alkuin", "Karl maktablarini boshqargan anglosaks rohibi"),
        ("Eyngard", "Buyuk Karl haqida yozgan tarixchi"),
        ("Kesariyalik Prokopiy", "VI asr Vizantiya tarixchisi"),
    ]),

    topic(22, "Arab xalifaligi mamlakatlari madaniyati", TEXT[22], [
        tf("Yunon mualliflarining ko'p asarlari bizgacha arabcha tarjimada yetib kelgan.", "T", "Aristotel, Gippokrat, Yevklid asarlari tarjima qilingan."),
        tf("Al-Xorazmiy algebraga asos solgan.", "T", "Shuningdek, raqamlar tizimi tarqalishiga hissa qo'shgan."),
        tf("\"Bayt ul-hikma\" Qohirada tashkil topgan.", "F", "U Bag'dodda tashkil topgan; Qohirada Al-Azhar bo'lgan."),
        tf("Ibn Sino \"Al-qonun fit-tib\" asarini Buxoroda yozib tugatgan.", "N", "Matnda asar qayerda yozilgani aytilmagan."),
        mcq("Yevropada Avitsenna nomi bilan mashhur olim kim?", ["Ibn Sino", "Beruniy", "Al-Farg'oniy", "Al-Xorazmiy"], "Abu Ali ibn Sino."),
        mcq("Meridian yoyi orqali Yer aylanasini hisoblagan olim kim?", ["Abu Rayhon Beruniy", "Ibn Sino", "Ibn Battuta", "Al-Ma'sudiy"], "Beruniy (973–1048)."),
        mcq("Quyidagilardan qaysi biri Buxorodagi xalifalik davri yodgorligi?", ["Ismoil Somoniy maqbarasi", "Al-Hamro saroyi", "Hasan masjidi", "Qutb Minor"], "Ismoil Somoniy maqbarasi."),
        mcq("Turli xalqlar ertaklari asosida yaratilgan mashhur arab asari qaysi?", ["\"Ming bir kecha\"", "\"Shohnoma\"", "\"Siyosatnoma\"", "\"Qutadg'u bilig\""], "\"Ming bir kecha\"."),
    ], terms=[
        ("Bayt ul-hikma", "\"Donishmandlik uyi\" — Bag'doddagi ilmiy markaz"),
        ("Zij", "astronomik jadval"),
        ("Madrasa", "musulmon oliy maktabi"),
    ], dates=[
        ("783–850-yillar", "al-Xorazmiy"),
        ("797–865-yillar", "al-Farg'oniy"),
        ("973–1048-yillar", "Beruniy"),
        ("980–1037-yillar", "Ibn Sino"),
        ("X asr", "Al-Azhar ochildi"),
    ], people=[
        ("Muhammad al-Xorazmiy", "algebra asoschisi"),
        ("Ahmad al-Farg'oniy", "astronom"),
        ("Abu Rayhon Beruniy", "qomusiy olim"),
        ("Abu Ali ibn Sino", "tabib, \"Al-qonun fit-tib\" muallifi"),
        ("Horun ar-Rashid", "Bag'dod xalifasi"),
    ]),

    topic(23, "Xitoy, Koreya, Yaponiya va Hindiston xalqlari madaniyati", TEXT[23], [
        tf("Xitoyliklar porox, kompas va seysmografni ixtiro qilgan.", "T", "IX asrda ilk bosma kitob ham chiqargan."),
        tf("Buddaviylik Koreyaga VIII asrda kirib kelgan.", "F", "IV asr oxirida kirib kelgan."),
        tf("Yapon alifbosi IX asr o'rtasida yaratilgan.", "T", "U xitoy iyerogliflariga asoslangan."),
        tf("Shaxmatni xitoyliklar kashf etgan.", "F", "Shaxmatni hindlar kashf etgan."),
        mcq("Qoyaga o'yib ishlangan 29 xonali buddaviy ibodatxona qaysi?", ["Ajanta", "Qutb Minor", "Oltin pavilion", "Ayo Sofiya"], "Ajanta ibodatxonasi Hindistonda."),
        mcq("Buyuk hind dramaturgi kim?", ["Kalidasa", "Xarsha", "Konfutsiy", "Syuan Szyan"], "Kalidasa sanskrit tilida yozgan."),
        mcq("Koreyslar arablardan olgan eng qimmatli bilim qaysi?", ["Tutilishlarni aniqlovchi taqvim", "Porox", "Qog'oz", "Kompas"], "Quyosh va Oy tutilishini aniqlovchi musulmon taqvimi."),
        mcq("Hind ayollarining o'rama kiyimi qanday atalgan?", ["Sari", "Kimono", "Toga", "Chopon"], "Sari."),
    ], terms=[
        ("Fonuslar bayrami", "Xitoydagi xalq karnavali"),
        ("U-shu", "Xitoy jang san'ati"),
        ("Sanskrit", "Hindistonning qadimgi adabiy tili"),
        ("Sari", "hind ayollarining o'rama kiyimi"),
    ], dates=[
        ("III–IV asrlar", "xitoyliklar choy bilan tanishdi"),
        ("IV asr oxiri", "buddaviylik Koreyaga keldi"),
        ("IX asr", "Xitoyda ilk bosma kitob"),
        ("IX asr o'rtasi", "yapon alifbosi yaratildi"),
    ], people=[
        ("Kalidasa", "hind dramaturgi"),
    ]),
]
