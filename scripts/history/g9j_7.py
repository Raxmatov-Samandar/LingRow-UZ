"""9-sinf «Jahon tarixi» (2024) — 26–31-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yaponiya yer solig'i hosilning 50 % emas, yer qiymatining 3 % i edi (1873) — "og'ir yer solig'i" deyildi.
- Yaponiya AQSH bilan 1854-yilda Kanagava shartnomasini imzolagan.
- Koreyada "tevongun" — hokim ismi emas, regent unvoni (Li Xa In, 1864–1873).
- Xitoy savdosi 1857-yilda emas, 1757-yilda Guanchjou bilan cheklangan. Taypinlar davlati 1851-yilda e'lon qilingan.
  Ikkinchi afyun urushi (1856–1860) darslikda yo'q — qo'shildi (afyun savdosi shundan keyin qonuniylashgan).
- Lakshmi Bay yoshi va Hindistondagi yetti savodsizlik foizi aniq emas — tushirildi.
- XIX asr boshida Misr ishida Salim I emas, Salim III; Marokash protektorati — 1912-yil (darslikda 1830-yillar atrofida berilgan).
- Yanicharlar 1826-yil iyunda tugatilgan; qurbonlar "o'n minglab" emas, minglab. Rus–turk urushi 1828–1829.
- Bobiylar yetakchisi 1850-yilda qatl etilgan; Amir Nizom = Amir Kabir.
- Konstantin shahri Jazoir poytaxti emas, 1837-yilda olingan; Jazoir shahri 1830-yilda. Abdulqodir 1847-yilda taslim bo'lgan.
- Fransiya qul savdosini 1815–1818, qullikni 1848-yilda taqiqlagan. Britaniya qullikni 1833-yilgi qonun bilan bekor qilgan.
- Qul savdosi qurbonlari "60–70 mln" emas (20-mavzu izohiga qarang).
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. 1800–1870-yillarda Osiyo va Afrika mamlakatlari"

TEXT = {
    26: [
        "## Yaponiyaning majburan ochilishi",
        "Yaponiya ikki asrdan ortiq vaqt yopiq yashagan edi. 1853-yilda AQSH harbiy kemalari keldi, 1854-yilda Yaponiya ikki portini ochishga majbur bo'ldi. Keyin Yevropa davlatlari ham teng bo'lmagan shartnomalar tuzdi. Syogunning zaifligi noroziliklarni kuchaytirdi.",
        "## Meydzi islohotlari",
        "1868-yilda syogunat ag'darilib, hokimiyat imperator Musuxitoga qaytdi. Uning davri Meydzi — \"ma'rifatli boshqaruv\" deb ataldi. Knyazliklar tugatilib, viloyatlarga gubernatorlar tayinlandi. Yer xususiy mulkka aylandi, ammo og'ir yer solig'i ko'p dehqonni ijarachiga aylantirdi. Umumiy harbiy majburiyat joriy etilib, samuraylar imtiyozini yo'qotdi. Qo'shin yevropacha qurollantirildi, lekin imperatorga sodiqlik ruhida tarbiyalandi.",
        "## Sanoatlashish",
        "Yagona bozor va pul birligi — iyena paydo bo'ldi. Davlat fabrikalar qurib, so'ng ularni firmalarga sotdi. Yaponiya G'arb texnikasini o'zlashtirib, milliy an'analari va mustaqilligini saqlab qoldi. U Osiyoda sanoat taraqqiyoti yo'liga kirgan birinchi davlat bo'ldi.",
        "## Koreya",
        "Li sulolasi boshqargan Koreyada amaldorlar zulmi, ocharchilik va dehqonlar qo'zg'olonlari kuchaydi. Hukumat G'arb missionerlari va savdogarlaridan qo'rqib, mamlakatni yanada qattiq yopdi. 1860-yillarda regent Li Xa In (tevongun) amaldorlar guruhini cheklab, soliqni barcha qatlamlarga yoydi va saroyni tikladi. Ammo iqtisodiyot isloh qilinmadi. Orqada qolgan Koreya keyinchalik Yaponiya mustamlakasiga aylandi.",
    ],
    27: [
        "## Imperiya inqirozi",
        "XIX asr boshida Chin (Sin) imperiyasida poraxo'rlik avj olgan, qo'shin eski qurollangan edi. 1757-yildan tashqi savdo faqat Guanchjou porti orqali olib borilardi. Inglizlar ipak va choy uchun kumush to'lashdan qutulish maqsadida Hindistondan afyun keltira boshladi. Bu aholi sog'lig'ini yemirdi va kumushni chetga oqizdi.",
        "## Afyun urushlari",
        "1839-yilda amaldor Lin Szesyuy Guanchjouda chet ellik savdogarlarning afyunini musodara qilib, yo'q qildi. Bunga javoban Britaniya urush boshladi (1839–1842). Nankin shartnomasiga ko'ra Xitoy Gonkongni berdi, besh portini ochdi va tovon to'ladi. Ikkinchi afyun urushida (1856–1860) Britaniya va Fransiya yana g'alaba qozonib, yangi imtiyozlar oldi.",
        "## Taypinlar qo'zg'oloni",
        "1850-yilda qishloq o'qituvchisi Xun Syusyuan boshchiligida ulkan dehqonlar qo'zg'oloni boshlandi. Qo'zg'olonchilar Taypin tyango — \"Buyuk farovonlik samo davlati\"ni e'lon qilib, 1853-yilda Nankinni poytaxt qildi. Ular yerni teng bo'lishni, erkak va ayollar tengligini, afyun va qimorni taqiqlashni va'da qildi. Yetakchilar nizosi va bajarilmagan va'dalar harakatni zaiflashtirdi. 1864-yilda hukumat chet elliklar yordamida Nankinni qaytarib oldi, urushda millionlab odam halok bo'ldi.",
        "## Oqibatlar",
        "Xitoy rasman mustaqil qolsa-da, amalda G'arb davlatlarining yarimmustamlakasiga aylandi. Shunga qaramay teatr, xattotlik va rassomlik rivojlandi.",
    ],
    28: [
        "## Mustamlaka tizimi",
        "1849-yilda Panjob bosib olingach, butun Hindiston inglizlar nazoratiga o'tdi. Yerning bir qismini \"Ost Indiya\" kompaniyasi bevosita boshqardi, qariyb 600 knyazlik esa inglizlarga qaram hukmdorlar qo'lida qoldi. Ulkan soliqlar yig'ildi, hind matolari Yevropaga kiritilmadi, ingliz mollari esa bojsiz kirdi. Minglab to'quvchi ishsiz qoldi, Hindiston xomashyo manbai va bozorga aylandi.",
        "## Sipohiylar qo'zg'oloni",
        "Norozilik yerlari tortib olingan knyazlar, dehqonlar va qo'shinda yig'ildi. 1857-yilda yangi miltiq patronlariga sigir va cho'chqa yog'i surtilgan, degan xabar tarqaldi; bu hind va musulmon askarlarning diniy tuyg'ularini haqorat qilardi. Qo'zg'olonchi sipohiylar Dehlini egallab, keksa boburiy hukmdor Bahodirshoh II ni rahbar deb e'lon qildi. Jansi malikasi Lakshmi Bay jasorat bilan jang qilib halok bo'ldi. Hindistonda bu voqea mustaqillik uchun birinchi urush deb ham ataladi.",
        "## Mag'lubiyat va natijalar",
        "Harakatning tarqoqligi va inglizlarning yaxshi qurollangani uchun qo'zg'olon 1858–1859-yillarda bostirildi. Boburiylar sulolasi tugatildi, \"Ost Indiya\" kompaniyasining boshqaruvi bekor qilinib, Hindiston 1858-yildan bevosita ingliz taxtiga bo'ysundirildi. Knyazlarning mulkiga tegilmasligi va'da qilindi.",
        "## Ta'lim va uyg'onish",
        "Inglizlar o'zlariga xodim tayyorlash uchun maktablar, 1857-yilda Kalkutta, Bombay va Madrasda universitetlar ochdi. Bu yerda o'qigan hind ziyolilari keyinchalik milliy madaniyatni tiklash va ozodlik harakatiga yetakchilik qildi.",
    ],
    29: [
        "## Zaiflashuv",
        "XIX asr boshida Usmoniylar imperiyasi chekka viloyatlarini nazorat qila olmay qoldi: Misrda 1805-yildan Muhammad Ali mustaqil siyosat yuritdi, 1830-yilda Gretsiya mustaqil bo'ldi, Fransiya esa Jazoirga bostirib kirdi.",
        "## Mahmud II islohotlari",
        "Sulton Mahmud II (1808–1839) 1826-yilda islohotlarga qarshi chiqqan yanicharlar qo'shinini yo'q qildi va yevropacha armiya tuza boshladi. Vazirliklar, harbiy-tibbiyot maktabi tashkil etildi, turk tilida birinchi gazeta chiqdi. Biroq 1838-yilgi ingliz-turk savdo bitimi chet el mollariga yo'l ochib, hunarmandlarni qiyin ahvolga soldi.",
        "## Tanzimat",
        "1839-yilda Mustafo Rashid posho tashabbusi bilan Tanzimat — tartib o'rnatish islohotlari boshlandi. Barcha fuqarolarning jon va mol daxlsizligi e'lon qilindi, yangi qonunlar, dunyoviy maktablar, telegraf va temiryo'llar paydo bo'ldi. Zodagon va ruhoniylar qarshiligi tufayli islohotlar chala qoldi.",
        "## Qrim urushi va qaramlik",
        "Qrim urushida (1853–1856) Usmoniylar Britaniya va Fransiya bilan birga Rossiyani yengdi. Ammo g'alaba imperiyani ularga yanada qaram qildi: chet eldan olingan qarz tez o'sdi.",
        "## Yangi usmoniylar va madaniyat",
        "1865-yilda konstitutsiya tarafdorlari \"Yangi usmoniylar\" maxfiy jamiyatini tuzdi. Ular orasida yozuvchi Namiq Kemal bor edi. U va Ibrohim Shinasi vatan, millat, erkinlik g'oyalarini yoydi; roman, dramaturgiya va zamonaviy teatr shakllandi.",
    ],
    30: [
        "## Buyuk davlatlar raqobati",
        "XIX asr boshida Eronda qojarlar hukmron edi. Uni Britaniya, Fransiya va Rossiya o'z ta'siriga olishga urindi. Rossiya va Britaniyaning Osiyodagi raqobati \"Katta o'yin\" deb ataldi.",
        "## Rus–eron urushlari",
        "Kavkazorti uchun boshlangan birinchi urush (1804–1813) Guliston shartnomasi bilan tugadi: Eron Gruziya, Dog'iston va Shimoliy Ozarbayjondan voz kechdi. Ikkinchi urushdan (1826–1828) keyin Turkmanchoy shartnomasiga ko'ra Yerevan va Naxichevan ham Rossiyaga o'tdi, chegara Araks daryosi bo'ylab belgilandi. Eron chet davlatlarga savdo imtiyozlari berishga majbur bo'ldi.",
        "## Bobiylar va Amir Nizom",
        "1844-yilda Said Ali Muhammad o'zini Bob — haqiqatga olib boradigan \"darvoza\" deb e'lon qildi va tenglik g'oyasini yoydi. 1848–1850-yillardagi bobiylar qo'zg'olonlari bostirilib, Bob 1850-yilda otib tashlandi. Birinchi vazir Amir Nizom (Amir Kabir) qo'shin, soliq va ta'limni isloh qildi, Tehronda Dor ul-funun maktabini ochdi. Saroy fitnasi oqibatida 1852-yilda o'ldirildi.",
        "## Afg'oniston",
        "Afg'onistonda Do'st Muhammad parchalangan mamlakatni birlashtira boshladi. Inglizlar taxtga o'zlariga bo'ysunadigan Shuja al-Mulkni qo'yish uchun 1838–1839-yillarda bostirib kirdi (birinchi ingliz–afg'on urushi, 1838–1842). Xalq qo'zg'oloni natijasida 1842-yil boshida Kobuldan chekingan ingliz kolonnasi deyarli butunlay qirildi. Do'st Muhammad taxtga qaytdi, Afg'oniston mustaqilligini saqlab qoldi.",
    ],
    31: [
        "## Misr va Suvaysh kanali",
        "1805-yilda Misr hokimi bo'lgan Muhammad Ali mamluklar hokimiyatini tugatdi, yevropacha armiya va flot, zavodlar, dunyoviy maktablar va birinchi arab gazetasini yaratdi. 1820–1822-yillarda Sudan bosib olindi. 1859–1869-yillarda Suvaysh kanali qazildi. U Yevropadan Osiyoga yo'lni juda qisqartirdi, ammo katta qarz Misrni Britaniya va Fransiyaga qaram qildi.",
        "## Jazoir",
        "1830-yilda Fransiya Jazoir shahrini egalladi. 1832-yildan qarshilikka amir Abdulqodir boshchilik qildi: u qabilalarni birlashtirib, davlat, qo'shin va soliq tizimini tuzdi. Uzoq urushdan keyin 1847-yilda taslim bo'ldi. 1848-yilda Jazoir Fransiya hududi deb e'lon qilindi.",
        "## Qit'aning o'rganilishi",
        "Sayohatchilar Niger, Chad ko'li, Tanganika va Viktoriya ko'llarini tadqiq qildi. Yangi ma'lumotlar yevropaliklarga xomashyo manbalarini topish va keyingi bosqinga tayyorlanishda xizmat qildi. Mustaqilligini saqlagan davlatlar qatorida Efiopiya va 1847-yilda sobiq qullar tuzgan Liberiya bor edi.",
        "## Qul savdosi va uning tugatilishi",
        "Abolitsionistlar harakati ta'sirida Britaniya 1807-yilda, AQSH 1808-yilda qul savdosini taqiqladi. Fransiya o'z mustamlakalarida qullikni 1848-yilda, AQSH esa 1865-yilda bekor qildi. Qariyb to'rt asrlik savdo natijasida Afrika millionlab odamini yo'qotdi, hunarmandchilik va davlatlar zaiflashdi. Quldorlikni oqlash uchun irqchilik — bir irqni boshqasidan ustun qo'yuvchi g'ayriilmiy qarash tarqatildi. Uning zarari hozirgacha seziladi.",
    ],
}

TOPICS = [
    topic(26, "Yaponiya va Koreya: ma'rifatli boshqaruv va mustaqil taraqqiyot uchun kurash", TEXT[26], [
        tf("1854-yilda Yaponiya portlarini AQSH bosimi bilan ochgan.", "T", "Yopiqlik davri tugadi."),
        tf("Meydzi islohotlari samuraylar imtiyozini kuchaytirgan.", "F", "Umumiy harbiy majburiyat ularni tugatgan."),
        tf("\"Meydzi\" \"ma'rifatli boshqaruv\" degani.", "T", "Imperator Musuxito davri nomi."),
        tf("Koreya G'arb bilan savdoni o'zi taklif qilgan.", "F", "U mamlakatni qattiq yopgan."),
        mcq("Yaponiyada syogunat qachon ag'darildi?", ["1868-yil", "1854-yil", "1603-yil", "1848-yil"], "Meydzi inqilobi."),
        mcq("Yaponiyaning yagona pul birligi nima?", ["Iyena", "Yuan", "Dollar", "Frank"], "Meydzi davrida joriy etilgan."),
        mcq("Koreyada tevongun nomi bilan kim mashhur?", ["Li Xa In", "Li Sun Sin", "Musuxito", "Lin Szesyuy"], "Regent bo'lib boshqargan."),
        mcq("Meydzi davrida viloyatlarni kimlar boshqargan?", ["Gubernatorlar", "Daymyolar", "Syogunlar", "Missionerlar"], "Ularni imperator tayinlagan."),
    ], terms=[
        ("Meydzi", "1868-yildan boshlangan islohotlar davri"),
        ("Busido", "samuraylar odob kodeksi"),
        ("Modernizatsiya", "jamiyat va davlatni yangilash"),
    ], dates=[
        ("1854-yil", "Yaponiya portlari ochildi"),
        ("1868-yil", "Meydzi inqilobi"),
    ], people=[
        ("Musuxito", "Meydzi davri imperatori"),
        ("Li Xa In", "Koreya regenti (tevongun)"),
    ]),

    topic(27, "Xitoy qo'zg'olon va urushlar davrida", TEXT[27], [
        tf("Birinchi afyun urushi 1839–1842-yillarda bo'lgan.", "T", "Britaniya g'alaba qozongan."),
        tf("Afyunni Xitoyga asosan ruslar keltirgan.", "F", "Uni inglizlar Hindistondan keltirgan."),
        tf("Taypinlar Nankinni poytaxt qilgan.", "T", "1853–1864-yillarda."),
        tf("G'arb davlatlari taypinlarga yordam bergan.", "F", "Ular Chin hukumatiga yordam bergan."),
        mcq("Afyunni musodara qilgan xitoy amaldori kim?", ["Lin Szesyuy", "Xun Syusyuan", "Li Shichjen", "Abaxay"], "Guanchjouda, 1839-yil."),
        mcq("Taypinlar qo'zg'oloniga kim boshchilik qilgan?", ["Xun Syusyuan", "Lin Szesyuy", "Shunchji", "Li Xa In"], "Qishloq o'qituvchisi."),
        mcq("Taypinlar qo'zg'oloni qaysi yillarda bo'lgan?", ["1850–1864", "1839–1842", "1856–1860", "1826–1828"], "XIX asrning eng yirik qo'zg'olonlaridan."),
        mcq("1842-yilda Britaniya nimani oldi?", ["Gonkongni", "Tayvanni", "Pekinni", "Koreyani"], "Nankin shartnomasi bilan."),
    ], terms=[
        ("Yopiq eshiklar siyosati", "mamlakatni tashqi dunyodan ajratish"),
        ("Taypin tyango", "taypinlar davlati nomi"),
        ("Yarimmustamlaka", "rasman mustaqil, amalda qaram davlat"),
    ], dates=[
        ("1839–1842-yillar", "birinchi afyun urushi"),
        ("1850–1864-yillar", "taypinlar qo'zg'oloni"),
        ("1856–1860-yillar", "ikkinchi afyun urushi"),
    ], people=[
        ("Lin Szesyuy", "afyunga qarshi kurashgan amaldor"),
        ("Xun Syusyuan", "taypinlar yetakchisi"),
    ]),

    topic(28, "Hindistonning Buyuk Britaniya mustamlakasiga aylanishi", TEXT[28], [
        tf("Sipohiylar qo'zg'oloni 1857-yilda boshlangan.", "T", "Patronlar voqeasi turtki bo'lgan."),
        tf("Qo'zg'olondan keyin Hindiston mustaqil bo'lgan.", "F", "Ingliz taxtiga bevosita bo'ysundirilgan."),
        tf("Qo'zg'olonchilar Bahodirshoh II ni rahbar deb e'lon qilgan.", "T", "U so'nggi boburiy hukmdor edi."),
        tf("Ingliz mollari hind hunarmandlariga foyda keltirgan.", "F", "Minglab to'quvchi ishsiz qolgan."),
        mcq("1849-yilda qaysi o'lka bosib olindi?", ["Panjob", "Bengaliya", "Kashmir", "Sind"], "Mustaqil qolgan so'nggi yirik o'lka."),
        mcq("Qo'zg'olonda jang qilgan Jansi malikasi kim?", ["Lakshmi Bay", "Mumtoz Mahal", "Yelizaveta I", "Nur Jahon"], "Hindiston milliy qahramoni."),
        mcq("1858-yilda nima tugatildi?", ["\"Ost Indiya\" kompaniyasi boshqaruvi", "Ingliz hukmronligi", "Hind knyazliklari", "Universitetlar"], "Hokimiyat ingliz taxtiga o'tdi."),
        mcq("Hindistonda dastlabki uchta universitet qachon ochildi?", ["1857-yil", "1849-yil", "1757-yil", "1864-yil"], "Kalkutta, Bombay, Madras."),
    ], terms=[
        ("Sipohiylar", "inglizlar yollagan hind askarlari"),
        ("Roja", "hind knyazi"),
        ("General-gubernator", "mustamlakani boshqaruvchi oliy amaldor"),
    ], dates=[
        ("1849-yil", "Panjobning bosib olinishi"),
        ("1857–1859-yillar", "sipohiylar qo'zg'oloni"),
        ("1858-yil", "Hindiston ingliz taxtiga bo'ysundirildi"),
    ], people=[
        ("Bahodirshoh II", "so'nggi boburiy hukmdor"),
        ("Lakshmi Bay", "qo'zg'olon qahramoni"),
    ]),

    topic(29, "Usmoniylar imperiyasi inqiroz va islohotlar davrida", TEXT[29], [
        tf("Mahmud II yanicharlar qo'shinini tugatgan.", "T", "1826-yilda."),
        tf("Qrim urushida Usmoniylar Rossiya tomonida bo'lgan.", "F", "Ular Rossiyaga qarshi jang qilgan."),
        tf("Tanzimat 1839-yilda boshlangan.", "T", "\"Tartib o'rnatish\" islohotlari."),
        tf("\"Yangi usmoniylar\" konstitutsiyaga qarshi bo'lgan.", "F", "Ular konstitutsiya tarafdori edi."),
        mcq("Tanzimat tashabbuskori kim?", ["Mustafo Rashid posho", "Namiq Kemal", "Muhammad Ali", "Salim III"], "Yevropacha bilimli davlat arbobi."),
        mcq("Qrim urushi qaysi yillarda bo'lgan?", ["1853–1856", "1839–1842", "1828–1829", "1861–1865"], "Parij sulhi bilan tugadi."),
        mcq("\"Yangi usmoniylar\" qachon tashkil topgan?", ["1865-yil", "1826-yil", "1839-yil", "1853-yil"], "Istanbulda maxfiy jamiyat."),
        mcq("Vatan va millat g'oyalarini yoygan turk yozuvchisi kim?", ["Namiq Kemal", "Sinon", "Kotib Chalabiy", "Mahmud II"], "U dramalar ham yozgan."),
    ], terms=[
        ("Tanzimat", "1839–1876-yillardagi islohotlar"),
        ("Konvensiya", "maxsus masala bo'yicha xalqaro bitim"),
        ("Konsessiya", "davlat mulkini chet el kapitaliga vaqtincha berish"),
    ], dates=[
        ("1826-yil", "yanicharlar tugatildi"),
        ("1839-yil", "Tanzimat boshlandi"),
        ("1853–1856-yillar", "Qrim urushi"),
        ("1865-yil", "\"Yangi usmoniylar\""),
    ], people=[
        ("Mahmud II", "islohotchi sulton"),
        ("Mustafo Rashid posho", "Tanzimat tashabbuskori"),
        ("Namiq Kemal", "yozuvchi, ma'rifatparvar"),
        ("Ibrohim Shinasi", "yozuvchi, noshir"),
    ]),

    topic(30, "G'arb mamlakatlarining Eron va Afg'onistonni egallash uchun urinishlari", TEXT[30], [
        tf("Guliston shartnomasi 1813-yilda tuzilgan.", "T", "Birinchi rus–eron urushini tugatgan."),
        tf("Turkmanchoy shartnomasi Eronga Yerevanni bergan.", "F", "Yerevan Rossiyaga o'tgan."),
        tf("Bobiylar harakatiga Said Ali Muhammad asos solgan.", "T", "U o'zini Bob deb atagan."),
        tf("Birinchi ingliz–afg'on urushi Afg'onistonni mustamlakaga aylantirgan.", "F", "Inglizlar chekinishga majbur bo'lgan."),
        mcq("Afg'oniston hukmdori sifatida inglizlarga kim qarshi kurashgan?", ["Do'st Muhammad", "Shuja al-Mulk", "Fotih Ali", "Amir Nizom"], "1842-yildan keyin taxtga qaytgan."),
        mcq("Rus–ingliz raqobati qanday nomlangan?", ["Katta o'yin", "Qit'a qamali", "Muqaddas ittifoq", "Yopiq eshiklar"], "Osiyo uchun raqobat."),
        mcq("Eronda qo'shin va ta'limni isloh qilgan vazir kim?", ["Amir Nizom", "Fathxon", "Said Ali Muhammad", "Mustafo Rashid posho"], "1852-yilda o'ldirilgan."),
        mcq("Ikkinchi rus–eron urushi qaysi yillarda bo'lgan?", ["1826–1828", "1804–1813", "1838–1842", "1853–1856"], "Turkmanchoy sulhi bilan tugagan."),
    ], terms=[
        ("Katta o'yin", "Rossiya va Britaniyaning Osiyodagi raqobati"),
        ("Bobiylar", "Eronda tenglik uchun chiqqan diniy harakat"),
        ("Sardor", "afg'on harbiy boshlig'i"),
    ], dates=[
        ("1813-yil", "Guliston shartnomasi"),
        ("1828-yil", "Turkmanchoy shartnomasi"),
        ("1838–1842-yillar", "birinchi ingliz–afg'on urushi"),
        ("1848–1850-yillar", "bobiylar qo'zg'olonlari"),
    ], people=[
        ("Said Ali Muhammad (Bob)", "bobiylar yetakchisi"),
        ("Amir Nizom", "islohotchi vazir"),
        ("Do'st Muhammad", "Afg'oniston amiri"),
    ]),

    topic(31, "Afrika: qul savdosi va mustamlakachilikning kuchayishi", TEXT[31], [
        tf("Suvaysh kanali 1869-yilda ochilgan.", "T", "O'rtayer va Qizil dengizlarni bog'ladi."),
        tf("Jazoirni Britaniya bosib olgan.", "F", "Fransiya 1830-yildan boshlab bosib olgan."),
        tf("Muhammad Ali Misrda armiya va ta'limni isloh qilgan.", "T", "Zavod va maktablar ochgan."),
        tf("Liberiya fransuz mustamlakasi edi.", "F", "U 1847-yilda mustaqil davlat bo'lgan."),
        mcq("Jazoirda fransuzlarga qarshi kurashga kim boshchilik qilgan?", ["Abdulqodir", "Muhammad Ali", "Mulay Ismoil", "Xayriddin Barbarossa"], "1832–1847-yillarda."),
        mcq("Britaniya qul savdosini qachon taqiqladi?", ["1807-yil", "1848-yil", "1865-yil", "1830-yil"], "Bir yildan so'ng AQSH ham taqiqladi."),
        mcq("Misr 1820–1822-yillarda qayerni bosib oldi?", ["Sudan", "Tunis", "Marokash", "Efiopiya"], "Muhammad Ali qo'shinlari."),
        mcq("Rasizm nima?", ["Bir irqni boshqasidan ustun qo'yish", "Qullikni bekor qilish", "Savdo monopoliyasi", "Diniy islohot"], "G'ayriilmiy va zararli qarash."),
    ], terms=[
        ("Intervensiya", "boshqa davlat ishiga zo'rlik bilan aralashish"),
        ("Rasizm", "irqiy ustunlik haqidagi g'ayriilmiy qarash"),
        ("Abolitsionizm", "qullikni bekor qilish harakati"),
    ], dates=[
        ("1807-yil", "Britaniya qul savdosini taqiqladi"),
        ("1830-yil", "Fransiya Jazoirga bostirib kirdi"),
        ("1847-yil", "Liberiya mustaqil davlat"),
        ("1869-yil", "Suvaysh kanali ochildi"),
    ], people=[
        ("Muhammad Ali", "Misr hukmdori, islohotchi"),
        ("Abdulqodir", "Jazoir ozodlik harakati yetakchisi"),
    ]),
]
