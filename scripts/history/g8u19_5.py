"""8-sinf «O'zbekiston tarixi» (2019) — 15–18-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: darslikdagi "sug'oriladigan yerlarning 75 foiziga paxta ekilgan" va "12 million bosh qo'y"
raqamlari manbada asoslanmagan, XIX asr boshi uchun shubhali — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Buxoro xonligi va Buxoro amirligi"

TEXT = {
    15: [
        "## Amir Haydar davri",
        "Shohmuroddan keyin taxtga o'g'li Amir Haydar (1800–1826) o'tirdi. Ayrim viloyat hokimlari uning tajribasizligidan foydalanib bo'ysunmaslikka urindi, ammo amir ularning ko'pchiligini markazga bo'ysundirdi. Viloyatlar mustaqilligi tugatilgach, davlat yerlari ko'paydi va ularni ijaraga olib ishlovchilar soni oshdi, bu iqtisodiyotga foyda keltirdi. Biroq to'la osoyishtalik bo'lmadi: Shahrisabz va Miyonqol uchun kurash, O'ratepa uchun Qo'qon bilan urush davom etdi. 1806-yilda Xiva qo'shini hujum qildi, ammo Amudaryo bo'yida yengildi.",
        "## Qo'zg'olonlar",
        "1804-yilda amirning ukasi Dinnosirbek boshqargan Marvda qo'zg'olon ko'tarildi; muxoliflar Dinnosirbekni taxtga chiqarmoqchi edi. Amir qo'shini Marv vohasini suv bilan ta'minlagan Sultonbandi to'g'onini buzib tashladi, suvsiz qolgan aholi boshqa yurtlarga ketdi, Dinnosirbek Erondan panoh topdi. 1821-yilda qora cherikka safarbarlik va yer solig'ini muddatidan oldin undirish Miyonqolda qo'zg'olonga sabab bo'ldi. Amir uni bostira olmay, qo'zg'olonchilarga mulk va shaxsiy daxlsizlik haqida yorliq berishga majbur bo'ldi.",
        "## Amir Nasrullo",
        "Haydardan keyin taxtga o'tirgan ikki o'g'li fitna qurboni bo'ldi va 1826-yilda uchinchi o'g'li Nasrullo (1826–1860) amir bo'ldi. U rasman amirlikka kirgan bekliklarni birlashtirish uchun qat'iy kurashdi; Shahrisabz va Kitob bilan 30 yillik kurash 1856-yilda ularning bo'ysundirilishi bilan tugadi. Mang'it amirlari mutlaq hokimiyatni mustahkamlash uchun amir shaxsiga sig'inish siyosatini yuritdi: odamlar uning nomini baland aytishdan qo'rqar, har bir amaldor yuqoridagisining qahridan qo'rqib yashardi.",
        "## Qo'shni xonliklar bilan munosabatlar",
        "Buxoro mintaqada yetakchilikka intilgani uchun Qo'qon va Xiva bilan munosabatlar keskin edi. 1842-yilda Nasrullo Qo'qon xonligini bosib oldi, ammo o'sha yili qo'zg'olon natijasida Qo'qon mustaqilligini tikladi. 1843-yilda Buxoro Qo'qondan Xo'jand va O'ratepani tortib oldi. Shu yili Marv uchun Xiva bilan urush boshlandi: Xiva qo'shini Hazorasp yaqinida Buxoroni yengdi, ammo Marvni faqat 1845-yilda egalladi.",
    ],
    16: [
        "## Davlat tuzumi",
        "Buxoro amirligi mutlaq monarxiya edi: amir cheklanmagan huquqqa ega bo'lib, arkoni davlat va qabila boshliqlari bilan maslahatlashib ish ko'rgan. Ashtarxoniylardagi dargoh va devonlar tizimi tugatilib, vazifalar saroydagi lavozimlar yoki nufuzli arboblar qo'lida to'plandi. Qo'shbegi amirdan keyingi ikkinchi shaxsga aylandi va Arkda yashadi, otaliq esa avvalgi mavqeyini yo'qotdi. Saroyda 300 ga yaqin amaldor xizmat qilgan, shulardan 30 ga yaqini yuqori lavozim edi.",
        "## Ma'muriy bo'linish",
        "Amirlik 27 ta viloyat (beklik)ka bo'lingan, ularni asosan qabila sardorlaridan tayinlangan beklar boshqargan. Boshqa birliklar sug'oriladigan yer miqdoriga qarab belgilangan: 100 ming tanob — tuman, 50 ming tanob — hazora, 25 ming — nim hazora, 10–15 ming tanobli qishloq — obikor, 400 tanoblisi — qoriya, 300 tanob va undan kami — marza. Bir tanob taxminan 8,33 sotixga teng. Bir necha qishloqdan iborat eng quyi birlik — amlokni amlokdor oqsoqollar, amin va miroblarga tayanib boshqargan: u hosil hisobini yuritib, soliqlar o'z vaqtida yig'ilishini kuzatgan.",
        "## Asosiy lavozimlar",
        "Oliy ijroiya hokimiyat qo'shbegi (vaziri buzruk) qo'lida bo'lib, u poytaxt, moliya, soliq va xazinani nazorat qilgan, barcha viloyatlar unga bo'ysungan. Undan keyin moliya vaziri — devonbegi (quyi qo'shbegi) turgan. Otaliq endi Buxoro va Samarqanddagi suv taqsimotiga mas'ul bo'ldi. Parvonachi yorliqlarni yetkazish bilan birga arablar jamoasi ishlari bilan shug'ullangan; lavozimning nufuzi unda kim o'tirganiga ham bog'liq edi. Bosh inoq amir buyruqlarini quyi amaldorlarga yetkazgan, kichik inoq elchilar hujjatlarini qabul qilib, amir muhriga javob bergan. To'qsoba davlat bayrog'ini saqlagan, shuningdek ko'kaldosh, mehtar, qutvol, miroxur, qorovulbegi, shig'ovul, mushrif, kitobdor, dodxoh lavozimlari bo'lgan.",
        "## Shariat va sud",
        "Eng yuqori ruhoniy — shayxulislom edi; uning roziligisiz hatto bo'lajak hukmdor taxtga o'tira olmagan. Undan keyingi o'rinda qozikalon (oliy qozi) turib, sud ishlarini boshqargan va beva-bechoralar huquqi himoyasini kuzatgan; viloyat, tuman va qishloqlarda ham sudlar bo'lgan. Muhtasib (rais) bozordagi qalloblik, o'lchov va tarozilar, shariat qoidalariga amal qilinishini nazorat qilgan. Muftiy murakkab masalalar bo'yicha fatvo chiqargan, qozi shu fatvo asosida hukm qilgan. Sadrlar vaqf mulklarini boshqargan.",
    ],
    17: [
        "## Muntazam qo'shinning tuzilishi",
        "Ashtarxoniylar taqdiri muntazam qo'shin yo'qligi qanchalik xavfli ekanini ko'rsatgan edi. XVIII asrning ikkinchi yarmida ham qo'shin asosan nomuntazam — qora cherikdan iborat bo'lib, urush paytida tinch aholidan yig'ilgan: amir farmoni bozorlarda e'lon qilinib, chaqiriluvchilar ro'yxati osib qo'yilgan, urushdan so'ng ular uylariga qaytgan. XIX asr boshida Amir Haydar navkariya deb atalgan muntazam qo'shin tuzishni boshladi.",
        "## 1837-yilgi harbiy islohot",
        "Amir Nasrullo 1837-yilda harbiy islohot o'tkazdi: muntazam qo'shin sarboz (piyoda), navkar (otliq) va to'pchilardan iborat bo'ldi. Dastlab sarbozlar 800, to'pchilar 250 kishi edi; sarbozlar yuztalik, elliktalik, yigirma beshtalik va o'ntalik bo'linmalarga ajratildi. Maxsus harbiy kiyim joriy etilib, har uch yilda almashtirilgan. Buxoro chetida 800 uydan iborat \"Sarbozxona\" qurildi; xizmat muddati cheklanmagan, askarlar u yerda hunarmandchilik va savdo bilan ham shug'ullangan.",
        "## Harbiy mansablar",
        "Oliy bosh qo'mondon amir edi, undan keyin vaziri harb — topchiboshi turgan. Qo'shinda pansodboshi, yuzboshi, panjaboshi (ellikboshi), dahboshi (o'nboshi) unvonlari bo'lgan. Qal'a garnizonini to'qsoba boshqargan — bu rus polk komandiriga teng mavqe edi. Urush paytida harbiy qarorgoh (shtab) boshlig'i vazifasini naqib bajargan va janglarni rejalashtirgan. Qozi askar harbiylar ishlarini ko'rib hukm chiqargan, muftiy askar bu hukmlarning shariatga mosligini tekshirgan, muhtasib intizomni kuzatgan.",
        "## Qurol-yarog' va ta'minot",
        "XIX asrning birinchi yarmida qurollar sifati past edi: piltamiltiq, to'pponcha, nayza, egri qilich, sovut va dubulg'a. Asr o'rtalaridan o'qotar qurollar ko'paydi; to'pchilar ixtiyorida 50 ta to'p bo'lgan, kichik \"xitoychi\" to'plar tuya egariga o'rnatilgan. To'plar Samarqandda quyilgan, porox Qarshida tayyorlangan, porox ustalari dorukash deb atalgan. Dastlab askarlarga oziq-ovqat berilgan, keyin maosh joriy etildi: sarboz va to'pchiga har uch oyda bir tilla, yuzboshiga oyiga olti tilla; urushda har bir ishtirokchiga qo'shimcha haq to'langan. Muntazam qo'shin askarlari soliq va majburiyatlardan ozod edi.",
    ],
    18: [
        "## Hudud va aholi",
        "XIX asrda amirlik Zarafshon vodiysi, Qashqadaryo, Hisor vodiysi, Xo'jand va O'ratepa, hozirgi Afg'onistonning bir qismi va Murg'obgacha bo'lgan yerlarni o'z ichiga olib, taxminan 200 ming km² ni tashkil etgan. XIX asrning birinchi yarmida aholisi 2 million kishiga yetgan, ko'pchiligi o'zbeklar bo'lib, tojiklar, turkmanlar, qozoqlar, qirg'izlar, qoraqalpoqlar, forslar, arablar, yahudiylar ham yashagan. Jamiyat zodagonlar, ulamolar, xizmatchilar, savdogarlar, hunarmandlar va dehqonlardan iborat edi.",
        "## Qishloq xo'jaligi",
        "Iqtisodiyotning yetakchi tarmog'i qishloq xo'jaligi bo'lib, aholining 90 foizi shu sohada ishlagan. Paxta, bog', poliz va sabzavot ekinlari, tog'larda pista yetishtirilgan. Chorvachilikda qo'ychilik, ayniqsa Qorako'l bekligidan nom olgan qorako'l qo'ychiligi rivojlangan; qorako'l teri jahon bozorlarida xaridorgir edi. Sug'orishsiz dehqonchilik mumkin bo'lmagani uchun dehqonlar katta tajriba to'plagan: chig'ir suvni 4 metr va undan baland ko'tara olgan, chuqur ariqlardan suv chiqarishda ot, tuya, eshak, ho'kiz kuchidan foydalanilgan. Asosiy qurol oddiy omoch edi.",
        "## Yer egaligi",
        "Davlat (amlok), mulk va vaqf yerlari saqlanib qoldi. Suvsiz dasht va to'qayzorlar soliq evaziga ko'chmanchi jamoalarga berilgan, ular sotilmagan. Suyurg'ol egalari endi xiroj to'lashi va chaqiriq bo'lsa qora cherik bilan yurishga borishi lozim edi. Mang'itlar davrida tanho berish kuchaydi: tanhodor yerga emas, undan olinadigan soliqning bir qismiga egalik qilgan; eng kichik tanho 36–60 tanob edi. Dehqon jamoalari tugatilib, ijarachi dehqonlar ko'paydi. Mulki hur jasorat ko'rsatganlarga berilib, barcha soliqlardan ozod bo'lgan. Vaqf yerlari daromadi masjid, madrasa va talabalar nafaqasiga sarflangan, uni mutavalli boshqargan.",
        "## Soliqlar",
        "Asosiy soliq xiroj hosilning taxminan 2/5 qismini tashkil etgan, XIX asrda uning bir qismi pul bilan yig'ila boshlandi. Bog', poliz va sabzavot yerlaridan tanobona olingan; keyinroq har juft ho'kiz hisobidan qo'sh puli joriy etildi. Zakot mol-mulk qiymatining 2,5 foizi bo'lib, asosan chorvadorlar va savdogarlardan olingan. Tanobona, zakot va qo'sh puli faqat pulda to'langan, urush paytida favqulodda soliqlar ham solingan.",
    ],
}

TOPICS = [
    topic(15, "Amirlikda markaziy hokimiyatning mustahkamlanishi", TEXT[15], [
        tf("Amir Nasrullo 1856-yilda Shahrisabz va Kitobni bo'ysundirgan.", "T", "30 yillik kurashdan so'ng."),
        tf("1806-yilda Xiva qo'shini Amudaryo bo'yida yengilgan.", "T", "Amir Haydar davrida."),
        tf("1842-yilda bosib olingan Qo'qon o'n yil Buxoroga qaram bo'lgan.", "F", "O'sha yilning o'zida mustaqilligini tiklagan."),
        tf("Miyonqol qo'zg'oloni 1821-yilda shafqatsiz bostirilgan.", "F", "Amir qo'zg'olonchilarga yorliq berishga majbur bo'lgan."),
        mcq("Amir Haydar qaysi yillarda hukmronlik qilgan?", ["1800–1826", "1785–1800", "1826–1860", "1758–1785"], "1800–1826."),
        mcq("Marvdagi qo'zg'olonga kim boshchilik qilgan?", ["Dinnosirbek", "Nasrullo", "Niyozbek", "Doniyolbiy"], "Amir Haydarning ukasi."),
        mcq("Marv vohasini suv bilan ta'minlagan qaysi to'g'on buzilgan?", ["Sultonbandi", "Abdullaxon bandi", "Ko'rpasoy", "Hazorasp"], "Sultonbandi."),
        mcq("Xiva Marvni qaysi yili egallagan?", ["1845", "1843", "1806", "1856"], "1843-yilgi urushdan keyin, 1845-yilda."),
    ], terms=[
        ("Qora cherik", "urush paytida aholidan yig'iladigan qo'shin"),
        ("Beklik", "amirlikdagi viloyat"),
    ], dates=[
        ("1804-yil", "Marv qo'zg'oloni"),
        ("1821-yil", "Miyonqol qo'zg'oloni"),
        ("1842-yil", "Buxoro Qo'qonni bosib oldi"),
        ("1856-yil", "Shahrisabz va Kitob bo'ysundirildi"),
    ], people=[
        ("Amir Haydar", "Buxoro amiri"),
        ("Amir Nasrullo", "Buxoro amiri"),
        ("Dinnosirbek", "Marv hokimi"),
    ]),

    topic(16, "Buxoro amirligida davlat boshqaruvi", TEXT[16], [
        tf("Buxoro amirligi mutlaq monarxiya bo'lgan.", "T", "Amir cheklanmagan huquqqa ega edi."),
        tf("Qo'shbegi amirdan keyingi ikkinchi shaxs bo'lgan.", "T", "U Arkda yashagan."),
        tf("Amirlikda otaliq lavozimi eng yuqori mavqega ko'tarilgan.", "F", "Otaliq avvalgi mavqeyini yo'qotgan."),
        tf("Muftiy sud hukmini o'zi chiqargan.", "F", "Muftiy fatvo bergan, hukmni qozi chiqargan."),
        mcq("Amirlikda nechta beklik bo'lgan?", ["27", "12", "40", "8"], "Adabiyotlarda 27 ta deb qayd etilgan."),
        mcq("Eng yuqori ruhoniy lavozimi qaysi?", ["Shayxulislom", "Qozikalon", "Muftiy", "Sadr"], "Uning roziligisiz taxtga o'tirib bo'lmagan."),
        mcq("Vaqf mulklarini kimlar boshqargan?", ["Sadrlar", "Muhtasiblar", "Mushriflar", "Miroblar"], "Sadrlar."),
        mcq("Elchilar hujjatlarini qabul qilib, amir muhriga javob bergan amaldor kim?", ["Kichik inoq", "Bosh inoq", "Shig'ovul", "To'qsoba"], "Kichik inoq."),
    ], terms=[
        ("Mutlaq monarxiya", "hukmdor hokimiyati cheklanmagan davlat"),
        ("Tanob", "yer o'lchovi, taxminan 8,33 sotix"),
        ("Fatvo", "shariat bo'yicha rasmiy xulosa"),
        ("Amlok", "bir necha qishloqdan iborat quyi birlik"),
    ], dates=[
        ("1756–1920-yillar", "mang'itlar hukmronligi"),
    ], people=[
        ("Niyozbek parvonachi", "Marvga yuborilgan qo'mondon"),
        ("Ibrohim parvonachi", "1842-yilda Qo'qonga noib"),
    ]),

    topic(17, "Buxoro amirligida harbiy ish", TEXT[17], [
        tf("Amir Nasrullo 1837-yilda harbiy islohot o'tkazgan.", "T", "Muntazam qo'shin tuzildi."),
        tf("Sarboz — muntazam piyoda askar.", "T", "Otliq askar navkar deb atalgan."),
        tf("Qora cherik doimiy xizmat qiluvchi muntazam qo'shin bo'lgan.", "F", "U faqat urush paytida aholidan yig'ilgan."),
        tf("Porox Samarqandda, to'plar Qarshida tayyorlangan.", "F", "To'plar Samarqandda, porox Qarshida tayyorlangan."),
        mcq("Buxoro chetida qurilgan askarlar manzilgohi qanday atalgan?", ["Sarbozxona", "Qo'rxona", "Borgoh", "Ark"], "800 uydan iborat."),
        mcq("Harbiy vazir qanday atalgan?", ["Topchiboshi", "To'qsoba", "Naqib", "Qo'shbegi"], "Vaziri harb — topchiboshi."),
        mcq("Urush paytida shtab boshlig'i vazifasini kim bajargan?", ["Naqib", "Muhtasib", "Dodxoh", "Qozi askar"], "Naqib."),
        mcq("Muntazam qo'shin islohotini kim boshlab bergan?", ["Amir Haydar", "Shohmurod", "Muzaffar", "Doniyolbiy"], "Nasrullo uni yakunlagan."),
    ], terms=[
        ("Sarboz", "muntazam piyoda askar"),
        ("Navkar", "muntazam otliq askar"),
        ("Dorukash", "porox tayyorlovchi usta"),
        ("To'qsoba", "garnizon boshlig'i"),
    ], dates=[
        ("1837-yil", "harbiy islohot"),
    ], people=[
        ("Amir Nasrullo", "muntazam qo'shin tuzgan"),
    ]),

    topic(18, "Buxoro amirligida ijtimoiy-iqtisodiy hayot", TEXT[18], [
        tf("XIX asrning birinchi yarmida amirlik aholisi 2 million kishi bo'lgan.", "T", "Ko'pchiligi o'zbeklar edi."),
        tf("Qorako'l qo'yi nomini Qorako'l bekligidan olgan.", "T", "Uning terisi jahon bozorida qadrlangan."),
        tf("Tanhodor yerning o'ziga xususiy egalik qilgan.", "F", "U yerdan olinadigan soliqning bir qismiga egalik qilgan."),
        tf("Mang'itlar davrida dehqon jamoalari mustahkamlangan.", "F", "Jamoalar tugatilib, ijarachi dehqonlar ko'paygan."),
        mcq("Zakot mol-mulk qiymatining necha foizi bo'lgan?", ["2,5 foiz", "10 foiz", "40 foiz", "1 foiz"], "Asosan chorvador va savdogarlardan olingan."),
        mcq("Har juft ho'kiz hisobidan olinadigan soliq qaysi?", ["Qo'sh puli", "Tanobona", "Xiroj", "Jul"], "Qo'sh puli."),
        mcq("Amirlik aholisining necha foizi qishloq xo'jaligida ishlagan?", ["90 foiz", "50 foiz", "30 foiz", "70 foiz"], "90 foiz."),
        mcq("Vaqf mulkini kim tasarruf etgan?", ["Mutavalli", "Amlokdor", "Qozi", "Mirob"], "Mutavalli."),
    ], terms=[
        ("Chig'ir", "suv chiqaruvchi g'ildirak"),
        ("Mulki hur", "soliqdan ozod xususiy yer"),
        ("Tanobona", "bog' va poliz yerlaridan soliq"),
    ], dates=[
        ("XIX asr 1-yarmi", "aholi 2 million kishi"),
    ], people=[]),
]
