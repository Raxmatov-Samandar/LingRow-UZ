"""9-sinf «Jahon tarixi» (2019) — 8–13-mavzular (Germaniya, Buyuk Britaniya). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Reyxstag dastlab 3 yilga, 1888-yildan 5 yilga saylangan. Tomas usuli fosforni olish emas, cho'yandan fosforni yo'qotish usuli.
- Vilgelm I dan keyin taxtga avval Fridrix III chiqqan (99 kun), keyin Vilgelm II (29 yoshda).
- Angra-Pekena 1883-yilda sotib olingan (Lyuderits). Zanzibar Germaniyaga o'tmagan: 1890-yilda Britaniya protektorati.
- Vilgelm II Falastinga 1889-yilda emas, 1898-yilda borgan.
- Gladston birinchi marta 1868–1874-yillarda bosh vazir (darslikda 1864). Sanoat "hajmi 2 marta qisqardi" emas —
  jahon sanoatidagi ulushi kamaydi. 54 soatlik hafta haqidagi raqam tushirildi.
- Parnell olsterlik emas (Uiklou grafligidan). Parnell bilan kelishuv 1882-yilda. Gomrul 1886 va 1893-yillarda rad etilgan,
  1914-yilda qabul qilinib, urush sabab to'xtatilgan.
- Eng kam ish haqi qonuni konchilarning 1912-yilgi ish tashlashidan keyin; pensiya 1908, sug'urta 1911.
- Suvaysh kanalining 44% aksiyasi. Eron inqilobini Britaniya yolg'iz bostirmagan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. G'arbiy Yevropa davlatlari XIX asr oxiri va XX asr boshlarida"

TEXT = {
    8: [
        "## Birlashuvning yakuni",
        "1871-yil 18-yanvarda Versal saroyida Prussiya qiroli Vilgelm I Germaniya imperatori deb e'lon qilindi. Germaniya Prussiya yetakchiligida \"yuqoridan\", urushlar yo'li bilan birlashdi. Prussiya imperiya hududining uchdan ikki qismini egallardi.",
        "## Davlat tuzumi",
        "1871-yil konstitutsiyasiga ko'ra Germaniya 25 hududdan iborat ittifoq davlat bo'ldi. Qonunlarni Ittifoq kengashi (Bundesrat) va Reyxstag qabul qilardi. Imperator qo'shinga qo'mondonlik qilar, kanslerni tayinlar, parlamentni tarqata olardi. Reyxstagga 25 yoshdan oshgan erkaklar ovoz berardi. Elzas va Lotaringiya imperator hokimi boshqaradigan alohida viloyat bo'ldi.",
        "## \"Temir kansler\"",
        "Birinchi kansler Otto fon Bismark 1871–1890-yillarda mamlakatni qattiqqo'llik bilan boshqardi va \"Temir kansler\" laqabini oldi.",
        "## Iqtisodiy yuksalish",
        "Germaniya qisqa vaqtda agrar mamlakatdan sanoat davlatiga aylandi. Bunga yagona bozor, pul va o'lchovlar, Fransiyadan olingan tovon, Lotaringiyaning temir rudasi, ilg'or texnologiyalar va harbiy buyurtmalar yordam berdi. Ingliz ixtirochisi Tomas usuli fosforli rudadan sifatli po'lat olish imkonini berdi. Germaniya kimyo sanoatida dunyoda birinchi, po'lat ishlab chiqarishda AQSHdan keyin ikkinchi o'ringa chiqdi. Ko'mir va po'lat bir necha yirik monopoliya qo'lida to'plandi. Banklar ham sanoat bilan chambarchas bog'landi.",
    ],
    9: [
        "## Prusslashtirish va Kulturkampf",
        "Hukumat bosib olingan polyak va fransuz yerlarida nemis tili va tartiblarini majburan joriy qildi. 1906-yilda 100 mingga yaqin polyak bolasi norozilik bildirib, maktabga bormadi. Bismark katolik cherkovi ta'sirini cheklash uchun maktab va nikohni davlat nazoratiga oldi. Bu siyosat Kulturkampf — \"madaniyat uchun kurash\" deb ataldi.",
        "## Sotsialistlarga qarshi qonun",
        "1875-yilda birlashgan sotsial-demokratik partiya tez kuchaydi. Imperatorga uyushtirilgan suiqasdlar bahonasida 1878-yilda partiya faoliyatini cheklovchi favqulodda qonun qabul qilindi va 1890-yilgacha amal qildi. Ayni paytda Bismark ishchilarni tinchlantirish uchun kasallik, jarohat va qarilik sug'urtasini joriy etdi. Bu dunyodagi ilk davlat ijtimoiy sug'urtasi edi.",
        "## Bismark iste'fosi",
        "1888-yilda taxtga chiqqan Vilgelm II hokimiyatni hech kim bilan bo'lishmoqchi emas edi. 1890-yilda Bismark iste'foga chiqdi. Sotsial-demokratlar ochiq ishlay boshladi, bolalar mehnati cheklandi, yakshanba dam olish kuni bo'ldi.",
        "## Qishloq va ishchilar",
        "Yirik yer egalari — yunkerlar mashina va mineral o'g'it qo'lladi, bo'shagan dehqonlar shaharga ketdi. Ishchilar manfaatini parlament yo'li bilan himoya qilgan sotsial-demokratlar 1912-yilgi saylovda 34,8 foiz ovoz oldi. Ular Reyxstagdagi eng katta partiyaga aylandi, ammo hukumatni baribir imperator tayinlardi.",
    ],
    10: [
        "## Ittifoqchi izlash",
        "Bismark Fransiyaning qasos olishidan xavotirda edi va ikki frontda urushdan qochdi. 1879-yilda Avstriya-Vengriya bilan ittifoq tuzdi, 1882-yilda unga Italiya qo'shildi. Shu tariqa Uchlar ittifoqi paydo bo'ldi.",
        "## Mustamlakalar",
        "1884–1885-yillarda Germaniya Janubi-G'arbiy Afrika, Togo, Kamerun va Sharqiy Afrikani egalladi. Tinch okeanidagi bir qator orollar va Xitoyning Shandun viloyatidagi bandargoh ham uning qo'liga o'tdi. Vilgelm II davrida bu siyosat kuchaydi: Germaniya \"quyosh ostidan joy\" talab qildi.",
        "## Bag'dod temiryo'li",
        "Nemis banki Berlinni Fors qo'ltig'i bilan bog'laydigan temiryo'l loyihasini boshladi. Usmonlilar davlati Germaniyani o'z yeriga da'vo qilmaydigan yagona buyuk davlat deb ko'rib, unga yaqinlashdi. Britaniya esa Hindiston yo'liga xavf sezib, Quvaytda o'z nazoratini o'rnatdi.",
        "## Flot va qurollanish",
        "Vilgelm II \"Germaniyaning kelajagi dengizda\" degan shior bilan kuchli flot qurdirdi. Kil kanali Shimoliy va Boltiq dengizlarini bog'ladi. Bu Britaniya bilan raqobatni keskinlashtirdi, Marokashga da'vo esa Fransiyani qarshi qo'ydi. 1905-yilda Bosh shtab bir vaqtda Fransiya va Rossiyaga qarshi urush rejasini ishlab chiqdi. Natijada raqiblar Antantaga birlashdi. Yevropa tinchligi endi har bir mahalliy mojaroga bog'liq bo'lib qoldi.",
    ],
    11: [
        "## Siyosiy tuzum",
        "Buyuk Britaniya cheklangan monarxiya edi: qirol davlat boshlig'i hisoblansa-da, mamlakatni parlament saylovida g'olib chiqqan partiya hukumati boshqarardi. Ikki asosiy partiya hokimiyatni navbatma-navbat egallardi. Konservatorlar an'analarga sodiq bo'lib, yirik yer egalari va cherkovga tayanardi. Liberallar o'rta sinfga suyanib, islohotlar tarafdori edi.",
        "## Islohotlar",
        "1867-yilgi parlament islohoti mulk talabini kamaytirib, shahar ishchilarining bir qismiga ham ovoz berdi. Liberal bosh vazir Gladston davrida kasaba uyushmalari (tred-yunionlar) qonuniy tan olindi, boshlang'ich maktablar tizimi yaratildi va yashirin ovoz berish joriy etildi. Konservator Dizraeli hukumati ish vaqtini qisqartirdi va bolalar mehnatini chekladi.",
        "## \"Jahon ustaxonasi\" orqada",
        "XIX asr oxirida Britaniya sanoatda AQSH va Germaniyadan keyingi uchinchi o'ringa tushdi. Sarmoyadorlar kapitalni katta foyda keltiradigan mustamlakalarga chiqardi, mahalliy zavodlar esa eskirib qoldi. Raqiblar arzon va sifatli mollari bilan bozorlarni egalladi, ular o'z bozorini baland boj bilan himoya qildi, Britaniya esa erkin savdoga sodiq qoldi.",
        "## Saqlanib qolgan ustunlik",
        "Shunga qaramay London jahon moliya markazi, funt sterling asosiy xalqaro pul, ingliz savdo floti esa eng yirigi bo'lib qolaverdi. Dunyo savdosining katta qismi ingliz kemalarida tashilardi.",
    ],
    12: [
        "## Irlandiya muammosi",
        "Irland dehqonlari ingliz lendlordlaridan yer ijaraga olib, qashshoq yashardi. Ocharchilikdan so'ng ko'plab irlandlar Amerikaga ketdi. Parlament deputati Parnell gomrul — Irlandiyaga o'zini o'zi boshqarish huquqini berishni talab qildi. U boshqargan \"Yer ligasi\" adolatli ijara uchun kurashdi.",
        "## Kurashning keskinlashuvi",
        "1881-yilgi yer qonuni ijara haqini tartibga soldi, ammo noroziliklar to'xtamadi. Parnell qamaldi, 1882-yilda Dublinda ingliz amaldorlari o'ldirildi. Gomrul loyihasi 1886 va 1893-yillarda rad etildi. 1905-yilda Griffit \"Shinfeyn\" (\"Biz o'zimiz\") partiyasiga asos soldi. Gomrul qonuni 1914-yilda qabul qilindi, lekin jahon urushi sabab kechiktirildi.",
        "## 1911-yilgi parlament islohoti",
        "Lordlar palatasining veto huquqi cheklandi: jamoalar palatasi uch marta ma'qullagan qonun lordlarsiz ham kuchga kirardi. Moliya qonunlariga lordlar aralasha olmay qoldi, parlament muddati 5 yil bo'ldi, deputatlarga maosh belgilandi.",
        "## Leyboristlar va ijtimoiy qonunlar",
        "Kasaba uyushmalari 1900-yilda o'z siyosiy tashkilotini tuzdi, u 1906-yildan Leyboristlar partiyasi deb ataldi va 29 o'rin oldi. Yirik ish tashlashlar ta'sirida 70 yoshdan pensiya, konchilarga 8 soatlik ish kuni, kasallik va ishsizlik sug'urtasi, eng kam ish haqi joriy etildi. Bu choralar keyingi ijtimoiy davlatga asos bo'ldi.",
    ],
    13: [
        "## Dengizlar hukmdori",
        "XIX asr oxirida Britaniya mustamlakalari 33 million kv. km maydonni egallab, ularda qariyb 370 million kishi yashardi. Bu imperiya kuchli harbiy flotga tayanardi. Hindiston eng boy mustamlaka hisoblanardi.",
        "## Suvaysh va Hindiston",
        "1875-yilda hukumat Suvaysh kanali aksiyalarining qariyb yarmini sotib olib, Hindiston yo'lini nazoratga oldi. 1876-yilda qirolicha Viktoriyaga Hindiston imperatori unvoni berildi. 1882-yilda Misr, so'ng Nigeriya, Keniya va Uganda egallandi.",
        "## Rossiya bilan raqobat",
        "O'rta Osiyo va Bolqonda ikki imperiya manfaati to'qnashdi. Rossiya 1877–1878-yillarda Usmonlilarni yenggach, Britaniya Berlin kongressida San-Stefano shartnomasini qayta ko'rishga erishdi va Kiprni oldi. Afg'oniston ikki davlat o'rtasida oraliq hudud bo'lib qoldi.",
        "## Janubiy Afrika va dominionlar",
        "1899–1902-yillardagi urushda Bur respublikalari — Transvaal va Oranj bosib olindi. 1910-yilda Janubiy Afrika Ittifoqi tuzildi. Inglizlar ko'p yashaydigan Kanada, Avstraliya, Yangi Zelandiya va shu ittifoq ichki ishlarda mustaqil dominion bo'ldi.",
        "## Ittifoqlarga burilish",
        "Germaniya xavfi Britaniyani eski raqiblari bilan kelishishga undadi: 1902-yilda Yaponiya, 1904-yilda Fransiya, 1907-yilda Rossiya bilan bitim tuzildi. Shu tariqa Britaniya uzoq yillar saqlab kelgan \"porloq yakkalanish\" siyosatidan, ya'ni doimiy ittifoqlarga kirmaslikdan voz kechdi va Antanta a'zosiga aylandi.",
    ],
}

TOPICS = [
    topic(8, "XIX asr oxiri – XX asr boshlarida Germaniya. Imperiyaning tashkil topishi", TEXT[8], [
        tf("Germaniya imperiyasi Versalda e'lon qilingan.", "T", "1871-yil 18-yanvarda."),
        tf("Imperiyada Prussiya yetakchi o'rin tutgan.", "T", "Prussiya qiroli imperator bo'lgan."),
        tf("Ayollar ham Reyxstagga ovoz bergan.", "F", "Faqat 25 yoshdan oshgan erkaklar."),
        tf("Germaniya bu davrda agrar davlat bo'lib qolgan.", "F", "Qudratli sanoat davlatiga aylangan."),
        mcq("\"Temir kansler\" kim?", ["Bismark", "Vilgelm I", "Moltke", "Simens"], "1871–1890-yillarda kansler."),
        mcq("Germaniya qaysi sanoatda dunyoda birinchi bo'lgan?", ["Kimyo", "Neft", "To'qimachilik", "Avtomobil"], "Bo'yoq va dori ishlab chiqarish."),
        mcq("Imperiya parlamenti qanday nomlangan?", ["Reyxstag", "Senat", "Duma", "Kortes"], "Bundesrat bilan qonun qabul qilgan."),
        mcq("Germaniyaning birinchi imperatori kim?", ["Vilgelm I", "Bismark", "Vilgelm II", "Napoleon III"], "Prussiya qiroli."),
    ], terms=[
        ("Reyxstag", "Germaniya imperiyasi parlamenti"),
        ("Bundesrat", "german davlatlari vakillari kengashi"),
        ("Landtag", "ayrim german yerlari parlamenti"),
    ], dates=[
        ("1871-yil 18-yanvar", "Germaniya imperiyasi e'lon qilindi"),
        ("1871–1890-yillar", "Bismark kansler"),
    ], people=[
        ("Otto fon Bismark", "imperiyaning birinchi kansleri"),
        ("Vilgelm I", "imperator"),
    ]),

    topic(9, "Germaniya imperiyasining ichki siyosati", TEXT[9], [
        tf("Kulturkampf katolik cherkovi ta'siriga qarshi qaratilgan.", "T", "\"Madaniyat uchun kurash\"."),
        tf("Sotsialistlarga qarshi qonun 1890-yilgacha amal qilgan.", "T", "1878-yilda qabul qilingan."),
        tf("Bismark ishchilar sug'urtasiga qarshi bo'lgan.", "F", "Uni o'zi joriy etgan."),
        tf("Vilgelm II Bismarkni umrining oxirigacha kansler qilib qoldirgan.", "F", "Bismark 1890-yilda iste'fo bergan."),
        mcq("Yunkerlar kim?", ["Yirik yer egalari", "Zavod ishchilari", "Bankirlar", "Katolik ruhoniylar"], "Prussiya zodagonlari."),
        mcq("Sotsial-demokratlar 1912-yilda necha foiz ovoz oldi?", ["34,8", "12", "50,5", "60"], "Eng yirik partiyaga aylandi."),
        mcq("Vilgelm II taxtga qachon chiqdi?", ["1888-yil", "1871-yil", "1890-yil", "1900-yil"], "1918-yilgacha hukmronlik qildi."),
        mcq("Prusslashtirish kimlarga qarshi edi?", ["Polyak va fransuz aholisiga", "Inglizlarga", "Yunkerlarga", "Bankirlarga"], "Til va maktabda cheklovlar bo'lgan."),
    ], terms=[
        ("Kulturkampf", "Bismarkning katolik cherkoviga qarshi siyosati"),
        ("Yunkerlar", "Prussiya yirik yer egalari"),
        ("GSDP", "Germaniya sotsial-demokratik partiyasi"),
    ], dates=[
        ("1878–1890-yillar", "sotsialistlarga qarshi qonun"),
        ("1890-yil", "Bismark iste'fosi"),
    ], people=[
        ("Vilgelm II", "Germaniyaning so'nggi imperatori"),
    ]),

    topic(10, "Germaniya imperiyasining tashqi siyosati", TEXT[10], [
        tf("Germaniya 1879-yilda Avstriya-Vengriya bilan ittifoq tuzgan.", "T", "Keyin Italiya qo'shilgan."),
        tf("Usmonlilar davlati Germaniyaga yaqinlashgan.", "T", "Boshqa davlatlar uning yeriga da'vogar edi."),
        tf("Bag'dod temiryo'li Britaniyani quvontirgan.", "F", "U Hindiston yo'liga xavf deb bilgan."),
        tf("Germaniya Afrikada mustamlaka olmagan.", "F", "Togo, Kamerun va boshqalarni egallagan."),
        mcq("Vilgelm II shiori qaysi?", ["\"Germaniyaning kelajagi dengizda\"", "\"Amerika amerikaliklar uchun\"", "\"Ochiq eshiklar\"", "\"Biz o'zimiz\""], "Flot qurish dasturi bilan bog'liq."),
        mcq("Kil kanali nimalarni bog'lagan?", ["Shimoliy va Boltiq dengizlarini", "O'rtayer va Qizil dengizni", "Qora va Marmara dengizini", "Atlantika va Tinch okeanni"], "1895-yilda ochilgan."),
        mcq("Ikki frontda urush rejasi qachon tayyorlangan?", ["1905-yil", "1879-yil", "1890-yil", "1914-yil"], "Shliffen rejasi."),
        mcq("Germaniya mustamlakasi qaysi edi?", ["Kamerun", "Nigeriya", "Jazoir", "Kongo"], "1884-yildan."),
    ], terms=[
        ("Koalitsiya", "davlatlarning birgalikda harakat qilish ittifoqi"),
        ("Ekspansiya", "hudud va ta'sirni kengaytirish siyosati"),
    ], dates=[
        ("1879-yil", "Avstriya-Vengriya bilan ittifoq"),
        ("1882-yil", "Uchlar ittifoqi"),
        ("1895-yil", "Kil kanali ochildi"),
    ], people=[
        ("Vilgelm II", "faol mustamlaka siyosati tarafdori"),
    ]),

    topic(11, "XIX asr oxiri – XX asr boshlarida Buyuk Britaniyaning siyosiy va iqtisodiy ahvoli", TEXT[11], [
        tf("Buyuk Britaniya cheklangan monarxiya bo'lgan.", "T", "Amalda parlament hukumati boshqargan."),
        tf("Konservatorlar o'rta sinfga tayangan.", "F", "Bu Liberallar tayanchi; Konservatorlar yer egalariga tayangan."),
        tf("Britaniya kapitali ko'proq chetga chiqarilgan.", "T", "Mahalliy zavodlar eskirgan."),
        tf("XX asr boshida Britaniya sanoatda birinchi bo'lib qolgan.", "F", "AQSH va Germaniya o'zib ketgan."),
        mcq("Liberallar rahbari kim edi?", ["Gladston", "Dizraeli", "Parnell", "Griffit"], "Maktab va saylov islohotlari muallifi."),
        mcq("Tred-yunion nima?", ["Kasaba uyushmasi", "Savdo boji", "Parlament palatasi", "Harbiy ittifoq"], "Ishchilar tashkiloti."),
        mcq("Jahon moliya markazi qaysi shahar edi?", ["London", "Parij", "Berlin", "Nyu-York"], "Hisob-kitob funt sterlingda edi."),
        mcq("1867-yilda nima o'tkazilgan?", ["Parlament islohoti", "Sanoat to'ntarishi", "Gomrul qonuni", "Bur urushi"], "Saylovchilar soni oshdi."),
    ], terms=[
        ("Cheklangan monarxiya", "monarx hokimiyati qonun bilan chegaralangan tuzum"),
        ("Mulk senzi", "ovoz berish uchun mulk talabi"),
        ("Tred-yunion", "ingliz kasaba uyushmasi"),
    ], dates=[
        ("1867-yil", "parlament islohoti"),
    ], people=[
        ("Uilyam Gladston", "Liberallar bosh vaziri"),
        ("Benjamin Dizraeli", "Konservatorlar bosh vaziri"),
    ]),

    topic(12, "Buyuk Britaniyaning ichki siyosati", TEXT[12], [
        tf("Gomrul — Irlandiyaning o'zini o'zi boshqarishi.", "T", "Parnell shuni talab qilgan."),
        tf("1911-yilda Lordlar palatasi huquqi kengaytirilgan.", "F", "Uning veto huquqi cheklangan."),
        tf("Leyboristlar partiyasi ishchilar manfaatini himoya qilgan.", "T", "Tred-yunionlar tuzgan."),
        tf("Gomrul loyihasi birinchi urinishdayoq qabul qilingan.", "F", "1886 va 1893-yillarda rad etilgan."),
        mcq("\"Shinfeyn\" partiyasiga kim asos solgan?", ["Griffit", "Parnell", "Gladston", "Lloyd-Jorj"], "1905-yilda."),
        mcq("Leyboristlar nomi qachondan ishlatilgan?", ["1906-yil", "1886-yil", "1911-yil", "1914-yil"], "Shu yili 29 o'rin oldi."),
        mcq("Pensiya necha yoshdan berilgan?", ["70", "60", "65", "55"], "1908-yilgi qonun."),
        mcq("Boykot nima?", ["Tovar yoki munosabatdan voz kechish", "Saylov islohoti", "Ijara haqi", "Harbiy ittifoq"], "Norozilik usuli."),
    ], terms=[
        ("Gomrul", "Irlandiyaga o'z-o'zini boshqarish huquqi"),
        ("Lendlord", "ingliz yirik yer egasi"),
        ("Boykot", "munosabatni to'xtatish orqali norozilik"),
    ], dates=[
        ("1905-yil", "\"Shinfeyn\" tuzildi"),
        ("1911-yil", "parlament islohoti"),
        ("1914-yil", "Gomrul qonuni qabul qilinib, kechiktirildi"),
    ], people=[
        ("Charlz Parnell", "irland harakati rahbari"),
        ("Artur Griffit", "\"Shinfeyn\" asoschisi"),
    ]),

    topic(13, "Buyuk Britaniyaning tashqi siyosati", TEXT[13], [
        tf("Britaniya 1875-yilda Suvaysh kanali aksiyalarini sotib olgan.", "T", "Hindiston yo'li uchun."),
        tf("Berlin kongressi Rossiya yutuqlarini kengaytirgan.", "F", "San-Stefano shartlari qisqartirilgan."),
        tf("Bur respublikalari Britaniyani yenggan.", "F", "Ular 1902-yilda taslim bo'lgan."),
        tf("Dominionlar ichki ishlarda mustaqil edi.", "T", "Masalan, Kanada va Avstraliya."),
        mcq("Viktoriyaga qaysi unvon berildi?", ["Hindiston imperatori", "Misr malikasi", "Xitoy imperatori", "Kanada prezidenti"], "1876-yilda."),
        mcq("Britaniya Misrni qachon egalladi?", ["1882-yil", "1875-yil", "1899-yil", "1904-yil"], "Kanal uchun muhim edi."),
        mcq("Janubiy Afrika Ittifoqi qachon tuzildi?", ["1910-yil", "1902-yil", "1899-yil", "1867-yil"], "Bur urushidan keyin."),
        mcq("Britaniya va Rossiya o'rtasida oraliq hudud qaysi edi?", ["Afg'oniston", "Kipr", "Misr", "Marokash"], "O'rta Osiyo va Hindiston orasida."),
    ], terms=[
        ("Dominion", "ichki ishlarda mustaqil Britaniya hududi"),
        ("Burlar", "Janubiy Afrikadagi golland ko'chmanchilari avlodi"),
    ], dates=[
        ("1876-yil", "Viktoriya — Hindiston imperatori"),
        ("1878-yil", "Berlin kongressi"),
        ("1899–1902-yillar", "ingliz–bur urushi"),
        ("1907-yil", "Rossiya bilan kelishuv"),
    ], people=[
        ("Viktoriya", "Buyuk Britaniya qirolichasi"),
    ]),
]
