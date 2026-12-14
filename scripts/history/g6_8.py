"""6-sinf «Qadimgi dunyo tarixi» — IV bo'lim, bosqinchilarga qarshi kurash (33–36-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "IV bo'lim. Mil. avv. VI – mil. III asrlarda O'rta Osiyo"

TEXT = {
    33: [
        "## Kir II va uning bosqinchilik yurishlari",
        "Kir II O'rta Osiyoni bosib olishga uringan birinchi fors hukmdorlaridan biri bo'lib, Parfiya, Marg'iyona va Baqtriyani egalladi. Mil. avv. 530-yilda u katta qo'shin bilan massagetlarga yurish qildi; o'shanda massaget qabilalarini malika To'maris boshqarardi. Gerodot bu jangni o'zi bilgan janglarning eng dahshatlisi deb ta'riflagan: avval ikki tomon bir-biriga o'q yog'dirgan, o'q tugagach xanjar va nayza bilan qo'l jangiga o'tgan, hech kim chekinmagan. Oxirida massagetlar g'alaba qozondi, fors qo'shinining ko'pi qirildi va Kir II ning o'zi ham halok bo'ldi.",
        "## Doro I ning saklarga qarshi yurishi",
        "Doro I hukmronligining birinchi yilida Marg'iyonada Frada boshchiligida forslarga qarshi katta xalq qo'zg'oloni ko'tarildi. Hal qiluvchi jang mil. avv. 522-yilda bo'lib, Frada asirga olindi va qatl etildi. Bu haqda Behistun yozuvlarida ma'lumot bor: Doro I qo'zg'olonni bostirish uchun Baqtriya satrapi Dadarshishni yuborgani aytiladi.",
        "Hukmronligining uchinchi yilida Doro I saklarga yurish qildi. Bu yurish haqida Behistun bitiklaridan tashqari, tarixchi Poliyen keltirgan rivoyat ham bor. Unga ko'ra, sak cho'poni Shiroq forslar oldiga kelib, ularni hech kim bilmaydigan so'qmoq orqali saklar ortiga olib borishini aytadi. Suvsiz cho'lda yetti kun yurgach, tashnalikdan qiynalgan forslar aldanganini tushunib, jasur cho'ponni o'ldiradi. Shiroq esa o'z xalqini qutqarish uchun dushmanni halokatga boshlaganini aytib, g'alaba qozonganini e'lon qilgan. Doro I ning saklarga yurishi muvaffaqiyatsiz tugadi.",
        "## Ahamoniylar davlat boshqaruvi",
        "Bosib olingan yerlarni itoatda saqlash uchun ahamoniylar davlatni satrapiyalarga bo'ldi; bu so'z forscha \"xshatra\" — \"viloyat\" so'zidan kelib chiqqan. Satraplar cheklanmagan hokimiyatga ega bo'lib, ko'pchiligi Ahamoniylar sulolasidan edi. O'rta Osiyoning bosib olingan yerlari uchta satrapiyaga bo'lingan va har biri fors shohiga yillik o'lpon to'lagan: kumush, ot, tuya, qo'y, sopol idish, qurol, zeb-ziynat, kiyim, mato va teri. Qaram xalqlar saroy va ibodatxona qurilishiga ham safarbar qilingan.",
        "O'rtaosiyoliklar yunon-fors urushlarida ham qatnashgan: mil. avv. 490-yildagi Marafon jangida fors qo'shini markazida turgan saklar yaxshi jang qilgan. Gerodot Kserks qo'shinidagi o'rtaosiyolik jangchilarni tasvirlagan: baqtriyaliklar kamon va nayza, saklar xanjar va jangovar bolta bilan, xorazmliklar va sug'diylar baqtriyaliklarga o'xshash qurollar bilan jang qilgan. Saklar va baqtriya suvoriylari Kserks qo'shinining eng yaxshi jangchilaridan sanalgan. Gerodot yozishicha, massagetlar saklarga o'xshab kiyingan, otda ham, piyoda ham jang qilgan, qurollari mis, bezaklari oltindan bo'lgan; ular g'alla ekmay, chorvachilik va baliqchilik bilan yashagan va Quyoshga sig'inib, unga ot qurbon qilgan.",
        "## Madaniyatning rivojlanishi",
        "Manbalar mil. avv. VI–IV asrlarda O'rta Osiyo xalqlari hunarmandchilik, zargarlik, tikuvchilik, kulolchilik va binokorlikda yuksak darajaga erishganini ko'rsatadi. Ko'ktepa (Zarafshon), Daratepa (Qashqadaryo), Xumbuztepa va Ko'zaliqir (quyi Amudaryo) kabi hunarmandchilik markazlari rivojlangan. Mis va temir qazib olingan, Sharq mamlakatlari bilan karvon savdosi olib borilgan; karvonlarni qaroqchilardan himoya qilish uchun daryo kechuvlari va tog' dovonlarida istehkomlar qurilgan. Doro I ning Suza saroyi qurilishiga Baqtriyadan oltin, Sug'diyonadan la'l va yoqut, Xorazmdan to'q ko'k yoqut keltirilgan. Mil. avv. V–IV asrlarda O'rta Osiyoda ilk tangalar tarqaldi.",
        "Zargarlikning yuksak darajasini 1877-yilda Qubodiyon vodiysida — qadimgi Baqtriya yerida topilgan \"Amudaryo (Oks) xazinasi\" ko'rsatadi. Uni sotish uchun olib ketayotgan buxorolik savdogarlarga 1880-yilda Afg'onistonda qaroqchilar hujum qiladi; ingliz zobiti F. Berton o'ljani qaytarib oladi, keyin buyumlar Britaniya muzeyiga topshiriladi va hozir o'sha yerda saqlanadi. Har bir shaharda ichki qal'a bo'lgan, atrofdagi qo'rg'onlarda ota urug'iga mansub katta oilalar yashagan, arxeologlar dalalarga suv olib kelgan anhor va ariqlar izlarini topgan.",
    ],
    35: [
        "## Mil. avv. IV asrda Makedoniyaning yuksalishi",
        "Mil. avv. 336-yilda Filipp II o'ldirilgach, uning 20 yoshli o'g'li Aleksandr Makedoniya podshosi bo'ldi. Mil. avv. 334-yilda u Sharqqa 10 yil davom etgan yurish boshlab, Kichik Osiyo, Suriya, Misr, Eron va Hindistonda katta hududlarni bosib oldi. Yunon madaniyatini yoyish uchun bosib olingan shaharlarga yunonlarni ko'chirib joylashtirdi.",
        "## O'rta Osiyo xalqlarining qurol-yarog'i va harbiy san'ati",
        "O'rta Osiyo jangchilari sovut va dubulg'a kiyib, xanjar (akinak), qilich, jangovar oybolta (sagaris) va nayza bilan qurollangan, uzoqdan kamon bilan jang qilgan. Hujumni suvoriylar boshlab, dushmanga o'q va nayza yog'dirgan. Shahar va qal'alar himoyasida o'q-yoy, palaxmon, tosh va pishirilgan loy yadrolar ishlatilgan. Shaharlar burj va shinakli mustahkam devorlar bilan o'ralgan, devor ustida kamonchilar yo'laklari bo'lgan, qal'aga boradigan yo'lni suvli keng xandaq to'sgan.",
        "## Aleksandrning istilochilik yurishlari",
        "Mil. avv. 330-yilda Aleksandr Ahamoniylarning oxirgi shohi Doro III qo'shinini tor-mor etdi. Hindistonga yurishdan oldin ortini xavfsiz qilish uchun Oks (Amudaryo) ortidagi elatlarni bo'ysundirishga qaror qildi. Birinchi bo'lib uning yo'lida Baqtriya poytaxti Baqtra (Zariasp) turardi, lekin Baqtriya satrapi, Ahamoniylar vakili Bess shaharni tashlab, Oks ortiga qochdi.",
        "## Maroqandaning bosib olinishi",
        "Mil. avv. 329-yilda yunon-makedonlar Maroqandani egalladi. Aleksandr qo'shinning bir qismini shu yerda qoldirib, rivoyatga ko'ra Kir II asos solgan Kurushkat (Kiropolis) shahrini olish uchun Sirdaryo tomon yurdi. Sug'diyona xalqi bosqinchilarga qarshi ko'tarildi, ularga baqtriyaliklar va saklar qo'shildi; qo'zg'olonga iste'dodli lashkarboshi Spitaman boshchilik qildi. Spitaman Maroqandani qamal qildi, yordamga kelgan uch mingga yaqin makedon jangchisini esa Zarafshon (manbalarda Politimet) bo'yida pistirmaga tushirib, qirib tashladi. Bu mag'lubiyat yunon-makedon qo'shinining yengilmasligi haqidagi afsonani puchga chiqardi. Aleksandr o'zi kelayotganini eshitgan Spitaman qamalni tashlab, cho'lga chekindi.",
        "Saklarga qarshi kurash uchun Aleksandr Yaksart (Sirdaryo) bo'yida, Xo'jand yaqinida Aleksandriya Esxata (\"Chekka Aleksandriya\") qal'asini qurdirdi. Mil. avv. 328-yil kuzida Spitaman Aleksandr bilan hal qiluvchi tengsiz jangda yengilib, yana cho'lga chekindi va u yerda ko'chmanchi qabila boshliqlari uni xoinlarcha o'ldirdi. Qo'zg'olon bostirilgan bo'lsa-da, yunon-makedonlar Sug'diyonada birinchi marta mag'lubiyatni totdi.",
        "Aleksandr mahalliy zodagonlar bilan yaqinlashish yo'lini izladi: Hisor tog'laridagi Xoriyen va Oksiart qal'alarini qo'lga kiritib, Oksiartning qizi Ravshanakka (Roksana) uylandi va Oksiartni Baqtriya viloyatlaridan biriga hokim qildi. Deyarli uch yil urinib ham u faqat Marg'iyona, Baqtriya, Sug'diyona va Bekobod bilan Xo'jand oralig'idagi Sirdaryo bo'ylarini bo'ysundira oldi; Xorazm, Toshkent vohasi va Farg'ona mustaqil qoldi.",
        "## Bosqin oqibatlari",
        "Yunon-makedon yurishlari O'rta Osiyo yerlarini xarobaga aylantirdi, aholining katta qismi qirildi, ko'p shaharlar vayron bo'ldi. Aleksandr O'rta Osiyoda o'z nomi bilan atalgan bir necha shahar qurdirdi: Oksdagi Aleksandriya, Aleksandriya Esxata, Marg'iyona Aleksandriyasi va boshqalar; ularda yunon-makedon askarlari joylashtirildi. Siyraklashgan saflar makedon tartibida qurollantirilgan baqtriya va sug'd yoshlari bilan to'ldirildi, zodagon yigitlar, jumladan Roksananing ukasi Itan, sara otliq gvardiya — agemaga olindi; ularga harbiy ish bilan birga yunoncha o'qish-yozish o'rgatilgan. Asta-sekin hunarmandchilik va savdo tiklanib, mahalliy va yunon madaniyati qo'shildi. Shu asosda Salavkiylar, Yunon-Baqtriya va Parfiya kabi antik davlatlar rivojlandi.",
    ],
}

TOPICS = [
    topic(33, "Ahamoniylarning O'rta Osiyoga bosqinchilik yurishlari", TEXT[33], [
        tf("Kir II massagetlar bilan jangda halok bo'lgan.", "T", "Mil. avv. 530-yilda To'maris qo'shini bilan jangda."),
        tf("Marg'iyonadagi qo'zg'olonga Spitaman boshchilik qilgan.", "F", "Marg'iyona qo'zg'oloniga Frada boshchilik qilgan."),
        tf("Doro I ning saklarga yurishi muvaffaqiyatsiz tugagan.", "T", "Shiroq jasorati tufayli."),
        tf("To'maris massagetlarni 20 yil boshqargan.", "N", "Uning hukmronlik muddati aytilmagan."),
        mcq("Kir II massagetlarga qachon yurish qilgan?", ["Mil. avv. 530-yilda", "Mil. avv. 522-yilda", "Mil. avv. 490-yilda", "Mil. avv. 329-yilda"], "Mil. avv. 530-yilda."),
        mcq("Forslarni suvsiz cho'lga boshlab borgan sak cho'poni kim?", ["Shiroq", "Frada", "Spitaman", "Dadarshish"], "Shiroq."),
        mcq("O'rta Osiyoning bosib olingan yerlari nechta satrapiyaga bo'lingan?", ["Uchta", "Bitta", "Beshta", "O'nta"], "Uchta satrapiyaga."),
        mcq("\"Amudaryo xazinasi\" bugun qayerda saqlanadi?", ["Britaniya muzeyida", "Toshkentda", "Luvrda", "Ermitajda"], "Britaniya muzeyida."),
    ], terms=[
        ("Satrapiya", "forscha \"xshatra\" — viloyat"),
        ("Satrap", "satrapiya hukmdori"),
        ("\"Amudaryo (Oks) xazinasi\"", "1877-yilda Qubodiyonda topilgan oltin va kumush buyumlar"),
    ], dates=[
        ("Mil. avv. 530-yil", "Kir II massagetlarga yurish qilib halok bo'ldi"),
        ("Mil. avv. 522-yil", "Frada qo'zg'oloni bostirildi"),
        ("Mil. avv. V–IV asrlar", "O'rta Osiyoda ilk tangalar"),
        ("1877-yil", "\"Amudaryo xazinasi\" topildi"),
    ], people=[
        ("To'maris", "massagetlar malikasi"),
        ("Frada", "Marg'iyona qo'zg'oloni rahbari"),
        ("Shiroq", "forslarni cho'lga adashtirgan sak cho'poni"),
    ]),

    topic(35, "O'rta Osiyo aholisining yunon-makedon istilochilariga qarshi kurashi", TEXT[35], [
        tf("Aleksandr 20 yoshida Makedoniya podshosi bo'lgan.", "T", "Mil. avv. 336-yilda."),
        tf("Aleksandr Xorazm va Farg'onani ham bo'ysundirgan.", "F", "Xorazm, Toshkent vohasi va Farg'ona mustaqil qolgan."),
        tf("Spitaman Zarafshon bo'yida makedonlarni pistirmaga tushirgan.", "T", "Shu tufayli yunon-makedonlar birinchi marta mag'lub bo'lgan."),
        tf("Bess Aleksandrga qarshi Maroqanda jangida qatnashgan.", "N", "Matnda Bess Baqtrani tashlab, Oks ortiga qochgani aytiladi, xolos."),
        mcq("Yunon-makedonlar Maroqandani qachon egallagan?", ["Mil. avv. 329-yilda", "Mil. avv. 330-yilda", "Mil. avv. 328-yilda", "Mil. avv. 336-yilda"], "Mil. avv. 329-yilda."),
        mcq("Xo'jand yaqinida qurilgan qal'a qanday atalgan?", ["Aleksandriya Esxata", "Kiropolis", "Baqtra", "Zariasp"], "Aleksandriya Esxata — \"Chekka Aleksandriya\"."),
        mcq("Aleksandr kimning qiziga uylangan?", ["Oksiartning", "Spitamanning", "Bessning", "Xoriyenning"], "Oksiartning qizi Ravshanak (Roksana)ga."),
        mcq("O'rta Osiyo jangchilarining jangovar oyboltasi qanday atalgan?", ["Sagaris", "Akinak", "Falanga", "Palaxmon"], "Sagaris; akinak — xanjar."),
    ], terms=[
        ("Akinak", "xanjar"),
        ("Sagaris", "jangovar oybolta"),
        ("Palaxmon", "tosh otish quroli"),
        ("Agema", "makedonlarning sara otliq gvardiyasi"),
    ], dates=[
        ("Mil. avv. 336-yil", "Aleksandr podsho bo'ldi"),
        ("Mil. avv. 334-yil", "Aleksandrning Sharqqa yurishi boshlandi"),
        ("Mil. avv. 330-yil", "Doro III qo'shini tor-mor etildi"),
        ("Mil. avv. 329-yil", "Maroqanda bosib olindi"),
        ("Mil. avv. 328-yil", "Spitamanning hal qiluvchi jangi va o'limi"),
    ], people=[
        ("Makedoniyalik Aleksandr", "Sharqqa yurish qilgan Makedoniya podshosi"),
        ("Spitaman", "sug'diylar qo'zg'oloni rahbari"),
        ("Bess", "Baqtriya satrapi"),
        ("Ravshanak (Roksana)", "Oksiartning qizi, Aleksandrning rafiqasi"),
    ]),
]
