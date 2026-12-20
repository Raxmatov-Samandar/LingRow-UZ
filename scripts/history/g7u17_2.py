"""7-sinf «O'zbekiston tarixi» (2017) — II bob, 8–11-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- «Oq kiyimlilar» qo'zg'oloni boshlanishi manbalarda turlicha: darslik 769, boshqa adabiyotlarda 776-yil — matnda ikkalasi ham hisobga olindi.
- Rofe ibn Lays qo'zg'olonini taslim qilgan Ma'mun 809-yildan keyin Xurosonni boshqargan; qo'zg'olon 806–810-yillarda davom etgan.
- Muqannaning Som qal'asidagi o'limi haqida bir necha rivoyat bor; darslikdagi tandir voqeasi rivoyat deb berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Arab xalifaligi davrida Movarounnahr"

TEXT = {
    8: [
        "## Islom va xalifalik",
        "VII asr boshida Arabistonda islom dini paydo bo'ldi. Uni Muhammad payg'ambar (570–632) Makka va Madinada targ'ib qildi. 630-yilga kelib arab qabilalari birlashdi. Keyin davlatni xalifalar boshqardi. Ular qisqa vaqtda Suriya, Misr, Iroq va Eronni egalladi. 651-yilda arablar Marvga yetib keldi. Amudaryoning janubidagi yerlar Xuroson, shimolidagilar Movarounnahr deb ataldi. Bu \"daryoning narigi tomoni\" degani.",
        "## Dastlabki yurishlar",
        "Avval arablar boj va o'lja olib, qaytib ketgan. 654-yilda Maymurg'ga, 667-yilda Chag'oniyonga hujum qilindi. 673-yilda Ubaydulloh ibn Ziyod Buxorodan katta tovon oldi.",
        "## Qutayba ibn Muslim",
        "705-yilda Xuroson noibi Qutayba to'liq bosib olishni boshladi. U 709-yilda Buxoroni, 710-yilda Naxshab va Keshni oldi. Xorazmshoh ukasi Hurzoddan qo'rqib, Qutaybani yordamga chaqirdi. Natijada Xorazm ham qaram bo'ldi.",
        "## Samarqand, Choch va Farg'ona",
        "712-yilda Qutayba Samarqandni qamal qildi. So'g'd ixshidi G'urak qattiq kurashdi, lekin sulh tuzishga majbur bo'ldi. 713-yilda Choch, 715-yilda Farg'ona egallandi. O'sha yili Qutayba xalifaga qarshi chiqdi va o'z askarlari qo'lida o'ldi.",
        "## Yer munosabatlari",
        "Yerlar xalifaniki deb hisoblandi. U yerni xizmatchilariga iqto qilib bergan. Iqto egasi daromaddan ushr, ya'ni o'ndan bir to'lagan. Eski dehqonlar yerida qoldi, lekin endi daromadning bir qismini xazinaga topshirgan.",
    ],
    9: [
        "## Istilo zarari",
        "Yurishlar paytida ko'p shahar va qishloq yoqildi. Kanallar buzilib, dalalar suvsiz qoldi. Shaharlardan oltin, kumush va qurol olindi. Minglab yigitlar arab qo'shiniga olindi. Buxoro va Samarqandda aholi uylarining yarmini arablarga bo'shatib berdi.",
        "## Soliqlar",
        "Arablar yangi soliqlar kiritdi. Xiroj — yer solig'i, hosilning uchdan biriga teng bo'lgan. Zakot musulmonlarning mol-mulkidan qirqdan bir hisobida olingan. Islomni qabul qilmaganlar jizya, ya'ni jon solig'ini to'lagan. Qarzdorlarning bo'yniga taxtacha osib qo'yilgan.",
        "## Islomga da'vat",
        "Hokimiyatni mustahkamlash uchun arablar islomni yoydi. Eski ibodatxonalar o'rnida masjidlar qurildi. Qutayba Buxorodagi ibodatxonani jome masjidiga aylantirdi. Juma namoziga kelganlarga ikki dirhamdan pul berilgan.",
        "## Nega odamlar islomni qabul qildi?",
        "Yangi musulmonlar dastlab xiroj va jizyadan ozod qilingan. Ko'p zodagonlar yeri va mavqeyini saqlash uchun islomni qabul qildi. Asta-sekin yangi din butun aholiga tarqaldi va xalq hayotining muhim qismiga aylandi. Keyinroq yurtimizdan mashhur islom olimlari chiqdi.",
        "## Madaniy yo'qotishlar",
        "Ko'p so'g'd kitoblari va hujjatlari yoqildi. Quvadagi budda haykallari parchalandi. Afrosiyobdagi rasmlarda odamlarning ko'zi o'yilgan. Shuning uchun qadimgi madaniyat haqida bizga kam yozma manba yetib kelgan. Arab tili esa davlat, din va fan tiliga aylandi.",
    ],
    10: [
        "## Norozilik sabablari",
        "Og'ir soliqlar va zo'ravonlik xalqni g'azablantirdi. Xalifa Umar ibn Abdulaziz (717–719) yangi musulmonlardan soliq olmaslikni buyurdi. Lekin xazina kamaygach, amaldorlar hammadan yana jizya talab qildi. Aldangan odamlar eski dinlariga qaytib, qo'zg'ola boshladi.",
        "## G'urak va Divashtich",
        "720-yilda So'g'dda katta qo'zg'olon boshlandi. Unga So'g'd ixshidi G'urak va Panjikent hokimi Divashtich boshchilik qildi. Yettisuvdan turklar yordamga keldi. Arablar faqat ayrim qal'alarda qoldi. Keyin noiblar soliqni yumshatib, zodagonlarni o'z tomoniga og'dirdi. Nasr ibn Sayyor ham islohot o'tkazib, Buxoro hokimining qiziga uylandi.",
        "## Muqanna",
        "VIII asrning 70-yillarida \"Oq kiyimlilar\" qo'zg'oloni bo'ldi. Uning rahbari Hoshim ibn Hakim yuzini parda bilan yopib yurgan. Shuning uchun uni Muqanna, ya'ni \"niqobdor\" deyishgan. Uning markazi Kesh yaqinidagi Som qal'asi edi. Qo'zg'olon So'g'd, Eloq va Shoshga yoyildi.",
        "## Qo'zg'olonning bostirilishi",
        "Xalifa katta qo'shin yubordi. Narshax va Samarqanddagi qo'zg'olonchilar yengildi. Boylar arablar tomoniga o'tdi. 783-yilda Som qal'asi taslim bo'ldi. Rivoyatga ko'ra, Muqanna asir tushmaslik uchun o'zini olovga tashlagan.",
        "## Rofe ibn Lays",
        "806-yilda Samarqandda Rofe ibn Lays qo'zg'olon ko'tardi. U tez orada boshqa viloyatlarga tarqaldi. Uni to'xtatishda Somonxudotning nabiralari yordam berdi. Bu kurashlar xalifalikni zaiflashtirdi.",
    ],
    11: [
        "## Umaviylarga qarshi kurash",
        "Xalifalikni 661-yildan umaviylar sulolasi boshqargan. VIII asr 40-yillarida ularga norozilik kuchaydi. Soliqlar oshgan, odamlar majburiy ishlarga haydalgan edi. Payg'ambarning amakisi Abbos avlodlari taxtga da'vo qildi. Ular viloyatlarga targ'ibotchilar yubordi.",
        "## Abu Muslim",
        "Xurosonga yuborilgan Abu Muslim xalqni birlashtira oldi. 747-yilda qo'zg'olon boshlandi. Qatnashchilar qora kiyim kiygan. Ular Marvni oldi va g'arbga yurdi. Oxirgi umaviy xalifa Marvon II yengildi. Taxtga Abul Abbos Saffoh chiqdi. Shunday qilib abbosiylar sulolasi hokimiyatga keldi.",
        "## Talos jangi",
        "Xalq hayoti esa yengillashmadi. 750-yilda Buxoroda qo'zg'olon bo'ldi, uni Abu Muslim bostirdi. 751-yilda uning qo'shini Talos vodiysida Xitoy armiyasini yengdi. Shundan keyin Xitoy O'rta Osiyoga hujum qilmadi.",
        "## Abu Muslimning o'limi",
        "Abbosiylar Abu Muslimning obro'yidan qo'rqdi. 755-yilda u saroyga chaqirildi va xalifa buyrug'i bilan o'ldirildi. Bu yangi qo'zg'olonlarga bahona bo'ldi.",
        "## Boshqaruv",
        "Yangi poytaxt Bag'dod bo'ldi. Xalifaga bosh vazir yordam bergan. Devon — davlat idorasi. Sharqiy viloyatlar ishi devon al-mashriqda ko'rilgan. Viloyat noiblarini xalifa tayinlagan. Movarounnahrda mahalliy hokimlar qolgan, lekin ular noibga bo'ysunishi shart edi. Sud ishlari Qur'on va payg'ambar ko'rsatmalariga qarab hal qilingan.",
    ],
}

TOPICS = [
    topic(8, "Movarounnahrda arab xalifaligining o'rnatilishi", TEXT[8], [
        tf("Movarounnahr \"daryoning narigi tomoni\" degani.", "T", "Amudaryo nazarda tutilgan."),
        tf("Qutayba Samarqandni 651-yilda egallagan.", "F", "712-yilda; 651-yilda arablar Marvga kelgan."),
        tf("G'urak So'g'd ixshidi edi.", "T", "U arablarga qarshi kurashgan."),
        tf("Ushr hosilning yarmiga teng soliq edi.", "F", "U o'ndan birga teng."),
        mcq("Xuroson markazi qaysi shahar edi?", ["Marv", "Kat", "Choch", "Kesh"], "Noib shu yerda turgan."),
        mcq("Qutayba qayerda o'ldirildi?", ["Farg'onada", "Buxoroda", "Makkada", "Urganchda"], "715-yilda, xalifaga qarshi chiqqanidan keyin."),
        mcq("Xorazmshoh nega Qutaybani chaqirdi?", ["Ukasi boshlagan qo'zg'olondan qo'rqib", "Savdo uchun", "Xitoydan himoya uchun", "Masjid qurish uchun"], "Natijada o'zi ham qaram bo'ldi."),
        mcq("Iqto nima?", ["Xizmat uchun berilgan yer", "Jon solig'i", "Arab qo'shini", "Shahar devori"], "Uni xalifa bergan."),
    ], terms=[
        ("Xalifa", "musulmon davlati hukmdori, payg'ambar o'rinbosari"),
        ("Iqto", "xizmat evaziga berilgan yer"),
        ("Ushr", "daromadning o'ndan biriga teng soliq"),
        ("Amir", "harbiy boshliq, hokim"),
    ], dates=[
        ("651-yil", "arablar Marvni egalladi"),
        ("709-yil", "Buxoro egallandi"),
        ("712-yil", "Samarqand egallandi"),
        ("715-yil", "Farg'ona egallandi"),
    ], people=[
        ("Qutayba ibn Muslim", "Xuroson noibi, sarkarda"),
        ("G'urak", "So'g'd ixshidi"),
        ("Narshaxiy", "\"Buxoro tarixi\" muallifi"),
    ]),

    topic(9, "Movarounnahrda islom dinining yoyilishi", TEXT[9], [
        tf("Jizya islomni qabul qilmaganlardan olingan.", "T", "Bu jon solig'i."),
        tf("Xiroj hosilning qirqdan biri edi.", "F", "Xiroj uchdan bir, zakot qirqdan bir."),
        tf("Buxoroda ibodatxona o'rnida masjid qurilgan.", "T", "Qutayba davrida."),
        tf("Barcha so'g'd kitoblari avaylab saqlangan.", "F", "Ko'plari yoqib yuborilgan."),
        mcq("Masjidga kelganlarga nima berilgan?", ["2 dirham pul", "Yer", "Ot", "Kitob"], "Islomga qiziqtirish uchun."),
        mcq("Zodagonlar nega islomni tez qabul qildi?", ["Yeri va mavqeyini saqlash uchun", "Sayohat qilish uchun", "Arab tilini bilgani uchun", "Uy olish uchun"], "Qabul qilmaganlar yeridan ayrilgan."),
        mcq("Aholi arablarga nimani bo'shatib berdi?", ["Uylarining yarmini", "Hamma yerni", "Barcha otlarni", "Kanallarni"], "Buxoro va Samarqandda."),
        mcq("Afrosiyob rasmlariga nima bo'ldi?", ["Odam ko'zlari o'yib tashlandi", "Bag'dodga olib ketildi", "Qayta chizildi", "Oltin bilan bezatildi"], "Odam tasviriga qarshilik sababli."),
    ], terms=[
        ("Xiroj", "yer solig'i, hosilning uchdan biri"),
        ("Jizya", "musulmon bo'lmaganlar to'laydigan jon solig'i"),
        ("Zakot", "mol-mulkning qirqdan biri"),
        ("Da'vat", "dinga chaqirish"),
    ], dates=[("VIII asr", "islom Movarounnahrda keng yoyila boshladi")]),

    topic(10, "Xalifalikka qarshi xalq noroziligi", TEXT[10], [
        tf("Muqanna \"niqobdor\" degani.", "T", "U yuzini parda bilan yopgan."),
        tf("Divashtich Xorazm hokimi edi.", "F", "U Panjikent hokimi."),
        tf("720-yilgi qo'zg'olonga turklar yordam bergan.", "T", "Ular Yettisuvdan kelgan."),
        tf("\"Oq kiyimlilar\" butunlay g'alaba qozongan.", "F", "783-yilda qo'zg'olon bostirilgan."),
        mcq("Muqannaning qarorgohi qayerda edi?", ["Som qal'asida", "Mug' qal'asida", "Marvda", "Katda"], "U Kesh yaqinida."),
        mcq("Muqannaning asl ismi nima?", ["Hoshim ibn Hakim", "Nasr ibn Sayyor", "Rofe ibn Lays", "Abu Muslim"], "U Marv yaqinida tug'ilgan."),
        mcq("806-yilgi qo'zg'olon qayerda boshlandi?", ["Samarqandda", "Urganchda", "Balxda", "Damashqda"], "Boshlig'i Rofe ibn Lays."),
        mcq("\"Oq kiyimlilar\" yengilishining sababi nima?", ["Boylar arablar tomoniga o'tdi va birlik bo'lmadi", "Rahbarsiz boshlandi", "Faqat ayollar qatnashdi", "Bir kunda tugadi"], "Uzoq kurash ham xalqni charchatdi."),
    ], terms=[
        ("Noib", "xalifa nomidan o'lkani boshqaruvchi"),
        ("Oq kiyimlilar", "Muqanna tarafdorlari"),
    ], dates=[
        ("720-yil", "G'urak va Divashtich qo'zg'oloni"),
        ("783-yil", "Som qal'asining taslim bo'lishi"),
        ("806-yil", "Rofe ibn Lays qo'zg'oloni"),
    ], people=[
        ("Muqanna", "\"Oq kiyimlilar\" rahbari"),
        ("Divashtich", "Panjikent hokimi"),
        ("Nasr ibn Sayyor", "Xuroson noibi"),
    ]),

    topic(11, "Abbosiylar davrida Xuroson va Movarounnahr", TEXT[11], [
        tf("Abu Muslim qo'zg'olonchilari qora kiyim kiygan.", "T", "Bu ularning belgisi edi."),
        tf("Abbosiylar poytaxti Damashq edi.", "F", "Damashq — umaviylar, Bag'dod — abbosiylar poytaxti."),
        tf("751-yilda Xitoy qo'shini Talosda yengildi.", "T", "Abu Muslim yuborgan qo'shin yengdi."),
        tf("Abu Muslim qarilikdan vafot etgan.", "F", "U xalifa buyrug'i bilan o'ldirilgan."),
        mcq("Oxirgi umaviy xalifa kim?", ["Marvon II", "Muoviya I", "Ma'mun", "Saffoh"], "U 750-yilda yengildi."),
        mcq("Birinchi abbosiy xalifa kim?", ["Abul Abbos Saffoh", "Horun ar-Rashid", "Umar ibn Abdulaziz", "Marvon II"], "750-yilda taxtga chiqdi."),
        mcq("Movarounnahr ishlari qaysi devonda ko'rilgan?", ["Devon al-mashriq", "Devon al-mag'rib", "Devon al-xaraj", "Vazirlar uyi"], "Mashriq — sharq degani."),
        mcq("Abbosiylar nega Abu Muslimdan qutuldi?", ["Obro'si oshib ketganidan qo'rqib", "U Xitoyga qochgani uchun", "U soliq to'lamagani uchun", "U kasal bo'lgani uchun"], "755-yilda o'ldirishdi."),
    ], terms=[
        ("Umaviylar", "661–750-yillardagi xalifalar sulolasi"),
        ("Abbosiylar", "750-yildan boshlangan xalifalar sulolasi"),
        ("Devon", "davlat idorasi"),
    ], dates=[
        ("747–750-yillar", "Abu Muslim qo'zg'oloni, abbosiylar g'alabasi"),
        ("751-yil", "Talos jangi"),
        ("755-yil", "Abu Muslim o'ldirildi"),
    ], people=[
        ("Abu Muslim", "umaviylarga qarshi qo'zg'olon boshlig'i"),
        ("Marvon II", "oxirgi umaviy xalifa"),
    ]),
]
