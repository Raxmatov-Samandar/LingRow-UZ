"""8-sinf «O'zbekiston tarixi» (2023) — 4, 5-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "I bo'lim. XIII asrda Movarounnahr va Xorazm"

TEXT = {
    4: [
        "## Sulton Jaloliddin shaxsiyati",
        "Jaloliddin Manguberdi mo'g'ullarga qarshi 11 yil davomida Xuroson, Hindiston, Eron, Iroq va Kavkazda kurash olib bordi, mo'g'ullar bilan 17 marta jang qilib, ularning 14 tasida g'olib chiqdi. U nafaqat mo'g'ullar, balki uning kuchidan xavotirlangan Bag'dod xalifasi, Ko'niya sultoni, xoin vazir va sarkardalar hamda ukasi G'iyosiddin Pirshohga qarshi ham kurashishga majbur bo'ldi. Kotibi Shihobiddin Nasaviy uni o'rta bo'yli, turkiy qiyofali, turkiy va forsiy tillarda so'zlashadigan, kam gapiradigan, jiddiy, adolatni ulug'laydigan, jangda esa eng botir sarkarda sifatida tasvirlagan.",
        "## Niso va Parvon",
        "1221-yil boshida Urganchdan chiqqan Jaloliddin 300 kishi bilan 16 kunda Xurosondagi Niso qo'rg'oni yaqiniga yetdi va pistirmada turgan 700 kishilik mo'g'ul guruhini tor-mor etdi. Bu g'alaba mo'g'ullar yengilmas degan mish-mishlarga chek qo'yib, xalqda umid uyg'otdi. Keyin u Valiyon qal'asini qamal qilayotgan mo'g'ullarni yengdi. Chingizxon unga qarshi Shiki Xutuxu no'yon boshchiligida 45 ming kishilik qo'shin yubordi, ammo G'azna yaqinidagi Parvon dashtida Jaloliddin g'alaba qozondi.",
        "## O'lja uchun nizo",
        "Parvon o'ljasini bo'lishda qang'li-qipchoq sarkardasi Amin Malik bilan turkmanlar boshlig'i Sayfiddin Ig'roq bir qimmatbaho arab oti ustida janjallashib, Amin Malik Ig'roqni qamchi bilan urdi. Jaloliddin qaynotasi bo'lgan Amin Malikni jazolamadi. Ranjigan Sayfiddin Ig'roq A'zam Malik va Muzaffar Malik bilan qo'shinni tark etdi va Jaloliddin qo'shini yarmiga qisqardi. Buni bilgan Chingizxon tezlik bilan ta'qibga tushdi va ajralib ketgan sarkardalarni birma-bir yengdi.",
        "## Sind daryosi bo'yidagi jang",
        "Jaloliddin kuch to'plash uchun Hindistonga o'tmoqchi edi, ammo 1221-yil noyabrida Sind (Hind) daryosi bo'yida Chingizxon unga yetib oldi. Sulton o'zidan uch baravar ko'p dushmanga qarshi qo'shinini yarim oy shaklida tizdi: o'ng qanotni tog' etagiga, so'l qanotni daryo bo'yiga qo'yib, qurshovga tushishning oldini oldi va soxta chekinayotgan mo'g'ullarni ta'qib qilmadi. U markazga o'zi boshchilik qilib, mo'g'ullar ilg'orini yengdi, ammo pistirmadagi 10 ming saralangan keshik jangga kirgach, tashabbus mo'g'ullarga o'tdi. Yarim kun qurshovda jang qilgan Jaloliddin oti bilan 18–20 metrli jarlikdan daryoga sakrab, narigi qirg'oqqa suzib o'tdi; 4 ming askari ham daryodan o'tib oldi. Hayratga tushgan Chingizxon unga o'q uzishni taqiqlab, o'g'illariga \"Otaning o'g'li shunday bo'lishi kerak\" degan. Daryoning bir qirg'og'i hozir ham \"Ot sakrash\", narigisi \"Cho'li Jaloliy\" deb ataladi.",
    ],
    5: [
        "## Hindistonda",
        "Sinddan o'tgach, Jaloliddin askarlarini to'plab, Shimoliy Hindiston hukmdorlari bilan aloqa o'rnatmoqchi bo'ldi. Unga hujum qilgan Shatra hukmdorini yengganidan so'ng uning 6 mingga yaqin askari Jaloliddin tomoniga o'tdi. Dehli sultoni Shamsuddin Eltutmish unga qarshi qilich ko'tarmasligini bildirdi. Jaloliddin Shimoliy Hindistonda uch yil hukmronlik qilib, o'z nomidan tanga zarb ettirdi, ammo mahalliy hukmdorlar unga qarshi til biriktira boshladi, ikki lashkarboshisi Eltutmish tomoniga o'tib ketdi.",
        "## Yangi davlat barpo etish",
        "1224-yilda Jaloliddin Iroq tomon yo'l oldi. Kirmon, Fors va Isfahon unga tobe bo'ldi: bu yerlarda ukasi G'iyosiddin Pirshohning zo'ravonligidan bezor aholi uni yaxshi kutib oldi. U mo'g'ullarga qarshi ittifoq tuzish uchun Bag'dod xalifasi Nosirga murojaat qildi, ammo xalifa mo'g'ullardan ko'ra Xorazmshoh kuchayishidan qo'rqib, unga qarshi 20 ming kishilik qo'shin yubordi; bu qo'shin Basra yaqinida tor-mor etildi. 1225-yilda Jaloliddin Ozarbayjonga yurdi. Otabek O'zbek davlat ishlarini tashlab qo'ygan, aholini gurjilar talonchiligidan himoya qila olmayotgan edi. Marog'a jangsiz, Tabriz esa malika bilan muzokaradan keyin taslim bo'ldi; keyinroq malika Jaloliddinga turmushga chiqdi. Tabriz yangi davlat poytaxtiga aylandi. 1226-yilda Ozarbayjon, Shirvon va Gurjiston uning qo'liga o'tdi.",
        "## G'alabalar va xiyonatlar",
        "1227-yil sentyabrida Isfahon yaqinida Jaloliddin Taynol no'yon qo'shinini yengdi; Taynol uni \"zamonasining haqiqiy bahodiri\" deb ta'riflagan. Sultonning Ko'niya, Damashq va Misr hukmdorlariga ittifoq taklif qilgan maktublari natija bermadi, aksincha, uning kuchayishi ularni xavotirga soldi. Ukasi G'iyosiddin xiyonat qilib ajralib ketdi va Kirmon hokimi tomonidan qatl etildi. Bosh vazir Sharofulmulk sultonga qarshi fitna uyushtirgani fosh bo'lib, qatl qilindi. 1230-yil avgustida Ko'niya, Jazira, Damashq va Misrning birlashgan qo'shini Arzinjon yaqinida Jaloliddinni mag'lub etdi.",
        "## Sultonning halokati",
        "Zaiflashgan sultonga 1231-yilda mo'g'ullar Ozarbayjonga bostirib kirib, tungi hujum bilan uning qo'shinini tor-mor etdi. Ta'qibdan qutulgan Jaloliddin tog'larda kurd qaroqchilari qo'liga tushdi. Sulton ekanini bilgan boshliq uni o'ldirmadi, ammo uning yo'qligida qarindoshi xuni uchun qasos olmoqchi bo'lgan bir kurd 1231-yil avgustida Mayaforiqin yaqinidagi Ayndor qishlog'ida Jaloliddinni nayza bilan o'ldirdi. Atigi 33 yil umr ko'rgan so'nggi xorazmshoh Mayaforiqinda dafn etildi, mo'g'ullar xorlamasin deb qabri yer bilan tekislandi. Uning ashaddiy dushmani Damashq hokimi Malik Ashraf ham bu o'lim mo'g'ullarga islom olamiga yo'l ochishini aytgan. Haqiqatan ham, mo'g'ullar O'rta Sharqni faqat 1256-yildan egalladi, 1258-yilda Bag'dodni olib, xalifalikni tugatdi. Uzoq vaqt xalq orasida \"Jaloliddin tirik\" degan gaplar yurgan.",
        "## Xotiraning tiklanishi",
        "Jaloliddin jasorati ko'plab Sharq xalqlari tillarida doston bo'ldi. Mustaqillik yillarida 1999-yilda uning tavalludining 800 yilligi nishonlandi, Xorazmda haykal o'rnatildi, 2000-yilda \"Jaloliddin Manguberdi\" ordeni ta'sis etildi. 2022-yil 29-avgustda Urganch markazida Jaloliddin Manguberdi yodgorlik majmuasi ochildi, Turkiyaning Silvan shahrida uning taxminiy qabri topildi. Tarixchi Sergey Tolstov fikricha, Xorazmshohlar davlati Jaloliddin timsolida Yevropani mo'g'ullar bosqinidan himoya qilgan.",
    ],
}

TOPICS = [
    topic(4, "Jaloliddin Manguberdi", TEXT[4], [
        tf("Jaloliddin mo'g'ullar bilan 17 marta jang qilib, 14 tasida g'olib chiqqan.", "T", "11 yillik kurash davomida."),
        tf("Parvon jangida Jaloliddin mag'lub bo'lgan.", "F", "U Shiki Xutuxu no'yon qo'shinini yengan."),
        tf("Sind jangidan so'ng Chingizxon Jaloliddinga o'q uzishni taqiqlagan.", "T", "Uning jasoratiga qoyil qolgan."),
        tf("Sayfiddin Ig'roq keyinchalik Jaloliddin qo'shiniga qaytgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Parvon jangidan keyin sarkardalar nima sababdan ajralib ketdi?", ["Bir arab oti ustidagi nizo", "Maosh to'lanmagani", "Chingizxon pora bergani", "Kasallik tarqalgani"], "O'lja bo'lishda bir ot uchun janjal chiqqan."),
        mcq("Sind daryosi bo'yidagi jang qachon bo'lgan?", ["1221-yil noyabr", "1220-yil fevral", "1225-yil may", "1231-yil avgust"], "1221-yilning kech kuzida."),
        mcq("Jaloliddinning Sind jangidagi qo'shin tizilishi qanday edi?", ["Yarim oy shaklida", "To'rtburchak shaklida", "Bitta ustun bo'lib", "Uch qator bo'lib"], "O'ng qanot tog'ga, so'l qanot daryoga tayangan."),
        mcq("Parvon jangida mo'g'ullarga kim boshchilik qilgan?", ["Shiki Xutuxu no'yon", "Taynol no'yon", "Aloq no'yon", "Jo'chi"], "45 ming kishilik qo'shin bilan."),
    ], terms=[
        ("Keshik", "Chingizxonning tajribali zaxira qo'shini"),
        ("Rikobdor", "hukmdor otini yetaklab yuruvchi"),
        ("\"Ot sakrash\"", "Sind daryosining Jaloliddin sakragan qirg'og'i"),
    ], dates=[
        ("1221-yil boshi", "Niso yaqinidagi g'alaba"),
        ("1221-yil bahor-yoz", "Parvon jangi"),
        ("1221-yil noyabr", "Sind daryosi bo'yidagi jang"),
    ], people=[
        ("Jaloliddin Manguberdi", "so'nggi xorazmshoh, mo'g'ullarga qarshi kurashchi"),
        ("Shihobiddin Nasaviy", "sultonning kotibi, tarixchi"),
        ("Amin Malik", "qang'li sarkarda, Jaloliddinning qaynotasi"),
        ("Sayfiddin Ig'roq", "qo'shinni tark etgan turkman sarkardasi"),
    ]),

    topic(5, "Jaloliddin Manguberdi Xorazmshohlar davlatini tiklash yo'lida", TEXT[5], [
        tf("Jaloliddin Shimoliy Hindistonda uch yil hukmronlik qilgan.", "T", "O'z nomidan tanga ham zarb ettirgan."),
        tf("Bag'dod xalifasi Jaloliddin bilan mo'g'ullarga qarshi ittifoq tuzgan.", "F", "Xalifa unga qarshi qo'shin yuborgan."),
        tf("Jaloliddin Tabrizni yangi davlatining poytaxti qilgan.", "T", "Ozarbayjon harbiy yurishlar uchun qulay edi."),
        tf("Jaloliddin mo'g'ullar bilan jangda halok bo'lgan.", "F", "U kurd qishlog'ida o'ldirilgan."),
        mcq("Isfahon yaqinida Jaloliddin yenggan mo'g'ul sarkardasi kim?", ["Taynol no'yon", "Shiki Xutuxu", "Xuloku", "Aloq no'yon"], "1227-yil sentyabrida."),
        mcq("1230-yilda Jaloliddinni qayerda birlashgan qo'shin mag'lub etdi?", ["Arzinjon", "Basra", "Tabriz", "Isfahon"], "Ko'niya, Jazira, Damashq va Misr qo'shini."),
        mcq("Jaloliddin qaysi yili halok bo'lgan?", ["1231-yil", "1221-yil", "1227-yil", "1258-yil"], "1231-yil avgustida."),
        mcq("Urganchdagi Jaloliddin Manguberdi yodgorlik majmuasi qachon ochilgan?", ["2022-yil", "1999-yil", "2000-yil", "2003-yil"], "2022-yil 29-avgustda."),
    ], terms=[
        ("Otabek", "Ozarbayjon hukmdorining unvoni"),
        ("Xutba", "juma va'zi, unda hukmdor nomi tilga olinadi"),
    ], dates=[
        ("1224-yil", "Jaloliddin Iroqqa yo'l oldi"),
        ("1225-yil", "Ozarbayjonga yurish, Tabriz egallandi"),
        ("1227-yil", "Isfahon yaqinidagi g'alaba"),
        ("1230-yil", "Arzinjon jangi"),
        ("1231-yil", "Jaloliddin halok bo'ldi"),
        ("2000-yil", "\"Jaloliddin Manguberdi\" ordeni ta'sis etildi"),
    ], people=[
        ("Shamsuddin Eltutmish", "Dehli sultoni"),
        ("G'iyosiddin Pirshoh", "Jaloliddinning xoin ukasi"),
        ("Sharofulmulk", "fitna uyushtirgan bosh vazir"),
        ("Malik Ashraf", "Damashq hokimi"),
    ]),
]
