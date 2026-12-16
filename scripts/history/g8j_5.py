"""8-sinf «Jahon tarixi» (2024) — 14–16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xizr Xonni Amir Temur Dehliga emas, Multon va Panjobga hokim qilgan; u 1414-yilda Sayyidlar sulolasini tuzgan.
- Xubilay davrida Koreya vassal bo'lgan; Birma, Vyetnam va Yaponiyaga yurishlar to'la bo'ysundirish bilan tugamagan.
  Sulola nomi Yuan 1271-yilda qabul qilingan, Sun 1279-yilda tugatilgan.
- Marko Poloning Xubilay saroyidagi "yuqori lavozimi" faqat uning o'z kitobidan ma'lum.
- Buyuk Xitoy devorining "600 km, 200 ming askar" raqamlari va "Ryukyu yaqinidagi g'alaba" tasdiqlanmagan — tushirildi.
  1388-yilgi g'alaba Shimoliy Yuanni zaiflashtirgan, lekin "butunlay tugatmagan".
- Chjan Xening asl ismi Ma Xe; ajdodi buxorolik Sayyid Ajall Shamsuddin Umar (darslikda "Mahmud", "Umar Kamoliddin").
- Yaponiyada imperator hokimiyati XII asrda "o'rnatilmagan", ancha qadimiy. Tayra–Minamoto urushi 1180–1185.
  Kamakura syogunligida amalda Xojo regentlari hukm surgan. Mo'g'ul kemalari va askarlari soni tushirildi.
- Sejong davridagi koreys yozuvi (hangul) qo'shildi; Xanson 1394-yilda poytaxt bo'lgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Osiyo, Afrika va Amerika xalqlari"

TEXT = {
    14: [
        "## Dehli sultonligining tashkil topishi",
        "Mahalliy hukmdorlarning o'zaro urushlari Shimoliy Hindistonni zaiflashtirdi va turk-afg'on qo'shinlari bu yerga kirib keldi. 1206-yilda Qutbiddin Oybek (1206–1210) Dehli sultonligiga asos soldi. Undan keyin taxtga chiqqan sobiq turk g'ulomi Shamsiddin Eltutmish (1211–1236) Panjob, Sind va Bengaliyani qo'shib oldi; 1229-yilda Bag'dod xalifasi uni mustaqil hukmdor deb tan oldi. Eltutmish o'g'illari layoqatsiz bo'lgani uchun qizi Roziyani voris qilgan. 1236-yilda Roziya taxtga chiqib, Janubiy Osiyodagi birinchi musulmon ayol hukmdor bo'ldi: u isyonlarni bostirdi, tanga zarb ettirdi, ilm va san'atga homiylik qildi. Ammo turk zodagonlari bilan nizo tufayli 1240-yilda taxtdan ag'darildi.",
        "## Xiljiylar va boshqaruv",
        "1290-yilda Jaloliddin Feruzshoh Xiljiylar sulolasiga asos soldi. Alouddin Xiljiy kuchli qo'shin tuzib, Gujarot, Rajastan va Dekanni egalladi hamda mo'g'ullar hujumlarini qaytardi. U bozorda narxlarni belgilab, ayg'oqchilar orqali nazorat qilgan, narx oshsa davlat omboridan don chiqarib, narxni tushirgan. Sultonlik shariatga asoslangan edi: sulton oliy hukmdor va bosh qo'mondon bo'lib, oliy amaldorlar kengashiga tayangan; devonlarni bosh vazir boshqargan. Islom davlat dini bo'lib, musulmon bo'lmaganlardan jizya olingan.",
        "## Yer egaligi va Tug'luqlar",
        "Barcha yer sultonniki hisoblangan. Musulmon harbiylar xizmati uchun iqto — vaqtincha yoki umrbod foydalanadigan yer olib, zarur bo'lganda qo'shin berishgan. Hind knyazlari — rojalar o'z viloyatlarini amalda mustaqil boshqarib, sultonga boj to'lagan; rajputlar yerga harbiy xizmat muddatida egalik qilgan. Xolisa yerlar daromadi to'g'ridan-to'g'ri xazinaga tushgan. Muhammad Tug'luq (1325–1351) davrida sultonlik eng katta hududga yetdi. Feruzshoh Tug'luq soliqlarni kamaytirib, ortiqcha yig'imlarni bekor qildi, ko'p qurilish ishlari olib bordi va \"xalq homiysi\" nomini oldi.",
        "## Inqiroz va Boburning kelishi",
        "XIV asr oxirida viloyatlar ajralib chiqa boshladi. 1398-yilda Amir Temur Dehli qo'shinini yengib, shaharni egalladi va ko'plab usta va me'morlarni Samarqandga olib ketdi. U Panjobga hokim qilib qoldirgan Xizr Xon 1414-yilda Dehlini olib, Sayyidlar sulolasini tuzdi, ammo ularning kuchi poytaxt atrofidan nariga o'tmadi — \"Sulton Shoh Olamning kuchi Dehlidan Palamgacha\" degan ibora shundan. 1451-yilda afg'on Bahlul Lo'diy taxtni egalladi; o'g'li Iskandar (1489–1517) poytaxtni Agraga ko'chirdi. So'nggi sulton Ibrohim Lo'diy zodagonlarga qattiq qo'l bo'lgani uchun ular Kobul hukmdori Boburdan yordam so'radi. 1526-yil 21-aprelda Panipat jangida Bobur Ibrohim Lo'diyni yengdi va Dehli sultonligi tugadi.",
    ],
    15: [
        "## Mo'g'ullar va Yuan sulolasi",
        "Chingizxon Shimoliy Xitoyni egallagan edi. 1260-yilda Tuluning o'g'li Xubilay ulug' xoqon bo'lib, 1271-yilda sulolasini Yuan deb atadi va 1279-yilda janubdagi Sun imperiyasini tugatib, butun Xitoyni egalladi. Poytaxt Xonbaliq (hozirgi Pekin) bo'ldi. Koreya vassalga aylandi, Birma, Vyetnam va Yaponiyaga yurishlar qilindi. Xubilay o'zini Osmon o'g'li deb atab, Xitoy boshqaruv an'analarini saqlab qoldi, ammo mahalliy amaldorlarga ishonmay, saroyda turli xalq vakillarini ishlatdi. Venetsiyalik Marko Polo kitobida Xubilay xizmatida bo'lganini yozgan. Vaqt o'tib mo'g'ullar Xitoy madaniyatini o'zlashtirib, xitoy tilida gaplasha boshladi.",
        "## Inqiroz va qo'zg'olon",
        "Sug'oriladigan yerlarning ko'pi mo'g'ul zodagonlariga o'tdi, dehqonlar ularga qaram bo'lib, hatto sotilar va yashash joyini tark eta olmas edi. XIV asr 40-yillarida Xuanxe toshqini Buyuk kanalni buzib, shimolda ochlik boshlandi; muvaffaqiyatsiz harbiy yurishlar moliyaviy inqirozni chuqurlashtirdi. 1351-yilda \"Oq nilufar\" jamiyati \"Qizil peshonabog'lilar\" qo'zg'olonini boshladi. Unga qo'shilgan sobiq rohib Chju Yuanchjan 1368-yilda o'zini imperator deb e'lon qilib, Min (\"yorug'lik\") sulolasiga asos soldi va mo'g'ullarni Xitoydan haydadi.",
        "## Min sulolasi islohotlari",
        "Yangi sulola aholini ro'yxatga olib, soliqlarni kamaytirdi, qullarni ozod qilish haqida qonun chiqardi, musodara qilingan yerlarni yersiz dehqonlarga bo'lib berdi va ochlik yillari uchun don zaxiralarini yaratdi. Poraxo'r amaldorlar qattiq jazolangan. Uch bosqichli davlat imtihonlari tiklanib, kambag'al oilalarning iqtidorli farzandlari ham yuqori lavozimlarga ko'tarila oldi. Imperator Yunle (1402–1424) davrida Buyuk kanal qayta qurildi, 1408-yilda ulkan \"Yunle ensiklopediyasi\" tuzildi, 1421-yilda poytaxt Nankindan Pekinga ko'chirildi.",
        "## Tashqi siyosat",
        "Mo'g'ullar Mo'g'ulistonda kuchini saqlab, shimolga hujum qilardi; 1388-yilda ularga katta zarba berildi. Sohillarni yapon qaroqchilari talardi. XV asr ikkinchi yarmidan Buyuk Xitoy devori qayta tiklana boshladi va u hozirgi ko'rinishini asosan Min davrida oldi. Min imperatorlari qo'shni davlatlarni o'z vassallari deb bilardi, bu Amir Temur bilan munosabatni buzdi: 1404-yil oxirida Temur Xitoyga yurish boshladi, ammo 1405-yilda yo'lda vafot etdi. Yunle keyin Shohrux va Ulug'bek bilan elchilik aloqalari o'rnatdi. 1405–1433-yillarda admiral Chjan Xe boshchiligidagi ulkan flot Janubi-Sharqiy Osiyo, Hindiston, Fors ko'rfazi, Arabiston va Sharqiy Afrikaga yetib bordi. Chjan Xening asl ismi Ma Xe bo'lib, u musulmon edi; ajdodi mo'g'ullar xizmatida bo'lgan buxorolik Sayyid Ajall Shamsuddin Umar hisoblanadi.",
    ],
    16: [
        "## Imperator va syogun",
        "Yaponiyada imperator — mikado quyosh ma'budasi Amaterasu avlodi va muqaddas hisoblangan, ammo amalda davlatni zodagonlar boshqargan. XII asrda kuchli Tayra va Minamoto xonadonlari hokimiyat uchun urushdi. 1185-yilda Minamoto Yoritomo raqiblarini yengdi va 1192-yilda imperator nomidan mamlakatni boshqaruvchi harbiy qo'mondon — syogun unvonini oldi. Kamakura syogunligi (1192–1333) davrida imperator nomigagina hukmdor bo'lib, haqiqiy hokimiyat samuraylarga tayangan syogun va keyinchalik uning Xojo urug'idan bo'lgan regentlari qo'lida edi.",
        "## Mo'g'ullarga qarshi kurash",
        "Xubilay Yaponiyadan bo'ysunishni talab qildi, ammo yaponlar rad etdi. 1274-yilda mo'g'ul-koreys floti qo'shin tushirdi, lekin kuchli tayfun kemalarni cho'ktirdi. 1281-yilda Xakata ko'rfaziga yanada katta flot keldi; yaponlar qirg'oq bo'ylab tosh devor qurib, hujumni qaytardi, keyin yana tayfun mo'g'ul flotini halok qildi. Yaponlar bu shamolni \"kamikadze\" — ilohiy shamol deb atadi. Urush og'irligi va mukofotdan norozilik syogunlikni zaiflashtirdi: 1333-yilda Kamakura syogunligi ag'darildi, 1338-yilda Asikaga Takauji syogun bo'lib, Kioto (Muromachi) syogunligini tuzdi.",
        "## Daymyolar va Onin urushi",
        "Asikaga davrida markaziy hokimiyat zaiflashdi: imperator ham, viloyatlardagi yirik feodallar — daymyolar ham syogundan mustaqillikka intildi. Har bir daymyo o'z viloyatida qonun chiqarib, soliq yig'ib, samuraylardan qo'shin tutgan. 1467–1477-yillardagi Onin urushi syogunlik taxti uchun kurashdan boshlanib, poytaxt Kiotoni vayron qildi va mamlakatni uzoq tarqoqlikka olib keldi.",
        "## Koryo va mo'g'ullar",
        "1231-yildan mo'g'ullar Koreyaga bostirib kirdi. Koryo hukumati poytaxtni otliqlar yeta olmaydigan Kanxva oroliga ko'chirib, uzoq kurashdi, ammo oxiri Yuan imperiyasining vassaliga aylandi: o'lpon to'lab, mo'g'ul qo'shinini boqdi, Yaponiyaga yurishlar uchun kema va askar berdi. Yuan zaiflashgach, qirol Kongmin 1356-yilda mo'g'ul tarafdorlarini lavozimlardan chetlatdi va 1368-yildan Koryo qaramlikdan qutuldi.",
        "## Choson qirolligi",
        "Min imperiyasi Koryodan yer talab qilgach, sarkarda Li Songe 1392-yilda to'ntarish qilib, Li sulolasiga asos soldi va qirol Txejo nomi bilan taxtga chiqdi. Davlat Choson deb atalib, poytaxt Xanson (hozirgi Seul) bo'ldi. Txejon (1400–1418) zodagonlarning xususiy qo'shinlarini tarqatdi, davlat kengashi tuzdi va 1413-yilda har bir kattaga ismi yozilgan yog'och yorliq olib yurishni majburiy qildi. Buyuk Sejon (1418–1450) davrida ekin maydonlari kengaydi, soliq hosilga qarab belgilandi, don zaxiralari yaratildi va koreys alifbosi — hangul yaratildi. Sejon yapon qaroqchilariga qarshi Yaponiya bilan hamkorlik qildi, shimolda qal'alar qurdi. Sonjon (1469–1494) davrida davlat boshqaruvi haqidagi Katta kodeks yakunlandi.",
    ],
}

TOPICS = [
    topic(14, "O'rta asrlarda Hindiston", TEXT[14], [
        tf("Dehli sultonligi 1206-yilda tashkil topgan.", "T", "Qutbiddin Oybek asos solgan."),
        tf("Roziya Janubiy Osiyodagi birinchi musulmon ayol hukmdor bo'lgan.", "T", "1236–1240-yillarda hukm surgan."),
        tf("Dehli sultonligida musulmon bo'lmaganlar soliqdan ozod bo'lgan.", "F", "Ulardan jizya olingan."),
        tf("Dehli sultonligini Amir Temur 1398-yilda tugatgan.", "F", "U 1526-yilda Bobur g'alabasi bilan tugagan."),
        mcq("Bozor narxlarini belgilagan sulton kim?", ["Alouddin Xiljiy", "Muhammad Tug'luq", "Eltutmish", "Bahlul Lo'diy"], "U narxlarni ayg'oqchilar orqali nazorat qilgan."),
        mcq("Poytaxtni Agraga ko'chirgan sulton kim?", ["Iskandar Lo'diy", "Ibrohim Lo'diy", "Feruzshoh Tug'luq", "Xizr Xon"], "1489–1517-yillarda hukm surgan."),
        mcq("Panipat jangi qachon bo'lgan?", ["1526-yil 21-aprel", "1398-yil", "1451-yil", "1206-yil"], "Bobur g'olib chiqqan."),
        mcq("Xizmat evaziga beriladigan yer qanday atalgan?", ["Iqto", "Xolisa", "Vaqf", "Suyurg'ol"], "Vaqtincha yoki umrbod beriladi."),
    ], terms=[
        ("G'ulom", "turkiy qullardan bo'lgan navkar"),
        ("Iqto", "xizmat uchun berilgan yer"),
        ("Roja", "hind knyazi"),
        ("Jizya", "musulmon bo'lmaganlardan olinadigan soliq"),
    ], dates=[
        ("1206–1526-yillar", "Dehli sultonligi"),
        ("1236-yil", "Roziya taxtga chiqdi"),
        ("1398-yil", "Amir Temur Dehlini oldi"),
        ("1526-yil", "Panipat jangi"),
    ], people=[
        ("Qutbiddin Oybek", "sultonlik asoschisi"),
        ("Roziya", "Dehli sultoni"),
        ("Alouddin Xiljiy", "Dehli sultoni"),
    ]),

    topic(15, "O'rta asrlarda Xitoy", TEXT[15], [
        tf("Min sulolasi 1368-yilda o'rnatilgan.", "T", "Chju Yuanchjan asos solgan."),
        tf("Yunle davrida poytaxt Pekinga ko'chirilgan.", "T", "1421-yilda."),
        tf("Xubilay Xitoy boshqaruv an'analarini butunlay bekor qilgan.", "F", "U ularni saqlab qolgan."),
        tf("Amir Temurning Xitoyga yurishi g'alaba bilan tugagan.", "F", "Temur 1405-yilda yo'lda vafot etgan."),
        mcq("Yuan sulolasining asoschisi kim?", ["Xubilay", "Chingizxon", "Munke", "Yunle"], "Sulola 1271-yilda Yuan deb atalgan."),
        mcq("Mo'g'ullarga qarshi 1351-yilgi qo'zg'olon qanday ataladi?", ["Qizil peshonabog'lilar", "Sariq sallalilar", "Boksyorlar", "Taypinlar"], "\"Oq nilufar\" jamiyati boshlagan."),
        mcq("Ulkan dengiz ekspeditsiyalariga boshchilik qilgan admiral kim?", ["Chjan Xe", "Marko Polo", "Chju Yuanchjan", "Xubilay"], "1405–1433-yillarda."),
        mcq("Yuan sulolasi poytaxti qanday atalgan?", ["Xonbaliq", "Nankin", "Qoraqurum", "Sian"], "Hozirgi Pekin."),
    ], terms=[
        ("Yuan", "Xitoydagi mo'g'ul sulolasi (1271–1368)"),
        ("Min", "\"yorug'lik\" sulolasi (1368–1644)"),
        ("Buyuk kanal", "shimol va janubni bog'lovchi suv yo'li"),
    ], dates=[
        ("1279-yil", "Sun imperiyasi tugatildi"),
        ("1351-yil", "Qizil peshonabog'lilar qo'zg'oloni"),
        ("1368-yil", "Min sulolasi"),
        ("1405–1433-yillar", "Chjan Xe ekspeditsiyalari"),
    ], people=[
        ("Xubilay", "Yuan asoschisi"),
        ("Chju Yuanchjan", "Min asoschisi"),
        ("Yunle", "Min imperatori"),
        ("Chjan Xe", "admiral"),
    ]),

    topic(16, "O'rta asrlarda Yaponiya va Koreya", TEXT[16], [
        tf("Minamoto Yoritomo 1192-yilda syogun unvonini olgan.", "T", "Kamakura syogunligi boshlangan."),
        tf("Choson qirolligiga 1392-yilda asos solingan.", "T", "Li Songe tomonidan."),
        tf("Mo'g'ullar 1281-yilda Yaponiyani bosib olgan.", "F", "Tayfun mo'g'ul flotini halok qilgan."),
        tf("Syogunlik davrida imperator amalda butun hokimiyatga ega bo'lgan.", "F", "Haqiqiy hokimiyat syogun qo'lida edi."),
        mcq("Yaponlar mo'g'ul flotini cho'ktirgan tayfunni qanday atagan?", ["Kamikadze", "Bushido", "Daymyo", "Mikado"], "\"Ilohiy shamol\"."),
        mcq("Viloyatlardagi yirik yapon feodallari qanday atalgan?", ["Daymyolar", "Samuraylar", "Syogunlar", "Rojalar"], "Ular o'z qo'shiniga ega edi."),
        mcq("Koreys alifbosi qaysi qirol davrida yaratilgan?", ["Sejon", "Txejo", "Txejon", "Kongmin"], "Buyuk Sejon (1418–1450)."),
        mcq("Kioto syogunligiga qaysi xonadon asos solgan?", ["Asikaga", "Minamoto", "Tayra", "Li"], "1338-yilda."),
    ], terms=[
        ("Syogun", "imperator nomidan boshqaruvchi harbiy hukmdor"),
        ("Samuray", "yapon jangchi zodagoni"),
        ("Daymyo", "yirik yapon feodali"),
        ("Tayfun", "dengizdagi kuchli bo'ron"),
    ], dates=[
        ("1192-yil", "Kamakura syogunligi"),
        ("1274, 1281-yillar", "Mo'g'ullarning Yaponiyaga yurishlari"),
        ("1392-yil", "Choson qirolligi"),
        ("1467–1477-yillar", "Onin urushi"),
    ], people=[
        ("Minamoto Yoritomo", "birinchi syogun"),
        ("Li Songe (Txejo)", "Choson asoschisi"),
        ("Sejon", "Choson qiroli"),
    ]),
]
