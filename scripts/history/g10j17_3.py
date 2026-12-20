"""10-sinf «Jahon tarixi» (2017, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 15–17-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Qo'sh 15–16-mavzu ikkiga ajratildi.
- Gorbachyov va Reygan 1987-yilda Vashingtonda raketalar haqida shartnoma imzolagan (darslikda Jeneva va Reykyavik bilan cheklangan).
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bo'lim. Ikkinchi jahon urushi va «sovuq urush»ning boshlanishi"

TEXT = {
    15: [
        "## Urush yo'lida",
        "1933-yilda hokimiyatga kelgan Gitler Birinchi jahon urushidagi mag'lubiyat uchun qasos olishni istardi. 1938-yil sentabrda Myunxenda Britaniya, Fransiya, Italiya va Germaniya Chexoslovakiyaning Sudet viloyatini Gitlerga berdi. 1939-yil avgustda Germaniya va SSSR hujum qilmaslik shartnomasini tuzdi.",
        "## Urush boshlanadi",
        "1939-yil 1-sentabrda Germaniya Polshaga bostirib kirdi. 3-sentabrda Britaniya va Fransiya unga urush e'lon qildi. 17-sentabrda sovet qo'shinlari Polshaning sharqini egalladi. Keyin SSSR Finlandiya bilan urushdi va shu sababli Millatlar Ligasidan chiqarildi.",
        "## Yevropaning bosib olinishi",
        "1940-yil bahorida Germaniya Daniya, Norvegiya, Belgiya va Niderlandiyani egalladi. Iyunda Fransiya taslim bo'ldi. Britaniya esa Cherchill boshchiligida havo hujumlariga bardosh berdi. Sentabrda Germaniya, Italiya va Yaponiya Uchlar paktini imzoladi.",
        "## SSSRga hujum",
        "1941-yil 22-iyunda Germaniya \"Barbarossa\" rejasi bo'yicha SSSRga hujum qildi. Sovet aviatsiyasining katta qismi aerodromlarda yo'q qilindi. Nemislar tez oldinga yurdi, ammo dekabrda Moskva yonida birinchi jiddiy mag'lubiyatga uchradi.",
        "## Ittifoqchilar",
        "1941-yil avgustda Ruzvelt va Cherchill Atlantika xartiyasini imzolab, xalqlarning erkin yashash huquqini tan oldi. Unga SSSR ham qo'shildi. 7-dekabrda Yaponiya Pyorl-Xarborga hujum qilgach, AQSH ham urushga kirdi. 1942-yil 1-yanvarda 26 davlat Birlashgan Millatlar deklaratsiyasini imzolab, birgalikda g'alabagacha kurashishga kelishdi.",
    ],
    16: [
        "## Urushdagi burilish",
        "1942-yil noyabrda sovet qo'shinlari Stalingradda nemislarning yirik guruhini o'rab oldi. 1943-yil fevralda u taslim bo'ldi. Shu yili nemislar Kursk yonida ham yengildi. Shimoliy Afrikada ittifoqchilar mayda g'alaba qozondi, keyin Italiyaga tushdi. Tinch okeanida Miduey jangidan so'ng ustunlik AQSHga o'tdi.",
        "## Germaniyaning taslim bo'lishi",
        "1944-yil 6-iyunda ittifoqchilar Normandiyaga qo'shin tushirib, ikkinchi frontni ochdi. Sovet armiyasi Sharqiy Yevropaga kirdi. 1945-yil aprelda Berlin uchun jang boshlandi, 2-mayda shahar olindi. 8-mayda Germaniya so'zsiz taslim bo'ldi.",
        "## Yaponiyaning mag'lubiyati",
        "1945-yil 6-avgustda AQSH Xirosimaga, 9-avgustda Nagasakiga atom bombasi tashladi. Yuz mingdan ortiq tinch aholi halok bo'ldi. SSSR ham Yaponiyaga qarshi urushga kirdi. 2-sentabrda Yaponiya taslim bo'lish hujjatini imzoladi va Ikkinchi jahon urushi tugadi.",
        "## Uchrashuvlar va BMT",
        "Uch davlat rahbarlari Tehronda, Yaltada va Potsdamda uchrashib, urushdan keyingi dunyoni kelishib oldi. 1945-yilda San-Fransiskoda Birlashgan Millatlar Tashkiloti tuzildi. Uning vazifasi tinchlikni saqlash edi.",
        "## Oqibatlar",
        "Urushda 60 milliondan ortiq kishi halok bo'ldi. Natsistlar olti millionga yaqin yahudiyni qirib tashladi. Nyurnberg va Tokio sudlarida harbiy jinoyatchilar jazolandi. Davlat rahbari ham jinoyati uchun javob berishi birinchi marta xalqaro miqyosda tan olindi. O'zbekistonlik jangchilar ham g'alabaga katta hissa qo'shdi.",
    ],
    17: [
        "## Ikki qutbli dunyo",
        "Ikkinchi jahon urushidan keyin ikki kuchli davlat — AQSH va SSSR raqibga aylandi. Ular to'g'ridan to'g'ri jang qilmadi, lekin qurollanish, tashviqot va iqtisodiyotda kurashdi. Bu davr \"sovuq urush\" deb ataladi. 1946-yil martda Cherchill Fulton shahrida Yevropani \"temir parda\" ajratib qo'yganini aytdi.",
        "## Ittifoqlar",
        "1947-yilda AQSH davlat kotibi Jorj Marshall Yevropani tiklash rejasini taklif qildi. G'arbiy Yevropa uni qabul qildi, SSSR rad etdi. 1949-yilda sotsialistik davlatlar O'zaro Iqtisodiy Yordam Kengashini, G'arb davlatlari esa NATO harbiy ittifoqini tuzdi. 1955-yilda Varshava Shartnomasi Tashkiloti paydo bo'ldi.",
        "## Xavfli to'qnashuvlar",
        "Koreya va Vyetnamda ikki tomon o'z ittifoqchilarini qo'llab urushdi. 1962-yilda SSSR Kubaga raketa joylashtirgach, dunyo yadro urushi yoqasiga kelib qoldi. Kennedi va Xrushchev kelishib, xavfni bartaraf etdi.",
        "## Qo'shilmaslik harakati",
        "Mustamlaka tizimi quladi, Osiyo va Afrikada o'nlab yangi davlat paydo bo'ldi. Tito, Neru va Jamol Abdul Nosir tashabbusi bilan 1961-yilda Qo'shilmaslik harakati tuzildi. Uning a'zolari hech qaysi blokka kirmaslikni ma'qul ko'rdi.",
        "## Yumshash va yakun",
        "1972 va 1979-yillarda strategik qurollarni cheklash shartnomalari imzolandi. 1975-yilda Xelsinkida Yevropa xavfsizligi hujjati qabul qilindi. 1979-yilda sovet qo'shini Afg'onistonga kirgach, keskinlik qaytdi. 1985-yildan Gorbachyov va Reygan muzokaralari \"sovuq urush\"ni tugatishga yo'l ochdi.",
    ],
}

TOPICS = [
    topic(15, "Ikkinchi jahon urushining boshlanishi (1939–1941)", TEXT[15], [
        tf("Britaniya va Fransiya 1939-yil 3-sentabrda urush e'lon qilgan.", "T", "Germaniyaga."),
        tf("Myunxenda Chexoslovakiya himoya qilingan.", "F", "Sudet viloyati Germaniyaga berilgan."),
        tf("\"Barbarossa\" SSSRga hujum rejasining nomi.", "T", "1941-yil 22-iyun."),
        tf("AQSH urushga birinchi kundan kirgan.", "F", "1941-yil dekabrda."),
        mcq("Uchlar paktini qaysi davlatlar imzoladi?", ["Germaniya, Italiya, Yaponiya", "SSSR, AQSH, Britaniya", "Fransiya, Polsha, Britaniya", "Xitoy, Koreya, Yaponiya"], "1940-yil sentabr."),
        mcq("Atlantika xartiyasini kimlar imzoladi?", ["Ruzvelt va Cherchill", "Stalin va Gitler", "De Goll va Stalin", "Mussolini va Franko"], "1941-yil avgust."),
        mcq("Nemislar birinchi jiddiy mag'lubiyatga qayerda uchradi?", ["Moskva yonida", "Parijda", "Varshavada", "Afinada"], "1941-yil dekabr."),
        mcq("Polshaning sharqini 1939-yilda kim egalladi?", ["SSSR", "Italiya", "Britaniya", "Vengriya"], "17-sentabrda."),
    ], terms=[
        ("Koalitsiya", "umumiy maqsadda tuzilgan ittifoq"),
        ("Kapitulatsiya", "taslim bo'lish"),
        ("Xartiya", "umumiy tamoyillar bayon qilingan hujjat"),
    ], dates=[
        ("1938-yil 29-sentabr", "Myunxen kelishuvi"),
        ("1939-yil 1-sentabr", "urush boshlandi"),
        ("1941-yil 22-iyun", "SSSRga hujum"),
        ("1941-yil 7-dekabr", "Pyorl-Xarbor"),
    ], people=[
        ("Adolf Gitler", "Germaniya diktatori"),
        ("Uinston Cherchill", "Britaniya bosh vaziri"),
    ]),

    topic(16, "Ikkinchi jahon urushidagi burilish va uning yakunlari (1942–1945)", TEXT[16], [
        tf("Stalingrad jangi 1943-yil fevralda tugagan.", "T", "Nemis guruhi taslim bo'lgan."),
        tf("Germaniya 1945-yil 2-sentabrda taslim bo'lgan.", "F", "8-mayda; 2-sentabrda Yaponiya."),
        tf("Nyurnbergda fashist rahbarlari sud qilingan.", "T", "1945–1946-yillarda."),
        tf("Atom bombasi Tokioga tashlangan.", "F", "Xirosima va Nagasakiga."),
        mcq("Ikkinchi front qayerda ochildi?", ["Normandiyada", "Bolqonda", "Norvegiyada", "Qrimda"], "1944-yil 6-iyun."),
        mcq("Urushda qancha kishi halok bo'ldi?", ["60 milliondan ortiq", "6 million", "16 million", "200 million"], "Ko'pi tinch aholi."),
        mcq("BMT qayerda tuzildi?", ["San-Fransiskoda", "Parijda", "Moskvada", "Tokioda"], "1945-yilda."),
        mcq("Yalta konferensiyasi qachon bo'ldi?", ["1945-yil fevral", "1943-yil noyabr", "1941-yil avgust", "1946-yil mart"], "Stalin, Ruzvelt, Cherchill."),
    ], terms=[
        ("Tribunal", "harbiy yoki favqulodda sud"),
        ("Xolokost", "natsistlarning yahudiylarni qirg'in qilishi"),
        ("Ikkinchi front", "G'arbiy Yevropada ochilgan front"),
    ], dates=[
        ("1943-yil fevral", "Stalingrad jangi tugadi"),
        ("1944-yil 6-iyun", "Normandiya"),
        ("1945-yil 8-may", "Germaniya taslim bo'ldi"),
        ("1945-yil 2-sentabr", "urush tugadi"),
    ]),

    topic(17, "Ikkinchi jahon urushidan keyingi xalqaro munosabatlar: «sovuq urush»ning boshlanishi", TEXT[17], [
        tf("NATO 1949-yilda tuzilgan.", "T", "Aprel oyida."),
        tf("SSSR Marshall rejasini qabul qilgan.", "F", "Rad etgan."),
        tf("Karib inqirozi 1962-yilda bo'lgan.", "T", "Kubadagi raketalar sababli."),
        tf("Qo'shilmaslik harakati NATOning bir qismi edi.", "F", "Bloklarga kirmagan davlatlar harakati."),
        mcq("\"Temir parda\" iborasini kim ishlatdi?", ["Cherchill", "Marshall", "Stalin", "Kennedi"], "1946-yil, Fulton."),
        mcq("Varshava Shartnomasi Tashkiloti qachon tuzildi?", ["1955-yil", "1949-yil", "1961-yil", "1945-yil"], "NATOga javoban."),
        mcq("Qo'shilmaslik harakati asoschilaridan biri kim?", ["Javoharlal Neru", "Richard Nikson", "Konrad Adenauer", "Nikita Xrushchev"], "Tito va Nosir bilan."),
        mcq("1979-yilda keskinlikni nima kuchaytirdi?", ["Sovet qo'shinining Afg'onistonga kirishi", "Marshall rejasi", "Berlin devori", "Xelsinki akti"], "Dekabr oyida."),
    ], terms=[
        ("Sovuq urush", "AQSH va SSSR bloklarining qurolsiz qarama-qarshiligi"),
        ("NATO", "Shimoliy Atlantika shartnomasi tashkiloti"),
        ("Marshall rejasi", "Yevropani tiklash uchun AQSH yordami"),
    ], dates=[
        ("1946-yil mart", "Fulton nutqi"),
        ("1949-yil", "NATO tuzildi"),
        ("1961-yil", "Qo'shilmaslik harakati"),
        ("1962-yil", "Karib inqirozi"),
    ], people=[
        ("Jorj Marshall", "AQSH davlat kotibi"),
        ("Iosip Broz Tito", "Yugoslaviya rahbari"),
    ]),
]
