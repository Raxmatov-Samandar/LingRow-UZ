"""9-sinf «O'zbekiston tarixi» (2019) — 6–12-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Turkiston shahri 1864-yil 12-iyunda olingan (darslikda 12-iyul); Toshkentga birinchi hujum 1864-yil 2-oktyabr.
- Volf mayor emas, ruhoniy-sayyoh edi; ingliz elchilari ro'yxati qisqartirildi. Amudaryo chap sohilining
  Afg'onistonga o'tishi 1850-yillar deb umumlashtirildi.
- Kaufman 1867–1882-yillarda general-gubernator bo'lgan (darslikda 1881 gacha).
- Jizzax jangidagi "6 mingdan ortiq halok" va Samarqand viloyati maydoni haqidagi noto'g'ri raqamlar tushirildi.
- Zirabuloq jangi 1868-yil 2-iyunda, Samarqand garnizoni qamali bilan bir vaqtda bo'lgan.
- Buxorodagi Rossiya siyosiy agentligi 1873-yilda emas, 1885–1886-yillarda tuzilgan (qarorgohi Kogonda).
- Xudoyorxon 1886-yilda vafot etgan (darslikda 1882). Ili o'lkasi 1871-yilda Rossiya tomonidan egallanib,
  1881-yilgi Peterburg shartnomasi bilan Xitoyga qaytarilgan — chegara shu shartnoma bilan aniqlangan.
- Kaspiyorti viloyati Turkiston general-gubernatorligiga 1898-yilda qo'shilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Rossiya imperiyasining O'rta Osiyoni bosib olishi"

TEXT = {
    6: [
        "## Tayyorgarlik va sabablar",
        "Rossiya avval elchilar, savdogar va sayyohlar orqali xonliklar haqida ma'lumot to'pladi. Pyotr I davrida A. Bekovich-Cherkasskiy boshchiligidagi ekspeditsiya (1717) Xivada halok bo'lgach, chegaralarda istehkomlar qurila boshlandi. XIX asrda Rossiya sanoati xomashyo va yangi bozorlarga muhtoj edi; to'qimachilik uchun arzon paxta kerak bo'lib, AQShdagi fuqarolar urushi (1861–1865) paxta taqchilligini keltirib chiqardi. Qrim urushidagi (1853–1856) mag'lubiyatdan keyin Rossiya Osiyoda o'rnini mustahkamlashga intildi.",
        "## Angliya bilan raqobat",
        "Hindistonni egallagan Angliya ham O'rta Osiyoga qiziqdi va bu yerga o'z vakillarini — Murkroft, A. Byorns, J. Abbot va boshqalarni yubordi. Xonliklarni Rossiyaga qarshi ittifoqqa chaqirgan Ch. Stoddart va A. Konolli 1842-yilda Buxoro amiri tomonidan qatl etildi. 1850-yillarda Amudaryoning chap sohilidagi Buxoroga qaram yerlar Afg'oniston tarkibiga o'tdi. Ikki imperiyaning bu kurashi tarixda \"Katta o'yin\" deb ataladi.",
        "## Istilo bosqichlari",
        "Xonliklarning o'zaro urushlari va ichki nizolari ularni zaiflashtirgan edi. Istilo to'rt bosqichda bo'ldi: 1847–1865-yillar — Qo'qonning shimoli-g'arbiy yerlari va Toshkent; 1865–1868-yillar — Qo'qon va Buxoroga qarshi yurishlar; 1873–1879-yillar — Xiva va Qo'qon xonligi; 1880–1885-yillar — turkmanlarning bo'ysundirilishi. 1847-yilda Sirdaryo quyilishida Raim qal'asi qurilib, Orenburg yo'li mustahkamlandi.",
        "## Oqmachit, Avliyoota, Turkiston, Chimkent",
        "1852-yilgi muvaffaqiyatsizlikdan keyin 1853-yilda 3 mingdan ortiq rus qo'shini Oqmachit qal'asini qamal qildi; 400 ga yaqin himoyachi 20 kun jang qilib, halok bo'ldi. Qal'a Perovskiy forti deb ataldi. Aleksandr II ning 1859-yilgi ko'rsatmasidan keyin harakatlar kuchaydi. 1864-yilda ikki tomondan — Perovskiy fortidan N. Veryovkin, Verniy (Olmaota)dan M. Chernyayev yo'lga chiqdi. Chernyayev 4-iyunda Avliyoota (Taroz)ni oldi. Veryovkin Xo'ja Ahmad Yassaviy maqbarasini vayron qilish bilan tahdid qilgach, Qo'qon amirlashkari Aliquli Turkistondan chekindi va shahar iyun oyida qo'lga o'tdi. 1864-yil kuzida Chimkent egallandi, istehkomlar Yangi Qo'qon chizig'iga birlashtirildi.",
    ],
    7: [
        "## Shahar",
        "Toshkent O'rta Osiyoning yirik siyosiy va savdo markazi edi. Uzunligi 20 km ga yaqin devori va o'n ikki darvozasi (Labzak, Taxtapul, Qorasaroy, Sag'bon, Chig'atoy, Ko'kcha, Samarqand, Kamolon, Beshyog'och, Qo'ymas, Qo'qon, Qoshg'ar) bo'lgan, devor ortida suvli xandaq bor edi. Shahar to'rt dahaga — Beshyog'och, Ko'kcha, Sebzor va Shayxontohurga bo'lingan, aholisi 80 mingga yaqin edi. Toshkentni olish istilochilarga keyingi yurishlar uchun tayanch beradi.",
        "## Birinchi hujum va qamal",
        "1864-yil oktyabr boshida M. Chernyayev shaharni tez olishga urindi, lekin yuzga yaqin askarini yo'qotib, Chimkentga chekindi. 1865-yil bahorida u qayta keldi va Chirchiq bo'yidagi Niyozbek qal'asini to'plardan o'qqa tutib egalladi, so'ng Chirchiqdagi to'g'onni buzib, shaharni suvsiz qoldirdi.",
        "## Toshkent mudofaasi",
        "May oyida boshlangan janglarda shaharni amirlashkar Aliquli boshchiligidagi Qo'qon qo'shini va toshkentliklar himoya qildi. Aliquli og'ir yaralanib vafot etgach, himoyachilar sarosimaga tushdi; Buxorodan kelgan yordam kechikdi. Iyun o'rtalarida Chernyayev Kamolon darvozasi yonidan devorni buzib kirdi, ammo har bir mahalla to'sig'ida qattiq jang bo'ldi. Himoyachilar o'qqa tutishdan saqlanish uchun qal'aga o't qo'ydi, suv yo'qligi tufayli shahar yong'in ichida qoldi.",
        "## \"Ixtiyoriy taslim\" va oqibatlar",
        "17-iyunda Chernyayev oqsoqollar va nufuzli kishilarni yig'ib, shahar go'yo ixtiyoriy taslim bo'lgani haqida imperatorga xat yozishga majbur qildi — bu jahon jamoatchiligini aldash uchun kerak edi. Bunga qarshi chiqqan qozikalon Hakimxo'ja, Abulqosim eshon, Solihbek dodxoh kabi vatanparvarlar Sibirga surgun qilindi. 1865-yilda Orenburg general-gubernatorligi tarkibida Turkiston viloyati tuzilib, Chernyayev uning harbiy gubernatori bo'ldi; 6-avgustdagi Muvaqqat nizom harbiylashgan boshqaruvni joriy qildi.",
    ],
    8: [
        "## Nima uchun yangi general-gubernatorlik",
        "Bosib olingan yerlar Orenburgdan juda uzoq edi, kelgusida egallanadigan hududlarni ham birlashtirish va o'lka boyliklarini imperiya manfaatiga moslashtirish kerak edi. Shu sababli 1867-yilda markazi Toshkent bo'lgan Turkiston general-gubernatorligi va 40 mingga yaqin askarli Turkiston harbiy okrugi tuzildi.",
        "## Kaufman — \"yarim podsho\"",
        "Birinchi general-gubernator etib general-adyutant Konstantin fon Kaufman (1867–1882) tayinlandi. U bir vaqtda harbiy okrug qo'mondoni, Yettisuv kazaklari boshlig'i va oliy sudya edi, qo'shni davlatlar bilan muzokara olib borish va urush e'lon qilish huquqiga ham ega bo'lgan. Boshqa gubernatorlarga nisbatan cheksiz vakolatlari uchun xalq uni \"yarim podsho\" deb atagan. Uning huzurida kengash, mahkama, diplomatik xodimlar va maxfiy politsiya ishlagan.",
        "## Ma'muriy bo'linish",
        "Dastlab general-gubernatorlik ikki viloyatga — Sirdaryo (markazi Toshkent) va Yettisuv (markazi Verniy) viloyatlariga bo'lindi. Keyingi bosqinlar natijasida 1868-yilda Zarafshon okrugi (markazi Samarqand, keyin Samarqand viloyati), 1873-yilda Amudaryo bo'limi (markazi Petro-Aleksandrovsk, hozirgi To'rtko'l), 1876-yilda Farg'ona viloyati (markazi Yangi Marg'ilon, keyin Skobelev, hozirgi Farg'ona) tuzildi. 1881-yilda tashkil etilgan Kaspiyorti viloyati (markazi Ashxobod) 1898-yilda general-gubernatorlikka qo'shildi. Turkiston viloyatlari Rossiyaning ko'p markaziy guberniyalaridan katta edi.",
    ],
    9: [
        "## \"Bo'lib tashla, hukmronlik qil\"",
        "Toshkentdan keyin istilochilar xonliklarni birma-bir bosib olishni rejaladi va ularning birlashishiga yo'l qo'ymaslikka harakat qildi. Chernyayev Peterburgga chaqirib olinib, o'rniga D. Romanovskiy tayinlandi. U Buxoro urushga tayyorlanayotganini bahona qilib, yurishga ruxsat oldi.",
        "## Erjar va Xo'jand",
        "1866-yil 8-mayda Erjar yaqinidagi jangda qurol jihatdan ancha zaif amir qo'shini yengildi. Romanovskiy so'ng Toshkent, Qo'qon va Buxoroni bog'lovchi muhim shahar — Xo'jandni qamal qildi. Shahar 20 ta to'pdan o'qqa tutildi, himoyachilar har bir qarich yer uchun kurashdi, ammo 24-mayda shahar qulab, ko'chalarda ko'plab himoyachi va tinch aholi halok bo'ldi.",
        "## O'ratepa va Jizzax",
        "Orenburg general-gubernatori N. Krijanovskiy Buxoro amiridan qisqa muddatda 100 ming rubl tovon talab qildi va bajarilmaganini bahona qilib, yangi hujumga buyruq berdi. 1866-yil kuzida 6 ming piyoda, kazaklar va 28 ta to'pdan iborat qo'shin O'ratepani uch kun to'plardan o'qqa tutib egalladi — 2 mingdan ortiq kishi halok bo'ldi. 18-oktabrda ikki kunlik jangdan so'ng Jizzax ham qo'lga o'tdi; Buxorodan kelgan yordam yana kechikdi. 1864–1866-yillarda bosib olingan yerlarda Sirdaryo viloyati tuzildi.",
    ],
    10: [
        "## Samarqandning bosib olinishi",
        "Qo'qon bilan urushlar va eski qurollar Buxoro qo'shinini zaiflashtirgan edi. Kaufman amir Muzaffarga chegarani Rossiya foydasiga o'zgartirishni taklif qildi, amir rad etgach, 1868-yil bahorida Samarqandga yurish boshladi. 1-mayda rus qo'shini Zarafshondan kechib, Cho'ponota tepaligidagi amir qo'shinini chekinishga majbur qildi va Samarqandga jangsiz kirdi. Urgut aholisi ham qattiq qarshilik ko'rsatdi, ammo to'plar istilochilarga ustunlik berdi; keyin Kattaqo'rg'on egallandi.",
        "## Samarqand qo'zg'oloni",
        "Iyun boshida Kitob hokimi Jo'rabek va Shahrisabz hokimi Bobobek qo'shinlari samarqandliklar bilan birga qal'adagi rus garnizonini qamal qildi; 4–7-iyun kunlari shiddatli janglar bo'ldi. Shu kunlarda Zirabuloq tepaligida amir qo'shini yana yengildi. 8-iyunda Kaufman yordamga qaytgach, qo'zg'olonchilar tog'larga chekindi. Bosib olingan yerlarda general Abramov boshchiligida Zarafshon okrugi tuzildi.",
        "## 1868-yilgi shartnoma",
        "1868-yil 23-iyunda amir Muzaffar Kaufman bilan shartnoma imzoladi: Xo'jand, O'ratepa, Jizzax, Samarqand, Kattaqo'rg'on, Panjikent Rossiyaga o'tdi, amir 500 ming rubl tovon to'ladi. Rossiya savdogarlari erkin savdo, agentliklar ochish va mollarga 2,5 foizdan oshmaydigan boj huquqini oldi. Amir general-gubernatorga bo'ysunadigan vassalga aylandi — Buxoro Rossiya protektorati bo'ldi.",
        "## Abdumalik to'ra va 1873-yilgi shartnoma",
        "Amirning tobeligidan norozi kuchlar uning katta o'g'li Abdumalik to'rani amir deb e'lon qildi. Jo'rabek va Bobobek bilan birga u Shahrisabz, Qarshi va Karmanani egalladi, biroq Abramov qo'shinlari ularni birin-ketin siqib chiqardi. Abdumalik to'ra Xiva va Afg'onistonga, so'ng Hindistonga ketdi va 1909-yilda Peshovarda vafot etdi. 1873-yilgi yangi shartnoma Buxoroning qaramligini yanada kuchaytirdi. 1885–1886-yillarda Buxoroda Rossiya siyosiy agentligi tuzilib, uning qarorgohi Kogonda joylashdi: amir rasman hukmdor bo'lib qolsa-da, muhim masalalarni agent bilan kelishishi kerak edi. Buxoroning Afg'oniston va Eron bilan chegarasi Rossiya va Angliya o'rtasidagi kelishuvlar bilan (1869–1887) belgilandi.",
    ],
    11: [
        "## Uzoq tayyorgarlik",
        "Xivaga qarshi yurishga Rossiya besh yil tayyorlandi, chunki Bekovich-Cherkasskiy (1717) va V. Perovskiy (1839–1840) yurishlari muvaffaqiyatsiz tugagan edi. Xivani egallash Amudaryo, uning suvi, daryo bo'ylab savdo yo'li va unumdor yerlar ustidan nazoratni berardi.",
        "## 1873-yilgi yurish",
        "1873-yil fevralida Toshkent, Orenburg, Mang'ishloq va Krasnovodskdan 12 mingdan ortiq askar, minglab ot va tuyadan iborat qo'shin Kaufman qo'mondonligida yo'lga chiqdi. Qishki sovuq, keyin jazirama va suvsiz cho'llar tufayli qo'shin kamayib bordi, Krasnovodsk otryadi yarim yo'ldan qaytdi. May oyida Hazorasp, Qo'ng'irot, Xo'jayli, Mang'it yonida janglar bo'ldi. Xivaga birinchi hujum qaytarilib, general Veryovkin yaralandi; may oxirida shahar egallandi. Kaufman xon xazinasi, taxti, qo'lyozmalar va hokimiyat ramzlarini Peterburgga jo'natdi.",
        "## Gandimiyon shartnomasi",
        "1873-yil 12-avgustda Gandimiyonda Muhammad Rahimxon II (Feruz) shartnoma imzoladi. Xon o'zini imperatorning \"sodiq xizmatkori\" deb tan oldi va qo'shnilar bilan mustaqil aloqa qilish huquqidan mahrum bo'ldi. Amudaryoning o'ng sohilidagi barcha yerlar Rossiyaga o'tdi, rus kemalari daryoda erkin suzib, chap sohilda bandargohlar (pristanlar) qurish huquqini oldi, rus savdogarlari bojsiz savdo qiladigan bo'ldi. Xonlik 20 yil ichida 2 million 200 ming rubl tovon to'lashi kerak edi va bu og'irlik xalq zimmasiga tushdi. Hududi ancha qisqargan Xiva protektoratga aylandi.",
    ],
    12: [
        "## Xonlikdagi inqiroz",
        "1868-yilgi shartnoma bilan Qo'qonda rus savdogarlariga katta imtiyozlar berildi. Yerlari qisqargan xonlikda daromad kamaydi, soliqlar oshdi va norozilik kuchaydi. 1875-yil bahorida Mulla Is'hoq Hasan o'g'li \"Po'latxon\" nomi bilan qo'zg'olon boshladi. Xudoyorxon unga qarshi yuborgan Abdurahmon Oftobachi qo'zg'olonchilar tomoniga o'tdi, keyin xonning o'g'li Nasriddinbek ham qo'shildi. Xudoyorxon Toshkentga, Kaufman panohiga qochdi; u Orenburgga jo'natildi, keyin Makkaga borib, 1886-yilda Afg'onistonda vafot etdi.",
        "## Nasriddinbek shartnomasi",
        "Taxtga chiqqan Nasriddinbek 1875-yil sentyabrida taslim bo'lib, Kaufman bilan shartnoma imzoladi: o'zini imperatorning \"sodiq quli\" deb tan oldi, tashqi siyosatdan voz kechdi, 2 million rubl tovon to'lashga va Sirdaryoning o'ng sohilidagi Namangan va Chust yerlarini Rossiyaga berishga rozi bo'ldi. Bu yerlarda general M. Skobelev boshliq Namangan bo'limi tuzildi.",
        "## Andijon va Namangan janglari",
        "Shartnomadan norozi xalq Po'latxon atrofida yanada jipslashdi va u hokimiyatni egalladi. 1875-yil oktyabrida Skobelev Andijonga hujum qilib, shaharni to'plardan o'qqa tutdi va yoqib yubordi, ammo himoyachilar uni chekinishga majbur qildi. Namanganda ham janglar bir necha oy davom etdi. 1876-yil yanvarida ikkinchi hujum bilan Andijon egallandi, Po'latxon qo'lga olinib qatl etildi.",
        "## Xonlikning tugatilishi va turkmanlar",
        "1876-yil 19-fevralda podsho farmoni bilan Qo'qon xonligi tugatilib, o'rnida Skobelev gubernator bo'lgan Farg'ona viloyati tuzildi. Shunday qilib, Buxoro va Xivadan farqli ravishda Qo'qon davlat sifatida butunlay yo'q qilindi. To'rtinchi bosqichda istilochilar turkmanlarga qarshi yurdi: 1879-yilgi yurish muvaffaqiyatsiz bo'ldi, 1881-yil yanvarida Skobelev uch haftalik qamaldan so'ng Go'ktepa qal'asini oldi; turkmanlar 1885-yilga kelib to'liq bo'ysundirildi. 1881-yilda Eron bilan, Peterburg shartnomasi orqali Xitoy bilan chegaralar belgilandi.",
        "## Mag'lubiyat sabablari",
        "Xonliklar harbiy va iqtisodiy jihatdan Rossiyadan ancha orqada edi, tashqi dunyodan ajralib qolgan edi. Ular o'rtasida birdamlik yo'q, ichki nizolar va taxt uchun kurashlar avjida edi; urush paytida biri ikkinchisiga yordam bermadi. Bu esa ularni birma-bir tor-mor etishni osonlashtirdi.",
    ],
}

TOPICS = [
    topic(6, "Rossiya imperiyasi tomonidan O'rta Osiyoni bosib olish uchun istilochilik harakatlarining boshlanishi", TEXT[6], [
        tf("AQShdagi fuqarolar urushi Rossiyada paxta taqchilligiga olib kelgan.", "T", "Bu istiloni tezlashtirgan omillardan biri."),
        tf("Oqmachit qal'asi 1853-yilda bosib olingan.", "T", "Keyin Perovskiy forti deb atalgan."),
        tf("Angliya O'rta Osiyoga qiziqmagan.", "F", "Angliya ham bu yerga vakillar yuborgan."),
        tf("Istilo bir bosqichda, bir yil ichida yakunlangan.", "F", "U to'rt bosqichda, 1847–1885-yillarda bo'lgan."),
        mcq("1842-yilda Buxoroda qatl etilgan ingliz vakillari kim?", ["Stoddart va Konolli", "Byorns va Murkroft", "Abbot va Volf", "Kaufman va Abramov"], "Amir buyrug'i bilan."),
        mcq("Avliyootani 1864-yilda kim egallagan?", ["M. Chernyayev", "N. Veryovkin", "K. Kaufman", "M. Skobelev"], "4-iyunda."),
        mcq("Istiloning to'rtinchi bosqichi kimlarga qarshi qaratilgan?", ["Turkmanlarga", "Qo'qonga", "Buxoroga", "Xivaga"], "1880–1885-yillar."),
        mcq("1847-yilda Sirdaryo quyilishida qaysi qal'a qurilgan?", ["Raim", "Verniy", "Perovskiy", "Krasnovodsk"], "Orenburg yo'lini mustahkamlash uchun."),
    ], terms=[
        ("Istilo", "bosib olish"),
        ("Istehkom", "mudofaa inshooti"),
        ("\"Katta o'yin\"", "Rossiya va Angliyaning Osiyodagi raqobati"),
    ], dates=[
        ("1717-yil", "Bekovich-Cherkasskiy ekspeditsiyasi"),
        ("1853-yil", "Oqmachit bosib olindi"),
        ("1864-yil", "Avliyoota, Turkiston, Chimkent bosib olindi"),
        ("1847–1885-yillar", "istilo bosqichlari"),
    ], people=[
        ("M. Chernyayev", "rus generali"),
        ("N. Veryovkin", "rus generali"),
        ("Aliquli (Alimqul)", "Qo'qon amirlashkari"),
    ]),

    topic(7, "Toshkentning bosib olinishi", TEXT[7], [
        tf("XIX asr o'rtalarida Toshkentning 12 ta darvozasi bo'lgan.", "T", "Shahar devor bilan o'ralgan edi."),
        tf("Chernyayev Toshkentni suvsiz qoldirish uchun to'g'onni buzgan.", "T", "Niyozbek qal'asi olingach."),
        tf("Toshkent 1864-yilgi birinchi hujumdayoq taslim bo'lgan.", "F", "Birinchi hujum muvaffaqiyatsiz bo'lgan."),
        tf("Toshkentning \"ixtiyoriy taslim\" bo'lgani haqidagi xatni hamma oqsoqollar qo'llab-quvvatlagan.", "F", "Qarshi chiqqanlar Sibirga surgun qilingan."),
        mcq("Toshkent mudofaasida halok bo'lgan Qo'qon sarkardasi kim?", ["Aliquli", "Xudoyorxon", "Po'latxon", "Jo'rabek"], "U amirlashkar edi."),
        mcq("\"Toshkent darvozasi\" deb atalgan qal'a qaysi?", ["Niyozbek qal'asi", "Oqmachit", "Raim", "Chimkent"], "Chirchiq bo'yida."),
        mcq("1865-yilda tuzilgan Turkiston viloyatiga kim gubernator bo'lgan?", ["M. Chernyayev", "K. Kaufman", "M. Skobelev", "D. Romanovskiy"], "Harbiy gubernator."),
        mcq("Toshkent qaysi dahalarga bo'lingan?", ["Beshyog'och, Ko'kcha, Sebzor, Shayxontohur", "Ichan qal'a va Dishan qal'a", "Ark va Registon", "Chorsu va Chilonzor"], "Har biri oqsoqol tomonidan boshqarilgan."),
    ], terms=[
        ("Ultimatum", "e'tirozga o'rin qoldirmaydigan qat'iy talab"),
        ("Chor Rossiyasi", "podsho (tsar) boshqargan Rossiya"),
        ("Daha", "shahar qismi"),
    ], dates=[
        ("1864-yil oktyabr", "Toshkentga birinchi hujum"),
        ("1865-yil iyun", "Toshkent bosib olindi"),
        ("1865-yil", "Turkiston viloyati tuzildi"),
    ], people=[
        ("Hakimxo'ja", "Toshkent qozikaloni"),
        ("Solihbek dodxoh", "vatanparvar"),
        ("Aliquli", "Toshkent himoyachisi"),
    ]),

    topic(8, "Turkiston general-gubernatorligining tashkil etilishi", TEXT[8], [
        tf("Turkiston general-gubernatorligi 1867-yilda tuzilgan.", "T", "Markazi Toshkent edi."),
        tf("Kaufman xalq orasida \"yarim podsho\" deb atalgan.", "T", "Katta vakolatlari uchun."),
        tf("Turkiston general-gubernatorligining markazi Samarqand bo'lgan.", "F", "Markazi Toshkent edi."),
        tf("Farg'ona viloyati 1867-yilda tuzilgan.", "F", "U 1876-yilda tuzilgan."),
        mcq("Birinchi Turkiston general-gubernatori kim?", ["K. P. fon Kaufman", "M. Chernyayev", "M. Skobelev", "N. Krijanovskiy"], "1867-yildan."),
        mcq("Yettisuv viloyatining markazi qaysi shahar?", ["Verniy", "Toshkent", "Samarqand", "Ashxobod"], "Hozirgi Olmaota."),
        mcq("Amudaryo bo'limining markazi qayer?", ["Petro-Aleksandrovsk (To'rtko'l)", "Xiva", "Nukus", "Qo'ng'irot"], "1873-yilda tuzilgan."),
        mcq("Dastlab general-gubernatorlik nechta viloyatdan iborat edi?", ["Ikkita", "Beshta", "Bitta", "To'rtta"], "Sirdaryo va Yettisuv."),
    ], terms=[
        ("General-gubernatorlik", "bir necha viloyatni birlashtirgan ma'muriy birlik"),
        ("Harbiy okrug", "hududdagi qo'shinlar birlashmasi"),
        ("Verst", "uzunlik o'lchovi (1,066 km)"),
    ], dates=[
        ("1867-yil", "Turkiston general-gubernatorligi"),
        ("1868-yil", "Zarafshon okrugi"),
        ("1873-yil", "Amudaryo bo'limi"),
        ("1876-yil", "Farg'ona viloyati"),
    ], people=[
        ("K. P. fon Kaufman", "birinchi general-gubernator"),
    ]),

    topic(9, "Buxoro amirligiga qarshi harbiy harakatlarning boshlanishi", TEXT[9], [
        tf("Erjar jangi 1866-yilda bo'lgan.", "T", "Amir qo'shini yengilgan."),
        tf("Jizzax 1866-yil oktyabrida bosib olingan.", "T", "Ikki kunlik jangdan so'ng."),
        tf("Romanovskiy Chernyayevdan oldin Turkiston gubernatori bo'lgan.", "F", "U Chernyayevdan keyin tayinlangan."),
        tf("Buxorodan kelgan yordam Jizzaxni qutqarib qolgan.", "F", "Yordam kechikib kelgan."),
        mcq("Istilochilarning siyosiy shiori qanday edi?", ["Bo'lib tashla, hukmronlik qil", "Hamma uchun tenglik", "Ozodlik va birdamlik", "Tinchlik va do'stlik"], "Xonliklarni birlashtirmaslik uchun."),
        mcq("Buxorodan 100 ming rubl tovon talab qilgan kim?", ["N. Krijanovskiy", "M. Chernyayev", "K. Kaufman", "I. Abramov"], "Orenburg general-gubernatori."),
        mcq("1866-yil 24-mayda qaysi shahar qulagan?", ["Xo'jand", "Jizzax", "O'ratepa", "Samarqand"], "Ikki kunlik qamaldan keyin."),
        mcq("1864–1866-yillarda olingan yerlarda qaysi viloyat tuzildi?", ["Sirdaryo", "Farg'ona", "Yettisuv", "Kaspiyorti"], "Markazi Toshkent."),
    ], terms=[
        ("Kazak", "chegarada xizmat qilgan rus otliq harbiylari"),
    ], dates=[
        ("1866-yil 8-may", "Erjar jangi"),
        ("1866-yil 24-may", "Xo'jand bosib olindi"),
        ("1866-yil oktyabr", "O'ratepa va Jizzax bosib olindi"),
    ], people=[
        ("D. Romanovskiy", "Turkiston viloyati gubernatori"),
        ("N. Krijanovskiy", "Orenburg general-gubernatori"),
    ]),

    topic(10, "Buxoro amirligi ustidan Rossiya imperiyasi protektoratining o'rnatilishi", TEXT[10], [
        tf("1868-yilgi shartnoma bilan Buxoro Rossiya protektoratiga aylangan.", "T", "Amir vassalga aylandi."),
        tf("Jo'rabek va Bobobek Samarqanddagi rus garnizonini qamal qilgan.", "T", "1868-yil iyun boshida."),
        tf("1868-yilgi shartnoma bilan Samarqand Buxoroda qolgan.", "F", "U Rossiyaga o'tgan."),
        tf("Abdumalik to'ra amir Muzaffarning Rossiyaga tobeligini qo'llab-quvvatlagan.", "F", "U bunga qarshi kurashgan."),
        mcq("Samarqand yaqinidagi qaysi tepalikda 1868-yil 1-mayda jang bo'lgan?", ["Cho'ponota", "Zirabuloq", "Go'ktepa", "Erjar"], "Amir qo'shini chekingan."),
        mcq("1868-yilgi shartnomaga ko'ra Buxoro qancha tovon to'lagan?", ["500 ming rubl", "2 mln 200 ming rubl", "100 ming rubl", "2 mln rubl"], "Harbiy xarajatlar uchun."),
        mcq("Rossiya siyosiy agentligining Buxorodagi qarorgohi qayer bo'lgan?", ["Kogon", "Karmana", "Qarshi", "Kitob"], "Buxorodan 15 km uzoqda."),
        mcq("Abdumalik to'ra qayerda vafot etgan?", ["Peshovar", "Buxoro", "Xiva", "Kobul"], "1909-yilda."),
    ], terms=[
        ("Protektorat", "tashqi siyosati boshqa davlatga o'tgan qaram davlat"),
        ("Vassal", "boshqa davlatga bo'ysunuvchi hukmdor"),
        ("To'ra", "yuqori tabaqa unvoni"),
    ], dates=[
        ("1868-yil 1-may", "Samarqand bosib olindi"),
        ("1868-yil 23-iyun", "Buxoro bilan shartnoma"),
        ("1873-yil", "Buxoro bilan yangi shartnoma"),
    ], people=[
        ("Amir Muzaffar", "Buxoro amiri"),
        ("Jo'rabek", "Kitob hokimi"),
        ("Bobobek", "Shahrisabz hokimi"),
        ("Abdumalik to'ra", "amirning o'g'li"),
    ]),

    topic(11, "Xiva xonligi ustidan Rossiya imperiyasi protektoratining o'rnatilishi", TEXT[11], [
        tf("Xivaga qarshi 1873-yilgi yurish to'rt yo'nalishdan boshlangan.", "T", "Toshkent, Orenburg, Mang'ishloq, Krasnovodsk."),
        tf("Gandimiyon shartnomasi 1873-yilda imzolangan.", "T", "12-avgustda."),
        tf("Perovskiyning 1839-yilgi yurishi Xivani bosib olgan.", "F", "U Xivaga yetib bora olmagan."),
        tf("Gandimiyon shartnomasidan keyin Xiva hududi kengaygan.", "F", "Hududi keskin qisqargan."),
        mcq("Gandimiyon shartnomasini qaysi xon imzolagan?", ["Muhammad Rahimxon II", "Xudoyorxon", "Amir Muzaffar", "Nasriddinbek"], "Feruz taxallusi bilan mashhur."),
        mcq("Xiva qancha tovon to'lashi kerak edi?", ["2 mln 200 ming rubl", "500 ming rubl", "100 ming rubl", "2 mln rubl"], "20 yil ichida."),
        mcq("Xivaga birinchi hujumda kim yaralangan?", ["Veryovkin", "Kaufman", "Skobelev", "Chernyayev"], "Hujum qaytarilgan."),
        mcq("Amudaryo bo'yidagi kema to'xtash joyi qanday atalgan?", ["Pristan", "Fort", "Raim", "Barbakan"], "Bandargoh."),
    ], terms=[
        ("Kontributsiya", "mag'lub davlat to'laydigan tovon"),
        ("Pristan", "kemalar to'xtaydigan joy"),
    ], dates=[
        ("1839–1840-yillar", "Perovskiy yurishi"),
        ("1873-yil may", "Xiva bosib olindi"),
        ("1873-yil 12-avgust", "Gandimiyon shartnomasi"),
    ], people=[
        ("Muhammad Rahimxon II (Feruz)", "Xiva xoni"),
        ("K. P. fon Kaufman", "yurish qo'mondoni"),
    ]),

    topic(12, "Qo'qon xonligining bosib olinishi", TEXT[12], [
        tf("Qo'qon xonligi 1876-yilda tugatilgan.", "T", "O'rnida Farg'ona viloyati tuzilgan."),
        tf("Po'latxon qo'zg'olonining asl rahbari Mulla Is'hoq bo'lgan.", "T", "U Po'latxon nomini olgan."),
        tf("Qo'qon xonligi Buxoro kabi protektorat sifatida saqlanib qolgan.", "F", "U butunlay tugatilgan."),
        tf("Go'ktepa qal'asi 1868-yilda olingan.", "F", "U 1881-yilda olingan."),
        mcq("Farg'ona viloyatining birinchi gubernatori kim?", ["M. Skobelev", "K. Kaufman", "M. Chernyayev", "I. Abramov"], "1876-yilda."),
        mcq("Kaufman panohiga qochgan Qo'qon xoni kim?", ["Xudoyorxon", "Nasriddinbek", "Po'latxon", "Umarxon"], "1875-yilda."),
        mcq("Nasriddinbek shartnomasi bilan qaysi yerlar Rossiyaga o'tdi?", ["Namangan va Chust", "Andijon va O'sh", "Xo'jand va O'ratepa", "Toshkent va Chimkent"], "Sirdaryoning o'ng sohili."),
        mcq("Mag'lubiyat sabablaridan biri qaysi?", ["Xonliklar o'rtasida birdamlik yo'qligi", "Xonliklarning qurolda ustunligi", "Rossiyaning zaifligi", "Angliyaning yordami"], "Ular bir-biriga yordam bermagan."),
    ], terms=[
        ("Qo'zg'olon", "hokimiyatga qarshi qurolli chiqish"),
        ("Kaspiyorti viloyati", "turkman yerlarida tuzilgan viloyat"),
    ], dates=[
        ("1875-yil", "Po'latxon qo'zg'oloni"),
        ("1876-yil 19-fevral", "Qo'qon xonligi tugatildi"),
        ("1881-yil", "Go'ktepa olindi"),
        ("1885-yil", "turkmanlar to'liq bo'ysundirildi"),
    ], people=[
        ("Xudoyorxon", "Qo'qon xoni"),
        ("Po'latxon (Mulla Is'hoq)", "qo'zg'olon rahbari"),
        ("M. Skobelev", "rus generali"),
    ]),
]
