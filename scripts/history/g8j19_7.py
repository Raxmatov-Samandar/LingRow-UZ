"""8-sinf «Jahon tarixi» (2019) — IV bob, 23–25-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Nikita Muravyov osilmagan — Sibirga surgun qilingan (osilganlar orasida Sergey Muravyov-Apostol bo'lgan).
- «Uxlayotgan go'zal» va «Shelkunchik» — balet (darslikda opera).
- Linkolnni o'ldirgan shaxs «yollangan qotil» emas, janub tarafdori bo'lgan.
- Jon Braun qo'zg'oloni 1859-yilda bo'lgan (darslikda «50-yillar oxiri»).
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. 1800–1870-yillarda Yevropa va Amerika mamlakatlari"

TEXT = {
    23: [
        "## Qoloqlik sabablari",
        "G'arbiy Yevropada mashinalashgan sanoat rivojlanayotgan paytda Rossiyada hamon manufaktura va krepostnoylik hukmron edi. Dehqonlar pomeshikka shaxsan qaram bo'lib, podshoning cheklanmagan hokimiyati — samoderjaviye har qanday erkin fikrni bo'g'ardi.",
        "## Dekabristlar",
        "1812-yilgi urushdan keyin ilg'or zodagonlar maxfiy jamiyatlar tuzdi. Janubiy jamiyat rahbari Pavel Pestel \"Rus haqiqati\" loyihasida respublika o'rnatishni, Shimoliy jamiyatdan Nikita Muravyov konstitutsion monarxiyani taklif qildi. 1825-yil 14-dekabrda boshlangan qo'zg'olon bostirildi: Pestel va yana to'rt kishi osildi, ko'plar Sibirga surgun qilindi.",
        "## Krepostnoylikning bekor qilinishi",
        "Qrim urushidagi (1853–1856) mag'lubiyat mamlakat qoloqligini ko'rsatdi. 1861-yil 19-fevralda Aleksandr II krepostnoylikni bekor qilish haqidagi qonunni imzoladi. Dehqonlar shaxsan ozod bo'ldi, lekin chek yer uchun to'lov — \"vikup\" berishi shart edi. Bu qarzni ular 49 yil davomida foizi bilan davlatga to'lashi kerak edi.",
        "## Tashqi siyosat",
        "Rossiya 1864-yilga kelib Kavkazni to'liq bosib oldi va O'rta Osiyoga yurish boshladi. 1867-yilda egallangan yerlarda Turkiston general-gubernatorligi tuzildi. Shu yili Alyaska AQSHga sotildi.",
        "## Madaniyat",
        "Bu davrda Pushkin, Lermontov, Gogol, Tolstoy va Dostoyevskiy rus adabiyotini dunyoga tanitdi. Glinka rus mumtoz musiqasiga asos soldi, Chaykovskiy \"Yevgeniy Onegin\" operasi, \"Uxlayotgan go'zal\" va \"Shelkunchik\" baletlarini yaratdi. Rassomlardan Bryullov va Repin mashhur bo'ldi.",
    ],
    24: [
        "## Ikki xil xo'jalik",
        "XIX asrning 30-yillarida AQSHda sanoat inqilobi boshlandi. Shimolda yollanma mehnatga tayangan fermer xo'jaliklari va fabrikalar rivojlandi, qullik erta bekor qilindi. Janubda esa qora tanli qullar mehnatiga asoslangan paxta plantatsiyalari hukmron edi. Fabrikalarning paxtaga talabi oshgani sari qullar ahvoli og'irlashdi.",
        "## Abolitsionistlar",
        "Qullikni yo'q qilish tarafdorlari abolitsionistlar deb ataldi. 1859-yilda oq tanli fermer Jon Braun 22 kishilik guruh bilan Virjiniyadagi qurol omborini egallab, qullarni qo'zg'olonga ko'tarmoqchi bo'ldi. Guruh tor-mor etildi, Braun osib o'ldirildi.",
        "## Linkolnning saylanishi",
        "1860-yilda prezidentlikka Respublikachilar partiyasi nomzodi Avraam Linkoln saylandi. U yerlarni fermerlarga bepul tarqatishni va'da qilgan edi. Bundan norozi bo'lgan janubiy shtatlar ittifoqdan chiqib, o'z konfederatsiyasini e'lon qildi.",
        "## Fuqarolar urushi",
        "1861-yil aprelda Shimol va Janub o'rtasida urush boshlandi. Aholisi va sanoati kuchliroq Shimol 1865-yil aprelda g'alaba qozondi. Oradan ko'p o'tmay Linkoln janub tarafdori tomonidan otib o'ldirildi. 1865-yil dekabrda qullik butun mamlakatda bekor qilindi. G'arbdagi bo'sh yerlarni tekin bo'lib berish haqidagi gomstedlar qonuni fermerlikka keng yo'l ochdi.",
        "## Adabiyot",
        "Fenimor Kuper \"Pionerlar\", German Melvill \"Mobi Dik\" asarlarini yozdi. Uolt Uitmen, Genri Longfello va Mark Tven ham shu asrda mashhur bo'ldi. Urushdan keyin AQSH tez rivojlanib, asr oxirida dunyoning yetakchi davlatiga aylandi.",
    ],
    25: [
        "## Kurash sabablari",
        "XIX asr boshida Lotin Amerikasi Ispaniya va Portugaliya mustamlakasi edi. Dastlabki ko'chib kelganlarning avlodlari — kreollar boy bo'lsa ham, yuqori lavozimlarga qo'yilmasdi, boshqa davlatlar bilan savdo taqiqlangandi. Og'ir soliqlar hindular, metis va mulatlarni ezardi.",
        "## Meksika",
        "1810-yilda qishloq ruhoniysi Migel Idalgo hindu va mulatlarni qo'zg'olonga chorladi, qullarni ozod qilishni buyurdi. Ispanlar uni qo'lga olib, otib tashladi. Ishini davom ettirgan Xose Morelos ham qatl etildi. Shunga qaramay, 1821-yilda Meksika mustaqillikka erishdi va qullikni bekor qildi.",
        "## Simon Bolivar",
        "Venesuelada kurashga boy kreol oilasidan chiqqan Simon Bolivar rahbarlik qildi, xalq unga \"Xaloskor\" nomini berdi. 1811-yilda Venesuela mustaqil deb e'lon qilindi. Keyin Bolivar Yangi Grenadani ozod etib, Buyuk Kolumbiya davlatini tuzdi va uning prezidenti bo'ldi. Pomeshiklar qarshiligi tufayli 1830-yilda iste'foga chiqdi.",
        "## Argentina va Braziliya",
        "Argentinada kurash 1810-yil 25-mayda boshlanib, uni Xose San-Martin qo'shini yakunlagan. 1822-yilda Braziliya Portugaliyadan ajraldi. Bolivarning safdoshi general Sukre Yuqori Peruni ozod qildi, yangi davlat Bolivar sharafiga Boliviya deb ataldi.",
        "## Natijalar",
        "Ispaniya qo'lida faqat Kuba va Puerto-Riko qoldi. Braziliyadan boshqa yangi davlatlarda respublika tuzumi o'rnatildi. Iqtisodiyot uzoq vaqt xomashyo eksportiga tayandi; 1860-yillardan chet el sarmoyasi va ko'chib kelganlar hisobiga o'sish tezlashdi.",
    ],
}

TOPICS = [
    topic(23, "1800–1870-yillarda Rossiya", TEXT[23], [
        tf("Rossiyada krepostnoylik 1861-yilda bekor qilindi.", "T", "Aleksandr II qonuni bilan."),
        tf("Dekabristlar qo'zg'oloni g'alaba bilan tugadi.", "F", "Qo'zg'olon shu kuniyoq bostirildi."),
        tf("1861-yilda dehqonlar yerni tekinga oldi.", "F", "Ular \"vikup\" to'lashi kerak edi."),
        tf("Alyaska 7 million dollarga sotilgan.", "N", "Matnda narx aytilmagan."),
        mcq("\"Rus haqiqati\" loyihasini kim yozgan?", ["Pavel Pestel", "Nikita Muravyov", "Aleksandr II", "Nikolay Gogol"], "U respublika tarafdori edi."),
        mcq("Turkiston general-gubernatorligi qachon tuzildi?", ["1867-yilda", "1861-yilda", "1864-yilda", "1825-yilda"], "O'rta Osiyoda egallangan yerlarda."),
        mcq("Rus mumtoz musiqasiga kim asos solgan?", ["Mixail Glinka", "Ilya Repin", "Pyotr Chaykovskiy", "Karl Bryullov"], "Glinka \"Ruslan va Lyudmila\" operasi muallifi."),
        mcq("\"Vikup\" nima?", ["dehqonning yer uchun to'lovi", "harbiy unvon", "maxfiy jamiyat", "savdo boji"], "Dehqon yerni haq to'lab sotib olardi."),
    ], terms=[("Samoderjaviye", "Rossiyada podshoning cheklanmagan hokimiyati"), ("Vikup", "dehqonning chek yer uchun to'lovi"), ("Dekabristlar", "1825-yil dekabridagi qo'zg'olon ishtirokchilari")],
        dates=[("1825-yil 14-dekabr", "dekabristlar qo'zg'oloni"), ("1853–1856", "Qrim urushi"), ("1861-yil 19-fevral", "krepostnoylik bekor qilindi"), ("1867", "Turkiston general-gubernatorligi; Alyaska sotildi")],
        people=[("Pavel Pestel", "Janubiy jamiyat rahbari"), ("Aleksandr II", "krepostnoylikni bekor qilgan imperator"), ("Aleksandr Pushkin", "zamonaviy rus adabiy tili asoschisi")]),
    topic(24, "1800–1870-yillarda Amerika Qo'shma Shtatlari", TEXT[24], [
        tf("AQSHda fuqarolar urushi 1861–1865-yillarda bo'ldi.", "T", "Shimol g'alaba qozondi."),
        tf("Jon Braun janubiy plantator edi.", "F", "U qullikka qarshi kurashgan fermer edi."),
        tf("Janubiy shtatlar Linkolnning saylanishini qo'llab-quvvatladi.", "F", "Ular ittifoqdan chiqib, konfederatsiya tuzdi."),
        tf("Fuqarolar urushida 600 ming askar halok bo'ldi.", "N", "Matnda qurbonlar soni yo'q."),
        mcq("Abolitsionistlar nimani talab qilgan?", ["qullikni bekor qilishni", "Janubning ajralishini", "paxta narxini oshirishni", "qirol tayinlashni"], "\"Abolitsiya\" — bekor qilish."),
        mcq("Qullik AQSHda qachon bekor qilindi?", ["1865-yil dekabrda", "1860-yilda", "1861-yil aprelda", "1859-yilda"], "Konstitutsiyaga tuzatish bilan."),
        mcq("\"Mobi Dik\" asari muallifi kim?", ["German Melvill", "Mark Tven", "Fenimor Kuper", "Uolt Uitmen"], "Melvill — amerikalik yozuvchi."),
        mcq("Gomstedlar qonuni nimani belgiladi?", ["yerlarni fermerlarga bepul berishni", "qullikni saqlashni", "boj solig'ini", "harbiy xizmatni"], "G'arbdagi bo'sh yerlar taqsimlandi."),
    ], terms=[("Abolitsionistlar", "qullikni bekor qilish tarafdorlari"), ("Plantatsiya", "bir ekin yetishtiriladigan yirik xo'jalik"), ("Konfederatsiya", "mustaqil davlatlar ittifoqi")],
        dates=[("1859", "Jon Braun qo'zg'oloni"), ("1860", "Linkoln prezident bo'ldi"), ("1861–1865", "fuqarolar urushi"), ("1865", "qullik bekor qilindi")],
        people=[("Avraam Linkoln", "AQSH prezidenti"), ("Jon Braun", "abolitsionist")]),
    topic(25, "Lotin Amerikasi xalqlarining milliy-ozodlik kurashi", TEXT[25], [
        tf("Meksika 1821-yilda mustaqillikka erishdi.", "T", "O'n bir yillik kurashdan keyin."),
        tf("Kreollar Amerikaning tub aholisi edi.", "F", "Ular ko'chib kelgan yevropaliklarning avlodlari."),
        tf("Braziliyada mustaqillikdan keyin darhol respublika o'rnatildi.", "F", "Braziliya respublika bo'lmagan yagona yangi davlat edi."),
        tf("San-Martin And tog'laridan 5 ming askar bilan o'tgan.", "N", "Matnda askarlar soni yo'q."),
        mcq("\"Xaloskor\" nomini kim olgan?", ["Simon Bolivar", "Migel Idalgo", "Xose Morelos", "Xose San-Martin"], "Venesuela ozodlik kurashi rahbari."),
        mcq("Boliviya kimning sharafiga atalgan?", ["Simon Bolivarning", "Kolumbning", "Sukrening", "Idalgoning"], "Yuqori Peru shunday nom oldi."),
        mcq("Braziliya qaysi davlat mustamlakasi edi?", ["Portugaliyaning", "Ispaniyaning", "Angliyaning", "Fransiyaning"], "1822-yilda mustaqil bo'ldi."),
        mcq("Ispaniya qo'lida qaysi mustamlakalar qoldi?", ["Kuba va Puerto-Riko", "Meksika va Peru", "Chili va Paragvay", "Argentina va Urugvay"], "Qolganlari mustaqil bo'ldi."),
    ], terms=[("Kreollar", "ko'chib kelgan ispan va portugallarning avlodlari"), ("Metis", "oq tanli va hindu nikohidan tug'ilgan avlod"), ("Mulat", "oq va qora tanli nikohidan tug'ilgan avlod")],
        dates=[("1810", "Meksika va Argentinada kurash boshlandi"), ("1811", "Venesuela mustaqilligi"), ("1821", "Meksika mustaqilligi"), ("1822", "Braziliya mustaqilligi")],
        people=[("Simon Bolivar", "Janubiy Amerika ozodlik kurashi rahbari"), ("Migel Idalgo", "Meksika qo'zg'oloni yo'lboshchisi"), ("Xose San-Martin", "Argentina ozodlik qo'shini qo'mondoni")]),
]
