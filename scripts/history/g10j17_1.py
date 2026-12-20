"""10-sinf «Jahon tarixi» (2017, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 1–7-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Insulin — oshqozon osti bezi gormoni (darslikda o't pufagi).
- Toshkentdagi 1928-yilgi tajriba «elektron televideniye tajribalaridan biri» deb berildi (birinchiligi bahsli).
- Guver 1928-yil noyabrda saylangan, 1929-yil martda ish boshlagan.
- Reparatsiya summasi (132 mlrd marka) 1921-yilda belgilangan.
- Qo'sh 7–8-mavzu ikkiga ajratildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bo'lim. 1918–1939-yillarda dunyo mamlakatlari"

TEXT = {
    1: [
        "## Urushdan keyingi dunyo",
        "Birinchi jahon urushi natijasida Germaniya, Avstriya-Vengriya, Usmoniylar va Rossiya imperiyalari quladi. Yevropa xaritasida Polsha, Chexoslovakiya, Yugoslaviya kabi yangi davlatlar paydo bo'ldi. Dunyoning yangi tartibini g'oliblar belgiladi.",
        "## Parij konferensiyasi",
        "1919-yil yanvarda Parijda 27 davlat ishtirokida tinchlik konferensiyasi ochildi. Asosiy qarorlarni Lloyd Jorj, Klemanso va Vudro Vilson qabul qildi. 28-iyunda Versal shartnomasi imzolandi. Germaniya urushning aybdori deb topildi, yer va mustamlakalaridan ayrildi. Keyinroq unga 132 milliard marka tovon belgilandi.",
        "## Millatlar Ligasi",
        "Vilson taklifi bilan tinchlikni saqlash uchun Millatlar Ligasi tuzildi. Lekin AQSHning o'zi unga kirmadi. Germaniya mustamlakalari va Usmoniylarning arab yerlari mandat nomi bilan asosan Buyuk Britaniya va Fransiyaga berildi.",
        "## Vashington konferensiyasi",
        "1921–1922-yillarda Vashingtonda to'qqiz davlat Uzoq Sharq va Tinch okeani masalalarini hal qildi, harbiy flotlar cheklandi. 1923-yilda Lozannada Turkiyaning mustaqilligi tan olindi. Shu shartnomalar Versal-Vashington tizimi deb ataladi.",
        "## Tizimning qulashi",
        "Bu tizim mag'lublarni kamsitdi, g'oliblarni ham to'liq qoniqtirmadi. Italiya va Germaniyada fashistik harakatlar kuchaydi. 1931-yilda Yaponiya Manchjuriyani bosib oldi, 1933-yilda Millatlar Ligasidan chiqdi. Liga tajovuzni to'xtata olmadi. 1930-yillar oxirida dunyo yangi urush yoqasiga keldi.",
    ],
    2: [
        "## Ilm ishlab chiqarishga kiradi",
        "XX asr boshida fan sanoatning eng muhim kuchiga aylandi. Laboratoriyadagi kashfiyot tez orada zavodda qo'llanila boshladi. Jamiyat hayoti misli ko'rilmagan darajada o'zgardi.",
        "## Atom fizikasi",
        "1938-yilda nemis olimlari uran yadrosining bo'linishini aniqladi. Frederik Jolio-Kyuri va Enriko Fermi zanjirli reaksiyani o'rgandi. 1942-yilda Fermi Chikagoda birinchi atom reaktorini ishga tushirdi. 1945-yil iyulda AQSHda ilk atom bombasi sinaldi. Ilm insonga ham foyda, ham katta xavf keltirishi mumkinligi ayon bo'ldi.",
        "## Tibbiyotdagi inqilob",
        "1921–1922-yillarda Frederik Banting va uning hamkasblari insulinni ajratib oldi. Bu oshqozon osti bezi gormoni qandli diabet bemorlarining hayotini saqlab qoldi. 1928-yilda Aleksandr Fleming penitsillinni kashf etdi. Antibiotiklar yuqumli kasalliklarni davolashga yo'l ochdi.",
        "## Aloqa va kino",
        "1927-yilda \"Jaz kuychisi\" filmi bilan ovozli kino davri boshlandi. Radio uylarga kirib bordi, 1927-yilda Bi-bi-si davlat korporatsiyasiga aylandi. 1928-yilda Boris Grabovskiy Toshkentda elektron televideniye tajribasini o'tkazdi.",
        "## Kundalik hayot",
        "Sanoat elektrga o'tdi, neylon kabi sun'iy tolalar yaratildi. Yo'lovchi samolyotlari qatnay boshladi. Boy va o'rtahol oilalarda avtomobil, telefon, sovitkich va changyutgich paydo bo'ldi. Ishchilar ishga velosiped yoki mototsiklda borardi.",
    ],
    3: [
        "## Qimmatga tushgan g'alaba",
        "Buyuk Britaniya urushda yutdi, mustamlakalari ko'paydi. Biroq u qarz beruvchidan AQSHga qarzdor davlatga aylandi. Sanoat eskirgan, ishsizlik yuqori edi. 1926-yil mayda shaxtyorlarning maoshi kamaytirilishiga qarshi mamlakat tarixidagi eng yirik umumiy ish tashlash bo'ldi.",
        "## Iqtisodiy tiklanish",
        "Jahon iqtisodiy inqirozi Britaniyaga boshqalarga qaraganda yengilroq ta'sir qildi. 1934-yildan o'sish boshlandi. Uy-joy qurilishi, avtomobil, samolyot va radio sanoati rivojlandi. Keyinchalik harbiy buyurtmalar ham ko'paydi.",
        "## Siyosiy hayot",
        "Ilgari hokimiyatni konservatorlar va liberallar navbatlashib boshqarardi. 1920-yillarda liberallar o'rnini Leyboristlar partiyasi egalladi. 1924-yilda u birinchi marta hukumat tuzdi va ishsizlar ahvolini yengillashtirishga harakat qildi.",
        "## Imperiyadagi o'zgarishlar",
        "1919-yilda inglizlar Hindistonning Amritsar shahrida tinch namoyishchilarni o'qqa tutdi. Shunga qaramay, milliy harakatlar kuchaydi. 1921-yilda Irlandiyaning katta qismi dominion bo'ldi, 1922-yilda Misr mustaqilligi tan olindi. 1931-yilgi Vestminster statuti dominionlarning to'liq huquqini belgilab, Britaniya Millatlar Hamdo'stligiga asos soldi.",
        "## Yon berish siyosati",
        "1937-yilda bosh vazir bo'lgan Nevill Chemberlen Gitlerga yon berib, urushning oldini olmoqchi bo'ldi. 1938-yilda Myunxenda Chexoslovakiyaning Sudet viloyati Germaniyaga berildi. Bu yordam bermadi: 1939-yil 3-sentabrda Britaniya urushga kirdi. 1940-yilda hukumatni Uinston Cherchill boshqardi.",
    ],
    4: [
        "## Urushning narxi",
        "Fransiya g'alaba qozondi, ammo urush asosan uning hududida bo'lgan edi. Shimoliy-sharqiy viloyatlardagi zavodlar, shaxta va qishloqlar vayron bo'ldi. Bir millionu uch yuz mingdan ortiq askar halok bo'ldi. Mamlakat AQSHdan qarzdor bo'lib qoldi.",
        "## Tiklanish",
        "Versal shartnomasiga ko'ra Fransiya Elzas va Lotaringiyani qaytarib oldi. Saar ko'mir havzasidan o'n besh yil foydalanish huquqiga ega bo'ldi. Tovon pullari yordamida 1920-yillarda avtomobil, samolyot va kimyo sanoati rivojlandi. Qishloq xo'jaligi esa turg'un edi.",
        "## Inqiroz",
        "Jahon inqirozi Fransiyaga 1930-yilda yetib keldi va uzoq davom etdi. Ishsizlar ko'paydi, mayda savdogarlar xonavayron bo'ldi. Sanoat 1930-yillar oxirigacha ham avvalgi darajasiga yetmadi.",
        "## Siyosiy kurash",
        "1919-yilgi saylovda o'ng partiyalarning Milliy bloki g'olib chiqdi. 1930-yillarda fashistik guruhlar kuchaydi. Ularga qarshi so'l kuchlar Xalq frontiga birlashdi. 1936-yilda Leon Blyum hukumati qirq soatlik ish haftasi va haq to'lanadigan ta'tilni joriy qildi.",
        "## Mag'lubiyat yo'li",
        "Fransiya Versal shartlarini saqlashga intildi, sharqiy chegarada Majino mudofaa chizig'ini qurdi. Ammo 1938-yilda bosh vazir Eduard Daladye Myunxen kelishuviga qo'shilib, ittifoqchisi Chexoslovakiyani yolg'iz qoldirdi. 1940-yil 14-iyunda nemis qo'shini Parijga kirdi. Uchinchi respublika tugadi.",
    ],
    5: [
        "## Gullagan yillar",
        "AQSH urushda kam zarar ko'rdi, Yevropaga qarz berib boyidi. 1920-yillarda u dunyoning eng kuchli iqtisodiyotiga aylandi. Avtomobil, kimyo, elektr va kino sanoati tez o'sdi. Radio, sovitkich va kir yuvish mashinalari ommaviy ishlab chiqarildi. Ko'p tovar qarzga sotilardi.",
        "## Buyuk depressiya",
        "1929-yil 24-oktabrda Nyu-York birjasida aksiyalar narxi keskin tushdi. Banklar va zavodlar yopildi. 1932-yilgacha sanoat ikki baravar qisqardi, 13 millionga yaqin kishi ishsiz qoldi. Inqiroz butun dunyoga yoyildi. Prezident Gerbert Guver davlatning keng yordam berishiga qarshi edi.",
        "## \"Yangi kurs\"",
        "1932-yilgi saylovda Franklin Ruzvelt yutdi. U \"Yangi kurs\" dasturini boshladi: banklar tartibga solindi, ishsizlar uchun yo'l va to'g'on qurilishi ochildi, fermerlarga yordam berildi. 1935-yilda pensiya va ishsizlik nafaqasi joriy qilindi. Davlat iqtisodiyotni faol boshqara boshladi.",
        "## To'rt marta prezident",
        "Ruzvelt AQSH tarixida to'rt marta saylangan yagona prezident. Odamlar u bilan radio orqali suhbatlar tufayli yaqin edi.",
        "## Tashqi siyosat",
        "AQSH Yevropa nizolariga aralashmaslik — izolatsionizm siyosatini yuritdi. 1933-yilda SSSR bilan diplomatik munosabat o'rnatildi. Urushayotgan davlatlarga qurol sotish taqiqlandi. 1941-yil 7-dekabrda Yaponiya Pyorl-Xarbor bazasiga hujum qilgach, AQSH Ikkinchi jahon urushiga kirdi.",
    ],
    6: [
        "## Noyabr inqilobi",
        "1918-yil noyabrda Kil shahridagi dengizchilar qo'zg'oloni butun Germaniyaga yoyildi. Imperator Vilgelm II taxtdan ketdi va respublika e'lon qilindi. 1919-yilda Veymar shahrida demokratik konstitutsiya qabul qilindi. Shu sababli davlat Veymar respublikasi deb ataldi.",
        "## Rur inqirozi",
        "1923-yilda tovon kechikkani uchun Fransiya va Belgiya Rur viloyatini egalladi. Marka shu qadar qadrsizlandiki, non milliardlab marka turardi. 1924-yilda amerikalik Charlz Daues rejasi bilan tovon to'lash yengillashtirildi va kredit berildi. Iqtisodiyot bir necha yil tiklandi.",
        "## Natsistlar",
        "Adolf Gitler boshchiligidagi natsistlar partiyasi 1923-yil noyabrda Myunxenda isyon ko'tardi. \"Pivo isyoni\" bostirildi, Gitler qamaldi. Jahon inqirozi davrida ishsizlik olti millionga yetgach, natsistlar ommalashdi. Ular Versal uchun qasos va ish va'da qildi, yahudiylarga nafrat uyg'otdi.",
        "## Diktatura",
        "1933-yil 30-yanvarda prezident Gindenburg Gitlerni reyxskansler qildi. Boshqa partiyalar taqiqlandi, kontslagerlar ochildi. 1934-yilda Gitler o'zini fyurer deb e'lon qildi. Yahudiylar fuqarolik huquqidan mahrum etildi. Kitoblar yoqildi, matbuot qattiq nazoratga olindi.",
        "## Urushga tayyorgarlik",
        "1935-yilda umumiy harbiy majburiyat tiklandi, harbiy xarajatlar keskin oshdi. 1938-yilda Avstriya qo'shib olindi, 1939-yil martda Chexiya egallandi. 1939-yil 1-sentabrda Germaniya Polshaga bostirib kirdi.",
    ],
    7: [
        "## Bolsheviklar hokimiyati",
        "1917-yilda Lenin boshchiligidagi bolsheviklar hokimiyatni egalladi. Boshqaruv sovetlar qo'liga o'tdi, aslida esa hamma qarorni bitta partiya qabul qilardi. Partiya va davlatning qo'shilib ketishi totalitar tuzum belgisi edi.",
        "## Brest sulhi",
        "1918-yil martda Sovet Rossiyasi Germaniya bilan Brest-Litovskda sulh tuzdi. U urushdan chiqdi, lekin katta hududlardan ayrildi va tovon to'lashga majbur bo'ldi. Bu shartnoma Rossiyada katta norozilik uyg'otdi.",
        "## Fuqarolar urushi",
        "Bolsheviklar va ularning raqiblari — \"oqlar\" o'rtasida qonli urush boshlandi. Antanta davlatlari ham Rossiyaga qo'shin kiritdi. Bolsheviklar katta Qizil armiya tuzdi va asosiy raqiblarini yengdi. Urush 1922-yil kuzida Vladivostok olingach tugadi. Millionlab odam janglar, ocharchilik va kasalliklardan halok bo'ldi.",
        "## \"Harbiy kommunizm\"",
        "1918–1921-yillarda sanoat davlatga o'tkazildi, erkin savdo taqiqlandi. Dehqonning ortiqcha g'allasi tekin tortib olindi. Maosh pul o'rniga mahsulot bilan berildi. Boshqacha fikrlaganlar ta'qib qilindi. Dehqonlar ko'p joyda qo'zg'oldi.",
        "## SSSRning tuzilishi",
        "1922-yil 30-dekabrda Rossiya, Ukraina, Belorusiya va Kavkazorti respublikalari Sovet Sotsialistik Respublikalari Ittifoqini tuzdi. 1924-yilda uning konstitutsiyasi qabul qilindi. O'sha yili O'rta Osiyoda milliy-hududiy chegaralanish o'tkazildi. Qog'ozda respublikalar teng huquqli edi, amalda esa Moskvaga bo'ysunardi.",
    ],
}

TOPICS = [
    topic(1, "1918–1939-yillarda xalqaro munosabatlar", TEXT[1], [
        tf("Versal shartnomasi 1919-yil 28-iyunda imzolangan.", "T", "Germaniya bilan."),
        tf("AQSH Millatlar Ligasiga a'zo bo'lgan.", "F", "Tashabbuskor bo'lsa ham kirmagan."),
        tf("Lozanna shartnomasi Turkiya mustaqilligini tan olgan.", "T", "1923-yilda."),
        tf("Versal-Vashington tizimi mustahkam tinchlik o'rnatgan.", "F", "1930-yillarda barbod bo'lgan."),
        mcq("Millatlar Ligasi kimning tashabbusi bilan tuzildi?", ["Vudro Vilson", "Klemanso", "Lloyd Jorj", "Lenin"], "AQSH prezidenti."),
        mcq("Mandat nima edi?", ["Hududni boshqarish vakolati", "Harbiy soliq", "Pul birligi", "Saylov turi"], "Liga nomidan berilgan."),
        mcq("Yaponiya 1931-yilda qayerni bosib oldi?", ["Manchjuriyani", "Filippinni", "Hindistonni", "Mo'g'ulistonni"], "Xitoyning shimoli-sharqi."),
        mcq("Vashington konferensiyasi nimani cheklagan?", ["Harbiy flotlarni", "Savdoni", "Aholini", "Aviatsiyani"], "1921–1922-yillar."),
    ], terms=[
        ("Reparatsiya", "mag'lub davlat to'laydigan tovon"),
        ("Mandat", "Millatlar Ligasi bergan boshqarish vakolati"),
        ("Fashizm", "zo'ravonlik va millatchilikka tayangan diktatura harakati"),
    ], dates=[
        ("1919-yil 28-iyun", "Versal shartnomasi"),
        ("1921–1922-yillar", "Vashington konferensiyasi"),
        ("1923-yil", "Lozanna shartnomasi"),
    ], people=[
        ("Vudro Vilson", "AQSH prezidenti"),
        ("Jorj Klemanso", "Fransiya bosh vaziri"),
        ("Devid Lloyd Jorj", "Britaniya bosh vaziri"),
    ]),

    topic(2, "1918–1939-yillarda ilmiy-texnik taraqqiyot va ilm-fandagi yutuqlar", TEXT[2], [
        tf("Penitsillinni Aleksandr Fleming kashf etgan.", "T", "1928-yilda."),
        tf("Insulin sil kasalligini davolaydi.", "F", "Qandli diabetni."),
        tf("Birinchi atom reaktori Chikagoda qurilgan.", "T", "1942-yilda, Fermi rahbarligida."),
        tf("Ovozli kino 1945-yildan keyin paydo bo'lgan.", "F", "1927-yilda."),
        mcq("\"Jaz kuychisi\" nimasi bilan mashhur?", ["Birinchi ovozli filmlardan", "Birinchi rangli film", "Birinchi roman", "Birinchi televizion dastur"], "1927-yil."),
        mcq("Toshkentda televideniye tajribasini kim o'tkazdi?", ["Boris Grabovskiy", "Enriko Fermi", "Frederik Banting", "Jolio-Kyuri"], "1928-yilda."),
        mcq("Antibiotik nimaga qarshi ishlatiladi?", ["Bakteriyalarga", "Qandli diabetga", "Radiatsiyaga", "Ochlikka"], "Penitsillin birinchisi."),
        mcq("Atom bombasi birinchi marta qayerda sinaldi?", ["AQSHda", "Germaniyada", "SSSRda", "Yaponiyada"], "1945-yil iyul, Nyu-Meksiko."),
    ], terms=[
        ("Antibiotik", "bakteriyalarni yo'q qiladigan dori"),
        ("Zanjirli reaksiya", "yadrolarning ketma-ket bo'linishi"),
        ("Sun'iy tola", "kimyo yo'li bilan olingan ip, masalan, neylon"),
    ], dates=[
        ("1921–1922-yillar", "insulin"),
        ("1928-yil", "penitsillin"),
        ("1942-yil", "birinchi atom reaktori"),
    ], people=[
        ("Aleksandr Fleming", "penitsillin kashfiyotchisi"),
        ("Enriko Fermi", "birinchi atom reaktori yaratuvchisi"),
        ("Frederik Banting", "insulinni ajratib olgan olim"),
    ]),

    topic(3, "1918–1939-yillarda Buyuk Britaniya", TEXT[3], [
        tf("Urushdan keyin Britaniya AQSHdan qarzdor bo'lib qolgan.", "T", "Ilgari o'zi qarz berardi."),
        tf("Leyboristlar birinchi marta 1924-yilda hukumat tuzgan.", "T", "Bir yildan kam boshqargan."),
        tf("Misr 1939-yilda mustaqil bo'lgan.", "F", "1922-yilda."),
        tf("Chemberlen Gitlerga keskin qarshi chiqqan.", "F", "Yon berish siyosatini yuritgan."),
        mcq("1926-yil mayda nima bo'ldi?", ["Umumiy ish tashlash", "Inqilob", "Saylov", "Urush"], "Shaxtyorlar boshlagan."),
        mcq("Vestminster statuti nima haqida?", ["Dominionlar huquqi", "Ish haqi", "Harbiy xizmat", "Maktab"], "1931-yil."),
        mcq("1940-yilda bosh vazir kim bo'ldi?", ["Uinston Cherchill", "Chemberlen", "Lloyd Jorj", "Daladye"], "Urush davrida rahbarlik qilgan."),
        mcq("Amritsar qaysi mamlakatda?", ["Hindistonda", "Misrda", "Irlandiyada", "Kanadada"], "1919-yilgi qirg'in joyi."),
    ], terms=[
        ("Dominion", "imperiya ichidagi o'zini boshqaradigan davlat"),
        ("Leyboristlar", "Britaniyadagi ishchilar manfaatini ko'zlagan partiya"),
        ("Yon berish siyosati", "tajovuzkorga talabini berib tinchlantirishga urinish"),
    ], dates=[
        ("1926-yil may", "umumiy ish tashlash"),
        ("1931-yil", "Vestminster statuti"),
        ("1938-yil", "Myunxen kelishuvi"),
    ], people=[
        ("Nevill Chemberlen", "bosh vazir, 1937–1940"),
        ("Uinston Cherchill", "urush davri bosh vaziri"),
    ]),

    topic(4, "1918–1939-yillarda Fransiya", TEXT[4], [
        tf("Fransiya Elzas va Lotaringiyani qaytarib olgan.", "T", "Versal shartnomasi bo'yicha."),
        tf("Jahon inqirozi Fransiyaga umuman ta'sir qilmagan.", "F", "1930-yildan boshlanib, uzoq cho'zilgan."),
        tf("Xalq fronti fashizmga qarshi so'l kuchlar ittifoqi edi.", "T", "1936-yilda hokimiyatga kelgan."),
        tf("Fransiya Myunxenda Chexoslovakiyani himoya qilgan.", "F", "Uni yolg'iz qoldirgan."),
        mcq("Nemislar Parijga qachon kirdi?", ["1940-yil 14-iyun", "1939-yil 1-sentabr", "1938-yil 29-sentabr", "1941-yil 22-iyun"], "Uchinchi respublika quladi."),
        mcq("Xalq fronti hukumatini kim boshqardi?", ["Leon Blyum", "Daladye", "Klemanso", "Pyer Laval"], "1936-yil."),
        mcq("Majino chizig'i nima?", ["Mudofaa istehkomlari", "Temiryo'l", "Shartnoma", "Partiya"], "Germaniya chegarasida."),
        mcq("Saar havzasida nima qazib olingan?", ["Ko'mir", "Oltin", "Neft", "Olmos"], "15 yil foydalanish huquqi berilgan."),
    ], terms=[
        ("Shovinizm", "o'z millatini boshqalardan ustun qo'yish"),
        ("Xalq fronti", "fashizmga qarshi so'l partiyalar ittifoqi"),
        ("O'nglar va so'llar", "tuzumni saqlash yoki keskin o'zgartirish tarafdorlari"),
    ], dates=[
        ("1919-yil noyabr", "Milliy blok g'alabasi"),
        ("1936-yil", "Xalq fronti hukumati"),
        ("1940-yil 14-iyun", "Parij egallandi"),
    ], people=[
        ("Eduard Daladye", "bosh vazir, Myunxenda qatnashgan"),
        ("Leon Blyum", "Xalq fronti hukumati rahbari"),
    ]),

    topic(5, "1918–1939-yillarda Amerika Qo'shma Shtatlari", TEXT[5], [
        tf("Buyuk depressiya 1929-yilda boshlangan.", "T", "Nyu-York birjasida."),
        tf("Guver ishsizlarga davlatning keng yordami tarafdori edi.", "F", "Bunga qarshi bo'lgan."),
        tf("Ruzvelt to'rt marta prezident etib saylangan.", "T", "1932, 1936, 1940, 1944."),
        tf("AQSH Ikkinchi jahon urushiga 1939-yilda kirgan.", "F", "1941-yil dekabrda."),
        mcq("\"Yangi kurs\" kimning dasturi?", ["Franklin Ruzvelt", "Gerbert Guver", "Vudro Vilson", "Charlz Daues"], "Inqirozdan chiqish siyosati."),
        mcq("Inqiroz paytida qancha kishi ishsiz qoldi?", ["13 millionga yaqin", "1 millionga yaqin", "500 ming", "100 million"], "AQSHda."),
        mcq("Izolatsionizm nima?", ["Xalqaro nizolarga aralashmaslik", "Mustamlaka olish", "Erkin savdo", "Harbiy ittifoq tuzish"], "Urushgacha AQSH siyosati."),
        mcq("AQSH SSSRni qachon tan oldi?", ["1933-yil", "1922-yil", "1941-yil", "1945-yil"], "Ruzvelt davrida."),
    ], terms=[
        ("Birja", "aksiya va tovarlar sotiladigan bozor"),
        ("Depressiya", "iqtisodiyotning uzoq va chuqur pasayishi"),
        ("Neytralitet", "urushda qatnashmaslik holati"),
    ], dates=[
        ("1929-yil 24-oktabr", "birja inqirozi"),
        ("1932-yil", "Ruzvelt saylandi"),
        ("1941-yil 7-dekabr", "Pyorl-Xarborga hujum"),
    ], people=[
        ("Franklin Ruzvelt", "AQSH prezidenti, 1933–1945"),
        ("Gerbert Guver", "AQSH prezidenti, 1929–1933"),
    ]),

    topic(6, "1918–1939-yillarda Germaniya", TEXT[6], [
        tf("Veymar respublikasi nomi konstitutsiya qabul qilingan shahardan olingan.", "T", "1919-yil."),
        tf("\"Pivo isyoni\" g'alaba qozongan.", "F", "Bostirilgan."),
        tf("Gitler 1933-yilda reyxskansler bo'lgan.", "T", "30-yanvarda."),
        tf("Avstriya 1945-yilda Germaniyaga qo'shilgan.", "F", "1938-yilda."),
        mcq("Noyabr inqilobi qaysi shahardan boshlandi?", ["Kil", "Veymar", "Myunxen", "Parij"], "Harbiy dengizchilar qo'zg'olgan."),
        mcq("Daues rejasi nimaga qaratilgan?", ["Tovon to'lash va kreditga", "Armiya tuzishga", "Yer islohotiga", "Saylovga"], "1924-yil."),
        mcq("Anshlyus nima?", ["Avstriyaning qo'shib olinishi", "Sudetning ajralishi", "Reyn kelishuvi", "Polshaga hujum"], "1938-yil mart."),
        mcq("Gitlerni kim hukumat boshlig'i qildi?", ["Gindenburg", "Ebert", "Vilgelm II", "Daues"], "Prezident."),
    ], terms=[
        ("Totalitarizm", "davlat jamiyatni butunlay nazorat qiladigan tuzum"),
        ("Natsizm", "Gitler partiyasining irqchi mafkurasi"),
        ("Reyxskansler", "Germaniya hukumati boshlig'i"),
    ], dates=[
        ("1923-yil", "Rur inqirozi va \"Pivo isyoni\""),
        ("1933-yil 30-yanvar", "Gitler hokimiyatga keldi"),
        ("1939-yil 1-sentabr", "Polshaga hujum"),
    ], people=[
        ("Adolf Gitler", "natsistlar rahbari"),
        ("Paul fon Gindenburg", "Germaniya prezidenti"),
    ]),

    topic(7, "SSSRning tashkil topishi: fuqarolar urushi va «harbiy kommunizm»", TEXT[7], [
        tf("Brest sulhi Germaniya bilan tuzilgan.", "T", "1918-yil martda."),
        tf("Fuqarolar urushida bolsheviklar yengilgan.", "F", "G'alaba qozongan."),
        tf("SSSR 1922-yil 30-dekabrda tuzilgan.", "T", "To'rt respublika tuzgan."),
        tf("\"Harbiy kommunizm\" erkin savdoga ruxsat bergan.", "F", "Taqiqlagan."),
        mcq("SSSRni tuzgan respublikalar orasida qaysi biri bor?", ["Belorusiya", "Finlandiya", "Polsha", "O'zbekiston"], "Rossiya, Ukraina va Kavkazorti ham."),
        mcq("\"Oqlar\" kimlar edi?", ["Bolsheviklarga qarshi kuchlar", "Qizil armiya", "Sovet a'zolari", "Nemis askarlari"], "Fuqarolar urushida."),
        mcq("Fuqarolar urushi qaysi shahar olingach tugadi?", ["Vladivostok", "Moskva", "Kiyev", "Boku"], "1922-yil."),
        mcq("Intervensiya nima?", ["Chet davlat qo'shinining aralashuvi", "Saylov", "Savdo shartnomasi", "Yer islohoti"], "Antanta qo'shin kiritgan."),
    ], terms=[
        ("Intervensiya", "boshqa davlat ishiga kuch bilan aralashish"),
        ("Razvyorstka", "oziq-ovqatni majburan tortib olish"),
        ("Milliylashtirish", "xususiy mulkni davlatga o'tkazish"),
    ], dates=[
        ("1918-yil mart", "Brest sulhi"),
        ("1922-yil 30-dekabr", "SSSR tuzildi"),
        ("1924-yil", "SSSR Konstitutsiyasi"),
    ], people=[("Vladimir Lenin", "bolsheviklar rahbari")]),
]
