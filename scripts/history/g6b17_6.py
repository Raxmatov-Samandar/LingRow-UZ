"""6-sinf «Qadimgi dunyo tarixi» (2017, 5-nashr) — III bo'lim, 26–30-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Olimpiya o'yinlari Olimp tog'ida emas, Peloponnesdagi Olimpiya shahrida o'tgan.
- O'yinlarning to'xtashini imperator Feodosiy I ning butparastlikka qarshi farmonlari bilan bog'lashadi (darslikda asosan zilzila).
- Olimpiya mash'alasi estafetasi qadimgi odat emas, 1936-yilda boshlangan.
- Arximedning ko'zgu bilan kemalarni yoqqani — tasdiqlanmagan rivoyat.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Qadimgi Yunoniston"

TEXT = {
    26: [
        "## Zaiflashgan polislar",
        "Forslar ustidan g'alabadan keyin yunon shaharlari birlasha olmadi. Afina, Sparta va Fiva bir-biri bilan uzoq urushdi. Bu urushlar hammasini holdan toydirdi. Shimoldagi Makedoniya esa kuchayib borardi.",
        "## Filipp II qo'shini",
        "Makedoniya podshosi Filipp II kuchli qo'shin tuzdi. Piyodalar 16 qatorli zich falangada turgan. Ularning nayzasi juda uzun edi. Qanotlarni otliqlar himoya qilgan. Bunday qo'shinni to'xtatish qiyin bo'lgan.",
        "## Demosfen",
        "Afinalik notiq Demosfen xavfni erta sezdi. U shaharma-shahar yurib, odamlarni birlashishga chaqirdi. Yoshligida u past ovozda gapirar va duduqlanardi. Dengiz bo'yida mashq qilib, mashhur notiqqa aylangan. Uning chaqirig'i bilan Afina va Fiva ittifoq tuzdi.",
        "## Xeroniya jangi",
        "Miloddan avvalgi 338-yilda Xeroniya yonida katta jang bo'ldi. Avval yunonlar ustun keldi va dushmanni quva boshladi. Natijada ularning safi bo'linib qoldi. Shu payt Filippning o'g'li Aleksandr otliqlar bilan zarba berdi. Yunonlar yengildi va mustaqilligini yo'qotdi.",
        "## Korinf ittifoqi",
        "337-yilda Filipp II Korinfda yunon shaharlari vakillarini yig'di. Faqat Sparta kelmadi. Shaharlar o'zaro urushmaslikka va forslarga qarshi birga yurishga kelishdi. Ammo tez orada Filipp o'ldirildi. Taxtga 20 yoshli Aleksandr chiqdi va otasining rejasini amalga oshirdi.",
    ],
    27: [
        "## Vatan himoyachisi",
        "Yunonlar bolani yaxshi fuqaro qilib tarbiyalashni muhim deb bilgan. U bilimli, kuchli va jasur bo'lishi kerak edi. Bolalar she'r, musiqa va sport bilan shug'ullangan. Yigitlar esa ikki yil harbiy ta'lim olgan. Birinchi yili safda yurish va chidamlilikni mashq qilgan. Ikkinchi yili chegara qal'alarida yoki portda xizmat qilgan.",
        "## Gerakl — namuna",
        "Afsonaviy qahramon Gerakl kuch va mardlik timsoli edi. Uning sher bilan jangi ko'p haykal va rasmlarda tasvirlangan. Haykaltaroshlar odam tanasining go'zalligi va kuchini ko'rsatishga uringan.",
        "## Olimpiya o'yinlari",
        "Birinchi o'yinlar miloddan avvalgi 776-yilda o'tgan. Ular Peloponnesdagi Olimpiya shahrida har to'rt yilda bir marta o'tkazilgan. Bayram Zevsga bag'ishlangan. O'yinlar paytida urushlar to'xtatilgan. Yunonlar yillarni ham o'yinlarga qarab hisoblagan.",
        "## Musobaqalar",
        "Asosiy musobaqa beshkurash edi: yugurish, sakrash, kurash, disk va nayza uloqtirish. Ot va arava poygalari ham bo'lgan. Faqat ozod yunon erkaklari qatnashgan. G'olibga zaytun novdasidan gulchambar kiydirilgan. Uch marta yutgan sportchi o'z haykalini qo'ydirishi mumkin edi.",
        "## To'xtashi va qaytishi",
        "Xristianlik tarqalgach, butparastlik bayramlari taqiqlandi. O'yinlar 394-yil atrofida to'xtadi. Ular 1896-yilda Afinada qayta tiklandi va bugun butun dunyoni birlashtiradi.",
    ],
    28: [
        "## Troya urushi",
        "Gomerning \"Iliada\" dostoni Troya urushi haqida. Rivoyatga ko'ra, shahzoda Paris Sparta malikasi Yelenani olib qochgan. Yunonlar Troyani o'n yil qamal qilgan. Oxirida ular ichi bo'sh yog'och ot yasab, ichiga askar yashirgan. Troyaliklar otni shaharga olib kirgan. Kechasi askarlar darvozani ochgan.",
        "## Iboralar",
        "\"Troya oti\" — yashirin xavfli sovg'a degani. Qahramon Axillesning faqat tovoni himoyasiz edi. Shuning uchun \"Axilles tovoni\" odamning zaif joyini bildiradi. \"Odisseya\" dostoni esa Odisseyning uyga qaytish sarguzashtlari haqida. XIX asrda Genrix Shliman qazishma qilib, Troya xarobalarini topdi.",
        "## Teatr",
        "Teatr Yunonistonda tug'ilgan. Tomosha bayramlarda ertalabdan kechgacha davom etgan. Hamma rolni niqob kiygan erkaklar o'ynagan. Kambag'allarga chipta uchun pul berilgan. Sofokl \"Shoh Edip\" kabi tragediyalarni yozgan. Aristofan kulgili komediyalari bilan mashhur.",
        "## Haykaltaroshlik",
        "Haykallar maydon, ibodatxona va stadionlarni bezagan. Eng buyuk usta Fidiy edi. Uning Olimpiyadagi Zevs haykali dunyoning yetti mo'jizasidan biri hisoblangan.",
        "## Parfenon",
        "Afina Akropolidagi marmar Parfenon iloha Afinaga atalgan. Qurilish ishlarini Fidiy kuzatgan. Uning ustunlari hozir ham turibdi. Quyosh nuri o'zgarsa, marmar ham turli rangda ko'rinadi.",
    ],
    29: [
        "## Falsafa",
        "Faylasuflar dunyo nimadan yaralganini va inson qanday yashashi kerakligini o'ylagan. Geraklit hamma narsa o'zgaradi, bir daryoga ikki marta kirib bo'lmaydi degan. Demokrit esa hamma narsa ko'zga ko'rinmas zarralar — atomlardan iborat deb aytgan. Diogen oddiy yashashni targ'ib qilgan va boylikdan voz kechgan.",
        "## Suqrot",
        "Afinalik Suqrot ko'chada odamlarga savol berib, ularni o'ylashga undagan. U \"O'zingni angla\" degan shiorni sevgan. Boylik ortidan quvishni tanqid qilgan. Hokimlar uni o'limga hukm qildi. U qochishi mumkin edi, lekin qonunni buzmadi.",
        "## Aflotun va Arastu",
        "Suqrot o'zi hech narsa yozmagan. Uning fikrlarini shogirdi Aflotun yozib qoldirgan. Arastu esa bilimlarni alohida fanlarga ajratgan. Sharqda u juda hurmat qilingan.",
        "## Arximed",
        "Sirakuzalik Arximed buyuk matematik va fizik edi. U masalaning javobini topib, \"Evrika!\" — \"Topdim!\" deb qichqirgan ekan. Richag qonunini tushuntirgan va shahar mudofaasi uchun mashinalar yasagan. Rimliklar Sirakuzani olganda, bir askar uni chizma chizib o'tirgan joyida o'ldirgan.",
        "## Gerodot",
        "Gerodot ko'p mamlakatlarni kezib, \"Tarix\" kitobini yozdi. U yunon-fors urushlari va turli xalqlar haqida yozgan. Shuning uchun uni \"tarixning otasi\" deb atashadi. Yunon olimlarining ishlari keyingi Sharq va Yevropa faniga asos bo'ldi.",
    ],
    30: [
        "## Afsona nima?",
        "Afsona, ya'ni mif — xudolar va qahramonlar haqidagi qadimgi hikoya. Yunonlar dunyo qanday paydo bo'lganini shu hikoyalar bilan tushuntirgan. Afsonalarda to'qima ko'p. Lekin ular qadimgi odamlarning hayoti va fikrini bilishga yordam beradi.",
        "## Dunyoning boshlanishi",
        "Afsonaga ko'ra, Geya — Yer, Uran — Osmon bo'lgan. Ularning farzandlari kuchli titanlar edi. Keyin Olimp xudolari titanlarni yengib, dunyoni boshqara boshladi. Titan Atlas esa osmonni yelkasida ko'tarib turishga majbur bo'lgan.",
        "## Uch aka-uka",
        "Bosh xudo Zevs osmon va yashinga egalik qilgan. Ukasi Poseydon dengizni, Aid esa o'liklar dunyosini boshqargan. Xudolar Olimp tog'ida yashaydi deb ishonishgan.",
        "## Boshqa xudolar",
        "Afina donolik ilohasi, Apollon yorug'lik va san'at xudosi edi. Ares urushni, Artemida ovni, Demetra hosilni boshqargan. Gefest temirchilar homiysi, Dionis uzumchilik xudosi bo'lgan. Yunonlar xudolarni odamga o'xshatgan. Ular ham quvonadi, jahl qiladi va urishadi.",
        "## Qahramonlar va maxluqlar",
        "Gerakl o'n ikki buyuk ishni bajargan. Shu jasorati uchun xudolar uni Olimpga qabul qilgan. Afsonalarda g'alati mavjudotlar ham bor. Kentavr — yarmi odam, yarmi ot. Siklopning peshanasida bitta ko'zi bor. Sirenalar ashula aytib, dengizchilarni halokatga tortgan. Bu obrazlar bugun ham kitob, rasm va kinolarda uchraydi.",
    ],
}

TOPICS = [
    topic(26, "Yunonistonning Makedoniya tomonidan bosib olinishi", TEXT[26], [
        tf("Demosfen yunonlarni birlashishga chaqirgan.", "T", "U mashhur notiq edi."),
        tf("Xeroniya jangida yunonlar g'olib chiqdi.", "F", "Makedonlar g'olib chiqdi."),
        tf("Makedon falangasi 16 qatordan iborat edi.", "T", "Qanotlarini otliqlar himoya qilgan."),
        tf("Sparta Korinf ittifoqiga qo'shilgan.", "F", "Faqat Sparta qo'shilmagan."),
        mcq("Xeroniyada otliqlarga kim boshchilik qildi?", ["Aleksandr", "Demosfen", "Leonid", "Perikl"], "U Filipp II ning o'g'li."),
        mcq("Nega yunon polislari zaiflashdi?", ["O'zaro urushlar tufayli", "Zilzila tufayli", "Savdo ko'paygani uchun", "Aholi ko'chib ketgani uchun"], "Afina, Sparta va Fiva urishgan."),
        mcq("Korinfda shaharlar kimga qarshi yurishga kelishdi?", ["Forslarga", "Rimliklarga", "Misrliklarga", "Xunnlarga"], "Miloddan avvalgi 337-yilda."),
        mcq("Filipp II qaysi davlat podshosi edi?", ["Makedoniya", "Sparta", "Fors", "Troya"], "U Yunonistonning shimolida joylashgan."),
    ], terms=[
        ("Notiq", "ta'sirli nutq so'zlaydigan odam"),
        ("Falanga", "piyodalarning zich jangovar safi"),
        ("Ittifoq", "bir maqsadda birlashgan davlatlar"),
    ], dates=[
        ("mil. avv. 338-yil", "Xeroniya jangi"),
        ("mil. avv. 337-yil", "Korinf ittifoqi"),
    ], people=[
        ("Filipp II", "Makedoniya podshosi"),
        ("Demosfen", "Afina notig'i"),
    ]),

    topic(27, "Fuqaro tarbiyasi", TEXT[27], [
        tf("Birinchi Olimpiya o'yinlari miloddan avvalgi 776-yilda o'tgan.", "T", "Ular Zevsga bag'ishlangan."),
        tf("O'yinlarda qullar ham qatnashgan.", "F", "Faqat ozod yunon erkaklari qatnashgan."),
        tf("O'yinlar paytida urushlar to'xtatilgan.", "T", "Sportchilar xavfsiz kelishi kerak edi."),
        tf("O'yinlar har yili o'tkazilgan.", "F", "Har to'rt yilda bir marta."),
        mcq("G'olibga nima berilgan?", ["Zaytun gulchambari", "Oltin medal", "Yer", "Kema"], "Medal hozirgi o'yinlarda beriladi."),
        mcq("Beshkurashga nima kirmagan?", ["Suzish", "Yugurish", "Disk uloqtirish", "Kurash"], "Sakrash va nayza uloqtirish ham kirgan."),
        mcq("Olimpiya o'yinlari qachon tiklandi?", ["1896-yil", "1936-yil", "1796-yil", "1996-yil"], "Birinchisi Afinada o'tdi."),
        mcq("Yigitlarning harbiy ta'limi necha yil davom etgan?", ["Ikki yil", "O'n yil", "Bir oy", "Yetti yil"], "Ikkinchi yili qal'ada yoki portda xizmat qilishgan."),
    ], terms=[
        ("Beshkurash", "besh turdan iborat sport musobaqasi"),
        ("Olimpiada", "ikki o'yin orasidagi to'rt yillik muddat; hozir o'yinlarning o'zi"),
    ], dates=[
        ("mil. avv. 776-yil", "birinchi Olimpiya o'yinlari"),
        ("milodiy 394-yil", "o'yinlar to'xtadi"),
        ("1896-yil", "o'yinlar tiklandi"),
    ], people=[("Gerakl", "yunon afsonalaridagi kuchli qahramon")]),

    topic(28, "Qadimgi Yunoniston madaniyati", TEXT[28], [
        tf("\"Iliada\"ni Gomer yozgan deb hisoblanadi.", "T", "U Troya urushi haqida."),
        tf("Yunon teatrida ayollar bosh rol o'ynagan.", "F", "Hamma rolni erkaklar o'ynagan."),
        tf("Aristofan komediyalar yozgan.", "T", "Sofokl esa tragediyalar yozgan."),
        tf("Parfenon Zevsga atalgan.", "F", "U iloha Afinaga atalgan."),
        mcq("\"Axilles tovoni\" nimani bildiradi?", ["Zaif joyni", "Katta kuchni", "Tez yugurishni", "Sovg'ani"], "Axillesning faqat tovoni himoyasiz edi."),
        mcq("Troya xarobalarini kim topdi?", ["Genrix Shliman", "Shampolyon", "Fidiy", "Gerodot"], "XIX asrda, hozirgi Turkiyada."),
        mcq("Zevs haykalini kim yasagan?", ["Fidiy", "Miron", "Sofokl", "Solon"], "U yetti mo'jizadan biri edi."),
        mcq("Troyaliklar shaharga nimani olib kirdi?", ["Yog'och otni", "Oltin sherni", "Marmar haykalni", "Katta kemani"], "Ichida askarlar yashiringan edi."),
    ], terms=[
        ("Tragediya", "fojiali yakunlanadigan asar"),
        ("Komediya", "kulgili asar"),
        ("Doston", "qahramonlar haqidagi katta she'riy asar"),
    ], people=[
        ("Gomer", "\"Iliada\" va \"Odisseya\" muallifi"),
        ("Fidiy", "buyuk yunon haykaltaroshi"),
        ("Sofokl", "tragediyalar muallifi"),
    ]),

    topic(29, "Qadimgi Yunoniston olimlari va mutafakkirlari", TEXT[29], [
        tf("Demokrit narsalar atomlardan iborat degan.", "T", "Atomlar ko'zga ko'rinmaydi."),
        tf("Suqrot ko'p kitob yozib qoldirgan.", "F", "U yozmagan, fikrlarini Aflotun yozgan."),
        tf("Gerodot \"tarixning otasi\" deb ataladi.", "T", "U \"Tarix\" kitobini yozgan."),
        tf("Arximed Afinada tug'ilgan shoir edi.", "F", "U Sirakuzalik matematik va fizik."),
        mcq("\"Evrika!\" so'zi nimani bildiradi?", ["Topdim!", "Yordam!", "Xayr!", "Olg'a!"], "Uni Arximed aytgan ekan."),
        mcq("Bilimlarni alohida fanlarga kim ajratdi?", ["Arastu", "Diogen", "Geraklit", "Suqrot"], "Uni Sharqda Arastu deyishgan."),
        mcq("\"Bir daryoga ikki marta kirib bo'lmaydi\" — bu kimning fikri?", ["Geraklitning", "Demokritning", "Arximedning", "Gerodotning"], "U hamma narsa o'zgaradi degan."),
        mcq("Suqrot nega qochmadi?", ["Qonunni buzishni istamadi", "Yo'lni bilmasdi", "Kasal edi", "Boylik kutgandi"], "U o'limga hukm qilingan edi."),
    ], terms=[
        ("Falsafa", "dunyo va inson haqidagi umumiy fan, \"donolikni sevish\""),
        ("Atom", "moddaning juda mayda zarrasi"),
        ("Richag", "og'ir narsani ko'tarishga yordam beradigan dastak"),
    ], people=[
        ("Suqrot", "Afina faylasufi"),
        ("Aflotun", "Suqrotning shogirdi"),
        ("Arximed", "matematik va fizik"),
    ]),

    topic(30, "Qadimgi Yunoniston afsonalari", TEXT[30], [
        tf("Poseydon dengiz xudosi edi.", "T", "U Zevsning ukasi."),
        tf("Kentavr — yarmi odam, yarmi qush.", "F", "Yarmi odam, yarmi ot."),
        tf("Gerakl o'n ikki buyuk ish bajargan.", "T", "Shu bilan shuhrat qozongan."),
        tf("Afsonalardagi hamma voqea aynan sodir bo'lgan.", "F", "Ularda to'qima ko'p."),
        mcq("Donolik ilohasi kim?", ["Afina", "Demetra", "Artemida", "Geya"], "U Zevsning qizi hisoblangan."),
        mcq("O'liklar dunyosi xudosi kim?", ["Aid", "Apollon", "Ares", "Gefest"], "Zevsning ukasi."),
        mcq("Osmonni yelkasida ko'targan titan kim?", ["Atlas", "Okean", "Uran", "Gerakl"], "Bu unga jazo edi."),
        mcq("Siklopning belgisi nima?", ["Bitta ko'zi borligi", "Qanoti borligi", "Ot tanasi", "Uch boshi"], "Ko'zi peshanasida."),
    ], terms=[
        ("Mif", "xudolar va qahramonlar haqidagi afsona"),
        ("Titan", "afsonadagi qadimgi bahaybat xudo"),
        ("Sirena", "ashulasi bilan dengizchilarni aldaydigan mavjudot"),
    ], people=[
        ("Zevs", "yunonlarning bosh xudosi"),
        ("Apollon", "yorug'lik va san'at xudosi"),
    ]),
]
