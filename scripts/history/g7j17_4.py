"""7-sinf «Jahon tarixi» (2017) — III bob, 15–21-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Cherkovning rasman bo'linishi — 1054-yil (darslikda faqat «XI asr o'rtasi»).
- Birinchi salib yurishida Quddus 1099-yilda olingan; so'nggi qal'a Akka 1291-yilda boy berilgan (sana qo'shildi).
- Quddusdagi qurbonlar soni (10 ming) manbalarda turlicha — aniq son berilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Jahon xalqlari o'rta asrlarning rivojlangan davrida"

TEXT = {
    15: [
        "## Qishloqdagi yangiliklar",
        "X–XI asrlarda Yevropada hayot yaxshilana boshladi. Dehqonlar og'ir plug va ot bo'yinturug'idan foydalandi. Dalani uchga bo'lib ekish yoyildi: biriga kuzda, biriga bahorda don ekilgan, uchinchisi dam olgan. Hosil ko'paydi. Endi ba'zi odamlar faqat hunarmandchilik bilan shug'ullana oldi.",
        "## Shaharlarning paydo bo'lishi",
        "Hunarmandlar qasr va monastirlar yonida, ko'prik va yo'l kesishgan joylarda o'rnashdi. Shunday joylar shaharga aylandi. Venetsiya, Genuya, Florensiya va Marsel eng oldin o'sgan shaharlardan edi.",
        "## Ozodlik uchun kurash",
        "Shahar senyorning yerida turgan. Senyor og'ir soliq olgan. Shuning uchun XII–XIII asrlarda shaharliklar erkinlik uchun kurashdi. Ba'zilari huquqni pulga sotib oldi, ba'zilari qurol ko'tardi. Ozod shaharni saylangan kengash boshqargan. Kengash binosi ratusha deb atalgan.",
        "## Shahar hayoti",
        "Shahar devor bilan o'ralgan. Ko'chalar tor va iflos bo'lgan. Yong'in va kasalliklar tez-tez bo'lib turgan. Ko'p shaharlarda 3–5 ming kishi yashagan. Eng yiriklarida aholi 80–100 mingga yetgan.",
        "## Sexlar",
        "Bir xil kasb ustalari sexga birlashgan. Sexning nizomi va oqsoqoli bo'lgan. U mahsulot sifatini va ish tartibini nazorat qilgan. Bola avval shogird, keyin xalfa bo'lgan. Usta bo'lish uchun juda chiroyli buyum yasab, sinovdan o'tish kerak edi. XIV–XV asrlarda ustalar xalfalarga yo'l bermay qo'ydi. Xalfalar kuniga 14–16 soat ishlagan. Ular o'z birodarliklarini tuzib, haqlari uchun kurashgan.",
    ],
    16: [
        "## Tovar xo'jaligi",
        "Ilgari odamlar hamma narsani o'zi uchun tayyorlagan. Bu natural xo'jalik deyiladi. Shaharlar o'sgach, buyumlar sotish uchun ham yasala boshladi. Buni tovar xo'jaligi deb ataymiz. Savdo uchun yo'l va ko'priklar qurildi.",
        "## Savdo yo'llari",
        "Ikki asosiy dengiz yo'li bor edi. Levant yo'li O'rta yer dengizi orqali Sharqqa olib borgan. U yerda Venetsiya va Genuya hukmron edi. Ular Sharqdan shoyi, chinni va ziravor keltirgan. Shimoliy yo'l Boltiq va Shimoliy dengizdan o'tgan. Undagi savdoni Ganza ittifoqi boshqargan. Bu ittifoqqa 70 dan ortiq shahar kirgan.",
        "## Marko Polo",
        "Venetsiyalik savdogar Marko Polo XIII asrda Xitoyga yetib bordi. U mo'g'ul xoni Xubilay saroyida 17 yil xizmat qildi. Qaytgach, ko'rganlari haqida kitob qoldirdi. Ikki asrdan keyin bu kitob Kolumbni ham ilhomlantirdi.",
        "## Bozor va yarmarkalar",
        "Bozorlar odatda haftada bir-ikki kun ishlagan. Yarmarka esa yilda bir necha marta bo'ladigan katta savdo edi. Unga turli mamlakat savdogarlari kelgan. Eng mashhuri Fransiyadagi Shampan yarmarkasi bo'lgan. U yerda tomoshalar ham ko'rsatilgan.",
        "## Banklar va birjalar",
        "Har shaharning o'z puli bo'lgani uchun pul almashtiruvchilar kerak edi. Italiyada ularning o'rindig'i \"banko\" deyilgan. Bank so'zi shundan chiqqan. Italiyaning yirik shaharlarida XIV–XV asrlarda banklar ko'paydi. Savdogarlar bitim tuzadigan joy birja deb ataldi. Birinchi birja 1409-yilda Bryuggeda ochildi.",
    ],
    17: [
        "## Sharqning yirik shaharlari",
        "Osiyoda shaharlar avval qal'a yoki boshqaruv markazi sifatida paydo bo'lgan. Keyin savdo va hunarmandchilik ularni o'stirgan. Chanyan, Kioto, Dehli, Bag'dod, Buxoro va Samarqand eng mashhurlari edi. Yevropadan farqli ravishda ular davlat yerida turgan. Shuning uchun ular senyorlarga qarshi kurashmagan.",
        "## Shahar qulayliklari",
        "Osiyo shaharlarida aholi Yevropadagidan ko'p edi. Xitoyda toza suv sopol quvurlardan kelgan. Axlat tashib ketilgan, yong'inga qarshi xizmat ham bo'lgan. XVI asrda Pekinda bir millionga yaqin odam yashagan.",
        "## O'rta Osiyo shaharlari",
        "Shahar markazida hukmdor qal'asi — ark turgan. Uning atrofi shahriston deb atalgan. Tashqaridagi rabodda hunarmandlar yashagan. Samarqand Amir Temur davrida dunyoga tanildi. Shoirlar uni \"yer yuzining sayqali\" deb atagan. Buxoro din, ilm va savdo markazi edi.",
        "## Hunarmandchilik",
        "Sharqda ham ustalar sexlarga birlashgan. Xitoyda sexga a'zo bo'lish majburiy edi. Xitoyliklar jonka degan ulkan kemalar yasagan. Unga 600–700 kishi sig'gan. Samarqand qog'ozi, G'ijduvon kulolchiligi va Eron gilamlari juda qadrlangan.",
        "## Savdo",
        "Savdo karvon yo'li va dengiz orqali olib borilgan. Bozorlar ko'pincha shahar darvozasi yonida bo'lgan. Katta bozor rastalarga bo'lingan. Har rastada bitta turdagi mol sotilgan. Ba'zi joylarda ko'chma bozorlar ham o'tkazilgan. O'rta Osiyo savdogarlari Buyuk Ipak yo'lining chorrahasida turib, Sharq va G'arbni bog'lagan.",
    ],
    18: [
        "## Xristianlikning yoyilishi",
        "Xristian dini IV asrdan german qabilalari orasida tarqala boshladi. V asr oxirida franklar qiroli Xlodvig uni qabul qildi. Angliya va Irlandiyadan chiqqan rohiblar uzoq yurtlarga ham borgan. Kiyev Rusi va Bolgariya dinni Vizantiyadan olgan.",
        "## Cherkovning bo'linishi",
        "Rim papasi va Konstantinopol patriarxi hokimiyat talashgan. 1054-yilda cherkov ikkiga bo'lindi. G'arbiysi katolik, sharqiysi pravoslav deb ataldi. Katoliklarda ibodat lotin tilida bo'lgan, ruhoniylar uylanmagan. Pravoslavlarda faqat rohiblar uylanmagan.",
        "## Cherkov boyligi",
        "Ekin yerlarining uchdan biri cherkovniki edi. Aholi hosilning o'ndan birini cherkovga bergan. Bu soliq ushr deyilgan. Cho'qintirish, nikoh va dafn uchun ham pul olingan. Cherkov indulgensiya degan yorliqlar sotgan. Go'yo u gunohlarni kechirgan.",
        "## Papaning kuchi",
        "Papa Innokentiy III (1198–1216) davrida cherkov eng kuchli bo'ldi. Papa itoatsiz davlatga interdikt e'lon qilishi mumkin edi. Bunda butun mamlakatda ibodat to'xtatilgan. Hatto qirollar ham papadan qo'rqqan. Rohiblar esa kitob ko'chirgan va bolalarni o'qitgan.",
        "## Inkvizitsiya",
        "Ba'zi odamlar cherkovning boyligini qoralagan. Ularni yeretiklar, ya'ni dindan qaytganlar deb atashgan. Ularga qarshi maxsus cherkov sudi — inkvizitsiya tuzildi. U odamlarni qiynoqqa solib, so'roq qilgan. Aybdor deb topilganlarni gulxanda yoqishgan. Bunday jazo autodafe deb atalgan. Inkvizitsiya ayniqsa Ispaniyada kuchli bo'lgan.",
    ],
    19: [
        "## Salib yurishlari nima?",
        "Salib yurishlari — G'arbiy Yevropa feodallarining Yaqin Sharqqa qilgan bosqinchilik urushlari. Ular 1096–1270-yillarda bo'lgan. Rasmiy maqsad Quddusni musulmonlardan tortib olish edi. Lekin cherkov va feodallar yangi yer va boylik ham xohlagan.",
        "## Sharqdagi vaziyat",
        "XI asr oxirida Kichik Osiyoning ko'p qismi saljuqiy turklar qo'lida edi. Quddusga boradigan ziyorat yo'li shu yerdan o'tgan. Musulmon hukmdorlar o'zaro urushgani uchun yo'l xavfli bo'lib qoldi. Vizantiya imperatori G'arbdan yordam so'radi.",
        "## Papaning chaqirig'i",
        "1095-yilda papa Urban II Fransiyaning Klermon shahrida nutq so'zladi. U xalqni Quddusga yurishga chaqirdi. Ishtirokchilarning gunohi kechirilishini va'da qildi. Sharqning boyliklarini ham maqtadi. Odamlar kiyimiga matodan xoch, ya'ni salib tikib oldi. \"Salibchi\" nomi shundan chiqqan.",
        "## Kimlar qatnashgan?",
        "Dehqonlar og'ir hayotdan qutulishni orzu qilgan. Ularning qarzi kechilgan, oilasi cherkov himoyasiga olingan. Ritsarlarning ko'pi kambag'al edi. Yevropada meros katta o'g'ilga tekkan. Bu tartib mayorat deyiladi. Kichik o'g'illar yer izlab yo'lga chiqqan.",
        "## Boshqa maqsadlar",
        "Gersog va qirollar yangi yerlarga hukmron bo'lishni istagan. Savdogarlar Sharq mollaridan boyib ketishni o'ylagan. Shu bilan birga, ko'pchilik bu ishni chindan ham muqaddas deb bilgan. Demak, yurishlarda diniy ishonch va boylikka intilish birga kelgan.",
    ],
    20: [
        "## Birinchi yurish",
        "1096-yilda Fransiya, Italiya va Germaniyadan ritsarlar Konstantinopolga to'plandi. Imperator Aleksey I ulardan sodiqlik qasamini oldi. 1099-yilda salibchilar Quddusni egalladi. Ular shaharda qirg'in qildi. Ko'p musulmon va yahudiy, ayollar va bolalar ham halok bo'ldi.",
        "## Salibchilar davlatlari",
        "Suriya va Falastinda salibchilar o'z davlatlarini tuzdi. Eng asosiysi Quddus qirolligi edi. Mahalliy dehqonlar qaram qilindi. Ular hosilning uchdan birini yangi xo'jayinlarga bergan. Qirolga va cherkovga ham soliq to'lagan. Shuning uchun xalq salibchilarni yomon ko'rgan va qo'zg'olonlar ko'targan.",
        "## Ritsarlik ordenlari",
        "Sharqda jangchi rohiblarning ordenlari paydo bo'ldi. Birinchisi gospitalyerlar edi. Keyin ular Rodosga, so'ng Maltaga ko'chgan. Tampliyerlar ziyoratchilarni qo'riqlagan va qarzga pul berib boyigan. Uchinchisi nemis ritsarlarining Tevton ordeni edi.",
        "## Ikkinchi yurish",
        "Musulmonlar asta-sekin kuch to'pladi va salibchilarni siqib bordi. XII asr o'rtasida ikkinchi yurish tashkil qilindi. Unda Fransiya qiroli ham qatnashdi. Lekin yurish muvaffaqiyatsiz tugadi.",
        "## Salohiddin Ayyubiy",
        "Misr sultoni Salohiddin Ayyubiy musulmonlarni birlashtirdi. 1187-yilda u Quddusni salibchilardan qaytarib oldi. Bunga javoban uchinchi yurish (1189–1192) boshlandi. Unga German imperatori, Fransiya va Angliya qirollari boshchilik qildi. Shunday kuchli qo'shin ham Quddusni ololmadi. Salohiddin dovyurakligi bilan raqiblari orasida ham hurmat qozondi.",
    ],
    21: [
        "## To'rtinchi yurish",
        "To'rtinchi yurish 1202–1204-yillarda bo'ldi. Salibchilar Venetsiya bilan kemalar haqida kelishdi, lekin pulni to'lay olmadi. Shunda ular Venetsiyaning raqibi Vizantiyaga qarshi yurdi. 1204-yilda Konstantinopol olindi va talandi. Xristianlar xristian shahrini bosib oldi.",
        "## Lotin imperiyasi",
        "Salibchilar bosib olgan yerda Lotin imperiyasini tuzdi (1204–1261). Dehqonlar ritsarlarga qaram bo'ldi. Cherkovga katolik ruhoniysi bosh bo'ldi. Yunonlar bunga qattiq qarshilik ko'rsatdi. Imperiya tezda mayda bo'laklarga ajraldi.",
        "## Vizantiyaning tiklanishi",
        "Nikeya shahrida yunon davlati saqlanib qolgan edi. 1261-yilda nikeyaliklar Konstantinopolni osongina qaytarib oldi. Chunki lotinlar qo'shini shahardan tashqarida edi, aholi esa darvozani ochib berdi. Mixail VIII Paleolog imperator bo'ldi. Lekin Vizantiya avvalgi kuchini tiklay olmadi.",
        "## Yurishlarning tugashi",
        "Fransiya qiroli Lyudovik IX 1270-yilda so'nggi yirik yurishga chiqdi. U ham natija bermadi. 1291-yilda salibchilar Sharqdagi oxirgi qal'asi Akkani yo'qotdi. Yevropada shaharlar o'sdi, qirollar kuchaydi. Odamlar uyda ham ish topa boshladi. Shuning uchun uzoq urushlarga qiziqish so'ndi.",
        "## Oqibatlari",
        "Yurishlarda juda ko'p odam halok bo'ldi. Sharqda mustahkam xristian davlati tuzilmadi. Biroq yevropaliklar Sharq madaniyati bilan tanishdi. Savdo kuchaydi. Feodallarga qimmat mollar uchun pul kerak bo'ldi. Ular dehqonlardan soliqni pul bilan ola boshladi, ba'zilarini to'lov evaziga ozod qildi.",
    ],
}

TOPICS = [
    topic(15, "Yevropada o'rta asr shaharlari", TEXT[15], [
        tf("Sex bir xil kasb ustalarini birlashtirgan.", "T", "Uning o'z nizomi bo'lgan."),
        tf("O'rta asr shaharlarining ko'chalari keng va toza edi.", "F", "Ular tor va iflos bo'lgan."),
        tf("Ratusha — shahar kengashi binosi.", "T", "Ozod shaharni kengash boshqargan."),
        tf("Shogird sinovsiz darrov usta bo'lgan.", "F", "Avval xalfa bo'lib, namunali buyum yasashi kerak edi."),
        mcq("Uch dalali ekishda uchinchi dala nima qilingan?", ["Dam olgan", "Sotilgan", "Suvga bostirilgan", "Qurilish qilingan"], "Yer kuchini tiklagan."),
        mcq("Shaharliklar kimga qarshi kurashgan?", ["Senyorlarga", "Xalfalarga", "Rohiblarga", "Sayyohlarga"], "Og'ir soliqlardan qutulish uchun."),
        mcq("Xalfalar nega birodarlik tuzdi?", ["Haqlarini himoya qilish uchun", "Urushga borish uchun", "Dengiz savdosi uchun", "Soliq yig'ish uchun"], "Ustalar ularga yo'l bermagan."),
        mcq("Ko'pchilik shaharda qancha odam yashagan?", ["3–5 ming", "1 million", "50 kishi", "500 ming"], "Yiriklarida 80–100 ming."),
    ], terms=[
        ("Sex", "bir kasb ustalarining uyushmasi"),
        ("Xalfa", "usta qo'lida ishlaydigan malakali ishchi"),
        ("Ratusha", "shahar kengashi binosi"),
    ], dates=[
        ("X–XI asrlar", "shaharlar o'sa boshladi"),
        ("XII–XIII asrlar", "shaharlarning ozodlik kurashi"),
    ]),

    topic(16, "Tovar ishlab chiqarishning yuksalishi. Bozor va yarmarkalar", TEXT[16], [
        tf("Bank so'zi italyancha \"o'rindiq\"dan kelib chiqqan.", "T", "Pul almashtiruvchi banko yonida o'tirgan."),
        tf("Ganza — italyan savdogarining ismi.", "F", "Ganza — shimoliy shaharlar ittifoqi."),
        tf("Shampan yarmarkasi Fransiyada bo'lgan.", "T", "Yevropadagi eng mashhur yarmarka."),
        tf("Marko Polo Amerikani kashf qilgan.", "F", "U Xitoyga borgan sayyoh."),
        mcq("Birinchi birja qayerda ochildi?", ["Bryuggeda", "Londonda", "Kiyevda", "Rimda"], "1409-yilda."),
        mcq("Levant yo'lida qaysi shaharlar hukmron edi?", ["Venetsiya va Genuya", "London va Parij", "Kiyev va Novgorod", "Kyoln va Lyubek"], "O'rta yer dengizi savdosi."),
        mcq("Natural xo'jalik nima?", ["Hamma narsa o'zi uchun tayyorlanadi", "Hamma narsa sotiladi", "Faqat oltin qazib olinadi", "Faqat kema yasaladi"], "Tovar xo'jaligining teskarisi."),
        mcq("Marko Polo kimning saroyida xizmat qildi?", ["Xubilayning", "Buyuk Karlning", "Salohiddinning", "Botuxonning"], "Xitoyda, 17 yil."),
    ], terms=[
        ("Yarmarka", "ma'lum vaqtda o'tadigan katta savdo"),
        ("Birja", "savdo bitimlari tuziladigan joy"),
        ("Tovar xo'jaligi", "sotish uchun mahsulot yetishtirish"),
    ], dates=[
        ("XIV–XV asrlar", "Italiyada banklar ko'paydi"),
        ("1409-yil", "Bryugge birjasi"),
    ], people=[("Marko Polo", "venetsiyalik sayyoh")]),

    topic(17, "Osiyo mamlakatlarining o'rta asr shaharlari", TEXT[17], [
        tf("Osiyo shaharlari davlat yerida turgan.", "T", "Senyorga qarshi kurash bo'lmagan."),
        tf("Ark — hunarmandlar mahallasi.", "F", "Ark — hukmdor qal'asi."),
        tf("Jonka — yirik Xitoy kemasi.", "T", "600–700 kishi sig'gan."),
        tf("Xitoyda sexga kirish ixtiyoriy edi.", "F", "Barcha ustalar uchun majburiy bo'lgan."),
        mcq("Rabodda kimlar yashagan?", ["Hunarmandlar", "Hukmdor", "Faqat askarlar", "Chet el elchilari"], "Shaharning tashqi qismi."),
        mcq("\"Yer yuzining sayqali\" deb qaysi shahar atalgan?", ["Samarqand", "Kioto", "Pekin", "Dehli"], "Amir Temur poytaxti."),
        mcq("Samarqandning qaysi mahsuloti mashhur edi?", ["Qog'oz", "Choy", "Kahrabo", "Vino"], "Chet elliklar uni qadrlagan."),
        mcq("Xitoy shaharlarida suv qanday kelgan?", ["Sopol quvurlar orqali", "Faqat yomg'irdan", "Temir vagonda", "Kemada"], "Toza suv ta'minoti yo'lga qo'yilgan."),
    ], terms=[
        ("Ark", "shahar ichidagi hukmdor qal'asi"),
        ("Rabod", "shaharning hunarmandlar yashagan tashqi qismi"),
        ("Rasta", "bozordagi do'konlar qatori"),
        ("Jonka", "katta Xitoy kemasi"),
    ], dates=[("XIV asr oxiri", "Samarqand Amir Temur poytaxti")]),

    topic(18, "O'rta asrlarda xristianlik", TEXT[18], [
        tf("Cherkov 1054-yilda ikkiga bo'lindi.", "T", "Katolik va pravoslav cherkovlariga."),
        tf("Ushr — hosilning yarmi.", "F", "Hosilning o'ndan biri."),
        tf("Indulgensiya gunohlarni kechirish yorlig'i.", "T", "Cherkov uni sotgan."),
        tf("Katolik ruhoniylari uylanishi shart edi.", "F", "Ularga uylanish taqiqlangan."),
        mcq("Inkvizitsiya nima?", ["Cherkov sudi", "Savdo yo'li", "Maktab", "Bayram"], "Yeretiklarni jazolagan."),
        mcq("Interdikt nimani anglatadi?", ["Ibodatlarning taqiqlanishi", "Toj kiyish", "Yer solig'i", "Salib yurishi"], "Papaning og'ir jazosi."),
        mcq("Papalik kimning davrida eng kuchli bo'ldi?", ["Innokentiy III", "Lev III", "Urban II", "Silvestr II"], "1198–1216-yillar."),
        mcq("G'arbda ibodat qaysi tilda o'tgan?", ["Lotin", "Yunon", "Nemis", "Slavyan"], "Sharqda yunoncha bo'lgan."),
    ], terms=[
        ("Katolik", "G'arbiy xristian cherkovi"),
        ("Pravoslav", "Sharqiy xristian cherkovi"),
        ("Yeretik", "cherkov ta'limotiga qarshi chiqqan kishi"),
        ("Indulgensiya", "gunohni kechirish yorlig'i"),
    ], dates=[("1054-yil", "cherkovning bo'linishi")], people=[("Innokentiy III", "eng qudratli Rim papasi")]),

    topic(19, "Salib yurishlari", TEXT[19], [
        tf("Salib yurishlari 1096-yilda boshlandi.", "T", "1270-yilgacha davom etdi."),
        tf("Yurishga papa Innokentiy III birinchi bo'lib chaqirdi.", "F", "Papa Urban II, 1095-yilda."),
        tf("Vizantiya imperatori G'arbdan yordam so'ragan.", "T", "Saljuqiylar unga xavf solgan."),
        tf("Yurishlarda faqat qirollar qatnashgan.", "F", "Dehqon, ritsar va savdogarlar ham borgan."),
        mcq("Mayorat nima?", ["Merosni katta o'g'il olishi", "Salibchi kiyimi", "Cherkov jarimasi", "Dengiz solig'i"], "Kichik o'g'illar yersiz qolgan."),
        mcq("Urban II qayerda nutq so'zladi?", ["Klermonda", "Quddusda", "Venetsiyada", "Parijda"], "Fransiyaning janubida."),
        mcq("\"Salibchi\" nomi nimadan?", ["Kiyimga tikilgan xochdan", "Shahar nomidan", "Qurol nomidan", "Papa ismidan"], "Matodan qirqib tikishgan."),
        mcq("Savdogarlar nimani xohlagan?", ["Sharq savdosidan boyishni", "Rohib bo'lishni", "Yer haydashni", "Papa bo'lishni"], "Sharq mollari qimmat turgan."),
    ], terms=[
        ("Salib yurishi", "ritsarlarning Yaqin Sharqqa bosqini"),
        ("Mayorat", "merosning katta o'g'ilga o'tishi"),
    ], dates=[
        ("1095-yil", "Klermon yig'ini"),
        ("1096–1270-yillar", "salib yurishlari davri"),
    ], people=[("Urban II", "yurishga chaqirgan Rim papasi")]),

    topic(20, "Dastlabki salib yurishlari", TEXT[20], [
        tf("Quddusni 1187-yilda Salohiddin qaytarib oldi.", "T", "U Misr sultoni edi."),
        tf("Uchinchi yurishda salibchilar Quddusni oldi.", "F", "Yurish muvaffaqiyatsiz tugadi."),
        tf("Tampliyerlar ritsarlik ordeni edi.", "T", "Ziyoratchilarni qo'riqlagan."),
        tf("Mahalliy aholi salibchilardan mamnun edi.", "F", "Og'ir soliqlar tufayli qo'zg'olon ko'targan."),
        mcq("Salibchilar Quddusni birinchi marta qachon oldi?", ["1099-yil", "1096-yil", "1204-yil", "1291-yil"], "Birinchi yurish oxirida."),
        mcq("Tevton ordenida asosan kimlar bo'lgan?", ["Nemislar", "Arablar", "Yunonlar", "Inglizlar"], "Nemis ordeni ham deyiladi."),
        mcq("Salibchilarning asosiy davlati qaysi?", ["Quddus qirolligi", "Lotin imperiyasi", "Nikeya", "Misr"], "Falastinda tuzilgan."),
        mcq("Uchinchi yurish sababi nima?", ["Quddusning boy berilishi", "Venetsiya qarzi", "Vizantiya qulashi", "Ocharchilik"], "1187-yilgi voqeaga javob."),
    ], terms=[
        ("Orden", "o'z nizomiga ega rohib yoki ritsarlar uyushmasi"),
        ("Gospitalyerlar", "birinchi ritsarlik ordeni"),
        ("Tampliyerlar", "ziyoratchilarni qo'riqlagan orden"),
    ], dates=[
        ("1096–1099-yillar", "birinchi yurish"),
        ("1187-yil", "Quddus musulmonlarga qaytdi"),
        ("1189–1192-yillar", "uchinchi yurish"),
    ], people=[
        ("Aleksey I", "Vizantiya imperatori"),
        ("Salohiddin Ayyubiy", "Misr sultoni"),
    ]),

    topic(21, "Keyingi salib yurishlari", TEXT[21], [
        tf("Salibchilar 1204-yilda Konstantinopolni oldi.", "T", "To'rtinchi yurishda."),
        tf("Lotin imperiyasi 500 yil yashadi.", "F", "1204–1261-yillarda mavjud bo'lgan."),
        tf("Vizantiya 1261-yilda tiklandi.", "T", "Mixail VIII Paleolog davrida."),
        tf("Salib yurishlari o'z maqsadiga to'liq yetdi.", "F", "Sharqda mustahkam davlat tuzilmadi."),
        mcq("Salibchilar nega Vizantiyaga yurdi?", ["Venetsiyaga qarzdor bo'lgani uchun", "Adashib qolgani uchun", "Papa buyurgani uchun", "Turklar so'ragani uchun"], "Vizantiya Venetsiyaning raqibi edi."),
        mcq("So'nggi yirik yurishga kim boshchilik qildi?", ["Lyudovik IX", "Filipp IV", "Richard I", "Fridrix I"], "1270-yilda."),
        mcq("Konstantinopolni kimlar qaytarib oldi?", ["Nikeyaliklar", "Venetsiyaliklar", "Arablar", "Bolgarlar"], "Aholi darvozani ochgan."),
        mcq("Yurishlarning ijobiy natijasi nima?", ["Sharq madaniyati bilan tanishuv", "Quddusning olinishi", "Urushlarning tugashi", "Papaning ketishi"], "Savdo ham kuchaydi."),
    ], terms=[("Lotin imperiyasi", "salibchilar Vizantiya yerida tuzgan davlat")], dates=[
        ("1202–1204-yillar", "to'rtinchi yurish"),
        ("1204–1261-yillar", "Lotin imperiyasi"),
        ("1270-yil", "so'nggi yirik yurish"),
        ("1291-yil", "Akka boy berildi"),
    ], people=[
        ("Mixail VIII Paleolog", "Vizantiyani tiklagan imperator"),
        ("Lyudovik IX", "Fransiya qiroli"),
    ]),
]
