"""9-sinf «Jahon tarixi» (2024) — 21–25-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Kasaba uyushmalari taqiqi 1824-yilda bekor qilingan; 1825-yilgi qonun ish tashlashni taqiqlamagan, cheklagan.
- Fabrika qonuni (1833): 9 yoshgacha mehnat taqiq, 9–13 yosh uchun 8 soat.
- Birinchi yo'lovchi temiryo'li — Stokton–Darlington (1825). Kanal aksiyalari 44 %, "45" emas.
- 1832-yilgi islohotda 56 "chirigan shahar" o'rnidan mahrum bo'lgan.
- Austerlis — 1805-yil 2-dekabr (darslikda 1807). Suvaysh 1869-yilda ochilgan, uni kompaniya qurgan.
- Sedan — 1870-yil 1–2-sentabr. Vena kongressida Fransiya 1790–1792-yil chegaralariga qaytarilgan, "1789" — taxminiy.
- German ittifoqida dastlab 39 ga yaqin davlat. 1866-yilda Italiya Prussiyaning (Fransiyaning emas) ittifoqchisi bo'lgan;
  Savoyya va Nitsa 1860-yilda Fransiyaga berilgan. Vilgelm I Prussiya imperatori emas, qiroli edi.
- Texas 1836-yilda mustaqillik e'lon qilgan, AQSHga 1845-yilda qo'shilgan.
- Isaakiyev ibodatxonasi Moskvada emas, Peterburgda. 1-fevral 1865 — kongress 31-yanvarda qabul qilgan, kuchga kirishi 1865-yil dekabr.
- Qurbonlar soni: kamida 620 ming, yangi baholarda 750 minggacha.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. 1800–1870-yillarda Yevropa va Amerika mamlakatlari"

TEXT = {
    21: [
        "## \"Dunyo ustaxonasi\"",
        "XIX asrning birinchi yarmida Buyuk Britaniyada sanoat to'ntarishi yakunlandi. Paxtani qayta ishlash 1820–1848-yillarda qariyb besh marta o'sdi, bug' mashinalari va metallurgiya tez rivojlandi. 1825-yilda Jorj Stefenson parovozi yuradigan birinchi jamoat temiryo'li ochildi. Britaniya jahon sanoati va savdosida birinchi o'ringa chiqib, \"dunyo ustaxonasi\" deb ataldi. 1870-yillardan AQSH va Germaniya unga yetib ola boshladi.",
        "## Ishchilar va chartizm",
        "Ishchilar uzoq ish kuni, kam maosh va ovoz huquqining yo'qligidan norozi edi. 1824-yilda kasaba uyushmalari — tred-yunionlarga ruxsat berildi. 1830–1840-yillarda chartistlar barcha erkaklarga saylov huquqi berilishini talab qilib, parlamentga petitsiyalar topshirdi.",
        "## Parlament islohotlari",
        "1832-yilgi islohot yirik sanoat shaharlariga deputatlik o'rinlarini berdi va sanoat burjuaziyasining ta'sirini oshirdi. Keyingi yili 9 yoshgacha bo'lgan bolalarning fabrikada ishlashi taqiqlandi. 1867-yilgi ikkinchi islohot shahar ishchilarining katta qismiga ovoz huquqini berdi. Hukumat quyi palata oldida javobgar bo'ldi.",
        "## Mustamlaka imperiyasi",
        "1805-yilda Trafalgar jangida fransuz-ispan floti yengilib, Britaniya dengizlar hukmdoriga aylandi. Birinchi afyun urushidan (1839–1842) keyin Xitoydan Gonkongni oldi, Hindistonda Sind va Panjobni bosib oldi, Yangi Zelandiyani qo'shib oldi. Aholisi asosan ko'chmanchi bo'lgan \"oq koloniyalar\" o'zini o'zi boshqarishga intildi, 1867-yilda Kanada dominion maqomini oldi. 1875-yilda Britaniya Suvaysh kanali aksiyalarining katta qismini sotib oldi.",
    ],
    22: [
        "## Birinchi imperiya",
        "1804-yilda Napoleon Bonapart imperator bo'ldi. U Fuqarolik kodeksini joriy etib, xususiy mulk va qonun oldida tenglikni mustahkamladi. 1805-yilda Austerlisda Rossiya va Avstriyani yengdi. Britaniyani savdo bilan bo'g'ish uchun qit'a qamalini e'lon qildi, 1807-yilda Rossiya Tilzit sulhi bilan unga qo'shildi.",
        "## Qulash",
        "1812-yilda Napoleon Rossiyaga bostirib kirdi. Borodino jangidan so'ng Moskvani egalladi, biroq chekinishga majbur bo'lib, armiyasining asosiy qismini yo'qotdi. 1813-yilda Leypsig yonidagi \"Xalqlar jangi\"da yengildi, 1814-yilda taxtdan voz kechib, Elba oroliga surgun qilindi. 1815-yilda qaytib, yuz kun hukmronlik qildi va Vaterlooda uzil-kesil yengildi. Vena kongressi (1814–1815) Yevropa xaritasini g'oliblar foydasiga o'zgartirdi, Rossiya, Avstriya va Prussiya inqiloblarga qarshi \"Muqaddas ittifoq\" tuzdi.",
        "## Inqiloblar",
        "Burbonlarning erkinliklarni cheklashi 1830-yil iyul inqilobiga olib keldi, taxtga Lui Filipp o'tirdi. Hosilsizlik va ishsizlik 1848-yil fevral inqilobini keltirib chiqardi: Ikkinchi respublika e'lon qilindi, barcha erkaklar ovoz huquqini oldi. Prezident etib Lui Napoleon Bonapart saylandi.",
        "## Ikkinchi imperiya",
        "1851-yilda Lui Napoleon to'ntarish qildi, 1852-yilda Napoleon III nomi bilan imperator bo'ldi. Sanoat, banklar va temiryo'llar o'sdi, ishchilar hayoti esa og'irligicha qoldi. 1870-yilda Prussiya bilan urushda Sedan yonida fransuz qo'shini taslim bo'ldi, imperiya quladi va respublika tiklandi. 1871-yilda Parij Kommunasi 72 kun yashadi.",
    ],
    23: [
        "## German ittifoqi",
        "1815-yilda Vena kongressi qariyb 39 davlatdan iborat German ittifoqini tuzdi. Uning umumiy qonuni, armiyasi va puli yo'q edi, eng kuchli a'zolari Avstriya va Prussiya edi. Bojxona to'siqlari bozor va sanoatga xalaqit berardi.",
        "## 1848-yil inqilobi",
        "Iqtisodiy inqiroz va Parijdagi voqealar ta'sirida 1848-yil martda Berlinda qo'zg'olon boshlandi. Inqilob maqsadi Germaniyani birlashtirish va feodal tartiblarni tugatish edi. Qirol uni bostirdi, ammo Prussiyada konstitutsiya joriy etildi. Qishloqda pomeshchiklar yerini saqlagan holda kapitalistik xo'jalikka asta-sekin o'tildi — bu \"prusscha yo'l\" deb ataladi. Krupp va Simens kabi yirik korxonalar paydo bo'ldi.",
        "## Bismark va birlashish",
        "Prussiya hukumati boshlig'i Otto fon Bismark birlashishga \"temir va qon\" bilan — urushlar orqali erishdi. 1866-yilda Avstriya yengilib, Shimoliy Germaniya ittifoqi tuzildi. Fransiya ustidan g'alabadan so'ng, 1871-yil yanvarda Versalda Prussiya qiroli Vilgelm I Germaniya imperatori deb e'lon qilindi.",
        "## Italiyaning birlashishi",
        "Italiya mayda davlatlarga bo'lingan, shimoli Avstriyaga qaram edi. Birlashish harakati Risorjimento deb ataldi. Karbonariylar va Juzeppe Madzinining \"Yosh Italiya\" tashkiloti qo'zg'olonlari yengildi. Sardiniya bosh vaziri Kamillo Kavur Fransiya yordamida Avstriyaga qarshi kurashdi, 1860-yilda Juzeppe Garibaldi ko'ngillilari Sitsiliya va Neapolni ozod qildi. 1861-yil 17-martda Viktor Emmanuil II boshchiligida Italiya qirolligi tuzildi. 1866-yilda Venetsiya, 1870-yilda Rim qo'shildi.",
    ],
    24: [
        "## Krepostnoylik iqtisodiyoti",
        "XIX asr boshida Rossiyada manufaktura va krepostnoy mehnat hukmron edi. Dehqonlarning majburiy mehnati unumsiz, yo'llar yomon edi; birinchi temiryo'l Peterburg va Sarskoye Selo o'rtasida 1837-yilda ochildi. Aleksandr I davrida cheklangan islohotlar o'tkazildi, masalan, 1803-yilda pomeshchiklarga dehqonni to'lov evaziga ozod qilishga ruxsat berildi.",
        "## Ijtimoiy harakatlar",
        "1825-yil 14-dekabrda ilg'or zodagonlar — dekabristlar Peterburgda Senat maydoniga chiqib, samoderjaviye va krepostnoylikni tugatishni talab qildi. Qo'zg'olon bostirilib, besh kishi qatl etildi, ko'pchiligi Sibirga surgun qilindi. Keyinroq Belinskiy va Gersen inqilobiy-demokratik g'oyalarni yoydi, 1860–1870-yillarda dehqonlarga tayangan narodniklar harakati paydo bo'ldi.",
        "## 1861-yilgi islohot",
        "Qrim urushidagi (1853–1856) mag'lubiyat mamlakat qoloqligini ko'rsatdi. 1861-yil 19-fevralda Aleksandr II krepostnoylik huquqini bekor qildi. Dehqonlar shaxsan ozod bo'ldi, ammo yer uchun davlatga 49 yil davomida to'lov to'lashi kerak edi. Sud, maktab va armiya islohotlari ham o'tkazildi, kapitalizm tez rivojlandi.",
        "## Tashqi siyosat va madaniyat",
        "Rossiya Gruziyani, Ozarbayjonning shimolini, Polshaning katta qismini qo'shib oldi, 1817–1864-yillarda Kavkaz urushini olib bordi, so'ng O'rta Osiyoga bostirib kirdi. XIX asr rus madaniyati dunyoga Pushkin, Gogol, Dostoyevskiy, Tolstoy va Chaykovskiy kabi ijodkorlarni berdi.",
    ],
    25: [
        "## Hududning kengayishi",
        "1803-yilda AQSH Fransiyadan Luizianani 15 million dollarga sotib olib, hududini ikki baravar kengaytirdi. 1845-yilda Texas qo'shildi. Meksika bilan urushdan (1846–1848) so'ng Kaliforniya va boshqa yerlar olindi, 1867-yilda Rossiyadan Alyaska 7,2 million dollarga sotib olindi. G'arbga siljish hindularni yeridan ayirdi.",
        "## Shimol va Janub",
        "Shimolda sanoat to'ntarishi boshlandi: 1807-yilda Robert Fulton paroxodi suzdi, kanallar va temiryo'llar qurildi, Morze telegrafi tarqaldi. Janub esa qullar mehnati bilan paxta yetishtirib, Yevropaga sotardi. Qullikni bekor qilish tarafdorlari — abolitsionistlarga Uilyam Garrison yetakchilik qildi. 1859-yilda Jon Braun qo'zg'oloni bostirildi.",
        "## Fuqarolar urushi",
        "1860-yilda qullikning yoyilishiga qarshi bo'lgan Avraam Linkoln prezident etib saylandi. Janubning 11 shtati ajralib, Konfederatsiya tuzdi. 1861-yil aprelda Samter fortiga hujum bilan urush boshlandi. Linkoln 1863-yil 1-yanvarda qullarni ozod qilish proklamatsiyasini e'lon qildi. Aholisi va sanoati kuchli bo'lgan Shimol 1865-yilda g'alaba qozondi. Urushda kamida 620 ming kishi halok bo'ldi.",
        "## Urushdan keyin",
        "1865-yilda Konstitutsiyaga kiritilgan 13-tuzatish qullikni bekor qildi. Shu yili Linkoln teatrda otib o'ldirildi. 14-tuzatish sobiq qullarga fuqarolik berdi, lekin ular yer olmadi, Janubda esa irqiy ajratish — segregatsiya shakllandi. 1869-yilda Atlantika va Tinch okeanini bog'lagan temiryo'l bitdi, AQSH tez sanoatlashdi.",
    ],
}

TOPICS = [
    topic(21, "Buyuk Britaniyaning yuksalishi", TEXT[21], [
        tf("XIX asrda Britaniya \"dunyo ustaxonasi\" deb atalgan.", "T", "Sanoatda birinchi o'rinda edi."),
        tf("Trafalgar jangida fransuz floti g'alaba qozongan.", "F", "Inglizlar g'alaba qozongan."),
        tf("Chartistlar saylov huquqini kengaytirishni talab qilgan.", "T", "Bu ishchilar harakati edi."),
        tf("Kanada 1867-yilda Britaniyadan butunlay ajralgan.", "F", "U dominion maqomini olgan."),
        mcq("Birinchi parlament islohoti qachon o'tkazildi?", ["1832-yil", "1805-yil", "1825-yil", "1867-yil"], "Sanoat shaharlari o'rin oldi."),
        mcq("Birinchi temiryo'l parovozi yaratuvchisi kim?", ["Jorj Stefenson", "Robert Fulton", "Jeyms Uatt", "Charlz Dilk"], "1825-yil."),
        mcq("Birinchi afyun urushidan keyin inglizlarga nima o'tdi?", ["Gonkong", "Suvaysh", "Malta", "Kanada"], "1842-yilda."),
        mcq("Tred-yunion nima?", ["Kasaba uyushmasi", "Savdo kompaniyasi", "Parlament palatasi", "Temiryo'l idorasi"], "Ishchilar huquqini himoya qiladi."),
    ], terms=[
        ("Chartizm", "ingliz ishchilarining saylov huquqi uchun harakati"),
        ("Dominion", "Britaniya imperiyasidagi o'zini o'zi boshqaruvchi davlat"),
        ("Tred-yunion", "ingliz kasaba uyushmasi"),
    ], dates=[
        ("1805-yil", "Trafalgar jangi"),
        ("1825-yil", "birinchi jamoat temiryo'li"),
        ("1832-yil", "parlament islohoti"),
        ("1867-yil", "ikkinchi islohot, Kanada — dominion"),
    ], people=[("Jorj Stefenson", "parovoz va temiryo'l muhandisi")]),

    topic(22, "Fransiya inqilob va imperiyalar davrida", TEXT[22], [
        tf("Napoleon 1804-yilda imperator bo'lgan.", "T", "Birinchi imperiya boshlandi."),
        tf("Vaterlooda Napoleon g'alaba qozongan.", "F", "U uzil-kesil yengilgan."),
        tf("1848-yilda Fransiyada Ikkinchi respublika e'lon qilingan.", "T", "Fevral inqilobidan so'ng."),
        tf("\"Muqaddas ittifoq\"ni Britaniya va Fransiya tuzgan.", "F", "Rossiya, Avstriya va Prussiya tuzgan."),
        mcq("\"Xalqlar jangi\" qayerda bo'lgan?", ["Leypsig", "Borodino", "Austerlis", "Sedan"], "1813-yilda."),
        mcq("Ikkinchi imperiya hukmdori kim edi?", ["Napoleon III", "Lui Filipp", "Karl X", "Lyudovik XVIII"], "1852–1870-yillar."),
        mcq("Qit'a qamali qaysi davlatga qarshi qaratilgan?", ["Buyuk Britaniya", "Rossiya", "Prussiya", "Ispaniya"], "Savdoni taqiqlagan."),
        mcq("1830-yil iyul inqilobidan keyin kim taxtga keldi?", ["Lui Filipp", "Karl X", "Napoleon I", "Lyudovik XVIII"], "\"Iyul monarxiyasi\"."),
    ], terms=[
        ("Qit'a qamali", "Britaniya bilan savdo qilishni taqiqlash"),
        ("Vena kongressi", "Napoleondan keyingi Yevropa tartibini belgilagan yig'in"),
        ("Parij Kommunasi", "1871-yilgi ishchilar hokimiyati"),
    ], dates=[
        ("1805-yil", "Austerlis jangi"),
        ("1812-yil", "Rossiyaga yurish"),
        ("1815-yil", "Vaterloo jangi"),
        ("1852–1870-yillar", "Ikkinchi imperiya"),
    ], people=[
        ("Napoleon I", "fransuzlar imperatori"),
        ("Lui Filipp", "Iyul monarxiyasi qiroli"),
        ("Napoleon III", "Ikkinchi imperiya hukmdori"),
        ("Mixail Kutuzov", "rus armiyasi bosh qo'mondoni"),
    ]),

    topic(23, "Germaniya va Italiyada mamlakatni birlashtirish uchun kurash", TEXT[23], [
        tf("Germaniya imperiyasi 1871-yilda Versalda e'lon qilingan.", "T", "Vilgelm I imperator bo'lgan."),
        tf("Germaniyani Avstriya birlashtirgan.", "F", "Birlashishga Prussiya boshchilik qilgan."),
        tf("Garibaldi Sitsiliya va Neapolni ozod qilgan.", "T", "1860-yilda."),
        tf("Rim 1861-yilda Italiya tarkibiga kirgan.", "F", "1870-yilda kirgan."),
        mcq("Germaniyaning birlashishiga kim rahbarlik qilgan?", ["Otto fon Bismark", "Alfred Krupp", "Kamillo Kavur", "Juzeppe Madzini"], "\"Temir kansler\"."),
        mcq("Italiyani birlashtirish harakati qanday atalgan?", ["Risorjimento", "Konkista", "Reformatsiya", "Chartizm"], "\"Uyg'onish\" degani."),
        mcq("\"Yosh Italiya\" tashkilotini kim tuzgan?", ["Juzeppe Madzini", "Juzeppe Garibaldi", "Viktor Emmanuil II", "Kamillo Kavur"], "Respublikachi inqilobchi."),
        mcq("1866-yilda Prussiya kimni yengdi?", ["Avstriyani", "Fransiyani", "Rossiyani", "Italiyani"], "Shimoliy Germaniya ittifoqi tuzildi."),
    ], terms=[
        ("Konfederatsiya", "mustaqil davlatlarning erkin ittifoqi"),
        ("Yunker", "Prussiyadagi yirik yer egasi"),
        ("Karbonariylar", "Italiyadagi maxfiy inqilobiy jamiyat"),
    ], dates=[
        ("1848-yil", "Berlinda inqilob"),
        ("1861-yil 17-mart", "Italiya qirolligi"),
        ("1866-yil", "Avstriya–Prussiya urushi"),
        ("1871-yil yanvar", "Germaniya imperiyasi"),
    ], people=[
        ("Otto fon Bismark", "Germaniya imperiyasining birinchi kansleri"),
        ("Vilgelm I", "Germaniya imperatori"),
        ("Juzeppe Garibaldi", "Italiya xalq qahramoni"),
        ("Kamillo Kavur", "Italiyaning birinchi bosh vaziri"),
    ]),

    topic(24, "Rossiya: taraqqiyotning o'zgacha yo'li", TEXT[24], [
        tf("Krepostnoylik 1861-yilda bekor qilingan.", "T", "19-fevral manifesti bilan."),
        tf("Dekabristlar qo'zg'oloni g'alaba qozongan.", "F", "U bostirilgan."),
        tf("Dehqonlar yer uchun 49 yil to'lov to'lashi kerak edi.", "T", "Qarz davlatga qaytarilardi."),
        tf("Rossiya Qrim urushida g'alaba qozongan.", "F", "U mag'lub bo'lgan."),
        mcq("Krepostnoylikni qaysi imperator bekor qilgan?", ["Aleksandr II", "Aleksandr I", "Nikolay I", "Pyotr I"], "Islohotchi imperator."),
        mcq("Dekabristlar qachon qo'zg'olon ko'targan?", ["1825-yil", "1812-yil", "1837-yil", "1861-yil"], "14-dekabr, Senat maydoni."),
        mcq("Rossiyadagi birinchi temiryo'l qayerda qurilgan?", ["Peterburg – Sarskoye Selo", "Moskva – Peterburg", "Moskva – Qozon", "Kiyev – Odessa"], "1837-yilda."),
        mcq("Kavkaz urushi qaysi yillarda bo'lgan?", ["1817–1864", "1853–1856", "1804–1813", "1806–1812"], "Tog' xalqlari uzoq qarshilik ko'rsatgan."),
    ], terms=[
        ("Samoderjaviye", "rus podshosining cheklanmagan hokimiyati"),
        ("Dekabristlar", "1825-yil dekabr qo'zg'oloni qatnashchilari"),
        ("Narodniklar", "dehqonlarga tayangan inqilobiy harakat"),
    ], dates=[
        ("1825-yil 14-dekabr", "dekabristlar qo'zg'oloni"),
        ("1853–1856-yillar", "Qrim urushi"),
        ("1861-yil 19-fevral", "krepostnoylik bekor qilindi"),
    ], people=[
        ("Aleksandr I", "imperator (1801–1825)"),
        ("Aleksandr II", "islohotchi imperator"),
        ("Aleksandr Pushkin", "buyuk rus shoiri"),
        ("Aleksandr Gersen", "inqilobiy-demokrat yozuvchi"),
    ]),

    topic(25, "1800–1870-yillarda AQSH: fuqarolar urushi va keyingi taraqqiyot", TEXT[25], [
        tf("Luiziana Fransiyadan sotib olingan.", "T", "1803-yil, 15 million dollar."),
        tf("AQSH janubida sanoat Shimoldagidan kuchli edi.", "F", "Janub qullar mehnati bilan paxta yetishtirgan."),
        tf("13-tuzatish qullikni bekor qilgan.", "T", "1865-yilda."),
        tf("Fuqarolar urushida Konfederatsiya yengib chiqqan.", "F", "Shimol g'alaba qozongan."),
        mcq("Fuqarolar urushi davrida AQSH prezidenti kim edi?", ["Avraam Linkoln", "Jorj Vashington", "Jon Braun", "Uilyam Garrison"], "1861–1865-yillar."),
        mcq("Qullikni bekor qilish tarafdorlari qanday atalgan?", ["Abolitsionistlar", "Plantatorlar", "Luddchilar", "Yunkerlar"], "Lotincha \"bekor qilish\" so'zidan."),
        mcq("Alyaska qaysi davlatdan sotib olingan?", ["Rossiya", "Fransiya", "Meksika", "Ispaniya"], "1867-yil, 7,2 million dollar."),
        mcq("Birinchi amaliy paroxodni kim qurgan?", ["Robert Fulton", "Semyuel Morze", "Jorj Stefenson", "Jon Braun"], "1807-yilda Gudzon daryosida suzgan."),
    ], terms=[
        ("Abolitsionist", "qullikni bekor qilish tarafdori"),
        ("Konfederatsiya", "1861-yilda ajralgan janubiy shtatlar ittifoqi"),
        ("Segregatsiya", "irqiga qarab ajratish"),
    ], dates=[
        ("1803-yil", "Luiziana sotib olindi"),
        ("1861–1865-yillar", "fuqarolar urushi"),
        ("1863-yil", "qullarni ozod qilish proklamatsiyasi"),
        ("1867-yil", "Alyaska sotib olindi"),
    ], people=[
        ("Avraam Linkoln", "AQSHning 16-prezidenti"),
        ("Jon Braun", "qullikka qarshi qo'zg'olon yetakchisi"),
        ("Uilyam Garrison", "\"Xaloskor\" gazetasi noshiri"),
    ]),
]
