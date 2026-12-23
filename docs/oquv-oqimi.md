# LingRow — yagona o'quv oqimi (tizim dizayni)

Holat: saytda amalga oshirilgan (2026-12-23). Kod: `src/lib/path/`, `src/components/path/`, `src/pages/learn/`.

## 1. Talablar

**Muammo.** Bosh sahifada darajalar aralash tartibda va hamma uchun bir xil edi, "keyingi dars" qo'lda yozilgan matn edi. Darslar, blok testlari, IELTS testlari va DTM mavzulari alohida menyularda turardi: kirgan odam nimadan boshlashni va qayerda to'xtaganini bilmasdi.

**Funksional**

| # | Talab |
|---|---|
| F1 | Darajalar tartibda: A1 → A2 → B1–B2 → C1 |
| F2 | Har darajaning darslari va testlari alohida ko'rinadi |
| F3 | Kirgan odam bir bosishda to'xtagan joyidan davom etadi |
| F4 | Keyingi daraja yakuniy imtihondan (30 savol, 80%) keyin ochiladi |
| F5 | Darajasini bilmagan odam uni test bilan aniqlaydi |
| F6 | Student, IELTS va DTM uchun bitta qoida va bitta ko'rinish, kontent har kimga o'ziniki |

**Nofunksional.** Internet uzilsa ham natija yo'qolmasin; boshqa qurilmadan davom etish mumkin bo'lsin; bosh sahifa og'irlashmasin; mobil ilovaning qoidalari va havolalari (`/blocks/...`) buzilmasin.

**Cheklovlar.** Bitta ishlab chiquvchi; Supabase + Vercel; yangi ilova build'i hozir chiqarilmaydi; dars kontenti faqat o'zbekcha.

## 2. Umumiy tuzilma

Hamma narsa to'rt tushunchaga keltirilgan: **bosqich → birlik → qadam → natija**.

```
                    Student            IELTS (kattalar)         DTM
Bosqich (Stage)     A1 A2 B1–B2 C1     A1 A2 B1–B2 C1 + IELTS   Matematika, Ona tili, Tarix, Ingliz tili
Birlik (Unit)       blok (52 ta)       blok / Cambridge kitobi  bo'lim / darslik
Qadam (Step)        dars, video,       + Listening, Reading,    mavzu, o'tgan yillar varianti
                    Reading, Listening   Writing, Speaking
Yopilishi           testlar o'tilsa    test topshirilsa         mavzu 75%
Qulf                imtihon bilan      yo'q                     yo'q (fanlar parallel)
```

O'quvchining yo'li:

```
 Ro'yxatdan o'tish ──► Maqsad ──► Daraja ──(bilmayman)──► Aniqlash testi (10–20 savol, moslashadi)
                                    │                              │
                                    ▼                              ▼
                       ┌────────── Bosh sahifa: "Davom eting" ◄────┘
                       │                 ▲
                       ▼                 │ har qadam oxirida "Keyingi qadam"
   Blok:  Dars ─► Video ─► Reading ─► Listening ──► keyingi blok
                                                        │ bloklarning 80%i yopildi
                                                        ▼
                                          Yakuniy imtihon (24/30)
                                            │ o'tdi          │ o'tmadi
                                            ▼                ▼
                                      Keyingi daraja    Xatolar + darslarga qaytish
```

Komponentlar:

```
 src/data/path/*.json ──┐  (kontent; generator scripts/path/make_path_data.py)
 Supabase: lessons,     │
   block_progress,      ├─► levels.ts / dtm.ts ─► Stage[] ─► usePath.ts ─┬─► Bosh sahifa, DTM bosh sahifasi
   Cambridge testlari ──┤     (sof funksiyalar)                          ├─► /learn/:bosqich, /tests/:bosqich
 Qurilma: steps, math,  │                                                └─► "Keyingi qadam" (dars va testlarda)
   native, english,   ──┘
   history, past  ◄──── learningSync.ts ────► Supabase: learning_progress (0040)
```

