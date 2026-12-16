"""7-sinf «Jahon tarixi» (2022) — 19, 20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikda "Xeyyan 1177-yilgi yong'indan keyin Kioto nomini oldi" deyilgan — aniq emas, matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. O'rta asr xalqlarining ijtimoiy-iqtisodiy va madaniy hayotidagi o'zgarishlar"

TEXT = {
    19: [
        "## Xo'jalik taraqqiyoti",
        "X–XI asrlarda Yevropada ishlab chiqarish o'sdi. Mehnat qurollari takomillashib, ustalar mahorati oshgani sababli hunarmandchilik dehqonchilikdan ajralib, alohida sohaga aylandi. Dehqonchilikda bo'yinturuq kashf etilib, plugni otga qo'shish yer haydashni tezlashtirdi. Hosil ko'payib, ortiqcha mahsulotni hunarmandchilik buyumlariga ayirboshlash imkoni tug'ildi. Qishloqda feodallar hukmronligi hunarmandning erkinligini cheklagani uchun ular buyum yasab sotish mumkin bo'lgan joylarga keta boshladi.",
        "## Shaharlarning paydo bo'lishi",
        "Shaharlar xavfsiz, mudofaaga qulay va savdo qilish mumkin bo'lgan joylarda — ko'pincha monastir va qasrlar atrofida paydo bo'lgan. Dengiz savdo yo'lidagi Venetsiya, Genuya, Florensiya, Marsel, Tuluza IX–X asrlardayoq yuksaldi; X–XI asrlarda Shimoliy Fransiya, Niderlandiya, Angliya va Germaniyada, XII–XIII asrlarda Vengriya, Boltiqbo'yi va Rus yerlarida yangi shaharlar vujudga keldi. Shaharlar odatda feodal yerida paydo bo'lgan: avval senyorlar ko'chib kelgan hunarmandlarni soliqdan ozod qilgan, keyin ulardan ko'proq daromad undirishga uringan. Shaharliklar erkinlikni ko'pincha pul to'lab, ba'zan qo'zg'olon bilan qo'lga kiritgan; Fransiyada XII–XIII asrlarda senyorlarga qarshi kurashlar bo'lgan.",
        "## Shaharlar qiyofasi va aholisi",
        "Shahar minorali devor va suvli xandaq bilan o'ralgan, kechasi ko'priklar ko'tarilib, darvozalar yopilgan. Markazda bozor maydoni, ibodatxona va shahar kengashi binosi — ratusha joylashgan. Dahalarda bir kasb egalari yashagan. Uylar asosan yog'ochdan, bir-biriga tutashib qurilgan, ko'chalar tor, ba'zisi ikki metrga ham yetmagan; kechalari yoritilmagan, suv quvuri va kanalizatsiya bo'lmagan, chiqindi ko'chaga tashlangan. Shu sababli yuqumli kasalliklar va yong'inlar tez-tez ko'plab odamning hayotiga zomin bo'lgan. Aholining asosini hunarmandlar va savdogarlar tashkil etgan, yirik shaharlarda zodagonlar, amaldorlar, tabiblar va ruhoniylar ham yashagan. Eng yirik shaharlar Parij, Konstantinopol, Milan, Florensiya, Kordova va Seviliya edi.",
        "## Sexlar",
        "Bir kasb ustalari sexlarga birlashgan. Sex nizomi buyumlarning namunasi, narxi, ustaning dastgohlari, shogird va xalfalari sonini belgilab, raqobatga yo'l qo'ymagan; uning bajarilishini saylangan oqsoqol nazorat qilgan. Xalfalik kasbga qarab 2–7 yil davom etib, nodir buyum yasab, oqsoqol sinovidan o'tish bilan tugagan. Sexlarning o'z gerbi, bayrog'i, ibodatxonasi bo'lgan, urushda ular shaharni alohida bo'linma bo'lib himoya qilgan. Vaqt o'tib boy sexlar ajralib chiqdi, ustalar xalfalarning usta bo'lishiga to'sqinlik qila boshladi: 10–12 yil usta bo'la olmagan xalfalar \"birodarlik\" jamiyatlari tuzib, 14–16 soatlik ish kunini qisqartirish uchun kurashgan.",
        "## Tovar xo'jaligi va savdo",
        "Hunarmandlar buyumlari ko'paygani sari xomashyo va qishloq mahsulotlariga talab ortdi. Natural xo'jalik o'rnini bozorda sotish uchun ishlab chiqaradigan tovar xo'jaligi egallay boshladi. Fransiyada qirol farmoni bilan yo'llarga tosh yotqizilib, ko'priklar qurilgan. Italiyalik, asosan genuyalik va venetsiyalik savdogarlar O'rta Yer dengizi sohillarida faktoriyalar tuzib, Sharqdan shoyi, chinni va ziravor olib kelgan. Venetsiyalik Marko Polo 25 yillik sayohatining 17 yilini Xubilay saroyida o'tkazib, Sharq o'lkalarini kitobida birinchilardan bo'lib tasvirlagan; bu kitob keyinchalik Xristofor Kolumbni ham ilhomlantirgan. Janubda Levant yo'li Ispaniya, Italiya va Fransiyani Vizantiya va Osiyo bilan, shimolda Boltiq yo'li London, Bryugge, Lyubek va Novgorodni bog'lagan; shimoliy yo'ldagi 70 dan ortiq nemis shahri Ganza ittifoqiga birlashgan. Avval haftada bir-ikki kun ishlagan bozorlar asta doimiy bo'ldi, savdo rivoji bank va birjalarni vujudga keltirdi.",
    ],
    20: [
        "## Osiyo shaharlarining o'ziga xosligi",
        "Sharq shaharlari ko'pincha ma'muriy markaz yoki harbiy qal'a sifatida paydo bo'lib, hunarmandchilik va savdo bilan tez o'sgan. Eng yiriklari Chanan, Loyan, Xanchjou, Kamakura, Kioto, Osaka, Dehli, Bag'dod, Buxoro va Samarqand edi; ularda maktab va kutubxonalar bo'lib, olim, shoir, rassom va musiqachilar ijod qilgan. Osiyo shaharlari davlat yerida vujudga kelgani uchun Yevropadagidek yirik yer egalariga qarshi kurashmagan. Xitoyda shaharlar IX–XIII asrlarda rivojlanib, imperatorga bo'ysungan. Hindiston shaharlari esa ko'plab bosqinlar tufayli zarar ko'rgan. Yaponiyada shaharlar budda ibodatxonalari, yo'llar, dengiz bo'yi va qal'alar atrofida paydo bo'lgan; Kioto ko'p asrlar mamlakatning poytaxti va iqtisodiy, madaniy markazi bo'lgan.",
        "## Shahar hayoti",
        "XI asrdayoq Xitoyda shaharsozlik yuksak darajada edi. Yog'och kam bo'lgani uchun g'isht, sopol va tosh ishlatilgan. Yevropadan farqli ravishda aholi sopol quvurlar orqali toza suv bilan ta'minlangan, ko'chalar chiqindidan tozalangan, o't o'chirish xizmati bo'lgan. Osiyo shaharlari aholisi Yevropanikidan ko'p edi. O'rta Osiyodagi musulmon shaharlari umumiy reja bo'yicha qurilgan: markazda ark — hokim qal'asi, uning atrofida aholi yashaydigan shahriston, tashqarisida hunarmandlar mahallalari joylashgan rabod. Boylar uylarini pishiq g'isht va marmardan, kambag'allar paxsa va guvaladan qurgan. Buxoro islom, madaniyat, savdo va hunarmandchilik markazi sifatida shuhrat qozongan, shuning uchun sulolalar Buxoro va Samarqandni poytaxt qilib tanlagan.",
        "## Hunarmandchilik",
        "Sharq hunarmandlari ipak gazlama va zeb-ziynatning katta qismini chet elga sotish uchun yasagan. Osiyo va Shimoliy Afrikada sexlar shaharlar bilan bir vaqtda paydo bo'lgan. Avval shahar aholisi soliqdan ozod edi, keyin usta va savdogarlardan ham soliq olina boshlandi; Arab xalifaligi, Yaponiya va Xitoyda uni sex oqsoqollari yig'ib bergan. Xitoyda barcha ustalar sexga a'zo bo'lishi shart edi. Xitoyliklar 600–700 kishi sig'adigan ulkan kemalar — jonkalar qurgan.",
        "## Savdo va bozorlar",
        "Arab xalifaligi va Tan imperiyasi kabi yirik davlatlar savdoni katta daromad manbaiga aylantirdi. Karvon yo'llaridan tashqari Fors ko'rfazi va Qizil dengizda arab, hind va xitoy kemalari suzgan. Afrika esa tuz, oltin, fil suyagi, ziravor va qullar manbai bo'lgan. Buyuk Ipak yo'li chorrahasidagi O'rta Osiyo shaharlari tranzit savdo markazlari edi: chet elliklar Samarqand qog'ozi va gazlamalarini, G'ijduvon kulolchiligini, Marv gazlama va kiyimlarini qadrlagan. Eronlik ustalar parcha, ipak va jun gilamlari bilan mashhur bo'lgan. Bozorlar odatda shahar darvozalari yonida bo'lib, rastalarga bo'lingan: har rastada bir xil mol sotuvchilar yoki hunarmandlar joylashgan. Bag'dod, Sevilya va Granadada mardikorlar bozori ham bo'lgan.",
    ],
}

TOPICS = [
    topic(19, "Yevropada o'rta asr shaharlarining o'ziga xosligi", TEXT[19], [
        tf("Venetsiya, Genuya va Marsel IX–X asrlardayoq yuksala boshlagan.", "T", "Dengiz savdo yo'lidagi joylashuvi yordam bergan."),
        tf("O'rta asr Yevropa shaharlarida kanalizatsiya va ko'cha yoritgichlari bo'lgan.", "F", "Ko'chalar yoritilmagan, kanalizatsiya bo'lmagan."),
        tf("Shaharliklar erkinlikni ko'pincha pul to'lab qo'lga kiritgan.", "T", "Imkon bo'lmasa qo'zg'olon ko'targan."),
        tf("Ganza ittifoqiga Venetsiya va Genuya kirgan.", "F", "Ganzaga Shimoliy savdo yo'lidagi 70 dan ortiq nemis shaharlari kirgan."),
        mcq("Shahar kengashi binosi qanday atalgan?", ["Ratusha", "Faktoriya", "Sex", "Rabod"], "Ratusha bozor maydoni yonida qurilgan."),
        mcq("Bir kasb ustalarining uyushmasi qanday atalgan?", ["Sex", "Ganza", "Orden", "Faktoriya"], "Sex nizomi asosida ishlagan."),
        mcq("Xubilay saroyida 17 yil xizmat qilgan venetsiyalik savdogar kim?", ["Marko Polo", "Xristofor Kolumb", "Ibn Battuta", "Vasko da Gama"], "Marko Polo."),
        mcq("Bozorda sotish uchun ishlab chiqaradigan xo'jalik qanday ataladi?", ["Tovar xo'jaligi", "Natural xo'jalik", "Feodal xo'jalik", "Jamoa xo'jaligi"], "Tovar xo'jaligi."),
    ], terms=[
        ("Sex", "bir kasb hunarmandlarining uyushmasi"),
        ("Ratusha", "shahar kengashi binosi"),
        ("Xalfa", "ustada ishlovchi, hali usta bo'lmagan hunarmand"),
        ("Faktoriya", "savdogarlarning chet eldagi savdo manzilgohi"),
        ("Tovar xo'jaligi", "mahsulotni bozorda sotish uchun ishlab chiqaruvchi xo'jalik"),
        ("Ganza", "Shimoliy Yevropadagi nemis shaharlari ittifoqi"),
    ], dates=[
        ("IX–X asrlar", "Italiya va Janubiy Fransiya shaharlari yuksaldi"),
        ("X–XI asrlar", "Yevropada ishlab chiqarish o'sdi"),
        ("XII–XIII asrlar", "Fransiya shaharlarining senyorlarga qarshi kurashi"),
        ("XIII asr", "Marko Polo sayohati"),
    ], people=[
        ("Marko Polo", "Sharqni tasvirlagan venetsiyalik sayyoh"),
        ("Xristofor Kolumb", "Marko Polo kitobidan ilhomlangan dengizchi"),
    ]),

    topic(20, "Osiyoning o'rta asr shaharlari", TEXT[20], [
        tf("Osiyo shaharlari asosan davlat yerlarida vujudga kelgan.", "T", "Shuning uchun yirik yer egalariga qarshi kurashmagan."),
        tf("O'rta asr Xitoy shaharlarida toza suv sopol quvurlar orqali berilgan.", "T", "Chiqindi tozalash va o't o'chirish ham yo'lga qo'yilgan."),
        tf("Xitoyda ustalarning sexga a'zo bo'lishi ixtiyoriy bo'lgan.", "F", "Xitoyda barcha ustalar sexga a'zo bo'lishi shart edi."),
        tf("Buxoro bozorlarida 20 ta rasta bo'lgan.", "N", "Matnda rastalar soni berilmagan."),
        mcq("O'rta Osiyo shaharlarida hokim qal'asi qanday atalgan?", ["Ark", "Rabod", "Shahriston", "Rasta"], "Markazda ark, atrofida shahriston, tashqarida rabod."),
        mcq("Hunarmandlar mahallalari joylashgan shahar tashqi qismi qanday atalgan?", ["Rabod", "Ark", "Shahriston", "Ratusha"], "Rabod."),
        mcq("600–700 kishi sig'adigan Xitoy kemalari qanday atalgan?", ["Jonka", "Galera", "Drakar", "Karavella"], "Jonka."),
        mcq("Chet ellik savdogarlar ayniqsa qadrlagan Samarqand mahsuloti qaysi?", ["Qog'oz", "Chinni", "Porox", "Fil suyagi"], "Samarqand qog'ozi va gazlamalari."),
    ], terms=[
        ("Ark", "shahar hokimi qal'asi"),
        ("Shahriston", "asosiy aholi yashaydigan shahar qismi"),
        ("Rabod", "shahar tashqarisidagi hunarmandlar mahallalari"),
        ("Rasta", "bozorda bir xil mol sotiladigan qator"),
        ("Jonka", "katta Xitoy kemasi"),
    ], dates=[
        ("IX–XIII asrlar", "Xitoyda o'rta asr shaharlari rivojlandi"),
        ("XI asr", "Xitoyda shaharsozlik yuksak darajada"),
    ]),
]
