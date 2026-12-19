"""9-sinf «O'zbekiston tarixi» (2019) — 1–5-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Qo'qon xonligi XVIII asr boshida (1709) Buxoro xonligidan ajralgan; o'sha paytda "amirlik" hali yo'q edi (1756-yildan).
- Umarxon Qo'qon xoni (1810–1822) bo'lgan, "amir" emas (u "amir ul-muslimin" unvonini olgan).
- Xudoyorxon O'rdasi 1871–1873-yillarda qurilgan (darslikda 1863–1870). Mo'yi muborak madrasasi XVI asr
  inshooti — "XX asr boshida qurilgan" degan chalkash gap tushirildi. "Xudoyqul anvar" asari nomi tasdiqlanmagani
  uchun tushirildi. Aholi soni va bekliklar soni taxminiy deb berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bo'lim. XIX asr o'rtalarida o'zbek xonliklarining siyosiy, iqtisodiy va madaniy hayoti"

TEXT = {
    1: [
        "## Uch davlat",
        "XIX asrda O'rta Osiyoda uchta mustaqil davlat bor edi: Buxoro amirligi, Xiva xonligi va Qo'qon xonligi. Ularda dehqonchilik, hunarmandchilik va savdo rivojlangan bo'lsa-da, taraqqiyoti ilg'or Yevropa davlatlaridan orqada qolgan edi. Ularning yerlari hozirgi O'zbekistondan tashqari Qozog'iston, Qirg'iziston, Tojikiston va Turkmanistonning bir qismini ham o'z ichiga olgan.",
        "## Buxoro amirligi",
        "Poytaxti \"Buxoroi Sharif\" — islom olamining muhim markazlaridan biri edi. Amirlik janubda Amudaryodan shimolda Sirdaryogacha, sharqda Pomirdan g'arbda Xiva yerlarigacha cho'zilgan; Eron, Afg'oniston, Qo'qon, Xiva va qozoq juzlari bilan chegaradosh bo'lgan. Markazi Buxoro va Samarqand joylashgan Zarafshon vodiysi edi; Shahrisabz, Qarshi, Kitob, G'uzor, Termiz, Hisor, Ko'lob kabi shaharlar ham bo'lgan. Amirlik amir tayinlagan beklar boshqaradigan ko'plab bekliklarga (darslikka ko'ra 40 ta) bo'lingan, aholisi 2 millionga yaqin edi.",
        "## Xiva va Qo'qon xonliklari",
        "Xiva xonligi janubda Eron, sharqda Buxoro, g'arbda Kaspiy dengizi, shimolda qozoq yerlari bilan chegaradosh bo'lib, markazi Xiva shahri edi; u 18 beklik va 2 noiblikka bo'lingan, aholisi 800 mingdan ortiq bo'lgan. Qo'qon xonligi XVIII asr boshida Farg'ona vodiysida Buxorodan ajralib chiqqan. U sharqda Sharqiy Turkiston, shimolda qozoq yerlari bilan chegaradosh bo'lib, Qorategin, Darvoz kabi tog'li o'lkalar uchun Buxoro bilan tez-tez to'qnashgan. Qo'qon, Toshkent, Andijon, Marg'ilon, Namangan, O'sh, Turkiston, Chimkent uning yirik shaharlari edi. Sersuv daryolar va unumdor yerlarga boy xonlik 15 beklikka bo'lingan, aholisi 3 millionga yaqin bo'lgan.",
        "## Aholi",
        "Uchala davlatda aholining asosiy qismini o'zbeklar tashkil qilgan; tojiklar, qozoqlar, qoraqalpoqlar, turkmanlar, qirg'izlar, Qo'qonda uyg'urlar ham yashagan. Buxoroda mang'it, saroy, qo'ng'irot, kenagas, qarluq, nayman, qipchoq kabi o'zbek urug'lari ko'p edi. O'zbeklar asosan o'troq bo'lib dehqonchilik, hunarmandchilik va savdo bilan, qozoqlar, qoraqalpoqlar, turkmanlar va qirg'izlar esa asosan ko'chmanchi chorvachilik bilan shug'ullangan.",
    ],
    2: [
        "## Buxoro amirligi boshqaruvi",
        "Amirlikni mang'itlar sulolasidan bo'lgan cheklanmagan hokimiyatli amir boshqargan, taxt meros bo'lib o'tgan. Ijro hokimiyati bosh vazir — qo'shbegi qo'lida edi, viloyat hokimlari uning tavsiyasi bilan tayinlangan. Devonbegi moliya, xazina, soliqlar va tashqi aloqalarni boshqargan, mirzaboshi hujjatlarni yuritgan, mushrif soliqlarni hisobga olgan. Dodxoh xalq shikoyatlarini ko'rgan, parvonachi amir farmonlarini e'lon qilgan. Shayxulislom shariat va sud ishlarini nazorat qilgan, muftiy diniy-huquqiy masalalarni, muhtasib (rais) shariat qoidalariga rioyani kuzatgan, qozikalon oliy sudya bo'lgan, sadr vaqf mulklariga mas'ul edi. Otaliq valiahdni tarbiyalagan, to'pchiboshi qo'shin qo'mondoni, mirshabboshi shahar tartibi uchun javobgar, ko'kaldosh esa xavfsizlik va axborot bilan shug'ullangan. Bu lavozimlarni ko'pincha amirning qarindoshlari va yaqinlari egallagan.",
        "## Xiva xonligi boshqaruvi",
        "Xivani qo'ng'irotlar sulolasidan bo'lgan xon boshqargan, uning ma'muriy, harbiy va sud hokimiyati cheklanmagan. Xiva shahri ichki — Ichan qal'a va mudofaa devori bilan o'ralgan tashqi qism — Dishan qal'adan iborat edi. Oliy amaldor devonbegi bo'lib, uning huzurida qo'shbegi, mehtar va otaliqdan iborat kengash ishlagan. Mirshabboshi tinchlikni, yasovulboshi qo'shin va tartib-intizomni, shayxulislom diniy ishlarni, mirobboshi esa sug'orish va suv taqsimotini boshqargan. Harbiy xizmatdagilar soliqdan ozod bo'lgan.",
        "## Qo'qon xonligi boshqaruvi",
        "Qo'qonni minglar sulolasidan bo'lgan xon boshqargan, hokimiyati merosiy va cheklanmagan edi. Eng yuqori harbiy lavozim — amirlashkar harbiy vazir vazifasini bajargan; alohida qismlarga mingboshilar boshchilik qilgan, keyinchalik mingboshi bosh vazir vazifasini ham bajargan. Xazina va xarajatlarni mehtar nazorat qilgan, qozikalon va qozilar shariat asosida sud qilgan, muhtasib (rais) diniy ishlar va bozordagi tartibni, mirshablar ichki tartibni kuzatgan. Uchala davlatda ham viloyatlarni hukmdor tayinlagan kishilar boshqargan.",
    ],
    3: [
        "## Yer egaligi",
        "Xonliklar agrar davlatlar edi: aholining ahvoli yer egaligi tartibi va soliqlar miqdoriga bog'liq bo'lgan. Ekin yerlarining katta qismi hukmdor, uning qarindoshlari va yirik yer egalari qo'lida edi. Yersiz dehqonlar ularning yerini ijaraga olib, hosilning bir qismini (ko'pincha beshdan yoki uchdan birini) to'lagan; Xivada hosilning yarmini beradigan ijarachilar yarimchi deb atalgan. Yerning uch turi bo'lgan: amlok — davlat yerlari, mulk — xususiy yerlar va vaqf — masjid, madrasalarga tegishli yerlar. Vaqf daromadini mutavalli boshqargan.",
        "## Soliqlar va majburiyatlar",
        "Aholi xiroj (hosil solig'i), zakot, suv, tegirmon, tuz, bog' solig'i va boshqa soliqlarni mahsulot yoki pul bilan to'lagan; Xivada asosiy soliq solg'ut deb atalgan. Hunarmand va savdogarlardan do'kon puli, tarozi puli olingan, chorvadorlar mol, yaylov va suv uchun to'lagan. Bundan tashqari aholi ariq, yo'l, ko'prik qurish va ta'mirlash kabi majburiy mehnat — begar o'tagan, urush paytida erkaklar o'z qurol va ozig'i bilan qo'shinga chiqishi kerak edi.",
        "## Sug'orma dehqonchilik",
        "Dehqonchilik suvga bog'liq bo'lgani va xazinaning asosiy daromadi dehqonlardan kelgani uchun sug'orish davlat ahamiyatidagi ish edi. Uni mutaxassis — miroblar boshqargan, ariq qazish va tozalash asosan hashar yo'li bilan qilingan. Farg'onada Shahrixonsoy, Andijonsoy, Yangiariq, Ulug'nor kabi yirik kanallar bo'lgan, suv chiqishi qiyin joylarga chig'ir bilan suv chiqarilgan. Paxta va g'alla asosiy ekin bo'lib, bog'dorchilik, uzumchilik va polizchilik ham rivojlangan.",
        "## Hunarmandchilik va savdo",
        "Har bir dehqon va chorvador hunarmand buyumlaridan foydalangan va ularga xomashyo bergan. Shaharlar ixtisoslashgan: Marg'ilonda atlas, Rishtonda kulolchilik, Chust va Shahrixonda pichoq va do'ppi, Qo'qonda temirchilik va zargarlik, Buxoroda zardo'zlik va zargarlik, Xivada ganchkorlik va me'morchilik mashhur edi. Hunar hurmatli kasb hisoblangan — \"Hunardan unar\", \"Yigit kishiga qirq hunar ham oz\" degan maqollar shundan. Savdogarlar Rossiya, Eron, Xitoy, Hindiston, Afg'oniston va qozoq juzlari bilan savdo qilgan, atlas, shoyi va zargarlik buyumlari chetda qadrlangan. Ammo xonliklar o'rtasidagi urushlar va ichki nizolar savdoga zarar yetkazgan.",
    ],
    4: [
        "## Xalq ijodi va tomoshalar",
        "Aholining ko'pchiligi o'zbek tilida so'zlashgan. Baxshilar \"Alpomish\", \"Go'ro'g'li\", \"Kuntug'mish\" kabi qahramonlik dostonlarini kuylagan — XIX asrda qirqqa yaqin doston ma'lum edi, ularda ezgulikning yovuzlik ustidan g'alabasi ulug'langan. Qiziqchi va askiyachilar ochko'z amaldorlarni kulgi ostiga olgan. Bahorda bog' va adirlarda sayillar o'tkazilib, bozor maydonlarida dorbozlar tomosha ko'rsatgan, polvonlar kurash tushgan.",
        "## Ta'lim",
        "Uchala davlatda ta'lim deyarli bir xil edi. Madrasalarda o'qish sentyabr oxiridan mart oxirigacha — olti oy davom etgan, chunki qolgan vaqtda talabalar dala ishlarida oilasiga yordam bergan. Haftada to'rt kun dars bo'lib, qolgan kunlar mustaqil tayyorgarlik va juma namoziga ajratilgan, o'qish muddati ko'pincha cheklanmagan. Madrasalar maktablar uchun mullalar, masjidlar uchun imomlar, davlat uchun qozi va mirzalar tayyorlagan.",
        "## Tarixchi va olimlar",
        "Xivada Eltuzarxon topshirig'i bilan Shermuhammad Munis (1778–1829) Xorazm tarixini — \"Firdavs ul-iqbol\" asarini yoza boshladi va Mirxondning \"Ravzat us-safo\" asarini o'zbekchaga tarjima qila boshladi; ikkalasini jiyani va shogirdi Muhammad Rizo Ogahiy (1809–1874) tugalladi. Ogahiy arab, fors va turk tillarini bilgan, Xorazmning 1812–1872-yillardagi tarixiga oid \"Riyoz ud-davla\", \"Zubdat ut-tavorix\", \"Gulshani davlat\", \"Shohidi iqbol\" asarlarini yozgan, xalq ahvolini \"Qish\" g'azalida tasvirlagan. Buxorolik mutafakkir Ahmad Donish (1827–1897) 1857-yilda elchilar bilan Peterburg va Moskvaga borgan, \"Navodir ul-vaqoe'\" asari va mang'it amirlari tarixini yozgan, astronomiyaga oid kitob tuzgan. Qo'qonda Umarxon davridagi barqarorlik madaniyatga yordam berdi: saroyda tarixnavislik, adabiyot va xattotlik rivojlandi, eng mashhur xattot Turdi Ali edi. Ijodkorlar ko'pincha ikki tilda — o'zbek va forsiyda (zullisonayn) yozgan.",
        "## Me'morchilik",
        "XIX asr o'rtalarida Xivada qurilish avj oldi: Ollohqulixon madrasasi, Ichan qal'adagi Muhammad Aminxon madrasasi (1851–1855), Ark qarshisidagi Muhammad Rahimxon madrasasi (1871) qurildi; ular zangori fonda oq va yashil naqshli koshinlar bilan bezatilgan. Qo'qonda bir qancha madrasalar va 100 dan ortiq xonali Xudoyorxon O'rdasi (1871–1873) qurildi. Toshkentda Baroqxon madrasasi ta'mirlandi, Tillashayx jome masjidi barpo etildi. Binolarni bezashda kufiy, rayhoniy, nasta'liq xatlaridan foydalanilgan.",
    ],
}

TOPICS = [
    topic(1, "XIX asr o'rtalarida O'rta Osiyo davlatlarining hududi va aholisi", TEXT[1], [
        tf("XIX asrda O'rta Osiyoda uchta mustaqil davlat bo'lgan.", "T", "Buxoro amirligi, Xiva va Qo'qon xonliklari."),
        tf("Uchala davlatda aholining asosiy qismi o'zbeklar edi.", "T", "Boshqa xalqlar ham yashagan."),
        tf("Qo'qon xonligi XIX asr oxirida tashkil topgan.", "F", "U XVIII asr boshida Buxorodan ajralgan."),
        tf("Xiva xonligining aholisi eng ko'p bo'lgan.", "F", "Eng ko'p aholi Qo'qon xonligida (3 mln ga yaqin) edi."),
        mcq("Qaysi davlat poytaxti \"Buxoroi Sharif\" deb atalgan?", ["Buxoro amirligi", "Xiva xonligi", "Qo'qon xonligi", "Qozoq xonligi"], "Islom markazlaridan biri."),
        mcq("Buxoro amirligining markaziy qismi qaysi vodiy edi?", ["Zarafshon vodiysi", "Farg'ona vodiysi", "Xorazm vohasi", "Chirchiq vodiysi"], "Buxoro va Samarqand shu yerda."),
        mcq("Qaysi shahar Qo'qon xonligi tarkibida bo'lgan?", ["Toshkent", "Qarshi", "Hazorasp", "Termiz"], "Toshkent xonlikning yirik shahri edi."),
        mcq("Xiva xonligi g'arbda nima bilan chegaradosh edi?", ["Kaspiy dengizi", "Pomir tog'lari", "Sharqiy Turkiston", "Afg'oniston"], "Janubda esa Eron."),
    ], terms=[
        ("Amirlik", "amir boshqaradigan davlat"),
        ("Beklik", "bek boshqaradigan ma'muriy hudud"),
        ("Noiblik", "noib boshqaradigan hudud"),
    ], dates=[
        ("XVIII asr boshi", "Qo'qon xonligi tashkil topdi"),
    ], people=[]),

    topic(2, "XIX asr o'rtalarida o'zbek xonliklarining ma'muriy boshqaruv tizimi", TEXT[2], [
        tf("Buxoro amirligini mang'itlar sulolasi boshqargan.", "T", "Amir hokimiyati cheklanmagan edi."),
        tf("Xiva xonligida mirobboshi suv taqsimotiga mas'ul bo'lgan.", "T", "Sug'orish inshootlarini ham boshqargan."),
        tf("Qo'qon xonligini qo'ng'irotlar sulolasi boshqargan.", "F", "Qo'qonni minglar, Xivani qo'ng'irotlar boshqargan."),
        tf("Xonliklarda hukmdor hokimiyati parlament bilan cheklangan.", "F", "Hukmdor hokimiyati cheklanmagan edi."),
        mcq("Buxoro amirligida bosh vazir qanday atalgan?", ["Qo'shbegi", "Dodxoh", "Parvonachi", "Mirshabboshi"], "Ijro hokimiyati uning qo'lida edi."),
        mcq("Buxoroda xalq shikoyatlarini ko'rgan amaldor kim?", ["Dodxoh", "Sadr", "Otaliq", "Mushrif"], "Sadr vaqf ishlariga qaragan."),
        mcq("Qo'qon xonligida harbiy vazir qanday atalgan?", ["Amirlashkar", "To'pchiboshi", "Yasovulboshi", "Ko'kaldosh"], "Eng yuqori harbiy lavozim."),
        mcq("Xiva shahrining ichki qal'asi qanday atalgan?", ["Ichan qal'a", "Dishan qal'a", "Ark", "O'rda"], "Tashqi qismi Dishan qal'a."),
    ], terms=[
        ("Qo'shbegi", "Buxorodagi bosh vazir"),
        ("Shayxulislom", "diniy va shariat ishlari boshlig'i"),
        ("Qozikalon", "oliy sudya"),
        ("Mirshab", "tartib saqlovchi"),
    ], dates=[], people=[]),

    topic(3, "XIX asr o'rtalarida o'zbek xonliklarining ijtimoiy-iqtisodiy hayoti", TEXT[3], [
        tf("Xonliklarda yerning uch turi bo'lgan: amlok, mulk va vaqf.", "T", "Davlat, xususiy va diniy muassasa yerlari."),
        tf("Sug'orish ishlarini miroblar boshqargan.", "T", "Ishlar ko'pincha hashar yo'li bilan qilingan."),
        tf("Begar — savdogarlardan olinadigan soliq.", "F", "Begar — majburiy mehnat."),
        tf("Xonliklar o'rtasidagi nizolar savdoni kuchaytirgan.", "F", "Ular savdoga salbiy ta'sir qilgan."),
        mcq("Xivada hosilning yarmini beradigan ijarachi qanday atalgan?", ["Yarimchi", "Mirob", "Mutavalli", "Chig'irchi"], "Hosilning yarmini to'lagan."),
        mcq("Vaqf daromadini kim boshqargan?", ["Mutavalli", "Mirob", "Mushrif", "Dodxoh"], "Vaqf — diniy muassasa yerlari."),
        mcq("Xiva xonligidagi asosiy soliq qanday atalgan?", ["Solg'ut", "Jizya", "Zakot", "Tamg'a"], "Yer solig'i."),
        mcq("Rishton qaysi hunar bilan mashhur bo'lgan?", ["Kulolchilik", "Atlas to'qish", "Zardo'zlik", "Ganchkorlik"], "Marg'ilon — atlas bilan."),
    ], terms=[
        ("Agrar", "qishloq xo'jaligiga oid"),
        ("Amlok", "davlat yerlari"),
        ("Vaqf", "diniy muassasalarga atalgan yer"),
        ("Begar", "majburiy mehnat"),
        ("Chig'ir", "suv chiqaruvchi g'ildirak"),
    ], dates=[], people=[]),

    topic(4, "XIX asr o'rtalarida O'rta Osiyo aholisining madaniy hayoti", TEXT[4], [
        tf("Madrasalarda o'qish yiliga taxminan olti oy davom etgan.", "T", "Sentyabr oxiridan mart oxirigacha."),
        tf("Ogahiy Munisning asarlarini nihoyasiga yetkazgan.", "T", "U Munisning jiyani va shogirdi edi."),
        tf("Ahmad Donish Xiva xonligida yashagan.", "F", "U buxorolik mutafakkir edi."),
        tf("Muhammad Aminxon madrasasi Qo'qonda joylashgan.", "F", "U Xivadagi Ichan qal'ada."),
        mcq("1857-yilda Peterburgga borgan buxorolik mutafakkir kim?", ["Ahmad Donish", "Ogahiy", "Munis", "Turdi Ali"], "\"Navodir ul-vaqoe'\" muallifi."),
        mcq("\"Firdavs ul-iqbol\" asarini kim boshlagan?", ["Shermuhammad Munis", "Ahmad Donish", "Muqimiy", "Furqat"], "Ogahiy tugallagan."),
        mcq("Qo'qon xonligining eng mashhur xattoti kim?", ["Turdi Ali", "Ogahiy", "Munis", "Ahmad Donish"], "Xon saroyida ishlagan."),
        mcq("Ikki tilda ijod qilish qanday ataladi?", ["Zullisonayn", "Askiya", "Epos", "Xonaqoh"], "O'zbek va fors tillarida."),
    ], terms=[
        ("Epos", "qahramonlik dostonlari majmuasi"),
        ("Xonaqoh", "darveshlar yashaydigan joy"),
        ("Zullisonayn", "ikki tilda ijod qiluvchi"),
        ("Truppa", "artistlar jamoasi"),
    ], dates=[
        ("1851–1855-yillar", "Muhammad Aminxon madrasasi"),
        ("1857-yil", "Ahmad Donishning Rossiyaga safari"),
        ("1871–1873-yillar", "Xudoyorxon O'rdasi"),
    ], people=[
        ("Shermuhammad Munis", "Xiva tarixchisi va shoiri"),
        ("Muhammad Rizo Ogahiy", "tarixchi, shoir, tarjimon"),
        ("Ahmad Donish", "buxorolik mutafakkir"),
        ("Turdi Ali", "qo'qonlik xattot"),
    ]),
]
