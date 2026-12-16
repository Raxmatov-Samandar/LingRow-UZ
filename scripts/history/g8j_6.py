"""8-sinf «Jahon tarixi» (2024) — 17–18-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Mali VIII asrda emas, XIII asrda Sundiata Keyta davrida kuchli davlatga aylangan; poytaxti Niani.
- Ganaga 1076-yilgi yurishni Marokash "sultoni" emas, murobitlar (almoravidlar) amiri Abu Bakr qilgan; Gananing
  bosib olinishi tarixchilar orasida bahsli — ehtiyotkor berildi. "24 o'lka" raqami tushirildi.
- Buyuk Zimbabve shahri XI–XV asrlarda gullagan; Monomotapa (Mutapa) davlati XV asrda undan keyin paydo bo'lgan.
  Mutapa shona davlati edi, u "shonalar tomonidan" emas, portugallar aralashuvi va Rozvi davlati tufayli zaiflashgan.
- Missisipi madaniyatida temir qurollar bo'lmagan (tosh va chig'anoq chopqilar). Atsteklar mustaqilligi 1428-yil.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Osiyo, Afrika va Amerika xalqlari"

TEXT = {
    17: [
        "## Qit'a va xalqlar",
        "Afrika kattaligi va aholisi bo'yicha dunyoda ikkinchi qit'a. Unumdor Nil vodiysida eng qadimgi sivilizatsiyalardan biri tug'ilgan. G'arbiy Afrika unumdor yerlar, oltin va temirga boy edi. Xo'jalik xilma-xil bo'lgan: shimoli-sharqdagi nilot qabilalari chorvachilik, Sahroyi Kabir janubidagi berberlar ko'chmanchilik, Markaziy va Janubiy Afrikadagi bantu xalqlari dehqonchilik, metall, sopol va to'qimachilik bilan shug'ullangan, janubdagi bushmenlar esa ovchilik va terimchilik bilan yashagan.",
        "## Misr mamluklari",
        "Salibchilarga qarshi kurashgan Salohiddin Ayyubiy XII asrda Ayyubiylar sulolasini tuzdi. Ayyubiylar turkiy va kavkazlik qul-o'smirlardan tarbiyalangan mamluk jangchilarni xizmatga oldi. Kuchayib ketgan mamluklar 1250-yilda hokimiyatni egalladi. 1260-yilda Sayfiddin Qutuz boshchiligida ular Ayn Jolutda mo'g'ullarni to'xtatdi, keyin salibchilarni Falastindan haydadi. Makka va Madinaning himoyachisi bo'lgan Mamluklar davlati 1517-yilgacha mavjud bo'ldi.",
        "## G'arbiy Sudan: Gana, Mali, Songay",
        "Arablar Sahroyi Kabir janubini \"Sudan\" — qora tanlilar mamlakati deb atagan. Ular sahro orqali karvon yo'llari ochib, tuzni oltinga ayirboshlardi; G'arbiy Sudandan oltin, fil suyagi va qimmatbaho buyumlar olib ketilardi. Savdodan boyigan qabila boshliqlari hukmdorga aylanib, davlatlar paydo bo'ldi. Gana oltin savdosini nazorat qilib, karvonlardan boj olardi, hukmdori \"oltin egasi\" deb atalgan. 1076-yilda murobitlar Ganaga yurish qildi; uzoq urushlar va oltin konlarining kamayishi uni zaiflashtirdi. XIII asrda Sundiata Keyta Malini kuchaytirib, Gana yerlari va oltinga boy Bambukni egalladi. Mansa Muso (1312–1337) davrida Mali eng qudratli bo'lib, Timbuktu, Gao, Jenne savdo va ilm markazlariga aylandi. XV asrda Mali zaiflashdi va Songay davlati ko'tarildi: Sunni Ali va Askiya Muhammad I davrida u Mali yerlarini qo'shib oldi, ammo 1591-yilda Marokash qo'shinlaridan yengildi.",
        "## Janubiy Afrika va qoloqlik sabablari",
        "Zambezi va Limpopo oralig'ida toshdan qurilgan Buyuk Zimbabve shahri XI–XV asrlarda oltin savdosi markazi bo'lib, unda 10–15 mingga yaqin aholi yashagan. XV asrda shona xalqining Monomotapa (Mutapa) davlati kuchaydi; u oltin qazib olish va savdodan boyidi, hukmdori lashkarboshi va oliy ruhoniy ham edi. Afrikaning taraqqiyotda orqada qolishining asosiy sabablari: qit'aning okeanlar va Sahroyi Kabir bilan boshqa sivilizatsiyalardan ajralib qolgani, shu bois Yevropa va Osiyodagi ixtirolar — yozuv, temirchilik usullari, qog'oz, porox kech yetib kelgani; issiq iqlimda oziq-ovqat mo'l bo'lgani uchun dehqonchilikka o'tishning kechikishi; tabiiy boyliklarni qayta ishlash usullarining sustligi; qabila va davlatlar o'rtasidagi tinimsiz urushlar.",
    ],
    18: [
        "## Shimoliy Amerika xalqlari",
        "Amerika qit'asining tub aholisi Osiyodan ko'chib kelgan va mongoloid irqiga yaqin belgilarga ega. Kolumb bu yerni Hindiston deb o'ylagani uchun ularni hindular deb atagan; \"qizil tanlilar\" iborasi jangchilarning badanini qizil bo'yoq bilan bo'yash odatidan chiqqan. Shimoliy Amerika xalqlarining ko'pchiligi ovchilik, terimchilik va baliqchilik bilan yashab, urug'-qabila tuzumida qolgan va yirik davlat tuzmagan. Uchta madaniy markaz ajralib turadi: janubi-g'arbdagi pueblo va pima qabilalari sug'orma dehqonchilik qilib, tosh va xom g'ishtdan ko'p qavatli uylar qurgan, paxtadan gazlama to'qigan; Missisipi havzasidagi krik, chiroki, natchez kabi qabilalar o'troq dehqonchilik qilib, tepaliklar ustida ibodatxonalar qurgan; Buyuk ko'llar atrofidagi irokezlar o'rmonni kuydirib ekin ekkan, 20 tagacha oila sig'adigan uzun uylarda yashagan va Besh qabila ittifoqi — Irokezlar ligasini tuzgan.",
        "## Kaliforniya hindulari, eskimoslar, aleutlar",
        "Kaliforniya hindulari dehqonchilikni bilmay, o'q-yoy bilan ov qilgan, baliq tutgan, yengil chaylalarda yashagan. Grenlandiyadan Alyaska va Chukotkagacha bo'lgan sovuq hududlarda eskimoslar kit, morj, tyulen va oq ayiq ovlagan: go'shti va yog'ini yeb, terisidan kiyim va qayiq, suyagidan asbob yasagan, yog' bilan uyini isitib yoritgan. Aleut orollari va Alyaska sohilidagi aleutlar ov, baliqchilik bilan shug'ullangan va suv o'tkazmaydigan kiyimlari bilan mashhur bo'lgan.",
        "## Mayyalar",
        "Mayyalar hozirgi Meksika (Yukatan), Gvatemala, Beliz hududida mustaqil shahar-davlatlar tuzgan — shuning uchun ularni \"Yangi dunyo yunonlari\" ham deyishadi. Tikal, Kopan, Chichen-Itsa, Uxmal, Mayyapan kabi yuzdan ortiq shaharlari bo'lgan; XIII asrdan Mayyapan Yukatanning asosiy markaziga aylandi. Shahar-davlatni cheklanmagan hokimiyatli hukmdor boshqarib, oliy kohin uning bosh maslahatchisi edi. Mayyalar o'rmonni tosh bolta bilan kesib, kuydirib ekin ekkan, kakaoni birinchilardan o'stirgan; kakao donlari pul vazifasini o'tagan. Ularning iyeroglif yozuvi va kalendari bo'lgan. Ispanlar 1520-yillardan Yukatanni bosib ola boshlab, so'nggi mayya shahrini faqat 1697-yilda egalladi.",
        "## Atsteklar va inklar",
        "Atsteklar Mexiko vodiysidagi Teskoko ko'li orollariga joylashib, 1325-yilda Tenochtitlanga asos soldi. Avval ular kuchli tepaneklarga tobe bo'lib, yollanma askar sifatida xizmat qilgan. 1376-yilda birinchi tlatoani (oliy hukmdor) saylandi. Teskoko va Tlakopan bilan ittifoq tuzgan atsteklar 1428-yilda tepaneklarni yengib, vodiyning eng kuchli davlatiga aylandi. Montezuma I to'g'onlar, saroylar qurdirib, Buyuk ibodatxonani qayta tikladi. Atsteklarda martaba asir olingan dushmanlar soniga bog'liq edi. 1521-yilda Ernan Kortes boshchiligidagi ispan konkistadorlari Tenochtitlanni egallab, Montezuma II davlatini tugatdi. Janubiy Amerikadagi eng yirik davlat — Inklar imperiyasining markazi Kusko edi. XV asrda Pachakutek davrida inklar ko'plab qabilalarni bo'ysundirib, Kolumbiyadan Chiligacha cho'zilgan to'rt viloyatli imperiya tuzdi. Oliy Inka barcha hokimiyatni qo'lida tutgan, bo'ysundirilganlar kechua tilini o'rganishi kerak edi. Inklar tog' yonbag'irlarida sug'orish tizimlari qurib, 40 ga yaqin ekin, jumladan, kartoshkaning ko'p navlarini o'stirgan. Taxt uchun kurash imperiyani zaiflashtirdi; 1532-yilda ispanlar Oliy Inkani asir oldi, 1572-yilda so'nggi inka hukmdori qatl etildi.",
    ],
}

TOPICS = [
    topic(17, "O'rta asrlarda Afrika", TEXT[17], [
        tf("Mamluklar 1250-yilda Misrda hokimiyatni egallagan.", "T", "Ayyubiylarni ag'darib."),
        tf("Mansa Muso davrida Mali eng qudratli bo'lgan.", "T", "1312–1337-yillarda."),
        tf("G'arbiy Sudanga arab savdogarlari oltin olib kelib, tuz sotib olgan.", "F", "Ular tuz olib kelib, oltin sotib olgan."),
        tf("Afrika sivilizatsiyalari Yevropa ixtirolaridan juda erta foydalangan.", "F", "Qit'aning ajralib qolgani tufayli ular kech yetib kelgan."),
        mcq("1260-yilda mo'g'ullarni to'xtatgan mamluk sarkardasi kim?", ["Sayfiddin Qutuz", "Salohiddin Ayyubiy", "Sundiata Keyta", "Sunni Ali"], "Ayn Jolut jangida."),
        mcq("Malining kuchayishini boshlagan hukmdor kim?", ["Sundiata Keyta", "Mansa Muso", "Askiya Muhammad", "Abu Bakr"], "XIII asrda."),
        mcq("Mali hukmdorlarining unvoni qanday?", ["Mansa", "Sulton", "Inka", "Tlatoani"], "Siyosiy va diniy oliy unvon."),
        mcq("Janubiy Afrikadagi toshdan qurilgan mashhur shahar qaysi?", ["Buyuk Zimbabve", "Timbuktu", "Gao", "Jenne"], "Oltin savdosi markazi."),
    ], terms=[
        ("Mamluk", "qul-o'smirlardan tarbiyalangan jangchi"),
        ("Mansa", "Mali hukmdori unvoni"),
        ("Sudan", "arabcha \"qora tanlilar mamlakati\""),
    ], dates=[
        ("1250-yil", "Mamluklar davlati"),
        ("1260-yil", "Ayn Jolut jangi"),
        ("1312–1337-yillar", "Mansa Muso"),
        ("1591-yil", "Songay yengildi"),
    ], people=[
        ("Salohiddin Ayyubiy", "Ayyubiylar asoschisi"),
        ("Sundiata Keyta", "Mali hukmdori"),
        ("Mansa Muso", "Mali hukmdori"),
    ]),

    topic(18, "O'rta asrlarda Amerika xalqlari", TEXT[18], [
        tf("Tenochtitlanga 1325-yilda asos solingan.", "T", "Teskoko ko'li orollarida."),
        tf("Inklar imperiyasining markazi Kusko bo'lgan.", "T", "Quyosh shahri."),
        tf("Shimoliy Amerika hindulari yirik imperiyalar tuzgan.", "F", "Ular asosan urug'-qabila tuzumida qolgan."),
        tf("Mayyalar yagona markazlashgan imperiya bo'lgan.", "F", "Ular mustaqil shahar-davlatlar tuzgan."),
        mcq("Atsteklar davlatini tugatgan konkistador kim?", ["Ernan Kortes", "Fransisko Pisarro", "Kolumb", "Vasko da Gama"], "1521-yilda."),
        mcq("Mayyalarda pul vazifasini nima bajargan?", ["Kakao donlari", "Oltin tangalar", "Tuz", "Chig'anoqlar"], "Loviya ham ishlatilgan."),
        mcq("Inklar imperiyasini kengaytirgan hukmdor kim?", ["Pachakutek", "Montezuma II", "Kortes", "Atauallpa"], "XV asrda."),
        mcq("Irokezlar qanday ittifoq tuzgan?", ["Besh qabila ligasi", "Ganza", "Uch shahar ittifoqi", "Mayyapan ligasi"], "Irokezlar ligasi."),
    ], terms=[
        ("Hindu", "Amerika tub aholisining nomi"),
        ("Konkistador", "Amerikani bosib olgan ispan va portugal bosqinchisi"),
        ("Tlatoani", "atsteklarning oliy hukmdori"),
        ("Irq", "tashqi irsiy belgilar bilan farqlanadigan guruh"),
    ], dates=[
        ("1325-yil", "Tenochtitlan"),
        ("1428-yil", "Atsteklar mustaqilligi"),
        ("1521-yil", "Tenochtitlan qulashi"),
        ("1532-yil", "Oliy Inka asir olindi"),
    ], people=[
        ("Montezuma II", "atsteklarning so'nggi hukmdori"),
        ("Pachakutek", "inka hukmdori"),
        ("Ernan Kortes", "ispan konkistadori"),
    ]),
]
