"""6-sinf «Qadimgi dunyo tarixi» — III bo'lim, yunon madaniyati (29–32-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Qadimgi Yunoniston"

TEXT = {
    29: [
        "## Fuqaro tarbiyasi",
        "Yunon maktablarining maqsadi — faol fuqaro va vatan himoyachisini tarbiyalash edi; sportni rivojlantirish va Olimpiya o'yinlariga ommaviy qiziqish ham shunga xizmat qilgan. O'g'il bolalarga bolalikdan she'riyat va musiqaga mehr singdirilgan. Umumiy ta'limdan keyin yigitlar ikki yil harbiy ta'lim olgan: birinchi yili uyda yashab, safda yurish, qurol taqish, ochlik va sovuqqa chidashni o'rgangan; ikkinchi yili ayrimlari Attika chegarasidagi qal'alarda xizmat qilgan, boshqalari Pirey portida dengizchilik asoslarini o'rgangan. Mamlakatni himoya qilish zarur bo'lsa, 30 yoshgacha bo'lgan barcha erkaklar qurol va harbiy kiyimi bilan ko'rikka kelishi shart edi. Vatanga muhabbat fuqarolarning fidoyiligi va jasoratida namoyon bo'lgan.",
        "## Olimpiya o'yinlari",
        "Sport barcha yunonlarning sevimli mashg'uloti edi. Mil. avv. 776-yilda Olimpiya shahrida birinchi o'yinlar o'tkazildi va shundan beri ular har to'rt yilda bir marta bo'lib turdi. Olimpiada olovi quyosh nurida yoqilgan, Yunonistonning hamma tomonidan kelgan sportchilar turli musobaqalardan iborat beshkurashda bellashgan, otchoparda arava va ot poygalari o'tkazilgan. Sportchi va tomoshabinlar Olimpiyaga eson-omon yetib kelishi uchun o'yinlar vaqtida urushlar to'xtatilgan.",
        "O'yinlar Olimp xudosi Zevs sharafiga o'tkazilgan, afsonaga ko'ra ularning asoschisi Gerakl bo'lgan. Ularda faqat jinoyat qilmagan, sha'niga dog' tushmagan ozod yunon qatnasha olgan. G'oliblar muqaddas zaytun novdasidan to'qilgan gulchambar bilan taqdirlangan, uch marta g'olib bo'lgan sportchi Olimpiyada o'z haykalini o'rnatishga haqli edi. Yunonlar yillarni ham Olimpiya o'yinlari bo'yicha hisoblagan.",
        "Xristian dini tarqalgach, Zevs sharafiga o'tkaziladigan o'yinlar taqiqlandi va milodiy 394-yilda qadimgi Olimpiya o'yinlari butunlay to'xtadi. Ular 1896-yilda qayta tiklandi. Quyosh nurida yoqilgan mash'alani o'yinlar o'tadigan joyga olib kelish odati hozirgacha saqlangan.",
    ],
    30: [
        "## Gomerning \"Iliada\" va \"Odisseya\" dostonlari",
        "Taxminan mil. avv. 1200-yilda yunonlar Kichik Osiyoning Egey dengizi qirg'og'idagi Troyaga boy o'lja ilinjida urush boshlagan. Rivoyatda boshqa sabab ham aytiladi: Troya podshosining o'g'li Paris Sparta podshosining go'zal rafiqasi Yelenani o'g'irlab ketgan, Sparta podshosi esa qasos olish uchun yunonlarni urushga chaqirgan. Yunonlar to'qqiz yil Troyani behuda qamal qilgan. Qadimgi yunon shoiri Gomer \"Iliada\" va \"Odisseya\" dostonlarini yaratgan; \"Iliada\" urushning so'nggi, o'ninchi yili haqida hikoya qiladi.",
        "Odissey maslahati bilan yunonlar ichi bo'sh ulkan yog'och ot yasab, unga jangchilarning bir qismini yashirgan, qolganlari yaqin orolga ketgan. Troyaliklar qamal tugadi va ot Troya homiysi Afina Pallada uchun sovg'a, deb o'ylab, uni shaharga olib kirgan. Kechasi otdan chiqqan jangchilar darvozani ochib, Troya bosib olindi. Shundan beri \"Troya oti\" iborasi zarar keltiradigan, xosiyatsiz sovg'ani bildiradi.",
        "\"Iliada\"ning bosh qahramoni — Axilles. Rivoyatga ko'ra, onasi uni o'lmas qilish uchun Stiks daryosiga botirgan, lekin u ushlab turgan tovonga suv tegmay qolgan. Axilles janglardan birida aynan tovoniga tekkan o'qdan halok bo'ldi, shuning uchun \"Axilles tovoni\" iborasi nozik, zaif joyni anglatadi. Urushdan keyin yunonlar Troyani talab, o'lja bilan Egey dengizi orqali uzoq va xavfli yo'lga chiqdi.",
        "## Yunonistonda teatr",
        "Ikki yarim ming yil oldin Yunonistonda teatr paydo bo'ldi; \"teatr\" yunoncha \"tomosha joyi\", \"tomoshaxona\" degani. Tomoshalar faqat bayramlarda, tongdan kechgacha davom etgan va bir necha pyesa ko'rsatilgan. Kirish haqi arzon bo'lgan, kambag'al fuqarolarga teatrga borish uchun pul berilgan. Barcha rollarni erkaklar o'ynagan va quvnoq, qayg'uli yoki yovuz qiyofali niqoblar taqqan. Qahramonlar halok bo'lishi bilan tugaydigan pyesalar tragediya deyilgan; eng mashhur tragediyalar — Sofoklning \"Shoh Edip\" va \"Antigona\" asarlari. Inson nuqsonlari ustidan kuladigan, hazilga boy komediyalarning eng mashhur muallifi Aristofan edi.",
        "## Arxitektura va haykaltaroshlik",
        "Yunonlar podsho va zodagonlar uchun saroy va maqbaralardan tashqari, hamma foydalanadigan jamoat binolarini ham qurgan. Haykallar maydon, ibodatxona, ochiq tomoshabog' va stadionlarni bezagan. Ibodatxona va jamoat binolari toshdan, xususiy uylar g'isht va paxsadan qurilgan; ibodatxonalarga ustunlar — kolonnalar alohida ko'rk bergan. Haykaltaroshlar olimlar, Olimpiya g'oliblari va jang qahramonlari sharafiga haykallar yasagan. Rivoyatga ko'ra, usta Dedal podsho Minos uchun chiqish yo'lini topib bo'lmaydigan Labirint saroyini qurgan. Haykaltarosh Fidiy Akropoldagi marmar ibodatxona — Parfenon qurilishiga boshchilik qilgan, uning peshtoqi ma'budlar haykallari bilan bezatilgan.",
    ],
    31: [
        "## Fan",
        "Qadimgi Yunonistonda olimlar donishmand va hayot murabbiylari sifatida hurmat qilingan. Yunon mutafakkirlari olamning tuzilishi va inson hayotining ma'nosini tushuntirishga uringan.",
        "Faylasuf Geraklit dunyodagi hamma narsa olovdan kelib chiqqan, deb o'rgatgan. \"Hamma narsa oqadi, hamma narsa o'zgaradi\" va \"bir daryoga ikki marta tushib bo'lmaydi\" degan mashhur fikrlar unga tegishli. Frakiyalik Demokrit unga e'tiroz bildirib, bizni o'rab turgan hamma narsa ko'zga ko'rinmaydigan mayda zarralar — atomlardan tuzilgan, degan g'oyani ilgari surgan. Faylasuf Diogen insonda hech qanday ehtiyoj bo'lmasligi kerak, deb hisoblagan va barcha qulayliklardan voz kechib, bochkada yashagan. Rivoyatga ko'ra, Makedoniyalik Aleksandr undan qanday yordam kerakligini so'raganda, Diogen undan quyoshni to'smay, nari turishni so'ragan.",
        "Mil. avv. V asrda yashagan Gerodot yunon-fors urushlariga bag'ishlangan \"Tarix\" kitobini yozib, mashhur bo'ldi; qadimdayoq unga \"tarixning otasi\" degan nom berilgan. Fizik va matematik Arximedning masala yechimini topgandagi \"Evrika!\" (\"Topdim!\") degan hayqirig'ini olimlar hamon takrorlaydi. U richag (dastak) qonunini kashf etgan va tayanch nuqtasi bo'lsa, Yerni ham joyidan siljita olishini aytgan. Rivoyatga ko'ra, Arximed ko'zgular yordamida quyosh nurini jamlab, Sirakuzaga hujum qilgan rimliklarning kemalarini yondirib yuborgan.",
    ],
    32: [
        "## Afsonalar: haqiqat va uydirma",
        "Afsonalar (yunoncha \"mif\") yunonlarning eng qadimgi davri haqida ko'p narsani bilishga yordam beradi. Ular olamning yaratilishi, yerda hayot va odamning paydo bo'lishi, qahramonlar jasorati va dengiz sayohatlari haqida hikoya qiladi. Afsonalarga ko'ra, azalda Yer har tomondan dengiz bilan o'ralgan, uning dastlabki hukmdori titan Okean bo'lgan; titan Atlant esa osmon gumbazini yelkasida tutib turgan.",
        "Rivoyatlar Gerakl, Axilles kabi bahodirlar jasoratini kuylaydi: ularning barchasi matonatli, kuchli va aqlli bo'lgan. Gerakl o'n ikki jasorati tufayli Olimpdagi xudolar saltanatidan faxrli o'rin olgan ekan. Afsonalarda titanlar (gigantlar), yarim qush-yarim ayol sirenalar, yarim ot-yarim odam kentavrlar va peshonasida bitta ko'zi bor bahaybat sikloplar kabi mavjudotlar ham uchraydi.",
        "## Qadimgi yunonlarning xudolari",
        "Yunonlar hayot va olam ko'rinmas sirli kuchlarga — xudolarga bo'ysunadi, deb ishongan. Olamni uch iloh boshqargan: oliy xudo Zevs — osmonda, Poseydon — dengizda, Aid — marhumlar saltanatida. Boshqa ma'budlar dehqonchilik va hunarmandchilik, san'at va she'riyat, muhabbat va go'zallik homiylari bo'lgan; urush va g'alaba, adolat, uyqu va tong shafag'i ma'budlari, o'rmon, daryo va tog'larda yashovchi ikkinchi darajali satir va nimfalar ham bo'lgan. Gera, Afina, Apollon, Artemida, Afrodita, Ares, Germes, Gefest va Dionis ham Olimp xudolari qatoriga kirgan.",
        "Yunonlar xudolar Shimoliy Yunonistondagi Olimp tog'ida yashaydi, deb tasavvur qilgan. Ular xudolarni odamlarga o'xshab rashkchi va shafqatsiz, kunini bazm va o'yin-kulgi bilan o'tkazadigan, o'zaro tortishadigan va irodasiga qarshi chiqqanni qattiq jazolaydigan qilib tasavvur qilgan. Shuning uchun yunonlar xudolardan qo'rqib, ular sharafiga ko'plab ibodatxonalar qurgan va qurbonliklar qilgan.",
    ],
}

TOPICS = [
    topic(29, "Yunon fuqarolari tarbiyasi", TEXT[29], [
        tf("Birinchi Olimpiya o'yinlari mil. avv. 776-yilda o'tkazilgan.", "T", "Olimpiya shahrida."),
        tf("Olimpiya o'yinlari har yili o'tkazilgan.", "F", "Har to'rt yilda bir marta."),
        tf("Olimpiya o'yinlari vaqtida urushlar to'xtatilgan.", "T", "Ishtirokchilar eson-omon yetib kelishi uchun."),
        tf("Birinchi Olimpiya o'yinlarida 1000 ta sportchi qatnashgan.", "N", "Sportchilar soni matnda aytilmagan."),
        mcq("Olimpiya o'yinlari qaysi xudo sharafiga o'tkazilgan?", ["Zevs", "Poseydon", "Apollon", "Ares"], "Olimp xudosi Zevs sharafiga."),
        mcq("Olimpiya g'oliblari nima bilan taqdirlangan?", ["Zaytun novdasidan gulchambar", "Oltin tanga", "Kumush qadah", "Yer ulushi"], "Muqaddas zaytun novdasidan to'qilgan gulchambar."),
        mcq("Qadimgi Olimpiya o'yinlari qachon butunlay to'xtagan?", ["Milodiy 394-yilda", "Mil. avv. 776-yilda", "1896-yilda", "Mil. avv. 338-yilda"], "Milodiy 394-yilda."),
        mcq("Afsonaga ko'ra, Olimpiya o'yinlari asoschisi kim?", ["Gerakl", "Axilles", "Zevs", "Perikl"], "Gerakl."),
    ], terms=[
        ("Olimpiya o'yinlari", "Zevs sharafiga har 4 yilda o'tkazilgan musobaqalar"),
        ("Beshkurash", "besh turdan iborat sport musobaqasi"),
    ], dates=[
        ("Mil. avv. 776-yil", "birinchi Olimpiya o'yinlari"),
        ("Milodiy 394-yil", "qadimgi Olimpiya o'yinlari to'xtadi"),
        ("1896-yil", "Olimpiya o'yinlari qayta tiklandi"),
    ]),

    topic(30, "Qadimgi Yunoniston madaniyati", TEXT[30], [
        tf("\"Iliada\" Troya urushining o'ninchi yili haqida hikoya qiladi.", "T", "Shunday."),
        tf("Yunon teatrida ayollar ham rol ijro etgan.", "F", "Barcha rollarni erkaklar ijro etgan."),
        tf("\"Axilles tovoni\" iborasi zaif joyni bildiradi.", "T", "Axilles tovoniga tekkan o'qdan halok bo'lgan."),
        tf("Gomer Troya urushida shaxsan qatnashgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("\"Shoh Edip\" va \"Antigona\" tragediyalari muallifi kim?", ["Sofokl", "Aristofan", "Gomer", "Gerodot"], "Sofokl."),
        mcq("Komediyalarning eng mashhur muallifi kim?", ["Aristofan", "Sofokl", "Fidiy", "Dedal"], "Aristofan."),
        mcq("Troya urushi taxminan qachon boshlangan?", ["Mil. avv. 1200-yilda", "Mil. avv. 776-yilda", "Mil. avv. 490-yilda", "Mil. avv. 2000-yilda"], "Taxminan mil. avv. 1200-yilda."),
        mcq("Rivoyatga ko'ra, Labirint saroyini kim qurgan?", ["Dedal", "Fidiy", "Minos", "Odissey"], "Usta Dedal podsho Minos uchun qurgan."),
    ], terms=[
        ("Tragediya", "qahramonlar halokati bilan tugaydigan pyesa"),
        ("Komediya", "kulgili, hazilga boy pyesa"),
        ("Kolonna", "bino ustuni"),
        ("\"Troya oti\"", "xosiyatsiz, zararli sovg'a"),
    ], dates=[
        ("Mil. avv. 1200-yil atrofi", "Troya urushi boshlandi"),
    ], people=[
        ("Gomer", "\"Iliada\" va \"Odisseya\" muallifi"),
        ("Sofokl", "tragediyanavis"),
        ("Aristofan", "komediyanavis"),
        ("Fidiy", "Parfenon qurilishiga boshchilik qilgan haykaltarosh"),
    ]),

    topic(31, "Qadimgi Yunoniston olimlari va mutafakkirlari", TEXT[31], [
        tf("Geraklit hamma narsa olovdan kelib chiqqan deb hisoblagan.", "T", "Shunday."),
        tf("Atomlar haqidagi g'oyani Diogen ilgari surgan.", "F", "Atomlar g'oyasini frakiyalik Demokrit ilgari surgan."),
        tf("Gerodotga \"tarixning otasi\" degan nom berilgan.", "T", "Shunday."),
        tf("Arximed Afinada tug'ilgan.", "N", "Arximedning tug'ilgan joyi matnda aytilmagan."),
        mcq("Bochkada yashagan faylasuf kim?", ["Diogen", "Demokrit", "Geraklit", "Gerodot"], "Diogen."),
        mcq("Richag (dastak) qonunini kim kashf etgan?", ["Arximed", "Demokrit", "Geraklit", "Gomer"], "Arximed."),
        mcq("\"Evrika!\" so'zi qanday ma'noni bildiradi?", ["Topdim!", "G'alaba!", "Yordam bering!", "To'xta!"], "\"Evrika!\" — \"Topdim!\""),
        mcq("Gerodot \"Tarix\" kitobini qaysi voqealarga bag'ishlagan?", ["Yunon-fors urushlariga", "Troya urushiga", "Rim urushlariga", "Misr fir'avnlariga"], "Yunon-fors urushlariga."),
    ], terms=[
        ("Faylasuf", "olam va hayot haqida mushohada qiluvchi donishmand"),
        ("Atom", "ko'zga ko'rinmas eng mayda zarra (Demokrit g'oyasi)"),
        ("Richag (dastak)", "kichik kuch bilan katta yuk ko'tarish moslamasi"),
    ], people=[
        ("Geraklit", "\"hamma narsa oqadi\" degan faylasuf"),
        ("Demokrit", "atomlar g'oyasi muallifi"),
        ("Diogen", "bochkada yashagan faylasuf"),
        ("Gerodot", "\"tarixning otasi\""),
        ("Arximed", "yunon fizigi va matematigi"),
    ]),

    topic(32, "Qadimgi Yunoniston afsonalari", TEXT[32], [
        tf("Yunonlarning oliy xudosi Zevs bo'lgan.", "T", "Zevs osmonda hukmronlik qilgan."),
        tf("Poseydon marhumlar saltanatining hukmdori bo'lgan.", "F", "Poseydon — dengiz, Aid — marhumlar saltanati xudosi."),
        tf("Afsonalarga ko'ra, titan Atlant osmon gumbazini yelkasida tutib turgan.", "T", "Shunday."),
        tf("Gerakl o'n ikki jasoratni bir yilda bajargan.", "N", "Jasoratlar qancha vaqtda bajarilgani aytilmagan."),
        mcq("Yunonlar tasavvuricha, xudolar qayerda yashagan?", ["Olimp tog'ida", "Krit orolida", "Akropolda", "Troyada"], "Shimoliy Yunonistondagi Olimp tog'ida."),
        mcq("Yarim ot, yarim odam mavjudotlar qanday ataladi?", ["Kentavrlar", "Sirenalar", "Sikloplar", "Titanlar"], "Kentavrlar."),
        mcq("Peshonasida bitta ko'zi bor bahaybat mavjudotlar kimlar?", ["Sikloplar", "Kentavrlar", "Nimfalar", "Satirlar"], "Sikloplar."),
        mcq("\"Mif\" so'zi qanday ma'noni bildiradi?", ["Afsona", "Tarix", "Xudo", "Qahramon"], "Yunoncha \"mif\" — afsona."),
    ], terms=[
        ("Mif", "afsona"),
        ("Titan", "afsonaviy bahaybat mavjudot"),
        ("Nimfa", "o'rmon, daryo va tog'lardagi ikkinchi darajali ma'buda"),
    ], people=[
        ("Zevs", "yunonlarning oliy xudosi, osmon hukmdori"),
        ("Poseydon", "dengiz xudosi"),
        ("Aid", "marhumlar saltanati xudosi"),
        ("Gerakl", "12 jasorati bilan mashhur qahramon"),
    ]),
]
