"""7-sinf «Jahon tarixi» (2022) — 12, 13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikda Xarsha poytaxti "Udjayini" va imperiya "XIII asr boshigacha yashagan" deyilgan — aniq emas
(poytaxt Kanauj, davlat Xarsha vafotidan keyin tez parchalangan); matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. V–XIII asrlarda Osiyo va Amerika"

TEXT = {
    12: [
        "## Guptalar imperiyasi",
        "Hindistonning katta qismi avval Kushon imperiyasi tarkibida edi. U yemirilgach, hind rojalaridan biri Chandragupta (320–340) Guptalar sulolasiga asos soldi. IV–V asrlarda Guptalar imperiyasi Arabiston dengizigacha bo'lgan yerlarni birlashtirdi. Hukmdorlar amaldorlar va harbiylarga yer in'om qilgani sababli yirik yer egalari toifasi paydo bo'ldi: ular soliq yig'ish bilan birga dehqonlar mehnatidan foydalanish huquqini ham oldi. Ammo imperiya siyosiy jihatdan mustahkam emas edi va VI asrda shimoli-g'arbdan kelgan eftaliylar hujumlari natijasida parchalanib ketdi.",
        "## Kasta tuzumi",
        "Hindistonda boshqa mamlakatlarda uchramaydigan kasta tuzumi saqlangan edi. Kishining jamiyatdagi o'rni mulki bilan emas, qaysi kastaga mansubligi bilan belgilangan. Bu tartib qadimgi oriylar istilosidan keyin rojaliklar paydo bo'lgan davrga borib taqaladi. Kasta a'zolarini avvalo otadan bolaga o'tadigan kasb birlashtirgan; bir kastadan boshqasiga o'tish va turli kastalar o'rtasidagi nikoh qoralangan. To'rt asosiy tabaqa bo'lgan: brahmanlar (kohinlar, o'qituvchilar, shifokorlar), kshatriylar (jangchilar, amaldorlar, yirik yer egalari), vayshilar (savdogarlar, chorvadorlar, dehqonlar) va shudralar (ko'nchilar, to'quvchilar, kulollar, musiqachilar). Ulardan ham pastda chiqindi tozalovchi chandallar — \"hazar qilinganlar\" turgan. Ilk o'rta asrlarda qullik ham saqlangan, qullar ko'pincha uy xizmatkori bo'lgan.",
        "## Xarsha davlati",
        "VII asr boshida shimoliy Hindistonda Kanauj rojasi Xarsha (606–647) yangi imperiya tuzdi. U Gang vodiysi bo'ylab sharqiy Panjobdan Bengaliya qo'ltig'igacha cho'zilgan, qirqqa yaqin vassal roja unga bo'ysungan. Xarsha shoir va dramaturg bo'lib, saroyiga rassom va shoirlarni to'plagan, har yili olimlar anjumanini o'tkazgan. Ajdodlari hinduiy bo'lsa-da, u buddaviylikni qabul qilib, ibodatxonalar qurdirgan. Vassal rojalarning ayirmachiligi tufayli imperiya uzoq yashamadi.",
        "## Rajputlar va yer egaligi",
        "VII asrda Hindistonda bo'lgan xitoylik Syuan Szyan bu yerda 70 ga yaqin katta-kichik knyazlik bo'lganini yozgan. Rojalar qarindoshlari, amaldorlari va jangchilariga xizmat evaziga yer in'om qilgan: yaqinlariga o'nlab-yuzlab qishloq, oddiy jangchiga bitta yoki yarim qishloq berilgan. Bunday yer \"grass\" (\"bo'lak\") deb atalib, egasi doim harbiy xizmatga shay turishi kerak edi. Xonadonga mansub bo'lmagan amaldorlarga muddatli beriladigan yer patta (\"yorliqqa olingan yer\") deyilgan, vaqt o'tib u ham merosiy bo'lib qolgan. Ibodatxonalar va braxmanlarning ham katta yerlari bo'lgan; bir roja ibodatxonalarga 1400 ta qishloq in'om qilgani yozilgan.",
        "Rajputlar (\"podsholar o'g'illari\") O'rta Osiyodan kelgan eftaliylar va mahalliy zodagonlarning avlodlari bo'lib, asosan Rajputanada (hozirgi Rojaston) yashagan. Bu \"hind ritsarlari\" faqat ov va harbiy ish bilan shug'ullangan, yengil sovut kiyib, qilich, nayza va xanjar bilan yakkama-yakka jang qilgan. Ularning or-nomus qoidalari sardorga sadoqat, jasorat, saxiylik va axloqni talab qilgan; Yevropa ritsarlaridan farqli ravishda ko'plari ta'lim olgan edi. Rajput hukmdorlari Shimoliy va Markaziy Hindistonda 20 dan ortiq knyazlik tuzgan, ularda hinduiylik hukmron din bo'lgan.",
        "## Musulmonlarning kelishi",
        "Rojalar goh ittifoq tuzib, goh o'zaro urushib, mamlakatni zaiflashtirgan. XI asr boshida G'azna hukmdori Mahmud Shimoliy Hindistonga 17 marta yurish qildi. Shimolga musulmonlar o'rnashib, XIII asr boshida bu yerda Dehli sultonligi tuzildi.",
    ],
    13: [
        "## Uch ta'limot",
        "Miloddan avvalgi V asrda Xitoyda Konfutsiy va Lao-szi ta'limotlari qaror topgan. Konfutsiylikka ko'ra, inson uchun eng muhimi insoniylikni saqlash bo'lib, buning uchun ajdodlar belgilagan marosim va odob qoidalariga qat'iy amal qilish kerak. Har kim jamiyatda o'z o'rnini topishi, kattalarni tinglab, kichiklarga g'amxo'rlik qilishi lozim. Konfutsiylik imperatorni — \"Osmon o'g'li\"ni xalqni insonga muhabbat ruhida boshqarishga, ezgulikka ezgulik, yovuzlikka adolat bilan javob berishga chaqirgan. Keyinroq Hindistondan kelgan buddaviylik rohiblari azob-uqubatlar istaklardan kelib chiqishini, inson istaklarini jilovlab, yomonlik qilmasligi kerakligini o'rgatgan. Ibodatxonalarda Konfutsiy, Lao-szi va Budda tasvirlari yonma-yon turgan: xitoyliklar ongida konfutsiylik, daosiylik va buddaviylik chirmashib ketgan.",
        "## Tarqoqlik davri",
        "III asrda Xan imperiyasi inqirozga yuz tutib, uch podsholikka bo'lindi. IV–V asrlarda shimoldan ko'chmanchilar siljishi bilan mamlakat ko'plab raqib podsholiklarga parchalandi. Ulardan biri — poytaxti Loyan bo'lgan Vey podsholigida davlat chek yer tizimi shakllandi: barcha yer imperatorniki hisoblanib, dehqon oilalariga mehnatga yaroqli a'zolar soniga qarab taqsimlangan, buning evaziga ular hosilning bir qismini soliq sifatida to'lagan.",
        "## Osmonosti imperiyasi",
        "VI asr oxirida Turk xoqonligi xavfi ostida Xitoy podsholiklari birlashdi. Imperiyani ketma-ket Suy (589–618), Tan (618–907), U Day (907–960) va Sun (960–1279) sulolalari boshqargan. Imperator — \"Osmon o'g'li\"ning so'zi qonun edi, oddiy odamlar u bilan faqat tiz cho'kib gaplashgan. Har bir erkin dehqonga 80 mu (1 mu taxminan 6 sotix) yer berilgan, uni sotish mumkin bo'lmagan; dehqon soliqdan tashqari ommaviy ishlarda ham qatnashgan. Shu kuch bilan Xuanxe va Yanszini bog'lovchi Buyuk kanal qurilgan, Buyuk Xitoy devori ta'mirlangan. Shaharlar o'sgan, tosh yo'llar, saroy va ibodatxonalar qurilgan. Shoyi va qog'ozdan tashqari xitoyliklar chinni yasash sirini, taxtachalar yordamida kitob bosishni va poroxni kashf etgan, kompasni takomillashtirgan.",
        "## Davlat imtihonlari",
        "Barcha xitoyliklar qishloq, hunarmandchilik va savdo jamoalariga birlashtirilgan, ularni imperiya amaldorlari boshqargan. Konfutsiy ta'limotiga ko'ra, amaldor bilimli, xushxulq, adolatli va beg'araz bo'lishi kerak edi. Shuning uchun amaldorlar davlat imtihonlari orqali tanlangan: imtihonni har kim topshira olgan, talabgorlar chiroyli iyerogliflar bilan davlat boshqaruvi haqida insho yozib, donishmandlar asarlaridan yoddan aytib berishgan. Ammo xalq \"Davlat boshqarmalari dengizdek chuqur, ulardagi suiiste'mollar osmondek baland\" degan. X–XII asrlarda amaldorlar suiiste'moli va yer tanqisligi tufayli dehqon qo'zg'olonlari boshlandi va zaiflashgan Xitoyni 1279-yilda mo'g'ul hukmdori Xubilay to'liq bosib oldi.",
        "## Uzoq Sharq sivilizatsiyasi",
        "Xitoy qo'shnilari — Koreya, Yaponiya, Vyetnam, Tibetda ilk shahar va davlatlar paydo bo'lib, ular Xitoydan iyeroglif yozuvi, qonunlar va uch ta'limotni o'zlashtirgan. Shu tariqa konfutsiylik, daosiylik va buddaviylik birlashmasiga asoslangan Uzoq Sharq sivilizatsiyasi shakllandi.",
    ],
}

TOPICS = [
    topic(12, "Hindiston – \"ming ajoyibotlar mamlakati\"", TEXT[12], [
        tf("Guptalar sulolasiga Chandragupta asos solgan.", "T", "320–340-yillarda hukmronlik qilgan."),
        tf("Hindistonda kishining jamiyatdagi o'rni mulki bilan belgilangan.", "F", "U kastaga mansubligi bilan belgilangan."),
        tf("Rajputlar o'tochar qurollarni qo'rqoqlar quroli deb hisoblagan.", "T", "Ular qilich, nayza, xanjar bilan jang qilgan."),
        tf("Xarsha Xitoyga elchi yuborgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Hindistonda kohinlar, o'qituvchilar va shifokorlar qaysi tabaqaga kirgan?", ["Brahmanlar", "Kshatriylar", "Vayshilar", "Shudralar"], "Brahmanlar — \"donishmandlar\"."),
        mcq("Guptalar imperiyasini kimlarning hujumlari parchalab yubordi?", ["Eftaliylar", "Arablar", "Mo'g'ullar", "Saljuqiylar"], "VI asrda shimoli-g'arbdan kelgan eftaliylar."),
        mcq("Xarsha qaysi dinni qabul qilgan?", ["Buddaviylik", "Hinduiylik", "Islom", "Konfutsiylik"], "Ajdodlari hinduiy bo'lsa-da, u buddaviylikni qabul qilgan."),
        mcq("Mahmud G'aznaviy Shimoliy Hindistonga necha marta yurish qilgan?", ["17 marta", "7 marta", "3 marta", "53 marta"], "XI asr boshida 17 marta."),
    ], terms=[
        ("Kasta", "kasb, kelib chiqish va dinga ko'ra belgilangan yopiq tabaqa"),
        ("Rajputlar", "\"podsholar o'g'illari\" — hind jangchi zodagonlari"),
        ("Grass", "harbiy xizmat sharti bilan berilgan yer"),
        ("Patta", "amaldorga muddatli berilgan yer"),
        ("Chandallar", "kastalardan tashqaridagi \"hazar qilinganlar\""),
    ], dates=[
        ("IV–V asrlar", "Guptalar imperiyasi gullagan davr"),
        ("VI asr", "eftaliylar hujumi, Guptalar parchalandi"),
        ("606–647-yillar", "Xarsha hukmronligi"),
        ("XIII asr boshi", "Dehli sultonligi tuzildi"),
    ], people=[
        ("Chandragupta", "Guptalar sulolasi asoschisi"),
        ("Xarsha", "Kanauj rojasi, imperiya asoschisi, shoir"),
        ("Syuan Szyan", "VII asrda Hindistonda bo'lgan xitoylik"),
        ("Mahmud G'aznaviy", "Hindistonga 17 marta yurish qilgan hukmdor"),
    ]),

    topic(13, "Xitoy – \"Osmonosti imperiyasi\": yuksalish va tushkunliklar", TEXT[13], [
        tf("Konfutsiylik ta'limoti miloddan avvalgi V asrda qaror topgan.", "T", "Konfutsiy va Lao-szi ta'limotlari."),
        tf("Xitoyda dehqon olgan 80 mu yerni erkin sotishi mumkin edi.", "F", "Yerni sotish mumkin bo'lmagan."),
        tf("Xitoyda amaldorlar davlat imtihonlari orqali tanlangan.", "T", "Imtihonni har kim topshira olgan."),
        tf("Sun sulolasi davrida Xitoy Hindistonni bosib olgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Tan sulolasi qaysi yillarda hukmronlik qilgan?", ["618–907", "589–618", "960–1279", "907–960"], "618–907-yillarda."),
        mcq("Xitoyni 1279-yilda bosib olgan mo'g'ul hukmdori kim?", ["Xubilay", "Chingizxon", "Botuxon", "Xuloku"], "Xubilay."),
        mcq("Quyidagilardan qaysi biri xitoyliklar kashfiyoti emas?", ["Temir plug", "Chinni", "Porox", "Kitob bosish"], "Matnda chinni, porox, kitob bosish, qog'oz va shoyi tilga olinadi."),
        mcq("Davlat chek yer tizimi qaysi podsholikda shakllana boshlagan?", ["Vey", "Suy", "Sun", "Xan"], "Poytaxti Loyan bo'lgan Vey podsholigida."),
    ], terms=[
        ("Osmon o'g'li", "Xitoy imperatorining unvoni"),
        ("Mu", "Xitoy yer o'lchovi, taxminan 6 sotix"),
        ("Davlat chek yer tizimi", "yer imperatorniki bo'lib, dehqonlarga taqsimlangan tartib"),
        ("Davlat imtihonlari", "amaldorlarni tanlash tartibi"),
    ], dates=[
        ("589–618-yillar", "Suy sulolasi"),
        ("618–907-yillar", "Tan sulolasi"),
        ("960–1279-yillar", "Sun sulolasi"),
        ("1279-yil", "Xitoyni mo'g'ullar bosib oldi"),
    ], people=[
        ("Konfutsiy", "axloqiy-siyosiy ta'limot asoschisi"),
        ("Lao-szi", "daosiylik asoschisi"),
        ("Xubilay", "Xitoyni bosib olgan mo'g'ul hukmdori"),
    ]),
]