**Sahifalar**

| Manzil | Vazifasi |
|---|---|
| `/home`, `/dtm/home` | "Davom eting" + yo'l xaritasi |
| `/learn/:bosqich` | Shu bosqich darslari |
| `/learn/:daraja/:blok` | Blok darsi: qoida, 24 so'z, 15 mashq |
| `/tests/:bosqich` | Shu bosqich testlari va yakuniy imtihon |
| `/exam/:daraja` | Daraja imtihoni |
| `/placement` | Darajani aniqlash |
| `/blocks`, `/blocks?level=` | `/tests` ga yo'naltiradi (ilovadagi eski havolalar uchun) |

## 3. Tafsilotlar

### Qoidalar (ilova bilan bir xil)

- Blok darsi va mini-test: 70%. Ular **ixtiyoriy**: bir marta urinib ko'rilsa, oqimni to'xtatmaydi.
- Blok yopilishi: Reading va Listening testlari o'tilganda.
- Imtihon: bloklarning 80%i yopilgach ochiladi, o'tish 24/30. O'tgach daraja ko'tariladi, +200 XP. Pastki daraja imtihonini qayta topshirish darajani tushirmaydi.
- Aniqlash testi moslashuvchan (`src/lib/path/placement.ts`): har javobdan keyin daraja ehtimoli qayta hisoblanadi, keyingi savol eng ko'p ma'lumot beradigan bosqichdan olinadi; 85% aniqlikda yoki 20 savolda tugaydi (kamida 10). Boshqa testlar savolni `src/lib/adaptive.ts` orqali o'quvchi tarixidan tanlaydi.
- Har savolda to'g'ri javob bitta: tarjimasi umumiy so'z (`src/lib/sameSense.ts`) yoki ma'nosi yaqin idioma (`like`) variantga tushmaydi. Natija hozirgi darajadan farq qilsa, o'quvchi o'z darajasida qolishi mumkin.
- Aqlli mashq (`/practice`): 10 savol — vaqti kelgan eski xatolar va zaif mavzular (`src/lib/practice.ts`). Mavzular modeli `src/lib/skills.ts`, imtihon prognozi `src/lib/forecast.ts`, DTM `src/lib/dtmModel.ts`. Ilova bilan umumiy tarix: `word_memory`.
- Reading/Listening: `src/lib/textSkill.ts` savol turlari bo'yicha zaif joy va band prognozini beradi (faqat birinchi topshirishdan), notanish so'zlar — `src/lib/textWords.ts`. Savol qiyinligi — `src/lib/calibration.ts` (migratsiya 0044).
- Hozirgi daraja = `profiles.level`; shu darajaning imtihoni o'tilgan bo'lsa — keyingisi.
- IELTS: ochiq, lekin B1 dan pastda "hali erta" eslatmasi chiqadi va bosh sahifada taklif qilinmaydi. Bo'sh topshirilgan test hisoblanmaydi.
- DTM: oxirgi ishlangan fandan davom etadi. Tarixning eski nashrlari hisobga kirmaydi.

### Ma'lumotlar modeli

| Nima | Qayerda | Kim yozadi |
|---|---|---|
| Hozirgi daraja | `profiles.level` | sayt va ilova |
| Blok Reading/Listening | `block_progress` (0025) | sayt; ilova o'qiydi |
| Qolgan qadamlar | `learning_progress` (0040): `user_id, step_id, correct, total` | sayt |
| Nusxa | localStorage | sayt |

`step_id` — `tur:id`: `lesson:beg-01`, `video:a1-01-1`, `exam:beginner`, `ielts:reading:<test>`, `math:<id>`, `past:<id>`. Yangi turdagi qadam uchun jadval o'zgarmaydi.

### Server bilan aloqa

- `my_learning_progress()` → `{"lesson:beg-01": [12, 15], …}` — hammasi bitta so'rovda.
- `save_learning_progress(p_rows)` — ko'pi bilan 500 qator; serverda ham faqat yaxshiroq natija yoziladi.
- RLS: har kim faqat o'z qatorlarini ko'radi va yozadi.

