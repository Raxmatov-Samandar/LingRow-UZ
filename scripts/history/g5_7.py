"""5-sinf «Tarixdan hikoyalar» — IX–X boblar (39–44-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_7 import TEXT

CH9 = "IX bob. Insoniyat tarixidagi jahon urushlari"
CH10 = "X bob. Jahonda tinchlik va hamkorlik uchun kurash"

CH9_TOPICS = [
    topic(39, "Birinchi jahon urushi", TEXT[39], [
        tf("Birinchi jahon urushi 1914–1918-yillarda bo'lgan.", "T", "To'rt yildan ortiq davom etgan."),
        tf("Rossiya \"Uchlar ittifoqi\" a'zosi bo'lgan.", "F", "Rossiya Buyuk Britaniya va Fransiya bilan birga \"Antanta\"da bo'lgan."),
        tf("Urushda suvosti kemalari, xlorli gaz va tanklar qo'llanilgan.", "T", "Bular o'sha davr uchun mutlaqo yangi qurollar edi."),
        tf("\"Luzitaniya\" kemasining barcha yo'lovchilari qutqarilgan.", "F", "Hujum oqibatida yo'lovchilarning ko'pchiligi halok bo'lgan."),
        mcq("Urush qanday voqea bilan boshlangan?", ["Avstriya-Vengriyaning Serbiyaga hujumi", "Germaniyaning Polshaga hujumi", "Yaponiyaning AQShga hujumi", "Rossiyaning Fransiyaga hujumi"], "1914-yil yozida."),
        mcq("Urush oxiriga borib nechta davlatni qamrab olgan?", ["38 ta", "60 dan ortiq", "12 ta", "100 ta"], "38 davlat."),
        mcq("Urushdan eng ko'p boyib chiqqan davlat qaysi?", ["AQSh", "Germaniya", "Rossiya", "Avstriya-Vengriya"], "AQSh qurol sotib, qarz berib boyidi."),
        mcq("Birinchi jahon urushida necha kishi halok bo'lgan?", ["10 million", "60 million", "1 million", "38 million"], "10 million halok, 20 million yarador."),
    ], terms=[
        ("Mustamlakachi davlat", "boshqa davlat hududlarini zo'rlik bilan bosib olgan davlat"),
        ("Antanta", "Buyuk Britaniya, Fransiya va Rossiya ittifoqi"),
        ("Uchlar ittifoqi", "Germaniya, Avstriya-Vengriya va Italiya ittifoqi"),
    ], dates=[
        ("1914-yil yozi", "Birinchi jahon urushi boshlandi"),
        ("1917-yil", "AQSh urushga qo'shildi; Rossiyada Romanovlar hokimiyati qulagan"),
        ("1918-yil kuzi", "Urush tugadi"),
    ]),

    topic(40, "Ikkinchi jahon urushi", TEXT[40], [
        tf("Ikkinchi jahon urushi Germaniyaning Polshaga hujumi bilan boshlangan.", "T", "1939-yil 1-sentabrda."),
        tf("Germaniya Buyuk Britaniyani bosib olgan.", "F", "Britaniyaning kuchli floti va havo kuchlari tufayli uni bosib ololmagan."),
        tf("Ikkinchi jahon urushi olti yil davom etgan.", "T", "1939–1945-yillar."),
        tf("Gitler Germaniyasi Turkiya bilan ittifoq tuzgan.", "N", "Matnda faqat Italiya va Yaponiya bilan ittifoq aytilgan."),
        mcq("Germaniya Sovet Ittifoqiga qachon hujum qilgan?", ["1941-yil 22-iyun", "1939-yil 1-sentabr", "1945-yil 8-may", "1940-yil 22-iyun"], "1941-yil 22-iyun."),
        mcq("Polsha necha kunda taslim bo'lgan?", ["17 kunda", "6 kunda", "45 kunda", "100 kunda"], "17 kunda."),
        mcq("Urush qachon to'liq tugagan?", ["1945-yil 2-sentabr — Yaponiya taslim bo'lgach", "1945-yil 8-may", "1944-yil dekabr", "1946-yil"], "8-mayda Germaniya, 2-sentabrda Yaponiya taslim bo'lgan."),
        mcq("Ikkinchi jahon urushida necha kishi halok bo'lgan?", ["60 milliondan ortiq", "10 million", "16 million", "90 million"], "60 mln dan ortiq halok, 90 mln dan ortiq yarador."),
    ], terms=[
        ("Fashizm", "bir millatni boshqalardan ustun qo'yuvchi zo'ravon tuzum"),
        ("So'zsiz taslim", "hech qanday shartsiz yengilganini tan olish"),
        ("O'lim lageri", "fashistlar odamlarni ommaviy o'ldirgan qamoqxona"),
    ], dates=[
        ("1933-yil", "Gitler Germaniyada hokimiyatga keldi"),
        ("1939-yil 1-sentabr", "Ikkinchi jahon urushi boshlandi"),
        ("1941-yil 22-iyun", "Germaniya SSSRga hujum qildi"),
        ("1945-yil 8-may", "Germaniya taslim bo'ldi"),
        ("1945-yil 2-sentabr", "Yaponiya taslim bo'ldi"),
    ], people=[
        ("Adolf Gitler", "fashistlar Germaniyasi yo'lboshchisi"),
    ]),

    topic(41, "O'zbekistonning buyuk g'alabaga qo'shgan hissasi", TEXT[41], [
        tf("Urushda O'zbekistondan 1,5 milliondan ortiq jangchi qatnashgan.", "T", "1 million 500 mingdan ortiq."),
        tf("O'zbekistonga ko'chirilganlarning hammasi kattalar bo'lgan.", "F", "Ulardan 200 mingi yetim bolalar edi."),
        tf("Shomahmudovlar oilasi 13 nafar bolani farzandlikka olgan.", "T", "Turli millatga mansub bolalarni."),
        tf("Sobir Rahimov urushdan keyin Toshkent shahri rahbari bo'lgan.", "F", "U 1945-yil 26-martda jangda halok bo'lgan."),
        mcq("O'zbekiston frontga nechta samolyot yetkazib bergan?", ["2100 ta", "280 ta", "1700 ta", "650 ta"], "2100 samolyot va 1700 dan ortiq motor."),
        mcq("Nechta o'zbekistonlik \"Sovet Ittifoqi Qahramoni\" bo'lgan?", ["280 nafar", "82 nafar", "13 nafar", "500 nafar"], "280 nafar."),
        mcq("Aholi mudofaa jamg'armasiga qancha oltin topshirgan?", ["55 kg ga yaqin", "650 kg", "5 tonna", "13 kg"], "55 kg ga yaqin tilla."),
        mcq("Urushda qancha o'zbekistonlik halok bo'lgan?", ["500 mingdan ortiq", "60 ming", "1,5 million", "200 ming"], "500 mingdan ortiq."),
    ], terms=[
        ("Front", "urush harakatlari bo'layotgan hudud"),
        ("Mudofaa jamg'armasi", "urush ehtiyojlari uchun to'plangan mablag'"),
        ("Bronepoyezd", "zirhli, qurollangan poyezd"),
    ], dates=[
        ("1941–1945-yillar", "O'zbekiston frontni ta'minladi"),
        ("1945-yil 26-mart", "General Sobir Rahimov halok bo'ldi"),
    ], people=[
        ("Sobir Rahimov", "general-mayor, Sovet Ittifoqi Qahramoni"),
        ("Shomahmudovlar oilasi", "13 yetimni asrab olgan toshkentlik oila"),
    ]),

    topic(42, "Bir yodgorlik tarixi", TEXT[42], [
        tf("O'zbekistonga 200 ming bola ko'chirib keltirilgan.", "T", "Bir milliondan ortiq ko'chirilganlar orasida."),
        tf("\"Hazrati inson\" kitobini Abdulla Qodiriy yozgan.", "F", "Kitob muallifi — yozuvchi Rahmat Fayziy."),
        tf("Shomahmudovlar oilasi temirchilik artelida ishlagan.", "T", "Shoahmad Shomahmudov va Bahriniso Akramova."),
        tf("Vitya keyinchalik mashhur olim bo'lgan.", "N", "Vityaning keyingi hayoti haqida matnda ma'lumot yo'q."),
        mcq("Hikoyada Mahkam aka qaysi bolani asrab olgan?", ["Vitya", "Seryoja", "Vova", "Shuhrat"], "Sepkilli bola Vitya."),
        mcq("\"Xalqlar do'stligi\" yodgorligi kimlar sharafiga qurilgan?", ["Shomahmudovlar oilasi", "Sobir Rahimov", "Yo'ldosh Oxunboboyev", "Rahmat Fayziy"], "13 yetimni asragan Shomahmudovlar oilasi."),
        mcq("Shomahmudovlar asrab olgan bolalar qaysi yili keltirilgan?", ["1942-yilda", "1945-yilda", "1939-yilda", "1950-yilda"], "1942-yilda."),
        mcq("Shomahmudovlar asrab olgan bolalarga nima berishgan?", ["O'z familiyasi va o'zbekcha ism", "Faqat yotoqxona", "Harbiy unvon", "Yangi pasport va pul"], "O'z familiyasini va o'zbekcha ismlar berishgan."),
    ], terms=[
        ("Bag'rikenglik", "boshqalarni mehr bilan qabul qilish fazilati"),
        ("Artel", "hamkorlikdagi hunarmandlar birlashmasi"),
        ("Saxovat", "saxiylik, himmat"),
    ], dates=[
        ("1942-yil", "Shomahmudovlar 13 yetimni farzandlikka oldi"),
    ], people=[
        ("Shoahmad Shomahmudov", "13 yetimni asrab olgan temirchi (1890–1970)"),
        ("Bahriniso Akramova", "uning rafiqasi (1903–1987)"),
        ("Rahmat Fayziy", "yozuvchi, \"Hazrati inson\" muallifi"),
    ]),
]

CH10_TOPICS = [
    topic(43, "Birlashgan Millatlar Tashkiloti (BMT)", TEXT[43], [
        tf("Atom bombasi Xirosima va Nagasaki shaharlariga tashlangan.", "T", "1945-yil 6- va 9-avgustda."),
        tf("Sadako 1000 dona turnaning hammasini o'zi yasab ulgurgan.", "F", "U 644 tasini yasagan; qolgan 356 tasini sinfdoshlari yasagan."),
        tf("BMT qarorgohi Nyu-Yorkda joylashgan.", "T", "AQShning Nyu-York shahrida."),
        tf("BMTning birinchi Bosh kotibi yapon bo'lgan.", "N", "Bosh kotiblar haqida matnda ma'lumot yo'q."),
        mcq("BMT qachon tuzilgan?", ["1945-yil 24-oktabr", "1945-yil 9-may", "1946-yil 2-mart", "1992-yil 2-mart"], "1945-yil 24-oktabr."),
        mcq("O'zbekiston BMTga qachon qabul qilingan?", ["1992-yil 2-mart", "1991-yil 1-sentabr", "1945-yil 24-oktabr", "1994-yil"], "1992-yil 2-mart."),
        mcq("Sadako nima sababdan kasallangan?", ["Atom bombasi nurlanishidan", "Ochlikdan", "Yuqumli kasallikdan", "Jarohatdan"], "Nurlanish asorati — qon saratoni."),
        mcq("Quyidagilardan qaysi biri BMT maqsadlariga kirmaydi?", ["Yangi mustamlakalar tashkil etish", "Tinchlikni ta'minlash", "Savodsizlikka qarshi kurash", "Inson huquqlarini hurmat qilish"], "BMT tinchlik va hamkorlik uchun tuzilgan."),
    ], terms=[
        ("Atom bombasi", "eng dahshatli ommaviy qirg'in quroli"),
        ("Radiatsiya", "atom portlashidan tarqaladigan zararli nur"),
        ("Bosh kotib", "BMT rahbari"),
    ], dates=[
        ("1945-yil 6- va 9-avgust", "Xirosima va Nagasakiga atom bombasi tashlandi"),
        ("1945-yil 24-oktabr", "BMT tuzildi"),
        ("1992-yil 2-mart", "O'zbekiston BMTga qabul qilindi"),
    ], people=[
        ("Sadako Sasaki", "atom bombasi qurboni bo'lgan yapon qizchasi"),
    ]),

    topic(44, "BMT va dunyo bolalari", TEXT[44], [
        tf("YUNISEF 1946-yilda tuzilgan.", "T", "Bolalarga yordam ko'rsatish xalqaro jamg'armasi sifatida."),
        tf("Konvensiyaga ko'ra 16 yoshgacha bo'lganlar bola hisoblanadi.", "F", "18 yoshgacha bo'lgan fuqarolar bola hisoblanadi."),
        tf("YUNISEF 1965-yilda Nobel mukofotini olgan.", "T", "Dunyo bolalariga ko'rsatgan yordami uchun."),
        tf("Yitka Samkova keyinchalik YUNISEF rahbari bo'lgan.", "N", "Bu haqda matnda ma'lumot yo'q."),
        mcq("O'zbekiston YUNISEFga qachon a'zo bo'lgan?", ["1994-yilda", "1992-yilda", "1989-yilda", "2007-yilda"], "1994-yilda."),
        mcq("\"Bola huquqlari to'g'risida\"gi konvensiya qachon qabul qilingan?", ["1989-yilda", "1946-yilda", "1965-yilda", "2007-yilda"], "1989-yilda BMT tomonidan."),
        mcq("YUNISEF har yili nechta bolaning hayotini saqlab qoladi?", ["3 million", "130 million", "140 ming", "1 million"], "Yiliga 3 million bola."),
        mcq("Tabrik ochiqxatlari an'anasi kimning rasmlaridan boshlangan?", ["Yitka Samkova", "Sadako Sasaki", "Tidzuko", "Bahriniso Akramova"], "Chexiyalik 7 yoshli Yitka Samkova."),
    ], terms=[
        ("Vaksina", "kasallikdan himoyalanish uchun emlashda ishlatiladigan dori"),
        ("Jamg'arma", "muayyan maqsadda yordam beruvchi tashkilot"),
        ("Konvensiya", "maxsus masala bo'yicha xalqaro shartnoma"),
    ], dates=[
        ("1946-yil", "YUNISEF tuzildi"),
        ("1949-yil", "Tabrik ochiqxatlari an'anasi boshlandi"),
        ("1965-yil", "YUNISEF Nobel mukofotini oldi"),
        ("1989-yil", "Bola huquqlari konvensiyasi qabul qilindi"),
    ], people=[
        ("Yitka Samkova", "chexiyalik qizcha, ilk YUNISEF ochiqxatlari rasmlari muallifi"),
    ]),
]

CHAPTERS = [(CH9, CH9_TOPICS), (CH10, CH10_TOPICS)]
