"""8-sinf «O'zbekiston tarixi» (2019) — 30–33-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Qoraqalpoqlarning VIII asrda bijanaklar negizida shakllanishi, X–XI asrlardagi poytaxti Kerder haqidagi fikr
  ilmiy jihatdan bahsli — "darslikda keltirilishicha"; rus yilnomalaridagi "qora qalpoqlilar" bilan bog'liqlik
  gipoteza sifatida berildi.
- 1859-yilda qoraqalpoqlarga "o'zini o'zi boshqarish huquqi" berilgani manbalarda tasdiqlanmagani uchun kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER3 = "III bob. Xiva xonligi"
CHAPTER4 = "IV bob. XVIII–XIX asrning birinchi yarmida Qo'qon xonligi"

TEXT = {
    30: [
        "## Qoraqalpoq xalqining shakllanishi",
        "Qoraqalpoqlar bugun O'zbekiston tarkibidagi Qoraqalpog'iston Respublikasiga ega xalqdir. Darslikda keltirilishicha, ularning Amudaryo quyi etagida xalq sifatida shakllanishi VIII asrda turkiy qabilalar negizida boshlanib, X–XI asrlarda yakunlangan. Ba'zi olimlar ularni rus yilnomalaridagi \"qora qalpoqlilar\" bilan bog'laydi; nom uchi ingichka qora qalpoq kiyish odatidan kelib chiqqan deb tushuntiriladi. Mo'g'ullar istilosi va Amudaryo o'zanining o'zgarishi tufayli qoraqalpoqlarning bir qismi Volga va Yoyiq bo'ylariga, Sirdaryo vohalariga ko'chib ketgan. XIV–XVI asrlarda ular No'g'ay (Mang'it) xonligi tarkibida o'z boshqaruviga ega bo'lib yashagan.",
        "## Sirdaryodan Orolbo'yiga",
        "No'g'ay xonligi parchalangach, qoraqalpoqlar Sirdaryoning quyi oqimiga ko'chib, qozoqlarning Kichik juzi tarkibiga kirdi. Ular \"yuqori\" (Toshkent tomonda) va \"quyi\" qoraqalpoqlarga bo'lindi; quyi qoraqalpoqlar Quvondaryodan suv chiqarib dehqonchilik qildi. 1598-yilgi Abdullaxon II yorlig'ida \"qoraqalpoqlar\" nomi alohida xalq sifatida tilga olingan. 1723-yilda jung'orlar bostirib kelgach, ular yana ko'chishga majbur bo'ldi.",
        "## Rossiya va Xiva bilan munosabatlar",
        "Jung'orlardan himoyalanish va savdo uchun qoraqalpoqlar Rossiya bilan aloqa izladi. 1726-yilda Kichik juz xoni Abulxayrxon Peterburgga elchi yuborganda, ular orasida qoraqalpoq vakili ham bor edi. 1731-yilda rus elchisi M. Tevkelev kelgach, Kichik juzdagi qoraqalpoqlar Rossiya fuqaroligiga qabul qilindi. Asta-sekin ular Orolbo'yi o'zbeklari bilan yaqinlashdi. Xiva xonlari ularni bo'ysundirishga intildi: 1735-yilda Orolbo'yi o'zbeklari va qoraqalpoqlar Xiva hokimiyatini tan oldi, 1811-yilda esa to'la bo'ysundirildi. 1827-yilda Xiva zulmiga qarshi Oydo'stbiy boshchiligida qo'zg'olon ko'tarildi; u bostirilib, Oydo'stbiy qatl etildi.",
        "## Ijtimoiy va xo'jalik hayoti",
        "Qoraqalpoqlarda urug'-qabilachilik munosabatlari kuchli edi: urug'larni biylar, harbiy qismlarni botirlar boshqargan, ovulning hayotiga oqsoqollar kengashi rahbarlik qilgan. Xivaga bo'ysungach, biylar og'asini xon tayinlaydigan bo'ldi. Qo'ng'irot va Chimboy ularning ma'muriy markazlariga aylandi. Qoraqalpoqlar bug'doy, arpa, tariq ekib, Janadaryo va Quvondaryo havzalarida kanallar qazgan; XVIII asr oxiri – XIX asr o'rtalarida Qalliko'l, Kegeyli, Chimboy, Qo'ng'irot vohalari vujudga kelgan. Chorvachilik, baliqchilik va ovchilik ham muhim edi.",
    ],
    31: [
        "## Turmush tarzi va shaharlar",
        "Qoraqalpoqlar ko'chmanchilikdan o'troqlikka o'tib borgan: aholi o'tov va paxsa uylardan iborat ovullarda yashagan, keyin qal'a va shaharlar paydo bo'lgan. Bir urug' ichida nikoh taqiqlangan. To'ylarda baxshilar kuylagan, polvonlar kurashgan. Arava, qayiq, sol va ot asosiy transport edi. Ayollarning kumush va marjon bilan bezatilgan savkele bosh kiyimi milliy liboslarning ramzi bo'lgan. XVII asr oxiri – XVIII asr boshida Qo'ng'irot va Chimboy shaharlari barpo etilgan; Xo'jayli Orol va Xiva oralig'idagi savdo markazi bo'lib, bojxona shu yerda edi. Janaqal'a, Oydo'stqal'a, Ernazarqal'a, Eshonqal'a kabi qal'a-shaharlar qurilgan. XIX asr boshida 318 maktab va bir qancha madrasa bo'lgan, yoshlar Xiva va Buxoroda ham o'qigan.",
        "## Og'zaki ijod va san'at",
        "Qoraqalpoq folklori juda boy: uning namunalari 20 jildda nashr etilgan. Xalq so'z ustalari — chechanlar va jirovlarni sevgan, qiziqchi O'mirbek laqqi latifalarida adolatsiz amaldorlar ustidan kulgan. \"Qirqqiz\", \"Alpomish\", \"Qoblon\", \"Edigey\" kabi qahramonlik dostonlarida xalq tarixi kuylanadi; \"Qirqqiz\"da ozodlik kurashi aks etgan. Doston ijrochilari uch guruhga bo'lingan: jirovlar qo'biz jo'rligida qahramonlik dostonlarini, baxshilar dutor va g'ijjak jo'rligida, qissaxonlar esa qo'lyozmalardan o'qib yoki yoddan aytgan. Gilam va kashtalardagi to'lqinsimon naqshlar suv bo'yidagi hayotni aks ettiradi, qadama naqshli yog'och o'ymakorligi ham o'ziga xos.",
        "## Yozma adabiyot",
        "Jiyen Jirov (1730–1784) baxshi va hajvchi shoir bo'lib, \"Darbadar el\" dostonida qoraqalpoqlarning ko'chishlardagi mashaqqatini tasvirlagan. Kunxo'ja Ibrohim (1799–1880) \"O'roqchilar\", \"Cho'ponlar\" she'rlarida xalqning og'ir ahvolini ko'rsatgan. Ajiniyoz Qo'siboy o'g'li (1824–1878) Xivadagi Sherg'ozixon madrasasida o'qigan, \"Bo'zatov\" dostonida xalqning majburiy ko'chishini kuylagan. Qoraqalpoq adabiyotining asoschisi Berdaq (Berdimurod Qarg'aboy o'g'li, 1827–1900) Navoiy, Fuzuliy, Maxtumquli asarlaridan o'rgangan; \"Soliq\", \"Umrim\" she'rlarida zulmni qoralagan, \"Oydo'stbiy\", \"Ernazarbiy\" asarlarida xalq qahramonlarini, \"Avlodlar\"da xalq tarixini kuylagan. Toshkent va Nukusda unga haykal o'rnatilgan.",
    ],
    32: [
        "## Mustaqil davlatning vujudga kelishi",
        "Farg'ona vodiysi ashtarxoniylar davrida Buxoroga qarashli edi. XVIII asr boshida markaziy hokimiyat zaiflashgach, jung'orlar vodiyga tez-tez bostirib kira boshladi, Sin (Xitoy) imperiyasi ham xavf solardi. Shunday sharoitda o'zbeklarning ming urug'i oqsoqollari 1709-yilda hokimiyatni qo'lga olib, Shohruxbiyni hukmdor qildi; uning qarorgohi Tepaqo'rg'on bo'ldi. Bu O'rta Osiyodagi uchinchi o'zbek davlati — keyinchalik Qo'qon xonligi deb atalgan davlatning boshlanishi edi. Dastlab u rasman Buxoroning bir qismi hisoblangan: Abulfayzxon Shohruxbiyga \"otaliq\" unvonini bergan, Buxoro pullari muomalada qolgan.",
        "## Shohruxbiy vorislari",
        "Farg'onadagi nufuzli qipchoqlar minglar hokimiyatini tan olmadi. Shohruxbiyning o'g'li Abdurahimbiy Qo'qonni obod qilib, poytaxtga aylantirdi, Xo'jand va O'ratepani qo'shib oldi, ammo fitna qurboni bo'ldi. Uning ukasi Abdulkarimbiy (1733–1750) Qo'qonni devor bilan o'ratdi. 1740 va 1745-yillarda jung'orlar hujum qildi; ularga qarshi minglar, yuzlar, qipchoqlar va qirg'izlar birga kurashdi, ammo bu ittifoq uzoq davom etmadi. Erdonabiy (1751–1762) O'sh va O'zganni bo'ysundirdi, lekin Xitoy bilan to'qnashuvda yengildi.",
        "## Norbo'tabiy",
        "1763-yilda taxtga Abdulkarimbiyning nabirasi Norbo'tabiy (1763–1798) chiqdi. U Chustni bo'ysundirdi, Namangan hokimi bilan sulh tuzdi, norozi shahzodalarni viloyatlarga hokim qilib muxolifatni susaytirdi. 1776-yilda u Qo'qon hukmdorlaridan birinchi bo'lib o'z pulini — fals zarb ettirdi; bu davlatning amalda mustaqil ekanini ko'rsatardi. Uning davrida hosil mo'l bo'lib, narxlar arzonlashdi. Norbo'tabiy vafotidan keyin taxt uchun o'g'illari Olimbek va Rustambek tarafdorlari o'rtasida kurash boshlandi.",
    ],
    33: [
        "## Olimxon",
        "Kurashda Olimxon tarafdorlari g'olib chiqdi va u 1798-yilda taxtga o'tirdi (1798–1810). 1805-yilda u xon nomi yozilgan kumush tanga zarb ettirib, o'zini xon deb e'lon qildi va davlat Qo'qon xonligi deb atala boshladi. Sulola hokimiyatini qonuniylashtirish uchun \"Oltin beshik\" rivoyatidan foydalanildi: unga ko'ra, Boburning Farg'onada qoldirilgan go'dak o'g'li ming urug'i orasida tarbiyalangan va minglar uning avlodi hisoblangan. Olimxon harbiy islohot o'tkazib, Ohangaron vohasi, Chimkent, Sayram, Turkiston va Quramani qo'shib oldi — hudud deyarli ikki barobar kengaydi. Uning qattiqqo'lligi norozilik uyg'otdi: 1810-yilda qishki yurish paytida fitnachilar ukasi Umarxonni taxtga chiqardi, Olimxon esa yo'lda o'ldirildi.",
        "## Umarxon",
        "Umarxon (1810–1822) raqiblarini chetlatib, o'z nomidan pul zarb ettirdi; 1817-yildan tangalarda \"Amir al-muslimin\" unvoni yozila boshladi. 1812-yilda Turkiston egallandi. Ulamolar 12 ming lashkarni ta'minlay oladigan hukmdor \"musulmonlar amiri\" deb atalishi mumkinligi haqida fatvo chiqardi. Usmonli sultoni Qo'qonning Buxorodan mustaqilligini tan oldi. Xonlik chegarasi shimolda Rossiya chegaralaridan Qashqargacha cho'zildi.",
        "## Madalixon va Buxoro istilosi",
        "Muhammad Alixon (Madalixon, 1822–1841) davrida Qorategin, Darvoz va Ko'lob egallandi. Ammo yosh xon otasining obro'li a'yonlarini ta'qib qilib, ularni surgun va qatl etdi, beklarni tez-tez almashtirdi; ruhoniylar unga qarshi chiqdi. 1841-yilda u ukasi foydasiga taxtdan voz kechdi. Norozilar Buxoro amiri Nasrullodan yordam so'radi va u 1842-yilda Qo'qonni bosib olib, Madalixon, uning ukasi va onasi — shoira Nodirabegimni qatl ettirdi. Buxoro noibi qo'shimcha soliqlar joriy etgach, o'sha yili qo'zg'olon ko'tarilib, Qo'qon mustaqilligi tiklandi va taxtga Sheralixon (1842–1845) o'tirdi. Nasrullo Qo'qonni 40 kun qamal qildi, ammo Xiva hujumi sababli qaytib ketdi.",
        "## Qipchoqlar hukmronligi",
        "Mustaqillikni tiklashda yordam bergan qipchoqlar sardori Musulmonqul mingboshi bo'ldi. 1845-yilda u kuyovi — 13 yoshli Xudoyorni taxtga o'tqazib, amalda xonlikni o'zi boshqardi. Qipchoqlar mahalliy aholini uylaridan haydab, sug'orish inshootlarini egallab oldi, aholi suv uchun ham soliq to'laydigan bo'ldi. Musulmonqulning ruslar bilan yashirin aloqasidan cho'chigan Xudoyorxon 1852-yilda qipchoqlar qirg'inini uyushtirdi, Musulmonqul qatl etildi. Ammo bu barqarorlik keltirmadi: Rossiya bosqini yaqinlashib qolgan bo'lsa ham, taxt uchun kurash va bekliklarning ayirmachiligi davom etdi.",
    ],
}

T30_31 = [
    topic(30, "XVI–XIX asrning birinchi yarmida qoraqalpoqlar", TEXT[30], [
        tf("1598-yilgi Abdullaxon II yorlig'ida \"qoraqalpoqlar\" nomi qayd etilgan.", "T", "Bu ularning alohida xalq ekanini tasdiqlaydi."),
        tf("1827-yilgi qo'zg'olonga Oydo'stbiy boshchilik qilgan.", "T", "Qo'zg'olon bostirilib, u qatl etilgan."),
        tf("Qoraqalpoqlar 1811-yilda Buxoro amirligiga bo'ysundirilgan.", "F", "Ular Xiva xonligiga to'la bo'ysundirilgan."),
        tf("Qoraqalpoqlar faqat chorvachilik bilan shug'ullangan.", "F", "Dehqonchilik, baliqchilik va ovchilik ham muhim edi."),
        mcq("1731-yilda Kichik juzga kelgan rus elchisi kim?", ["M. Tevkelev", "F. Beneveni", "N. Muravyov", "G. Danilevskiy"], "Muzokaralar natijasida qoraqalpoqlar Rossiya fuqaroligiga olingan."),
        mcq("Qaysi shaharlar qoraqalpoqlarning ma'muriy markazlariga aylangan?", ["Qo'ng'irot va Chimboy", "Xiva va Urganch", "Nukus va Mo'ynoq", "Xo'jayli va Kat"], "Qo'ng'irot va Chimboy."),
        mcq("1723-yilda qoraqalpoqlarni ko'chishga majbur qilgan kimlar?", ["Jung'orlar", "Ruslar", "Eronliklar", "Qozoqlar"], "Jung'orlar Sirdaryoning o'rtasini egallagan."),
        mcq("Ovul hayotiga nima rahbarlik qilgan?", ["Oqsoqollar kengashi", "Xon devoni", "Qozi", "Mirob"], "Oqsoqollar kengashi."),
    ], terms=[
        ("Biy", "urug' boshlig'i"),
        ("Ovul", "qoraqalpoq qishlog'i"),
        ("Biylar og'asi", "qoraqalpoqlar boshlig'i"),
    ], dates=[
        ("1598-yil", "\"qoraqalpoqlar\" nomi yorliqda qayd etildi"),
        ("1731-yil", "Rossiya fuqaroligi"),
        ("1811-yil", "Xivaga to'la bo'ysundirildi"),
        ("1827-yil", "Oydo'stbiy qo'zg'oloni"),
    ], people=[
        ("Oydo'stbiy", "qo'zg'olon rahbari"),
        ("Abulxayrxon", "Kichik juz xoni"),
    ]),

    topic(31, "Qoraqalpoqlarda madaniy va ma'naviy hayot", TEXT[31], [
        tf("Berdaq qoraqalpoq adabiyotining asoschisi hisoblanadi.", "T", "1827–1900-yillarda yashagan."),
        tf("Jirovlar qahramonlik dostonlarini qo'biz jo'rligida ijro etgan.", "T", "Baxshilar dutor va g'ijjak chalgan."),
        tf("Qoraqalpoqlarda bir urug' ichida nikoh odat bo'lgan.", "F", "Bir urug' ichida nikoh taqiqlangan."),
        tf("Ajiniyoz Buxoroda Mir Arab madrasasida o'qigan.", "F", "U Xivadagi Sherg'ozixon madrasasida o'qigan."),
        mcq("\"Darbadar el\" dostoni muallifi kim?", ["Jiyen Jirov", "Berdaq", "Ajiniyoz", "Kunxo'ja"], "Ko'chishlar mashaqqati haqida."),
        mcq("Qoraqalpoq ayollarining bezakli bosh kiyimi qanday atalgan?", ["Savkele", "Do'ppi", "Qalpoq", "Ro'mol"], "Kumush va marjon bilan bezatilgan."),
        mcq("Orol va Xiva oralig'idagi savdo markazi qaysi shahar edi?", ["Xo'jayli", "Chimboy", "Qo'ng'irot", "Mo'ynoq"], "Bojxona shu yerda bo'lgan."),
        mcq("Qoraqalpoq qiziqchi qahramoni kim?", ["O'mirbek laqqi", "Afandi", "Aldar ko'sa", "Alpomish"], "U adolatsiz amaldorlar ustidan kulgan."),
    ], terms=[
        ("Jirov", "qo'biz bilan doston aytuvchi"),
        ("Qissaxon", "dostonni o'qib yoki yoddan aytuvchi"),
        ("Savkele", "qoraqalpoq ayollari bosh kiyimi"),
    ], dates=[
        ("1730–1784-yillar", "Jiyen Jirov"),
        ("1824–1878-yillar", "Ajiniyoz"),
        ("1827–1900-yillar", "Berdaq"),
    ], people=[
        ("Berdaq", "qoraqalpoq adabiyoti asoschisi"),
        ("Ajiniyoz", "shoir"),
        ("Kunxo'ja Ibrohim", "shoir"),
    ]),
]

T32_33 = [
    topic(32, "Qo'qon xonligining tashkil topishi", TEXT[32], [
        tf("Qo'qon xonligi 1709-yilda tashkil topgan.", "T", "Ming urug'i hokimiyatni qo'lga olgan."),
        tf("Norbo'tabiy 1776-yilda o'z pulini zarb ettirgan.", "T", "Fals deb atalgan."),
        tf("Shohruxbiy dastlabdanoq xon unvoni bilan hukmronlik qilgan.", "F", "Unga Buxoro xoni \"otaliq\" unvonini bergan."),
        tf("Jung'orlarga qarshi kurashda qipchoqlar minglarga qarshi turgan.", "F", "Ular birgalikda kurashgan."),
        mcq("Qo'qonni poytaxtga aylantirgan hukmdor kim?", ["Abdurahimbiy", "Shohruxbiy", "Norbo'tabiy", "Erdonabiy"], "Shohruxbiyning o'g'li."),
        mcq("Shohruxbiyning qarorgohi qayer edi?", ["Tepaqo'rg'on", "Marg'ilon", "Andijon", "Xo'jand"], "Tepaqo'rg'on."),
        mcq("Norbo'tabiy qaysi yillarda hukmronlik qilgan?", ["1763–1798", "1709–1721", "1751–1762", "1798–1810"], "1763–1798."),
        mcq("O'sh va O'zganni bo'ysundirgan hukmdor kim?", ["Erdonabiy", "Abdulkarimbiy", "Olimxon", "Umarxon"], "Erdonabiy."),
    ], terms=[
        ("Ming", "o'zbek urug'i, Qo'qon sulolasi"),
        ("Fals", "mis tanga"),
        ("Otaliq", "Buxoro bergan unvon"),
    ], dates=[
        ("1709-yil", "Qo'qon xonligi tashkil topdi"),
        ("1740, 1745-yillar", "jung'orlar hujumi"),
        ("1776-yil", "Qo'qonning o'z puli"),
    ], people=[
        ("Shohruxbiy", "sulola asoschisi"),
        ("Abdurahimbiy", "Qo'qonni poytaxt qilgan"),
        ("Norbo'tabiy", "Qo'qon hukmdori"),
    ]),

    topic(33, "XVIII asr oxiri – XIX asrning birinchi yarmida Qo'qon xonligida siyosiy ahvol", TEXT[33], [
        tf("Olimxon 1805-yilda o'zini xon deb e'lon qilgan.", "T", "Davlat Qo'qon xonligi deb atala boshlangan."),
        tf("1842-yilda Amir Nasrullo Qo'qonni bosib olgan.", "T", "O'sha yili qo'zg'olon bilan mustaqillik tiklangan."),
        tf("\"Oltin beshik\" — minglarni Chingizxonga bog'lovchi rivoyat.", "F", "U minglarni Boburga bog'laydi."),
        tf("Xudoyorxon Musulmonqulni umrbod vazir qilib qoldirgan.", "F", "1852-yilda u qatl etilgan."),
        mcq("Tangalarda \"Amir al-muslimin\" deb yozdirgan xon kim?", ["Umarxon", "Olimxon", "Madalixon", "Sheralixon"], "1817-yildan."),
        mcq("Nasrullo buyrug'i bilan qatl etilgan shoira kim?", ["Nodirabegim", "Uvaysiy", "Mahzuna", "Dilshodi Barno"], "Madalixonning onasi."),
        mcq("Qipchoqlar sardori kim edi?", ["Musulmonqul", "Ibrohim dodxoh", "Hojibek", "Rustambek"], "U mingboshi bo'lgan."),
        mcq("Qipchoqlar qirg'ini qaysi yili bo'lgan?", ["1852", "1842", "1845", "1810"], "Xudoyorxon uyushtirgan."),
    ], terms=[
        ("Oltin beshik", "minglarni Boburga bog'lovchi rivoyat"),
        ("Amir al-muslimin", "musulmonlar amiri unvoni"),
        ("Mingboshi", "Qo'qondagi yuqori lavozim"),
    ], dates=[
        ("1798-yil", "Olimxon taxtga o'tirdi"),
        ("1805-yil", "Olimxon xon deb e'lon qilindi"),
        ("1842-yil", "Buxoro istilosi va mustaqillikning tiklanishi"),
        ("1852-yil", "qipchoqlar hukmronligi tugadi"),
    ], people=[
        ("Olimxon", "Qo'qon xoni"),
        ("Umarxon", "Qo'qon xoni"),
        ("Madalixon", "Qo'qon xoni"),
        ("Musulmonqul", "qipchoqlar sardori"),
        ("Xudoyorxon", "Qo'qon xoni"),
    ]),
]

CHAPTERS = [(CHAPTER3, T30_31), (CHAPTER4, T32_33)]
