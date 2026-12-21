"""9-sinf «O'zbekiston tarixi» (2024, yangi nashr) — II bob, 10–13-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Boburiylar Balxdan 1647-yilda ketgan; darslikdagi «1648-yil, 200 ming kishilik qo'shin» berilmadi.
- Sherdor (1619–1636) va Tillakori (1646–1660) qurilish yillari qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "Mamlakatimiz tarixida ashtarxoniylar va mang'itlar sulolasi"

TEXT = {
    10: [
        "## Sulolaning kelib chiqishi",
        "1556-yilda Ashtarxon xonligi Rossiya tomonidan bosib olingach, Yor Muhammadxon Buxoroga ko'chib keldi. Shayboniy Iskandarxon qizi Zuhrabonuni uning o'g'li Joni Muhammadga berdi. Bu nikohdan Din Muhammad, Boqi Muhammad va Vali Muhammad tug'ildi.",
        "## Hokimiyat almashuvi",
        "So'nggi shayboniy Pir Muhammadxon II ashtarxoniylar bilan jangda halok bo'ldi. 1601-yilda taxtni Boqi Muhammadxon egalladi. U ajralib ketgan Balx, Marv, Badaxshonni qaytarish uchun kurashdi, safaviylar va qozoq xonlariga qarshi turdi. Undan keyin Vali Muhammadxon olti yil hukmronlik qildi.",
        "## Imomqulixon",
        "Vali Muhammad Eron shohi Abbos bilan murosa qilgani amaldorlarni norozi etdi. 1611-yilda taxtga Samarqand hokimi Imomquli chiqarildi. U davlatni o'ttiz yildan ortiq boshqardi, o'zaro urushlarni jilovladi va chegaralarni mustahkamladi. Eng yirik tayanchi Yalangto'sh Bahodir edi — u 1626-yildan Samarqandni idora qilgan.",
        "## Ichki nizolar",
        "1642-yilda taxtga kelgan Nadr Muhammadxon zodagonlarning mulkini tortib olib, viloyatlarni qarindoshlariga bo'lib berdi. Norozi amirlar 1645-yilda uning o'g'li Abdulazizni xon deb e'lon qildi. Keyingi xonlar davrida Toshkent, Balx, Hisor kabi viloyatlar deyarli mustaqil bo'lib oldi.",
        "## Nodirshoh bosqini",
        "1740-yilda Eron shohi Nodirshoh Buxoroga yurish qildi. Abulfayzxon jangsiz taslim bo'ldi va faqat nomigagina xon bo'lib qoldi. Shartnomaga ko'ra, Buxoro ko'p miqdorda g'alla va o'n ming kishilik qo'shin berdi. Qo'shinga Muhammad Hakimbiyning o'g'li Muhammad Rahim boshchilik qildi.",
    ],
    11: [
        "## Boshqaruv tizimi",
        "Ashtarxoniylar boshqaruvi shayboniylarnikidan kam farq qilgan. Dargoh asosiy idora bo'lib qoldi. Naqib, otaliq, parvonachi, dodxoh, devonbegi kabi mansablar saqlandi. Otaliq va qushbegining mavqeyi oshdi: qushbegi xon yorlig'isiz ham mansab berishi va yozma ko'rsatma chiqarishi mumkin edi. Chuhra oqosi xonning shaxsiy soqchilariga boshliq bo'lgan.",
        "## Eron va Usmoniylar",
        "Xuroson masalasi bu davrda ham hal bo'lmadi, Balxning janubiy chegaralarini himoya qilish muhim vazifa edi. Usmoniylar xavfi kuchayganda safaviylar Buxoroga do'stlik elchilarini yuborgan. 1691-yilda usmoniy sulton Ahmad II elchisi Mustafo Subhonqulixonga Eronga qarshi birga kurashishni taklif qildi.",
        "## Hindiston",
        "Imomqulixon Jahongirshoh huzuriga elchi yubordi va u hurmat bilan qabul qilindi. 1657-yilda Abdulazizxon naqshbandiya tariqati vakilini elchi qilib jo'natdi. Hindistondan Yakkatozxon elchiligi keldi. Ikki tomon safaviylarga qarshi birga kurashish rejalarini muhokama qilgan.",
        "## Rossiya bilan aloqalar",
        "1671-yilda Moskvaga Mulla Farrux elchiligi bordi. Rossiya buxorolik savdogarlarga metall va metall buyumlarni olib chiqishni taqiqladi, chunki u qurol tayyorlashda kerak edi. Buxoroga Ivan Xoxlov, aka-uka Pazuxinlar va boshqa rus elchilari keldi. Ular yo'llar, aholi va shaharlar haqida ma'lumot ham to'plagan.",
        "## Florio Beneveni",
        "Pyotr I ning elchisi Florio Beneveni 1721–1725-yillarda Buxoroda bo'ldi. Unga harbiy ittifoq taklif qilish, xonga rus soldatlaridan gvardiya tavsiya etish, Buxoro oltini va qo'shni davlatlar qo'shini haqida ma'lumot yig'ish topshirilgan edi.",
    ],
    12: [
        "## Dehqonchilik va chorvachilik",
        "Bug'doyning yigirmadan ortiq navi, sholi, g'o'za, arpa, tariq, kunjut, zig'ir, sabzavot va bo'yoq o'simliklari ekilgan. Bog'dorchilik va pillachilik ham rivojlandi. Chorva boylik belgisi edi: Nadr Muhammadxonning 8 ming oti va 80 ming qorako'l qo'yi bo'lgan.",
        "## Yer munosabatlari",
        "Davlat yerlari ko'paydi. Ular amaldor va dindorlarga xizmati uchun suyurg'ol, iqto yoki tanho tarzida berilgan. Yeri yo'q aholi esa yerni ijaraga olib ekkan. \"Buxoro yer hujjatlari\" to'plami vaqf va xususiy yer masalalari qanday hal qilinganini ko'rsatadi.",
        "## Hunarmandchilik",
        "To'qimachilik, duradgorlik, temirchilik, kulolchilik, zargarlik va qurolsozlik asosiy sohalar bo'lib qoldi. Mahsulotlar ichki bozorda ham, qo'shni mamlakatlarda ham sotilgan.",
        "## 1708-yilgi pul islohoti",
        "XVII asr ikkinchi yarmidan tangadagi kumush asta-sekin kamaytirildi, siyosiy beqarorlik xazinani bo'shatib qo'ydi. 1708-yilda Ubaydullaxon tarkibida bor-yo'g'i 9 foiz kumush bo'lgan yangi tanga chiqarib, uni 35 foiz kumushli eski tangaga teng deb e'lon qildi. Savdogar va hunarmandlar norozi bo'lib qo'zg'olon ko'tardi, u shafqatsiz bostirildi. XVIII asrda oltin ashrafiy muntazam zarb etildi, bittasi 50–80 kumush tangaga teng edi.",
        "## Soliqlar va zaiflashuv",
        "Aholi xiroj, ushr, tanob puli, alaf puli va zakot to'lagan, mehnat majburiyatlarini ham bajargan. Tarixchilar Imomqulixonni adolatli hukmdor sifatida ta'riflaydi. Keyinchalik esa markaziy hokimiyat zaiflashdi, mamlakat Yevropadagi fan va harbiy texnika yangiliklaridan uzilib qoldi.",
    ],
    13: [
        "## Samarqand me'morchiligi",
        "Yalangto'sh Bahodir Registon maydonida ikki madrasa qurdirdi: Sherdor (1619–1636) va Tillakori (1646–1660). Ulug'bek madrasasi bilan birga ular hozirgi mashhur ansamblni tashkil etadi.",
        "## Buxoro me'morchiligi",
        "Vazir Nodir devonbegi mablag'iga madrasa, xonaqoh va hovuzdan iborat ansambl qurildi. Abdulazizxon madrasasi 1652-yilda Ulug'bek madrasasi qarshisida barpo etildi, naqshlarida semurg' va ajdarlar tasvirlangan. Jo'ybori Kalon madrasasining kutubxonasida 8 ming jilddan ortiq kitob saqlangan.",
        "## Tibbiyot",
        "Subhonqulixon 1682-yilda Buxoro arki yonida Dor ush-shifo — shifoxona qurdirdi. U madrasa vazifasini ham bajargan: talabalar tabobat va ilohiyotni o'rgangan. Xonning o'zi \"Ihyo at-tibbi Subhoniy\" asarini yozgan, uning qo'lyozmasi Budapeshtda saqlanadi. Yozgi ich ketishning oldini olish uchun u nonga kunjut sepishni buyurgan.",
        "## Adabiyot va tarix",
        "Bu davrda Sayido Nasafiy, Turobiy, So'fi Olloyor, Mashrab ijod qildi. Subhonqulixon \"Nishoniy\" taxallusi bilan she'r yozgan. Mahmud ibn Valining \"Bahr ul-asror\", Muhammad Yusuf Munshiyning \"Muqimxon tarixi\", Mir Muhammad Amin Buxoriyning \"Ubaydullanoma\" asarlari muhim tarixiy manbalardir.",
        "## Kitob san'ati",
        "Abdulazizxon mohir xattot edi. Buxoro miniatyura maktabida Muhammad Sharif, Muhammad Murod Samarqandiy va boshqalar ishladi. Muhammad Murod \"Shohnoma\" qo'lyozmasiga 115 ta miniatyura chizgan. Hind va Buxoro musavvirlari bir-birining uslubini boyitdi. Miniatyuralar hozir Parij, Dublin va Vashingtonda ham saqlanadi.",
    ],
}

TOPICS = [
    topic(10, "Ashtarxoniylarning hukmronlik davri", TEXT[10], [
        tf("Ashtarxoniylar shayboniylar bilan nikoh orqali qarindosh bo'lgan.", "T", "Joni Muhammad Iskandarxonning qizi Zuhrabonuga uylangan."),
        tf("Imomqulixon atigi uch yil hukmronlik qilgan.", "F", "U o'ttiz yildan ortiq — 1611–1642-yillarda boshqargan."),
        tf("1740-yilda Abulfayzxon Nodirshohga jangsiz taslim bo'lgan.", "T", "Undan keyin nomigagina xon bo'lib qolgan."),
        tf("Zuhrabonu Samarqandda tug'ilgan.", "N", "Uning tug'ilgan joyi matnda aytilmagan."),
        mcq("Ashtarxoniylardan birinchi bo'lib taxtga kim chiqdi?", ["Boqi Muhammadxon", "Nadr Muhammadxon", "Abdulazizxon", "Imomqulixon"], "Bu 1601-yilda bo'lgan."),
        mcq("Yalangto'sh Bahodir qaysi shaharni boshqargan?", ["Samarqandni", "Toshkentni", "Marvni", "Xo'jandni"], "U 1626-yildan Samarqandni idora qilgan."),
        mcq("Vali Muhammadxondan amaldorlar nega norozi bo'ldi?", ["Safaviylar bilan murosa qilgani uchun", "Poytaxtni ko'chirgani uchun", "Pul islohoti uchun", "Hajga ketgani uchun"], "Shundan keyin taxtga Imomquli chiqarildi."),
        mcq("1645-yilda amirlar kimni xon deb e'lon qildi?", ["Abdulazizni", "Subhonqulini", "Ubaydullani", "Yalangto'shni"], "U Nadr Muhammadxonning o'g'li edi."),
    ], terms=[("Ashtarxoniylar", "1601-yildan Buxoro xonligini boshqargan sulola")],
       dates=[("1601-yil", "ashtarxoniylar hokimiyatga keldi"), ("1611–1642", "Imomqulixon hukmronligi"), ("1740-yil", "Nodirshohning Buxoroga yurishi")],
       people=[("Boqi Muhammadxon", "ashtarxoniylardan birinchi xon"), ("Imomqulixon", "sulolaning eng uzoq hukm surgan xonlaridan"), ("Yalangto'sh Bahodir", "davlat va harbiy arbob"), ("Nodirshoh", "Eron shohi")]),
    topic(11, "Ashtarxoniylar davrida davlat boshqaruvi va tashqi siyosat", TEXT[11], [
        tf("Bu davrda qushbegi va otaliqning mavqeyi oshgan.", "T", "Qushbegi xon yorlig'isiz ham ko'rsatma bera olgan."),
        tf("Rossiya buxorolik savdogarlarga metallni erkin sotgan.", "F", "Metall va undan yasalgan buyumlarni olib chiqish taqiqlangan."),
        tf("Florio Beneveni Pyotr I ning elchisi bo'lgan.", "T", "U Buxoroda 1721–1725-yillarda bo'lgan."),
        tf("Mulla Farrux Moskvada kasal bo'lib qolgan.", "N", "Matnda bu haqda ma'lumot yo'q."),
        mcq("Usmoniy elchi Mustafo nimani taklif qildi?", ["Eronga qarshi birga kurashishni", "Rossiya bilan savdoni to'xtatishni", "Hindistonga yurishni", "Yangi madrasa qurishni"], "Elchi 1691-yilda Subhonqulixon saroyiga kelgan."),
        mcq("Xonning shaxsiy soqchilariga kim boshliq bo'lgan?", ["Chuhra oqosi", "Dodxoh", "Naqib", "Munshiy"], "Bu lavozimga xonning ishonchli kishisi tayinlangan."),
        mcq("Imomqulixon Hindistonda qaysi hukmdorga elchi yubordi?", ["Jahongirshohga", "Boburga", "Humoyunga", "Akbarshohga"], "Jahongir Akbarshohning o'g'li edi."),
        mcq("Beneveniga berilgan topshiriqlardan biri qaysi?", ["Buxoro oltini haqida ma'lumot yig'ish", "Buxoroda zavod qurish", "Xonni Moskvaga olib borish", "Soliqlarni yig'ish"], "U harbiy ittifoq ham taklif qilishi kerak edi."),
    ], terms=[("Chuhra oqosi", "xonning shaxsiy soqchilari boshlig'i"), ("Gvardiya", "hukmdorning saralangan qo'shini")],
       dates=[("1671-yil", "Mulla Farrux elchiligi"), ("1691-yil", "usmoniy elchi Buxoroda"), ("1721–1725", "F. Benevenining Buxorodagi faoliyati")],
       people=[("Florio Beneveni", "Pyotr I ning elchisi"), ("Mulla Farrux", "Moskvaga borgan Buxoro elchisi"), ("Subhonqulixon", "ashtarxoniy xon (1681–1702)")]),
    topic(12, "Ashtarxoniylar davrida ijtimoiy-iqtisodiy hayot", TEXT[12], [
        tf("Bug'doyning yigirmadan ortiq navi ekilgan.", "T", "Dehqonchilik iqtisodiyotning asosi edi."),
        tf("1708-yilgi yangi tangada kumush eskisidan ko'p bo'lgan.", "F", "Yangi tangada 9, eskisida 35 foiz kumush bo'lgan."),
        tf("Pul islohoti qo'zg'olonga sabab bo'lgan.", "T", "Savdogar va hunarmandlar norozi bo'lgan."),
        tf("Qo'zg'olonda besh ming kishi qatnashgan.", "N", "Qatnashchilar soni matnda yo'q."),
        mcq("1708-yilgi pul islohotini kim o'tkazdi?", ["Ubaydullaxon", "Imomqulixon", "Abulfayzxon", "Abdulazizxon"], "Maqsad — bo'shab qolgan xazinani to'ldirish edi."),
        mcq("\"Buxoro yer hujjatlari\" nima haqida?", ["Yer va vaqf munosabatlari", "Harbiy yurishlar", "Elchilar qabuli", "Hunarmandlar mahsuloti"], "Bu yer huquqiga oid muhim manba."),
        mcq("Bir oltin ashrafiy nechta kumush tangaga teng bo'lgan?", ["50–80 ta", "5–10 ta", "20–21 ta", "100–150 ta"], "XVIII asrda oltin tanga muntazam zarb etilgan."),
        mcq("Yeri yo'q aholi qanday kun ko'rgan?", ["Yerni ijaraga olib", "Faqat savdo qilib", "Qo'shinda xizmat qilib", "Boshqa davlatga ko'chib"], "Davlat yerlari esa amaldorlarga berilgan."),
    ], terms=[("Suyurg'ol", "xizmati uchun beriladigan yer-mulk"), ("Tanho", "amaldor yoki harbiyga xizmati evaziga berilgan yer daromadi"), ("Vaqf", "diniy va xayriya muassasalariga ajratilgan mulk")],
       dates=[("1708-yil", "Ubaydullaxonning pul islohoti")],
       people=[("Ubaydullaxon II", "ashtarxoniy xon (1702–1711)"), ("Nadr Muhammadxon", "katta chorva egasi bo'lgan xon")]),
    topic(13, "Ashtarxoniylar davrida me'morchilik va ta'lim", TEXT[13], [
        tf("Sherdor va Tillakori madrasalarini Yalangto'sh Bahodir qurdirgan.", "T", "Ular Registon maydonida joylashgan."),
        tf("Dor ush-shifoda faqat davolashgan, dars berilmagan.", "F", "U madrasa vazifasini ham bajargan."),
        tf("Subhonqulixon tibbiyotga oid asar yozgan.", "T", "Asari — \"Ihyo at-tibbi Subhoniy\"."),
        tf("Nodir devonbegi she'r ham yozgan.", "N", "Matnda bu haqda aytilmagan."),
        mcq("Abdulazizxon madrasasi qachon qurilgan?", ["1652-yilda", "1601-yilda", "1682-yilda", "1740-yilda"], "U Buxorodagi Ulug'bek madrasasi qarshisida joylashgan."),
        mcq("Subhonqulixon nonga kunjut sepishni nega buyurgan?", ["Yozgi kasallikning oldini olish uchun", "Non narxini oshirish uchun", "Bayram munosabati bilan", "Savdogarlar iltimosi bilan"], "Kunjut shifobaxsh deb bilingan."),
        mcq("\"Shohnoma\"ga 115 ta miniatyura ishlagan musavvir kim?", ["Muhammad Murod Samarqandiy", "Kamoliddin Behzod", "Sayido Nasafiy", "Mahmud ibn Vali"], "U Buxoro miniatyura maktabi vakili."),
        mcq("\"Muqimxon tarixi\" muallifi kim?", ["Muhammad Yusuf Munshiy", "Mashrab", "So'fi Olloyor", "Hofiz Tanish Buxoriy"], "Bu ashtarxoniylar davri tarixiy asari."),
    ], terms=[("Dor ush-shifo", "shifoxona"), ("Xonaqoh", "darveshlar yashaydigan va ibodat qiladigan bino"), ("Islimiy naqsh", "o'simliksimon naqsh")],
       dates=[("1619–1636", "Sherdor madrasasi qurilishi"), ("1646–1660", "Tillakori madrasasi qurilishi"), ("1682-yil", "Dor ush-shifo qurildi")],
       people=[("Nodir devonbegi", "vazir, Buxorodagi ansambl homiysi"), ("Subhonqulixon", "xon, tibbiyotga oid asar muallifi"), ("Muhammad Murod Samarqandiy", "miniatyurachi musavvir")]),
]
