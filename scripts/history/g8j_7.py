"""8-sinf «Jahon tarixi» (2024) — 19–21-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ingliz va nemis tillari roman (lotin) tillaridan emas, german tillaridan; fransuz, italyan, ispan, portugal — roman tillari.
- Salerno maktabining "1213-yilda universitet bo'lgani" tasdiqlanmagan — tushirildi. Ilk karantin 1377-yilda Raguzada.
- Qora o'lat Yevropa aholisining uchdan biridan yarmigacha qismini qirgan; aholi tiklanishi ikki asrga yaqin cho'zilgan
  (darslikda "75 mln dan uchdan biri", "250 yil").
- Shampan yarmarkalari Trua, Provan, Lan'i va Bar-syur-Ob shaharlarida o'tgan (darslikda "Provans, Lan").
- Bryugge birjasining sanasi manbalarda turlicha — "XV asr boshi" deb berildi. Yuan davridagi dengiz safarlari
  nomlari va Mansa Musoning "300 pud oltini" raqami tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XIII–XV asrlarda jahon xalqlarining ijtimoiy-iqtisodiy va madaniy hayoti"

TEXT = {
    19: [
        "## Tabaqalar va uy-joy",
        "O'rta asrlar Yevropasida aholi ruhoniylar, yirik zodagonlar, ritsarlar, erkin va qaram dehqonlar, hunarmand va savdogarlarga bo'lingan. Zodagonning yerlari va qasri birga manor deb atalgan; xo'jayin urushga ketganda manorni xotini yoki qizi boshqargan. Dastlab yog'ochdan, keyin toshdan qurilgan qasrning pastki qavatida oshxona va katta zal — ovqatlanish, mehmon kutish va sud joyi, yuqori qavatda bazm zali va yotoqxonalar bo'lgan. Dehqonlar loy suvalgan yoki yog'och, ko'pincha bir xonali uylarda yashagan. Ularning yili ish bilan to'la edi: avgust-sentyabrda g'alla o'rish, oktyabrda kuzgi ekinga yer tayyorlash, noyabrda mol so'yib go'shtni tuzlash, bahorda shudgor va ekish, yozda o'toq va qo'y qirqimi. O'tin qimmat bo'lgani uchun kambag'allar ko'pincha isitilmagan suv bilan yuvinardi.",
        "## Kiyim, bazm va taom",
        "Kiyim tabaqani ko'rsatgan va bu qonun bilan tartibga solingan: oltin, kumush va binafsha ipakni faqat qirol oilasi kiyishi mumkin edi. Boylar baxmal va qimmatbaho matolardan tikuvchilarga kiyim tiktirib, mo'yna va toshlar bilan bezatgan; kambag'allar uyda to'qilgan qo'pol jun va zig'ir mato kiygan. Qirol va zodagonlar to'y, toj kiyish, g'alaba munosabati bilan dabdabali ziyofatlar berib, ularda sozanda, masxaraboz va hikoyachilar qatnashgan. Qaynatilgan bug'doydan tayyorlanadigan frumentiy dastlab dehqon taomi bo'lib, keyin go'sht, tuxum, bodom, ziravorlar qo'shilgan bazm taomiga aylandi. Oddiy xalqning asosiy taomi javdar, arpa yoki suli noni edi, go'sht kam yeyilgan — lord o'rmonida ov qilish taqiqlangan.",
        "## Ritsarlar va turnirlar",
        "Yigitlar o'n olti yoshdan ritsar bo'lishi mumkin edi: qirol yoki senyor qilich bilan yelkasiga sekin urib ritsarlikka qabul qilgan. Ritsar sovut, dubulg'a, qalqon, nayza va qilich bilan otda jang qilgan va ritsarlik kodeksiga — halollik, jasorat, ayollarni va cherkovni hurmat qilish, kuchsizlarni himoya qilishga amal qilishi kerak edi. Tinchlik paytida turnirlar o'tkazilib, ritsarlar nayza bilan raqibni otdan yiqitishga urinardi; g'oliblar taqdirlangan.",
        "## Tibbiyot, til va din",
        "Shifokorlar kam edi. Italiyadagi Salerno maktabi Yevropaning tibbiyot markaziga aylandi; u yerda Gippokrat va Galen bilan birga XII asrdan lotinchaga tarjima qilingan Ibn Sino va ar-Roziy asarlari o'rganilgan. Kasallik dorivor o'tlar va qon olish bilan davolangan, asboblar tozalanmagan, og'riqsizlantirish deyarli yo'q edi. XIV asr oxirida Adriatika port shaharlarida karantin — kemalar va odamlarni 40 kun ushlab turish joriy qilindi. G'arbiy Yevropada xalq roman (fransuz, italyan, ispan, portugal) va german (ingliz, nemis) tillarida, Sharqiy Yevropada slavyan tillarida gaplashgan; cherkov, hujjatlar va ilm tili lotin edi. Kundalik hayot katolik cherkovi bilan chambarchas bog'liq: ruhoniylar maktab va kasalxonalarni boshqarib, nikoh, dafn marosimlarini o'tkazgan, tug'ilish va o'limni qayd etgan.",
    ],
    20: [
        "## O'rta asr shaharlari",
        "Feodal urushlardan himoyalanish ehtiyoji va savdo-hunarmandchilikning o'sishi yangi shaharlarni vujudga keltirdi. Shaharlar feodal yerlarida paydo bo'lgani uchun aholisi dastlab senyorga bo'ysungan; ularda hunarmandlar, savdogarlar va qochgan qaram dehqonlar yashagan. Ko'p shaharlar 1–5 ming kishilik bo'lib, XIV–XV asrlarda 20–30 ming aholili shahar yirik hisoblangan; Konstantinopol, Parij, Milan, Florensiya kabi shaharlarda 80–100 mingdan ortiq kishi yashagan. Joy torligidan uylar yuqoriga o'sgan, yuqori qavatlar ko'chaga osilib turgan; yog'och uylar ko'p bo'lgani uchun yong'inlar katta talafot keltirgan. Ko'chalarga axlat tashlangani sababli havo va suv ifloslangan, odamlar quduq suvini ichgan.",
        "## Qora o'lat",
        "O'rta asrlar Yevropasining eng dahshatli ofati — bubon vabosi kalamushlardagi burgalar orqali tarqalgan. 1347-yil oktyabrida italyan savdogarlari uni Qora dengizdagi Kaffadan Sitsiliyaga olib keldi va 1351-yilga qadar u butun Yevropaga, Shimoliy Afrikaga, hatto Skandinaviyaga yoyildi. Zich shaharlar va tibbiyotning ojizligi tufayli Yevropa aholisining uchdan biridan yarmigacha qismi halok bo'ldi, Angliyada mingga yaqin qishloq bo'shab qoldi. Aholi o'z sonini ikki asrga yaqin vaqtda tikladi. Ishchi qo'l kamaygani uchun ish haqi oshdi, oziq-ovqat narxi tushdi, erkin dehqonlar ko'paydi — vabo feodal tuzumni zaiflashtirdi.",
        "## Gildiyalar",
        "XI asrdan hunarmandlar va savdogarlar o'z kasbi bo'yicha uyushmalar — gildiyalar (sexlar) tuzdi. Gildiya mahsulot miqdori, sifati va narxini belgilab, a'zolarini begona va o'zaro raqobatdan himoya qilgan. Usta uyining pastki qavatida ustaxona va do'kon bo'lgan. Shogird maoshsiz, ovqat va joy evaziga ishlagan, muddat tugagach maosh oladigan xalfa bo'lgan; usta bo'lish uchun xalfa imtihon topshirgan. Dastlab gildiyalar hunarmandchilik rivojiga yordam berdi, ammo XIV asr o'rtalaridan ularning qat'iy qoidalari ishlab chiqarishni ko'paytirish va yangi dastgohlarga to'sqinlik qila boshladi. XVI asrda boylar ochgan yirik ustaxonalar — manufakturalar bilan raqobatlasha olmagan gildiyalar asta-sekin yo'qoldi.",
        "## Yarmarka, bank va birja",
        "X–XII asrlarda ulgurji va chakana savdo uchun yarmarkalar paydo bo'ldi. Eng mashhuri XII–XIV asrlardagi Shampan yarmarkalari bo'lib, ular Trua, Provan va boshqa shaharlarda navbatma-navbat deyarli yil bo'yi o'tgan. Turli pullarni almashtiradigan sarroflar boylik to'plab, foiz evaziga qarz bera boshladi va ilk bankirlarga aylandi — \"bank\" so'zi italyancha sarrof peshtaxtasidan kelib chiqqan. 1407-yilda Genuyada ilk zamonaviy banklardan biri ochildi; XV asrda Italiyada Medichilar, Germaniyada Fuggerlar, Fransiyada Jak Kyor yirik bank ishini olib bordi. Pul ko'chirish uchun veksel — boshqa joyda naqd pul olish huquqini beruvchi yozma hujjat ishlatildi. XV asr boshida Bryuggeda Van der Byurse oilasi uyi oldida savdogarlar yig'ila boshlab, \"birja\" so'zi shundan kelib chiqqan.",
    ],
    21: [
        "## Osiyo",
        "XIII asrda mo'g'ullar Buxoro, Samarqand, Nishopur, Ray, Isfahon kabi shaharlarni vayron qilib, Osiyoni chuqur inqirozga soldi. Ammo Buyuk ipak yo'li ahamiyatini anglagan mo'g'ullar asta-sekin yo'llar xavfsizligini tikladi va tajribali turkistonlik savdogarlardan foydalandi. Dengiz savdosi ham o'sdi: Yaponiya Xitoydan ipak, paxta, mis va qurol olib kelgan, Xakata va Sakay yirik portlarga aylangan. Xitoy Indoneziya, Hindiston, Fors ko'rfazi va arab mamlakatlari bilan savdo qilgan; Chjan Xe yetti marta safarga chiqib, ipak, choy va chinni sotgan. Mo'g'ullardan keyin O'rta Osiyo va Eronda ipak mato va gilam ishlab chiqarish jonlandi, qurol va sovut yasovchilarga talab katta edi. Xitoyda sholi, ipak, qog'oz, shisha va chinni ishlab chiqarish rivojlanib, Min davrida chinni tayyorlaydigan yirik ustaxonalar paydo bo'ldi.",
        "## Afrika",
        "Niger va Senegal daryolari oralig'idagi Gana oltin va tuz savdosining markazi edi: oltin janubdagi konlardan, tuz shimoldagi Sahrodan keltirilgan. Oltin konlari joyini sir saqlash uchun \"so'zsiz\" savdo qilingan: tuz savdogarlari tuzni daryo bo'yiga terib, nog'ora chalib uzoqlashgan, konchilar tuz yoniga oltin qo'yib ketgan; ikki tomon rozi bo'lguncha bu takrorlangan. Gananing poytaxti Kumbi-Sale yirik bozor shahri edi. Mali ham shu savdoni nazorat qilib boyidi. 1324-yilda Mansa Muso hajga borayotib, yo'lda shunchalik ko'p oltin tarqatdiki, Mali dovrug'i Osiyo va Yevropaga yetdi.",
        "## Amerika",
        "Atsteklar bo'ysundirilgan qabilalardan oltin, paxta va oziq-ovqat bilan o'lpon olgan, savdodan boj undirgan. Tenochtitlanning ulkan bozorida oltin, kumush, qimmatbaho toshlar va oziq-ovqat sotilgan. Orol-shaharni qirg'oq bilan uchta dambali yo'l bog'lagan, ichimlik suvi tosh suv o'tkazgich orqali keltirilgan, shahar ichida kanallar bo'lgan. Yer yetishmagani uchun atsteklar ko'lning sayoz joylarida qamish va loydan \"suzuvchi dalalar\" — chinampalar yasab, yil bo'yi hosil olgan. Inklar tog' yonbag'irlarida sug'oriladigan dalalar qurib, vodiylarda makkajo'xori, yuqorida kartoshka o'stirgan, baland tog'larda lama boqqan. Inklarda bozor va pul bo'lmagan: fuqarolar soliq o'rniga mita — davlat belgilagan mehnat majburiyatini o'tagan (dalada, konda, yo'l qurilishida ishlagan); yig'ilgan mahsulot aholiga tarqatilgan yoki omborlarda saqlangan.",
    ],
}

TOPICS = [
    topic(19, "O'rta asrlar Yevropa aholisining kundalik hayoti", TEXT[19], [
        tf("Zodagonning yerlari va qasri birga manor deb atalgan.", "T", "Manorning markazi qasr edi."),
        tf("Karantin so'zi \"qirq kun\" degan ma'noni beradi.", "T", "Italyan tilidan."),
        tf("O'rta asrlarda har kim istagan kiyimini kiya olgan.", "F", "Kiyim qonun bilan tabaqaga qarab tartibga solingan."),
        tf("Ingliz va nemis tillari roman tillari guruhiga kiradi.", "F", "Ular german tillari."),
        mcq("O'rta asrlarda cherkov va ilm tili qaysi edi?", ["Lotin", "Yunon", "Fransuz", "Arab"], "Hujjatlar ham lotincha yozilgan."),
        mcq("Ritsarlar musobaqasi qanday atalgan?", ["Turnir", "Yarmarka", "Bazm", "Gildiya"], "Tinchlik paytida o'tkazilgan."),
        mcq("Italiyadagi mashhur tibbiyot maktabi qaysi?", ["Salerno", "Oksford", "Sorbonna", "Praga"], "Ibn Sino asarlari ham o'rganilgan."),
        mcq("Qaynatilgan bug'doydan tayyorlangan taom qanday atalgan?", ["Frumentiy", "Manor", "Veksel", "Chinampa"], "Keyin bazm taomiga aylangan."),
    ], terms=[
        ("Manor", "zodagon yerlari va qasri"),
        ("Lord", "yirik yer egasiga hurmat bilan murojaat"),
        ("Karantin", "kasallikdan saqlash uchun 40 kun ushlab turish"),
        ("Ritsarlik kodeksi", "ritsar xulq qoidalari"),
    ], dates=[
        ("XII asr", "Ibn Sino asarlari lotinchaga tarjima qilindi"),
        ("1377-yil", "ilk karantin (Raguza)"),
    ], people=[
        ("Ibn Sino", "Yevropada o'rganilgan tabib"),
        ("Abu Bakr ar-Roziy", "tabib"),
    ]),

    topic(20, "XIII–XV asrlarda Yevropa iqtisodiy rivojlanishining o'ziga xos jihatlari", TEXT[20], [
        tf("Qora o'lat 1347-yilda Kaffadan Sitsiliyaga keltirilgan.", "T", "Italyan savdogarlari orqali."),
        tf("Shogird usta bo'lish uchun avval xalfa bo'lgan.", "T", "Keyin imtihon topshirgan."),
        tf("Qora o'latdan keyin ish haqi keskin pasaygan.", "F", "Ishchi qo'l kamaygani uchun oshgan."),
        tf("Gildiyalar o'z a'zolarini erkin raqobatga undagan.", "F", "Ular raqobatdan himoya qilgan."),
        mcq("Hunarmandlar uyushmasi qanday atalgan?", ["Gildiya", "Birja", "Yarmarka", "Manor"], "XI asrdan paydo bo'lgan."),
        mcq("O'rta asrlarning eng mashhur yarmarkasi qaysi?", ["Shampan yarmarkasi", "Ganza yarmarkasi", "London yarmarkasi", "Kordova yarmarkasi"], "XII–XIV asrlarda."),
        mcq("Pul ko'chirish uchun ishlatilgan hujjat nima?", ["Veksel", "Xartiya", "Bulla", "Yorliq"], "Nemischa \"almashtirish\"."),
        mcq("\"Birja\" so'zi qaysi shahar bilan bog'liq?", ["Bryugge", "Venetsiya", "Parij", "Lyubek"], "Van der Byurse oilasi nomidan."),
    ], terms=[
        ("Gildiya", "hunarmand yoki savdogarlar uyushmasi"),
        ("Yarmarka", "davriy yirik savdo"),
        ("Bank", "italyancha \"sarrof peshtaxtasi\""),
        ("Veksel", "pulni boshqa joyda olish hujjati"),
    ], dates=[
        ("1347–1351-yillar", "Qora o'lat"),
        ("1407-yil", "Genuyada ilk zamonaviy bank"),
        ("XII–XIV asrlar", "Shampan yarmarkalari"),
    ], people=[
        ("Medichilar", "Florensiya bankirlari"),
        ("Fuggerlar", "nemis bankirlari"),
        ("Jak Kyor", "fransuz savdogar-bankiri"),
    ]),

    topic(21, "Osiyo, Afrika va Amerika xalqlari iqtisodiy hayoti", TEXT[21], [
        tf("Ganada oltin va tuz \"so'zsiz\" ayirboshlangan.", "T", "Konlar joyini sir saqlash uchun."),
        tf("Inklarda fuqarolar soliq o'rniga mehnat majburiyatini o'tagan.", "T", "Bu mita deb atalgan."),
        tf("Atsteklar \"suzuvchi dalalar\"ni Tinch okeanda qurgan.", "F", "Ular ko'lning sayoz joylarida qurilgan."),
        tf("Inklar davlatida katta bozorlar bo'lgan.", "F", "Inklarda bozor bo'lmagan."),
        mcq("Atsteklarning \"suzuvchi dalalari\" qanday atalgan?", ["Chinampa", "Mita", "Manor", "Iqto"], "Yil bo'yi hosil berardi."),
        mcq("Gananing poytaxti qaysi?", ["Kumbi-Sale", "Timbuktu", "Kusko", "Gao"], "Yirik bozor shahri."),
        mcq("1324-yilda hajga borib, ko'p oltin tarqatgan hukmdor kim?", ["Mansa Muso", "Sundiata Keyta", "Sunni Ali", "Montezuma"], "Mali hukmdori."),
        mcq("Inklar baland tog'larda qaysi hayvonni boqqan?", ["Lama", "Tuya", "Ot", "Qo'y"], "Go'sht va jun uchun."),
    ], terms=[
        ("Chinampa", "atsteklarning suzuvchi dalasi"),
        ("Mita", "inklardagi mehnat majburiyati"),
        ("\"So'zsiz\" savdo", "tomonlar ko'rishmasdan mol almashishi"),
        ("Pud", "og'irlik o'lchovi (16,38 kg)"),
    ], dates=[
        ("1324-yil", "Mansa Musoning haj safari"),
        ("1405–1433-yillar", "Chjan Xe safarlari"),
    ], people=[
        ("Mansa Muso", "Mali hukmdori"),
        ("Chjan Xe", "Xitoy admirali"),
    ]),
]
