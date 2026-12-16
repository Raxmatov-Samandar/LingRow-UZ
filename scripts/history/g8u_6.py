"""8-sinf «O'zbekiston tarixi» (2023) — 12, 13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: darslikdagi "Azov daryosi bo'yidagi Azov qo'rg'oni" o'rniga "Don daryosi quyilishidagi Azoq";
Anqara jangi sanasi manbalarda 20- va 28-iyul deb turlicha beriladi — "1402-yil iyulida" deb yozildi;
Boyazid vafotidan keyin taxt masalasi murakkab bo'lgani uchun "o'g'illaridan biri" deb umumlashtirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    12: [
        "## XIV asr oxiridagi xalqaro vaziyat",
        "XIV asr oxirida Amir Temur davlati, Usmoniylar (Turkiya), Misr va Oltin O'rda eng qudratli davlatlar edi. Temur uchun eng katta xavf shimoldagi Oq O'rda va Oltin O'rda bo'lib, Jo'chi ulusi birlashsa, butun Turonga yana tahdid solishi mumkin edi. 1376-yilda Oq O'rda hokimi O'rusxon qurultoyda raqiblarini qatl ettirganda, To'xtamish Samarqandga, Temur huzuriga qochib keldi va uning yordamida taxtni egalladi. Ammo To'xtamish yaxshilikni tez unutdi: 1385-yilda Temur davlatiga qarashli Ozarbayjonni egallashga urindi va ikki hukmdor orasida urushlar boshlandi.",
        "## Qunduzcha va Terek janglari",
        "1391-yilda Dashti Qipchoqqa yurgan Temur Ulug'tog' yonbag'rida yurish xotirasiga turkiy yozuvli bitiktosh o'rnattirdi (hozir Sankt-Peterburgdagi Ermitajda). Shu yili Qunduzcha jangida To'xtamish yengildi. To'xtamish Misr va Usmoniylar bilan ittifoq tuzib, yana hujumga o'tdi. 1395-yil aprelida Shimoliy Kavkazdagi Terek daryosi bo'yida hal qiluvchi jang bo'ldi. Klavixoning yozishicha, Temur lashkargohda ayollarga dubulg'a kiydirib, jangchilar o'rnida qoldirgan, o'zi esa asosiy qo'shin bilan tunda daryodan kechib o'tib, dushmanning ortidan chiqqan. To'xtamish qochdi; Temur Don bo'yidagi Azoqni, Ryazan va Yelets yerlarini, Oltin O'rda poytaxti Saroy Berkani egalladi. Natijada xalqaro savdo yo'llari yana janubga, Movarounnahr orqali o'tadigan an'anaviy yo'nalishga qaytdi.",
        "## Hindiston yurishi",
        "1398-yil mayida Temur 92 ming askar bilan Hindistonga yurdi, Kobul va Mo'ltonni egallab, Hind daryosidan o'tdi. Dekabrda Dehli sultoni Mahmud bilan jangda hindlar 120 ta sovut kiygan jangovar fil bilan chiqdi. Temur qo'shin oldiga xandaq qazdirdi, fillarga qarshi temir tikanlar tayyorlatdi. Dushman tor-mor etildi; jangda 16 yoshli Xalil Sulton bir filni haydab keltirib, qahramonlik ko'rsatdi. Yurish 1399-yil bahorida tugadi. Shu yurishda bergan va'dasiga ko'ra Temur Samarqandda jome masjidini qurdirdi: toshlarni tashishda Hindistondan keltirilgan 95 fil ishlatildi.",
        "## Anqara jangi",
        "Usmoniylar sultoni Boyazid tezkor g'alabalari uchun \"Yildirim\" (chaqmoq) laqabini olgan, 1396-yilda Nikopol yaqinida Yevropa salibchilarini yengib, Konstantinopolni qamal qilgan edi. U Misr sultoni, Qoraqo'yunli Qora Yusuf va Sulton Ahmad Jaloyir bilan Temurga qarshi ittifoq tuzdi; Misr Temurning elchilarini zindonga tashladi. 1400-yil kuzida Temur Suriyada Halab va boshqa shaharlarni egalladi. Boyazid bilan to'rt marta maktub almashilgan bo'lsa-da, kelishuvga erishilmadi va 1402-yil iyulida Anqara yaqinida jang bo'ldi. Temur dushman qanotlarini qurshab oldi, Boyazid qo'shinining bir qismi muzokaralar orqali uning tomoniga o'tdi. Boyazid asirga tushdi; Temur unga izzat ko'rsatdi, 1403-yilda Boyazid vafot etgach, taxtni uning o'g'illaridan biriga qoldirdi. Usmoniylar davlati Yevropa bilan oradagi \"devor\" sifatida saqlab qolindi.",
        "## Xitoy yurishi va Temurning vafoti",
        "Min imperatorlari qo'shni davlatlarni o'ziga qaram deb bilib, Temurdan o'lpon talab qildi. 1404-yil oxirida Temur 200 ming qo'shin bilan Xitoyga yo'lga chiqdi. O'sha qish nihoyatda qattiq keldi, Sirdaryo qalin muzlab qoldi. O'trorda Temur qattiq shamollab qoldi va 1405-yil 18-fevralda vafot etdi. U Movarounnahrda mo'g'ul zulmini tugatib, Eron, Iroq, Kavkaz, Oltin O'rda va Shimoliy Hindistongacha cho'zilgan ulkan saltanat barpo etdi. Valiahd nabirasi Muhammad Sulton 1403-yilda vafot etgan bo'lib, Go'ri Amir maqbarasiga dafn etilgan edi.",
    ],
    13: [
        "## O'sha davrdagi \"dunyo\"",
        "XV asr boshida Amerika, Avstraliya va Okeaniya hali kashf etilmagan, \"dunyo\" deganda Yevropa, Osiyo va Shimoliy Afrika tushunilgan. Bu dunyo uchun Amir Temurning faoliyati hal qiluvchi ahamiyatga ega bo'ldi: u o'z yurtini va qo'shni mamlakatlarni mo'g'ul hukmronligidan xalos etdi, Anqaradagi g'alabasi bilan esa Bolqon va Yevropani Boyazid tajovuzidan qutqardi. Nizomiddin Shomiy \"Zafarnoma\"da Temur davrida yo'llar shunchalik xavfsiz bo'lganki, savdogarlargina emas, beva ayollar ham Xo'tandan Misrgacha qimmatbaho mollar olib yurganini yozadi.",
        "## Yevropa bilan elchilik aloqalari",
        "Temur Usmoniylarni yenggach ham Turkiyani mustamlaka qilmadi, boshqaruvni Usmoniylar sulolasida qoldirdi; Nikopolda asir tushgan salibchilar ozod etildi, Bosfor qamali yarim asrga to'xtadi. Angliya, Fransiya va Ispaniya qirollari Temurni g'alaba bilan tabrikladi, uni \"Yevropaning xaloskori\" deb ulug'laganlar ham bo'ldi. 1402-yil yozida Temur Fransiya qiroli Karl VI va Angliya qiroli Genrix IV ga maktublar yo'lladi. Karl VI ga yozgan maktubida u ikki mamlakat savdogarlari bir-birining yurtida erkin va xavfsiz savdo qilishini taklif etib, \"Dunyo savdo ahli bilan obod bo'ladi\" degan fikrni bildirgan. Elchilar Parijga 1403-yil mayida yetib bordi, Karl VI 15-iyunda taklifni mamnuniyat bilan qabul qilganini bildirdi. G'arbiy viloyatlar hokimi Mironshoh nasroniy savdogarlar xavfsizligini ta'minlagani uchun G'arbda \"katolik oqimining homiysi\" deb tanilgan.",
        "## Ispaniya elchilari va Klavixo",
        "Kastiliya (Ispaniya) qiroli Genrix III 1402-yilda Temur va Boyazid haqida ma'lumot to'plash uchun elchilar yubordi. Temur ularni qabul qilib, qirolga maktub va sovg'alar bilan birga o'z elchisi Muhammadqozini ham jo'natdi. Ikkinchi elchilar guruhi tarkibidagi Rui Gonsales de Klavixo 1404-yilda Samarqandda tantanali qabul qilindi. Uning \"Samarqandga sayohat kundaligi\" Temur saroyi va poytaxt hayoti haqidagi muhim manbadir.",
        "## Xitoy va xalqaro savdo",
        "Xitoyning Min imperatorlari Temur elchilarining sovg'alarini o'lpon deb hisoblagan. Klavixoning yozishicha, 1404-yilda Samarqandga kelgan Xitoy elchilari boshqa elchilardan yuqoriga o'tqazilganda, Temur ularni quyiroqqa o'tkazishni buyurgan. Temur Samarqand atrofidagi qishloqlarga Damashq, Misr, Bag'dod, Sultoniya va Sheroz nomlarini berdi — poytaxt dunyoning eng mashhur shaharlaridan ustun turishi kerak edi. Samarqandga Hindistondan qimmatbaho toshlar, Xitoydan atlas, choy va mushk keltirilgan; Klavixo Xitoy poytaxti Xonbaliqdan 800 tuyalik karvon kelganini qayd etgan. Buyuk ipak yo'lida karvonlar xavfsizligini ta'minlash Sharq bilan G'arb orasidagi savdo va elchilik aloqalarini kengaytirdi.",
    ],
}

TOPICS = [
    topic(12, "Amir Temurning davlat chegaralarini mustahkamlashi", TEXT[12], [
        tf("To'xtamish dastlab Amir Temur yordamida hokimiyatga kelgan.", "T", "U O'rusxondan qochib, Samarqandga kelgan edi."),
        tf("Terek daryosi bo'yidagi jang 1395-yilda bo'lgan.", "T", "1395-yil aprelida."),
        tf("Anqara jangida Boyazid Yildirim g'alaba qozongan.", "F", "Boyazid yengilib, asirga olingan."),
        tf("Amir Temur Xitoy yurishi paytida Pekinni egallagan.", "F", "U yurish boshida O'trorda vafot etgan."),
        mcq("Amir Temur qayerda va qachon vafot etgan?", ["O'trorda, 1405-yil 18-fevral", "Samarqandda, 1404-yil", "Anqarada, 1402-yil", "Keshda, 1405-yil"], "Xitoyga yurish paytida."),
        mcq("Boyazidning \"Yildirim\" laqabi nimani anglatadi?", ["Chaqmoq", "Arslon", "Temir", "Bo'ron"], "Tezkor g'alabalari uchun berilgan."),
        mcq("Hindiston yurishi qaysi yillarda bo'lgan?", ["1398–1399", "1391–1392", "1400–1402", "1386–1388"], "1398-yil mayida boshlangan."),
        mcq("Ulug'tog'dagi bitiktosh hozir qayerda saqlanadi?", ["Ermitaj muzeyida", "Samarqand muzeyida", "Luvrda", "Britaniya muzeyida"], "Sankt-Peterburgdagi Ermitajda."),
    ], terms=[
        ("Bitiktosh", "yozuv o'yilgan yodgorlik toshi"),
        ("Hirovul", "qo'shinning oldingi qismi"),
        ("Valiahd", "taxt vorisi"),
        ("O'lpon", "tobe davlat to'laydigan soliq"),
    ], dates=[
        ("1391-yil", "Qunduzcha jangi"),
        ("1395-yil", "Terek daryosi bo'yidagi jang"),
        ("1398–1399-yillar", "Hindiston yurishi"),
        ("1402-yil", "Anqara jangi"),
        ("1405-yil 18-fevral", "Amir Temur vafot etdi"),
    ], people=[
        ("To'xtamish", "Oltin O'rda xoni"),
        ("Boyazid Yildirim", "Usmoniylar sultoni"),
        ("Xalil Sulton", "Temurning nabirasi"),
        ("Muhammad Sulton", "Temurning valiahd nabirasi"),
    ]),

    topic(13, "Amir Temurning tashqi siyosati", TEXT[13], [
        tf("Amir Temur Anqara g'alabasidan keyin Turkiyani o'z o'g'liga topshirgan.", "F", "U boshqaruvni Usmoniylar sulolasida qoldirgan."),
        tf("Amir Temur Fransiya qiroli Karl VI bilan yozishgan.", "T", "Savdo aloqalarini taklif qilgan."),
        tf("Klavixo Angliya qirolining elchisi bo'lgan.", "F", "U Kastiliya (Ispaniya) qiroli Genrix III elchilaridan biri edi."),
        tf("Amir Temur Samarqand atrofidagi qishloqlarga mashhur shaharlar nomini bergan.", "T", "Damashq, Misr, Bag'dod, Sheroz kabi."),
        mcq("G'arbda \"katolik oqimining homiysi\" deb tanilgan temuriy kim?", ["Mironshoh", "Shohrux", "Umarshayx", "Xalil Sulton"], "G'arbiy viloyatlar hokimi Mironshoh."),
        mcq("Temurning elchisi sifatida Ispaniyaga kim yuborilgan?", ["Muhammadqozi", "Hoji Sayfiddin", "Alafa tavochi", "Jaloliddin Keshiy"], "Muhammadqozi."),
        mcq("Klavixo Samarqandda qaysi yili bo'lgan?", ["1404", "1395", "1370", "1410"], "1404-yilda."),
        mcq("Temur Angliyaning qaysi qiroliga maktub yo'llagan?", ["Genrix IV", "Karl VI", "Genrix III", "Richard I"], "Genrix IV ga."),
    ], terms=[
        ("Diplomatiya", "davlatlar o'rtasidagi elchilik munosabatlari"),
        ("Elchi", "davlat nomidan boshqa davlatga yuborilgan vakil"),
        ("Mustamlaka", "boshqa davlatga qaram qilingan hudud"),
    ], dates=[
        ("1402-yil", "Fransiya va Angliyaga maktublar"),
        ("1403-yil 15-iyun", "Karl VI ning javob maktubi"),
        ("1404-yil", "Klavixo Samarqandda"),
    ], people=[
        ("Karl VI", "Fransiya qiroli"),
        ("Genrix IV", "Angliya qiroli"),
        ("Genrix III", "Kastiliya qiroli"),
        ("Rui Gonsales de Klavixo", "ispan elchisi, sayohatnoma muallifi"),
        ("Nizomiddin Shomiy", "\"Zafarnoma\" muallifi"),
    ]),
]
