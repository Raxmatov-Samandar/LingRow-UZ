"""7-sinf «O'zbekiston tarixi» (2022) — 39–42-mavzular (islom, ta'lim). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "Ma'naviyat va ilm-fan"

TEXT = {
    39: [
        "## Islomning tarqalish omillari",
        "Islomning Turonga kirib kelishi arab istilosi va arablarning ko'p asrlik hukmronligi bilan bog'liq. Turon ikki qismga — Movarounnahr va arablarga bo'ysunmagan Arodi at-turk (\"turklar yerlari\")ga bo'lindi. Abu Muslim qo'zg'oloniga qadar mahalliy hukmdorlar mavqeini saqlab, arablar uchun soliq yig'gan. Islomni qabul qilganlar jamiyatda arablar kabi imtiyozga ega bo'lgan. Abu Hanifaning arab bo'lmagan musulmonlar teng huquqli degan g'oyasi islomning keng tarqalishiga imkon berdi. Hadislarni yig'ishda vatandoshlarimiz Abu Abdulloh Buxoriy, Imom Termiziy, Hakim Termiziy va Imom Dorimiyning xizmati katta bo'ldi.",
        "## Abu Hanifa va mazhablar",
        "Hanafiylik mazhabi asoschisi Imomi A'zam nomi bilan ulug'langan Abu Hanifa No'mon ibn Sobit (699–767) Kufada tug'ilib, Bag'dodda vafot etgan. Mazhab — islomda diniy huquq yo'nalishi; hanafiylik har qanday yangi savolga javob topishga intilgan, Abu Hanifa odamlarga qulaylik yaratish, turmush qurishda teng huquq, yetimlar huquqini himoya qilishni qo'llagan. Hozir Markaziy Osiyo musulmonlarining aksariyati hanafiylikka ergashadi. Molikiylik asoschisi Molik ibn Anas 711-yilda tug'ilgan, shofe'iylik asoschisi Muhammad ibn Idris Shofe'iy (767–804), hanbaliylik asoschisi Ahmad ibn Hanbal (780–855) bo'lgan. Sunniylikdagi to'rt mazhab teng hisoblanadi va hukmlarning yengil yoki qattiqligi bilan farq qiladi.",
        "## Islom — jahon dini",
        "IX–XII asrlarda islom O'rta Osiyo davlatchiligida katta rol o'ynadi, Sharqda keng tarqalib jahon dini darajasiga ko'tarildi. Turon xalqi arab tili va islom ilmlarini chuqur o'rganib, shariat bo'yicha kitoblar yozgan olimlarni yetishtirdi. Buxoroda dastlabki madrasalar VIII–IX asrlardan qurilgan, hatto qonunshunoslar uchun \"Faqihlar madrasasi\" bo'lgan. Shuning uchun Buxoro \"Qubbatul islom\" — \"Islom gumbazi\" nomi bilan shuhrat topdi.",
        "## Moturidiylik va ash'ariylik",
        "VIII–IX asrlarda Qur'on va hadislarni noto'g'ri tushungan toifalar paydo bo'lgach, sunniy olimlar ularga raddiyalar yozdi. Abu Mansur Moturidiy (870–944) moturidiya ta'limotiga asos soldi: u diniy aqida doirasida aql-idrokni ulug'lab, inson o'z xatti-harakatini tanlashda ixtiyorli ekanini ta'kidlagan. Bu ta'limot bugun ham ko'plab mamlakatlarda alohida fan sifatida o'qitiladi; Moturidiy maqbarasi Samarqandda. Abul Hasan Ash'ariy (873–936) asos solgan ash'ariya ta'limoti ham sunniylik aqidasiga mos bo'lib, Iroqda, so'ng saljuqiylar davrida Xurosonda rivojlangan. 2017-yildan Imom Moturidiy majmuasida \"Kalom ilmi maktabi\", Abul Mu'in Nasafiy ziyoratgohida \"Aqoid maktabi\" tashkil etildi.",
        "## Tasavvuf va tariqatlar",
        "Tasavvufning mohiyati nafsni poklash, axloqni sayqallash va ma'naviy kamolotga erishishdir; \"tasavvuf\" va \"so'fiy\" so'zlari arabcha \"suf\" — jun so'zidan kelib chiqqan. Bu maqsadlar uchun tariqatlar (arabcha \"yo'l\") tuzilgan. Eng yirik tariqatlar — Yassaviya, Kubraviya va Naqshbandiya — barchasi ona yurtimizda yuzaga kelgan.",
    ],
    41: [
        "## Ilm haqida",
        "Abu Homid G'azzoliy (1058–1111) \"Hujjatul islom\" nomi bilan mashhur bo'lgan ilohiyotchi va faylasuf edi. U \"Ihyou ulumid-din\" asarida ilm avval sukut, so'ng tinglash, yod olish, unga amal qilish va boshqalarga o'rgatishdan iborat ekanini yozgan; ilmni faqat qalbi ezgu insonlarga o'rgatish kerak, ilm ezgulikka xizmat qilishi lozim, deb hisoblagan.",
        "## Islomgacha bo'lgan ta'lim",
        "Turonda islomgacha ham asrlar davomida shakllangan ta'lim tizimi bo'lgan. S. P. Tolstov Xorazmdagi Jonbosqal'a va Tuproqqal'a ibodatxonalaridan teri va yog'ochga yozilgan 140 ta hujjat hamda 138 ta haykalcha topilganini yozgan. Mug' tog'idan topilgan VIII asrga oid hujjat ipak tolasi aralash qog'ozga Divashtichning quli tomonidan yozilgan — bu qullar ham savodli bo'lganini ko'rsatadi. Akademik A. Sagdullayev sug'd yozuvi qadimgi uyg'ur, mo'g'ul va manjur yozuvlariga asos bo'lganini ta'kidlaydi. Turk xoqoni Istami Vizantiyaga sug'd tilida bitilgan nomani sug'dlik elchi orqali yuborgan. Eftaliylar davrida sug'dcha, xorazmcha, buxorocha, karoshti va eftaliycha yozuvlar bo'lgan.",
        "## Madrasalar",
        "Islom o'rnatilgach, oliy ta'lim muassasalari — madrasalar paydo bo'ldi. Ilk oliy o'quv yurti VIII–IX asrlarda Buxoroda vujudga kelgan, ularning eng mashhuri Farjak madrasasi 937-yilda yonib ketgan. Samarqandda X asrda 17 ta madrasa bo'lgan. \"Madrasa\" nomi qaror topguncha bunday maskanlar \"majlis\" deyilgan, ularda shayx, hakim yoki ustoz deb atalgan olimlar dars bergan. Qutayba ibn Muslim davrida Buxoro hisorida jome masjid va madrasa qurilib, Afshona qishlog'i yerlari talabalarga vaqf qilingan. Madrasalar pul va g'alla bilan ta'minlangan, har birida boshlang'ich maktab bo'lgan.",
        "## Ta'lim tartibi",
        "Boshlang'ich maktabda 6 yoshdan 12 yoshgacha bolalar o'qigan, madrasada esa ta'lim 12–14 yoshdan boshlangan. Ta'lim asosan bepul bo'lgan, nizomiya madrasalarida talabalarga stipendiya berilgan. IX asr boshida Balxda 400 ta madrasa va 900 ta maktab bo'lgan. Darslik ma'lumotiga ko'ra, xorazmshoh Anushtegin davrida jami 4440 ta, birgina Gurganchda 700 ta madrasa bo'lgan. Sayyoh Istaxriy (850–934) \"Kitob masolik va-l-mamolik\" asarida Bag'dodda xorazmlik shogirdi bo'lmagan olim yo'qligini yozgan. Turon Uyg'onish davri matematika, astronomiya, fizika, kimyo, geodeziya, farmakologiya, tibbiyot, tarix, falsafa va adabiyotning rivojida namoyon bo'ldi. Kaykovus \"Qobusnoma\"da tabiblik, muhandislik, binokorlik kabi har bir kasbning o'z qoida va tartibini bilish zarurligini uqtiradi.",
    ],
}

TOPICS = [
    topic(39, "Mintaqada Islom dinining yoyilishi", TEXT[39], [
        tf("Buxoro \"Qubbatul islom\" nomi bilan shuhrat topgan.", "T", "\"Islom gumbazi\"."),
        tf("Abu Hanifa Samarqandda tug'ilgan.", "F", "U Kufada tug'ilgan."),
        tf("Yassaviya, Kubraviya va Naqshbandiya tariqatlari yurtimizda yuzaga kelgan.", "T", "Shunday."),
        tf("Imom Moturidiy 100 dan ortiq kitob yozgan.", "N", "Uning asarlari soni aytilmagan."),
        mcq("Moturidiya ta'limotiga kim asos solgan?", ["Abu Mansur Moturidiy", "Abul Hasan Ash'ariy", "Ahmad ibn Hanbal", "Imom Shofe'iy"], "Abu Mansur Moturidiy (870–944)."),
        mcq("Markaziy Osiyo musulmonlarining aksariyati qaysi mazhabga ergashadi?", ["Hanafiylik", "Molikiylik", "Shofe'iylik", "Hanbaliylik"], "Hanafiylik."),
        mcq("\"Tariqat\" so'zi arabchada nimani anglatadi?", ["Yo'l", "Jun", "Ilm", "Ta'limot"], "\"Yo'l\"."),
        mcq("Ash'ariya ta'limotiga kim asos solgan?", ["Abul Hasan Ash'ariy", "Abu Hanifa", "Imom Termiziy", "Hakim Termiziy"], "Abul Hasan Ash'ariy (873–936)."),
    ], terms=[
        ("Mazhab", "islomda diniy huquq yo'nalishi"),
        ("Ijmo", "ulamolarning bir ovozdan qabul qilgan qarori"),
        ("Tasavvuf", "nafsni poklash va ma'naviy kamolot ta'limoti"),
        ("Tariqat", "tasavvuf maktabi, \"yo'l\""),
        ("Kunya", "\"Abu\" bilan boshlanuvchi ism qismi"),
    ], dates=[
        ("699–767", "Abu Hanifa"),
        ("870–944", "Abu Mansur Moturidiy"),
        ("2017-yil", "\"Kalom ilmi maktabi\" va \"Aqoid maktabi\" tashkil etildi"),
    ], people=[
        ("Abu Hanifa", "hanafiylik mazhabi asoschisi"),
        ("Abu Mansur Moturidiy", "moturidiya ta'limoti asoschisi"),
        ("Abul Hasan Ash'ariy", "ash'ariya ta'limoti asoschisi"),
        ("Imom Buxoriy", "muhaddis"),
    ]),

    topic(41, "Ta'lim", TEXT[41], [
        tf("Turonda islomgacha ham ta'lim tizimi bo'lgan.", "T", "Shunday."),
        tf("Farjak madrasasi Samarqandda joylashgan.", "F", "Farjak madrasasi Buxoroda bo'lgan va 937-yilda yonib ketgan."),
        tf("Nizomiya madrasalarida talabalarga stipendiya berilgan.", "T", "Shunday."),
        tf("Farjak madrasasida 500 talaba o'qigan.", "N", "Talabalar soni aytilmagan."),
        mcq("G'azzoliy qanday nom bilan mashhur bo'lgan?", ["Hujjatul islom", "Imomi A'zam", "Qubbatul islom", "Shayx ul-islom"], "\"Hujjatul islom\"."),
        mcq("Samarqandda X asrda nechta madrasa bo'lgan?", ["17", "400", "700", "4440"], "17 ta."),
        mcq("Boshlang'ich maktabda necha yoshli bolalar o'qigan?", ["6–12 yosh", "3–6 yosh", "12–18 yosh", "10–16 yosh"], "6 yoshdan 12 yoshgacha."),
        mcq("Mug' tog'idan topilgan hujjatni kim yozgan?", ["Divashtichning quli", "Qutayba", "Istaxriy", "Tolstov"], "Divashtichning quli."),
    ], terms=[
        ("Madrasa", "musulmonlarning o'rta va oliy o'quv yurti"),
        ("Majlis", "madrasa nomi qaror topgunga qadar oliy ta'lim maskani"),
        ("Vaqf", "diniy-ma'rifiy maqsadlarga berilgan mulk"),
    ], dates=[
        ("VIII–IX asrlar", "Buxoroda ilk madrasalar"),
        ("937-yil", "Farjak madrasasi yonib ketdi"),
        ("1058–1111", "Abu Homid G'azzoliy"),
    ], people=[
        ("Abu Homid G'azzoliy", "ilohiyotchi va faylasuf"),
        ("S. P. Tolstov", "Xorazmni o'rgangan arxeolog"),
        ("Istaxriy", "sayyoh, \"Kitob masolik va-l-mamolik\" muallifi"),
        ("Kaykovus", "\"Qobusnoma\" muallifi"),
    ]),
]
