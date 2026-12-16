"""8-sinf «O'zbekiston tarixi» (2019) — 34–37-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: darslikdagi "Yusufxo'ja bilan 70 ming uyg'ur oilasi ko'chib keldi" raqami manbalarda tasdiqlanmagan —
"ko'plab uyg'ur oilalari" deb berildi; aholi soni (3 mln) darslik ma'lumoti sifatida keltirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. XVIII–XIX asrning birinchi yarmida Qo'qon xonligi"

TEXT = {
    34: [
        "## Hudud va aholi",
        "Dastlab faqat Farg'ona vodiysini egallagan Qo'qon XIX asrning birinchi yarmida O'rta Osiyodagi hududi eng katta o'zbek davlatiga aylandi. U shimolda Rossiya (Betpaqdala cho'li orqali), sharqda Sharqiy Turkiston, g'arbda Xiva va Buxoro bilan chegaradosh edi; janubda Qorategin, Darvoz, Ko'lob, Shug'non qo'shib olingan. Xonlikka Qurama, Toshkent vohasi, hozirgi Qozog'istonning janubi, Yettisuv va Issiqko'l bo'ylari kirgan; Xo'jand va O'ratepa Buxoro bilan qo'ldan qo'lga o'tib turgan. Xonlik 15 beklikka, ular sarkorlik, oqsoqollik va aminliklarga bo'lingan. Darslik ma'lumotiga ko'ra, aholi 3 millionga yaqin bo'lib, asosan o'zbeklar, shuningdek tojiklar, qirg'izlar va uyg'urlar yashagan; aholi o'troq, ko'chmanchi va yarim ko'chmanchilardan iborat edi.",
        "## Davlat boshqaruvining xususiyatlari",
        "Qo'qon ham mutlaq monarxiya edi: xon minglar urug'i, boshqa qabilalar zodagonlari, amaldorlar, ruhoniylar va harbiylarga tayangan. Buxorodan farqli ravishda bu yerda harbiylarning, ayniqsa mingboshining nufuzi juda yuqori edi: u ham qo'shin bosh qo'mondoni, ham bosh vazir bo'lgan. Har bir ma'muriy birlik ayni paytda harbiy okrug hisoblanib, hokimlar qo'shinga ham qo'mondonlik qilgan; ro'yxatga olingan aholi chaqiriq bilan darhol yig'ilishi shart edi — bu xonga zarur bo'lsa 60 mingga yaqin askar to'plash imkonini bergan. Toshkent eng muhim beklik bo'lib, unga xonning qarindoshlari yoki eng ishonchli kishilari tayinlangan.",
        "## Qabilalar muvozanati",
        "Markaziy hokimiyat o'troq va ko'chmanchi urug'lar o'rtasidagi manfaatlar muvozanatini hisobga olishga majbur edi; Umarxon va Madalixon buni ayniqsa yaxshi bilgan. Buxoro istilosidan qutulishda yordam bergan qipchoq va qirg'iz qabilalari keyin siyosatda yetakchilikka intildi: ular uchun taxtda minglarning voyaga yetmagan vakilini o'tqazib, regentlikni qo'lga olish muhim edi. Ruhoniylarning davlat ishlariga ta'siri Buxorodagidek kuchli bo'lmagan.",
        "## Mansablar",
        "Mansabdorlar umaro (dunyoviy) va ulamo (diniy) toifalariga bo'lingan. Umaroning eng nufuzlisi mingboshi edi. Devonbegi devonxonani va moliyani boshqargan, mirza xazina tushumlarini hisoblagan, dasturxonchi — eng ishonchli kishi — xon taomiga javob bergan. Mehtar bu yerda devonbegining o'rinbosari bo'lgan, xolos. Shig'ovul, inoq, otaliq, dodxoh, qo'shbegi, parvonachi, xazinachi lavozimlari ham bor edi. Ulamo orasida shayxulislom, qozi kalon, xo'ja kalon (naqib), qozi askar, muftiy, a'lam va rais alohida o'rin tutgan.",
    ],
    35: [
        "## Muntazam qo'shin",
        "Olimxon 1805-yilda birinchi bo'lib 10 ming kishilik muntazam qo'shin — navkariya tuzdi; uning asosini tog'li tojiklar tashkil etib, o'qotar qurollar bilan qurollangan bu qo'shin zarbdor kuchga aylandi. Umarxon davrida u 12 ming kishiga yetdi, Xudoyorxon Usmonlilardan sifatli miltiqlar keltirdi. Bundan tashqari qilquyruq, qoraqozon, qora cherik deb atalgan nomuntazam yordamchi qo'shin ham bo'lgan. XIX asrning 30–40-yillarida xonlikda jami 30 ming askar bor edi. Muntazam qo'shinga olish meros tarzida bo'lib, ota xizmatdan chiqsa o'rniga o'g'li chaqirilgan; oilaning yolg'iz erkagi xizmatga olinmagan.",
        "## Qo'shin tuzilishi va mansablar",
        "Qo'shin sipoh (otliq), to'pchi (artilleriya), sarboz (piyoda) va maxsus bo'lim (mergan va g'alabotirlar)dan iborat edi; asosiy kuch otliqlar bo'lib, ularga davlat 80 tillagacha turadigan ot va egar-jabduq bergan. Xudoyorxon nisbatan zamonaviy to'pchi qo'shin tuzdi. Urush paytida qo'mondonga amiri lashkar unvoni berilgan. Harbiy mansablar: mingboshi, qo'shbegi, botirboshi, valiy, qal'abon, qo'rboshi, yovar, to'pchiboshi, to'qsoba, ponsadboshi. Qozi askar urushdan oldin jihod e'lon qilib, o'ljani baholagan. Har bo'linmada yaradorlarni olib chiqadigan 5 kishilik guruh bo'lgan. Jangda qo'shin ilg'or, maymana (o'ng qanot), maysara (chap qanot) va markazga bo'lingan; 1000 kishilik bo'linma tug', 500–1000 kishilik bayroq deb atalgan.",
        "## Ta'minot va qal'alar",
        "Harbiy xarajatlar uchun aholidan \"miltiq puli\" olingan: o'rtahollardan 2,5 tilla, boylardan 5 tilla. Askarlarga unvoniga qarab pul va g'alla berilgan, urushdan oldin qo'shimcha tilla to'langan. Ammo zobit tayyorlaydigan harbiy maktablar yo'q edi, askarlarni tajribali shogirdpeshalar o'rgatgan, shuning uchun tayyorgarlik past bo'lgan. Qal'alar uch guruhga bo'lingan: Toshkent, Marg'ilon, Qo'qon, Andijon, Namangandagi yirik qal'alar; Turkiston, Chimkent, Avliyoota, O'ratepa, Pishpak, Oqmasjiddagi mahalliy qal'alar; yo'llardagi kichik qal'alar. Ular devor, suvli xandaq, o'q otish teshiklari va to'plar bilan himoyalangan, savdo yo'llarini ham qo'riqlagan.",
    ],
    36: [
        "## Yer egaligi",
        "Barcha yer davlatniki bo'lib, amlok (davlat), xususiy va vaqf yerlariga bo'lingan. Amlokning xonga tegishli qismi uchga ajralgan: xos mulk (daromadi saroy xarajatiga), taqiq yer (yaylov, qamishzor, chakalakzor) va chek yerlar. Xizmati uchun yer olgan amaldorlar yerga emas, undan olinadigan daromadga egalik qilib, hosilning 1/5 qismini soliq to'lagan; yer meros qolmagani uchun ular uni \"vaqf avlod\" qilib, daromadning bir qismini avlodlariga qoldirgan. Sotib olingan yerlar (mulki hur xolis) soliqdan ozod bo'lgan; bitim qozixonada xonning ishtirokida tuzilgan. Harbiylarga tanho yerlari berilgan.",
        "## Dehqonlar va soliqlar",
        "Xon yerlarida 10 minggacha safarbar etilgan mardikorlar ishlagan. Yersiz, ot-ulovsiz kambag'allar hosilning 1/4 qismi uchun ishlaydigan chorikor, o'z qurollari bilan hosilning yarmiga ishlovchilar koranda deb atalgan. Asosiy soliq — xiroj hosilning 1/3 dan 1/5 gacha qismini tashkil etgan. Ko'chmanchilardan qo'raboshi (mol boshiga zakot), tutun haqi (har xonadondan bir qo'y) olingan, yig'im soliq esa bekka beriladigan in'omlar edi. Yaylov, ko'l, to'qaylar xonniki bo'lgani uchun aholi deyarli hamma narsaga soliq to'lagan, qal'a ta'miri, kanal qazish, yo'l qurish majburiyatlarini ham o'tagan.",
        "## Xo'jalik va savdo",
        "Asosiy ekinlar bug'doy va paxta edi; Rossiya paxta sotib ola boshlagach, paxta maydonlari kengaydi va paxta savdosidan boj olinmaydigan bo'ldi. Qo'qonda miskarlik, zargarlik, o'ymakorlik, kulolchilik, qog'ozgarlik, baxmalbofchilik, pillakashlik, miltiqsozlik kabi o'nlab hunarlar rivojlangan. Xonlik Buxoro, Xiva, Qashqar, Hindiston, Afg'oniston, Eron, Xitoy va Rossiya bilan savdo qilgan. 1832-yilgi Qo'qon–Xitoy shartnomasiga ko'ra, Qo'qon xoni Qashqarda savdogarlardan boj yig'ish huquqini olgan.",
        "## Shaharlar",
        "Qo'qon (Havoqand, Xo'qand) haqidagi ma'lumotlar X asrdan uchraydi. 1842-yilda u 12 darvozali devor bilan o'ralgan — shahar 12 dahaga bo'lingani uchun; aholisi 30 mingga yaqin edi. Madalixon, Norbo'tabiy, Jome, Hokimoyim, Mingoyim madrasalari mashhur bo'lgan. Andijon Buyuk ipak yo'lidagi qadimiy shahar bo'lib, XV asrdan Farg'ona markazi edi; Bobur uni \"Boburnoma\"da ta'riflagan. Qadimda Choch, Shosh, Binkat deb atalgan Toshkent 2009-yilda 2200 yilligini nishonladi. U 1723–1758-yillarda jung'orlarga qaram bo'lgan, keyin to'rt dahaga (Shayxontohur, Beshyog'och, Ko'kcha, Sebzor) bo'lingan, 1784-yilda yagona beklikka birlashgan va 1810-yilda Qo'qon xonligiga qo'shilgan. Shahar hayotining markazi Chorsu edi.",
    ],
    37: [
        "## Xitoy bilan munosabatlar",
        "Sin imperiyasi 1755–1759-yillarda Sharqiy Turkistonni bo'ysundirib, Qo'qonni kuchsizlantirishga urindi. Erdonabiy davrida Xitoy O'shni egallab, Andijon, Marg'ilon, Namangan beklari unga vassallikni tan oldi; Erdonabiy ham Xitoy bilan og'ir shartlarda kelishishga majbur bo'ldi. Qashqar hukmdorlari Qo'qondan panoh topgan edi, Xitoy ularni qaytarib yubormaslikni talab qildi. Madalixon Xitoyga bo'ysunmay, 1825-yilda Qashqardagi ozodlik kurashini qo'llab-quvvatladi. Xitoy 1829-yilda qo'qonlik savdogarlarni haydab, mollarini musodara qildi. Madalixon Jahongirxo'ja va Yusufxo'jaga qo'shin yubordi, Yusufxo'ja Qashqarni egalladi, ammo qo'shin chaqirib olingach yengildi va ko'plab uyg'ur oilalari bilan Farg'onaga ko'chdi.",
        "## 1832-yilgi shartnoma",
        "Moliyaviy qiyinchilik tufayli ochiq urushga qodir bo'lmagan Xitoy 1832-yilda Qo'qon bilan shartnoma tuzdi. Qo'qon Jahongirxo'ja avlodlarini Sharqiy Turkistonga o'tkazmaslikka va'da berdi; Xitoy esa qo'qonlik savdogarlarga qo'yilgan taqiqni bekor qildi, ularga bojsiz savdo huquqini berdi, musodara qilingan mollar uchun tovon to'ladi va Sharqiy Turkistonda O'rta Osiyo savdogarlaridan boj yig'ish huquqini Qo'qonga topshirdi.",
        "## Buxoro va Usmonlilar",
        "Buxoro Qo'qon hududi ilgari o'ziga qarashli bo'lganini ta'kidlab, o'zini uch o'zbek davlati orasida yetakchi deb hisoblardi; Qo'qon esa Buxoro da'vo qilgan viloyatlar hisobiga kengayardi. Shuning uchun munosabatlar dushmanona bo'lib, qurolli to'qnashuvlarda goh u, goh bu tomon g'olib chiqdi. Amir Haydar Usmonli sultoni Mahmud II ga Xiva va Qo'qon ustidan shikoyat yozgan, ammo sulton Qo'qonning mustaqilligini tan oldi. Madalixon sultondan qurol ustalari so'radi, lekin rad javobini oldi.",
        "## Rossiya bilan munosabatlar",
        "1831-yilda Madalixon Rossiyaga elchi yubordi, ammo ikki davlat O'rta juz qozoqlariga da'vogar bo'lgani uchun elchilar Orenburgdan nariga o'tkazilmadi, qurol va zobit so'rash iltimosi rad etildi. 1842-yilda Sulton Mahmudxon yuborgan elchilarni Nikolay I qabul qildi, ammo o'sha bahordagi Buxoro hujumi natijalarni yo'qqa chiqardi. Xudoyorxon Qo'qon chegarasida qurilgan Raim istehkomidan norozilik bildirdi, biroq Rossiya uni buzmadi. Oqmasjidni egallash rejasi ma'lum bo'lgach, Rossiya bosqini muqarrar ekani aniq bo'ldi.",
    ],
}

TOPICS = [
    topic(34, "Qo'qon xonligida davlat boshqaruvi", TEXT[34], [
        tf("Qo'qon xonligida mingboshi ham bosh vazir, ham qo'shin bosh qo'mondoni bo'lgan.", "T", "Butun ijro hokimiyati uning qo'lida edi."),
        tf("Qo'qon XIX asr birinchi yarmida uch o'zbek davlati orasida hududi eng katta bo'lgan.", "T", "Yettisuv va Issiqko'lgacha cho'zilgan."),
        tf("Qo'qonda ruhoniylarning ta'siri Buxorodagidan kuchliroq bo'lgan.", "F", "Bu yerda ularning ta'siri kamroq edi."),
        tf("Qo'qonda mehtar bosh vazir bo'lgan.", "F", "Mehtar devonbegining o'rinbosari edi."),
        mcq("Qo'qon xonligida nechta beklik bo'lgan?", ["15", "27", "23", "12"], "15 ta."),
        mcq("Eng muhim beklik qaysi edi?", ["Toshkent", "Andijon", "Marg'ilon", "Namangan"], "Unga xonning ishonchli kishilari tayinlangan."),
        mcq("Dunyoviy mansabdorlar toifasi qanday atalgan?", ["Umaro", "Ulamo", "Sayyidlar", "Xo'jalar"], "Ulamo — diniy mansabdorlar."),
        mcq("Xon zarur bo'lsa qancha askar to'play olgan?", ["60 mingga yaqin", "5 ming", "200 ming", "1 million"], "Va 12 ming arava."),
    ], terms=[
        ("Mingboshi", "bosh vazir va qo'shin qo'mondoni"),
        ("Regent", "voyaga yetmagan hukmdor o'rniga boshqaruvchi"),
        ("Umaro", "dunyoviy mansabdorlar"),
        ("Ulamo", "diniy mansabdorlar"),
    ], dates=[
        ("XIX asr 1-yarmi", "Qo'qon eng katta hududga ega bo'ldi"),
    ], people=[
        ("Umarxon", "qabilalar muvozanatini saqlagan"),
        ("Madalixon", "hududni janubga kengaytirgan"),
    ]),

    topic(35, "Qo'qon xonligida harbiy ish", TEXT[35], [
        tf("Olimxon 1805-yilda muntazam qo'shin tuzgan.", "T", "10 ming kishilik navkariya."),
        tf("Oilaning yolg'iz erkagi harbiy xizmatga olinmagan.", "T", "Bu qoida mavjud edi."),
        tf("Qo'qonda zobitlar tayyorlaydigan harbiy maktablar bo'lgan.", "F", "Bunday maktablar tashkil etilmagan."),
        tf("Qo'qon qo'shinining asosiy kuchi piyodalar bo'lgan.", "F", "Asosiy kuch otliqlar edi."),
        mcq("Harbiy xarajatlar uchun aholidan qanday soliq olingan?", ["Miltiq puli", "Jul", "Tanobona", "Zakot"], "Boylardan 5 tilla."),
        mcq("1000 kishilik bo'linma qanday atalgan?", ["Tug'", "Bayroq", "Yuzlik", "Ponsad"], "500–1000 kishilik — bayroq."),
        mcq("Qo'shinning o'ng qanoti qanday atalgan?", ["Maymana", "Maysara", "Ilg'or", "Hirovul"], "Maysara — chap qanot."),
        mcq("Usmonlilardan sifatli miltiqlar keltirgan xon kim?", ["Xudoyorxon", "Olimxon", "Umarxon", "Norbo'tabiy"], "Xudoyorxon."),
    ], terms=[
        ("Navkariya", "muntazam qo'shin"),
        ("Sipoh", "otliq askar"),
        ("Amiri lashkar", "urush paytidagi qo'mondon"),
        ("Botmon", "og'irlik o'lchovi, taxminan 164 kg"),
    ], dates=[
        ("1805-yil", "muntazam qo'shin tuzildi"),
        ("XIX asr 30–40-yillari", "30 ming askar"),
    ], people=[
        ("Olimxon", "muntazam qo'shin asoschisi"),
        ("Xudoyorxon", "to'pchi qo'shin tuzgan"),
    ]),

    topic(36, "Qo'qon xonligida ijtimoiy-iqtisodiy hayot", TEXT[36], [
        tf("Toshkent 1810-yilda Qo'qon xonligiga qo'shilgan.", "T", "Olimxon davrida."),
        tf("Qo'qon 1842-yilda 12 darvozali devor bilan o'ralgan.", "T", "Shahar 12 dahaga bo'lingan edi."),
        tf("Chorikor hosilning yarmini olgan.", "F", "Chorikor 1/4 qismini, koranda yarmini olgan."),
        tf("Toshkent 1723–1758-yillarda Xitoyga qaram bo'lgan.", "F", "U jung'orlarga qaram bo'lgan."),
        mcq("Asosiy soliq xiroj hosilning qancha qismini tashkil etgan?", ["1/3–1/5", "1/10", "1/2", "2/3"], "Ekin turiga qarab."),
        mcq("Ko'chmanchilardan har xonadondan bir qo'y olinadigan soliq qaysi?", ["Tutun haqi", "Qo'raboshi", "Yig'im soliq", "Miltiq puli"], "Bahorda olingan."),
        mcq("Toshkent qachon yagona beklikka birlashgan?", ["1784", "1723", "1810", "1758"], "To'rt hokimlik tugatilgan."),
        mcq("Toshkentning 2200 yilligi qaysi yili nishonlangan?", ["2009", "1997", "2019", "2000"], "2009-yilda."),
    ], terms=[
        ("Chorikor", "hosilning 1/4 qismiga ishlovchi"),
        ("Koranda", "hosilning yarmiga ijarachi"),
        ("Vaqf avlod", "daromadi avlodga qoladigan vaqf"),
        ("Daha", "shahar qismi"),
    ], dates=[
        ("1784-yil", "Toshkent bekligi tashkil topdi"),
        ("1810-yil", "Toshkent Qo'qonga qo'shildi"),
        ("1832-yil", "Qo'qon–Xitoy shartnomasi"),
        ("1842-yil", "Qo'qon devor bilan o'raldi"),
    ], people=[
        ("Zahiriddin Muhammad Bobur", "Andijonni ta'riflagan"),
    ]),

    topic(37, "Qo'qon xonligining tashqi siyosati", TEXT[37], [
        tf("1832-yilda Qo'qon–Xitoy shartnomasi imzolangan.", "T", "Qo'qon savdogarlari imtiyozlar olgan."),
        tf("Madalixon 1825-yilda Qashqardagi ozodlik kurashini qo'llagan.", "T", "Bu Xitoy bilan munosabatni keskinlashtirgan."),
        tf("Usmonli sultoni Buxoroning Qo'qon ustidan hokimiyatini tan olgan.", "F", "U Qo'qonning mustaqilligini tan olgan."),
        tf("Rossiya Xudoyorxon iltimosi bilan Raim istehkomini buzgan.", "F", "Rossiya uni buzmagan."),
        mcq("Sin imperiyasi Sharqiy Turkistonni qaysi yillarda bo'ysundirgan?", ["1755–1759", "1825–1832", "1709–1721", "1842–1845"], "1759-yilda yakunlangan."),
        mcq("Qashqarni egallagan ozodlik kurashi rahbari kim?", ["Yusufxo'ja", "Musulmonqul", "Erdonabiy", "Aliquli"], "U Jahongirxo'janing ukasi edi."),
        mcq("Qo'qon elchilari 1831-yilda qaysi shahardan nariga o'tkazilmagan?", ["Orenburg", "Moskva", "Astraxan", "Omsk"], "Orenburgdan."),
        mcq("Amir Haydar qaysi sultonga Qo'qon ustidan shikoyat yozgan?", ["Mahmud II", "Sulaymon I", "Abdulhamid II", "Salim I"], "Mahmud II."),
    ], terms=[
        ("Vassal", "kuchli davlatga qaram hukmdor"),
        ("Tovon", "zarar evaziga to'lov"),
        ("Istehkom", "harbiy mudofaa inshooti"),
    ], dates=[
        ("1759-yil", "Xitoy Sharqiy Turkistonni bo'ysundirdi"),
        ("1825-yil", "Qashqar kurashi qo'llandi"),
        ("1831-yil", "Rossiyaga elchilik"),
        ("1832-yil", "Qo'qon–Xitoy shartnomasi"),
    ], people=[
        ("Madalixon", "Qo'qon xoni"),
        ("Jahongirxo'ja", "Qashqar kurashi rahbari"),
        ("Nikolay I", "Rossiya imperatori"),
    ]),
]