### Saqlash va xatolar

1. Natija darhol qurilmaga yoziladi, ekran serverni kutmaydi.
2. 1,5 soniyadan keyin faqat yangi yoki yaxshilangan natijalar yuboriladi.
3. Yuborilmasa — keyingi natijada yoki internet qaytganda qayta urinadi.
4. Kirganda server va qurilma birlashtiriladi, har qadamda eng yaxshisi qoladi.
5. Bitta qurilmada boshqa akkaunt kirsa, natijalar aralashmaydi.
6. 0040 qo'llanmagan bo'lsa ham sayt ishlaydi, faqat natijalar shu qurilmada qoladi.

### Yuklanish

Bosh sahifaga faqat yengil indekslar kiradi (blok ro'yxati va DTM mavzulari, ~60 KB). Dars matnlari daraja bo'yicha alohida fayllarda (64–97 KB), imtihon va aniqlash testi ham faqat ochilganda yuklanadi.

## 4. Hajm va ishonchlilik

- Bitta o'quvchida ko'pi bilan ~1 000 qator, odatda 50–100. 10 000 o'quvchi × 100 qator = 1 mln qator, taxminan 150–200 MB (indeks bilan). Bungacha Supabase'da hech narsa o'zgartirish shart emas.
- So'rovlar: kirganda 1 ta o'qish, har tugagan qadamda 1 ta yozish.
- Kuzatuv: hozir alohida ogohlantirish yo'q; sinxron xatosi jim o'tadi (qurilmadagi nusxa bor).

## 5. Tanlovlar va ularning narxi

| Tanlov | Nega | Narxi |
|---|---|---|
| Bitta model (bosqich–birlik–qadam) hamma rolga | Bitta ekran va bitta qoida; yangi bo'lim qo'shish — faqat ro'yxat berish | DTM va IELTS'ning o'ziga xosligi uchun `optional`, `extra`, `early` belgilari kerak bo'ldi |
| Holat saqlanmaydi, har safar natijalardan hisoblanadi | Eskirgan yoki zid holat bo'lmaydi | Qoida o'zgarsa, hammaning ko'rinishi birdan o'zgaradi |
| Qurilma birinchi, server — nusxa | Internet yomon joyda ham ishlaydi | Natijani brauzerda soxtalashtirish mumkin; reyting yoki sertifikat uchun yaramaydi |
| Kontent JSON fayllarda | Tez, bepul, ilova bilan bir manba | Tuzatish uchun generator + deploy kerak |
| Darslar ixtiyoriy, testlar shart | Biladigan odam testdan boshlab tez o'tadi; ilova bilan bir xil | Darsni o'qimasdan o'tib ketish mumkin |
| Qulf — yo'l-yo'riq | Ilova va eski havolalar ishlayveradi | Havolani bilgan odam yopiq darajadagi darsni ocha oladi |

**Taxminlar.** Kattalar roli IELTS uchun kelgan deb olinadi. Blokni yopishga Reading va Listening yetarli (Writing/Speaking blok topshiriqlari hozircha faqat ilovada).

## 6. Keyin qayta ko'rish kerak

1. Sertifikat yoki pulli funksiya qo'shilsa — imtihonni serverda tekshirish.
2. Imtihonda 30 ta doimiy savol bor; ko'p qayta topshirilsa, savollar banki kerak.
3. Ilovadagi dars, imtihon va so'z natijalarini ham `learning_progress` ga yozish (yangi build bilan).
4. Blok nomlari va izohlarini rus tiliga tarjima qilish.
5. IELTS video darslari chiqqach, ular "Darslar" da o'zi paydo bo'ladi (kod tayyor).
6. Qaysi blokda o'quvchilar to'xtab qolayotganini Dev Panel'da ko'rsatish (`learning_progress` dan).
