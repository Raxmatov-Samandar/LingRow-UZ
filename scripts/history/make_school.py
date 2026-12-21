"""Tarix: maktab darsliklari asosidagi darslar → src/data/dtm/school/<kitob>.json

Har mavzu: o'z so'zlarimiz bilan yozilgan matn, atamalar, sanalar, shaxslar va 8 ta savol
(4 ta To'g'ri / Noto'g'ri / Berilmagan + 4 ta test). Faktlar darslikdan, matn ko'chirilmaydi.
Reja va manbalar: D:/Dasturlar/LingRow/_history_work/reja.md

Ishga tushirish (LingRow-UZ-main papkasidan):
    python scripts/history/make_school.py
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from helpers import TF, place_answer  # noqa: E402

# Kalit — kitob id (sahifadagi /dtm/history/school/<id>/<n>); katalog: src/data/dtm/school.ts
BOOKS = {
    "5": {
        "grade": 5,
        "subject": "Tarixdan hikoyalar",
        "source": "5-sinf «Tarixdan hikoyalar» darsligi",
        "modules": ["g5_1", "g5_2", "g5_3", "g5_4", "g5_5", "g5_6", "g5_7", "g5_8"],
        "meta": "g5_meta",  # PAGES: darslikdagi betlar (bosma raqam)
    },
    "6": {
        "grade": 6,
        "subject": "Qadimgi dunyo tarixi",
        "source": "6-sinf «Qadimgi dunyo tarixi» darsligi (2022)",
        "modules": ["g6_1", "g6_2", "g6_3", "g6_4", "g6_5", "g6_6", "g6_7", "g6_8", "g6_9", "g6_10"],
        "meta": "g6_meta",  # PAGES + LABELS (qo'sh paragraflar, masalan "19–20")
    },
    "7-uzb": {
        "grade": 7,
        "subject": "O'zbekiston tarixi",
        "source": "7-sinf «O'zbekiston tarixi» darsligi (2022)",
        "modules": ["g7u_1", "g7u_2", "g7u_3", "g7u_4", "g7u_5", "g7u_6", "g7u_7", "g7u_8", "g7u_9", "g7u_10", "g7u_11", "g7u_12", "g7u_13"],
        "meta": "g7u_meta",
    },
    "7-jahon": {
        "grade": 7,
        "subject": "Jahon tarixi",
        "source": "7-sinf «Jahon tarixi» darsligi (2022)",
        "modules": ["g7j_1", "g7j_2", "g7j_3", "g7j_4", "g7j_5", "g7j_6", "g7j_7", "g7j_8", "g7j_9", "g7j_10"],
        "meta": "g7j_meta",  # PAGES + LABELS ("2–3")
    },
    "8-uzb": {
        "grade": 8,
        "subject": "O'zbekiston tarixi",
        "source": "8-sinf «O'zbekiston tarixi» darsligi (2023)",
        "modules": ["g8u_1", "g8u_2", "g8u_3", "g8u_4", "g8u_5", "g8u_6", "g8u_7", "g8u_8", "g8u_9", "g8u_10", "g8u_11"],
        "meta": "g8u_meta",
    },
    "8-jahon": {"grade": 8, "subject": "Jahon tarixi", "source": "8-sinf «Jahon tarixi» darsligi (2024, yangi nashr)", "modules": ["g8j_1", "g8j_2", "g8j_3", "g8j_4", "g8j_5", "g8j_6", "g8j_7", "g8j_8"], "meta": "g8j_meta"},
    "9-uzb-2024": {"grade": 9, "subject": "O'zbekiston tarixi", "source": "9-sinf «O'zbekiston tarixi» darsligi (2024, yangi nashr)", "modules": ["g9u24_1", "g9u24_2", "g9u24_3", "g9u24_4", "g9u24_5", "g9u24_6", "g9u24_7", "g9u24_8"], "meta": "g9u24_meta"},
    "9-uzb": {"grade": 9, "subject": "O'zbekiston tarixi (2019 nashri)", "source": "9-sinf «O'zbekiston tarixi» darsligi (2019, 3-nashr)", "modules": ["g9u_1", "g9u_2", "g9u_3", "g9u_4", "g9u_5", "g9u_6", "g9u_7", "g9u_8", "g9u_9"], "meta": "g9u_meta"},
    "9-jahon": {"grade": 9, "subject": "Jahon tarixi", "source": "9-sinf «Jahon tarixi» darsligi (2024, yangi nashr)", "modules": ["g9j_1", "g9j_2", "g9j_3", "g9j_4", "g9j_5", "g9j_6", "g9j_7"], "meta": "g9j_meta"},
    "9-jahon-2019": {"grade": 9, "subject": "Jahon tarixi (2019 nashri)", "source": "9-sinf «Jahon tarixi» darsligi (2019, 4-nashr)", "modules": ["g9j19_1", "g9j19_2", "g9j19_3", "g9j19_4", "g9j19_5", "g9j19_6", "g9j19_7", "g9j19_8", "g9j19_9", "g9j19_10"], "meta": "g9j19_meta"},
    "8-uzb-2019": {"grade": 8, "subject": "O'zbekiston tarixi (2019 nashri)", "source": "8-sinf «O'zbekiston tarixi» darsligi (2019, 4-nashr)", "modules": ["g8u19_1", "g8u19_2", "g8u19_3", "g8u19_4", "g8u19_5", "g8u19_6", "g8u19_7", "g8u19_8", "g8u19_9", "g8u19_10", "g8u19_11"], "meta": "g8u19_meta"},
    "10-uzb": {"grade": 10, "subject": "O'zbekiston tarixi", "source": "10-sinf «O'zbekiston tarixi» darsligi (2022)", "modules": ["g10u_1", "g10u_2", "g10u_3", "g10u_4", "g10u_5", "g10u_6"], "meta": "g10u_meta"},
    "10-jahon": {"grade": 10, "subject": "Jahon tarixi", "source": "10-sinf «Jahon tarixi» darsligi (2022)", "modules": ["g10j_1", "g10j_2", "g10j_3", "g10j_4", "g10j_5", "g10j_6"], "meta": "g10j_meta"},
    "10-uzb-2017": {"grade": 10, "subject": "O'zbekiston tarixi (2017 nashri)", "source": "10-sinf «O'zbekiston tarixi» darsligi (2017)", "modules": ["g10u17_1", "g10u17_2", "g10u17_3", "g10u17_4", "g10u17_5", "g10u17_6"], "meta": "g10u17_meta"},
    "10-jahon-2017": {"grade": 10, "subject": "Jahon tarixi (2017 nashri)", "source": "10-sinf «Jahon tarixi» darsligi (2017)", "modules": ["g10j17_1", "g10j17_2", "g10j17_3", "g10j17_4", "g10j17_5"], "meta": "g10j17_meta"},
    "11-uzb": {"grade": 11, "subject": "O'zbekiston tarixi", "source": "11-sinf «O'zbekiston tarixi» darsligi (2025)", "modules": ["g11u_1", "g11u_2", "g11u_3", "g11u_4", "g11u_5", "g11u_6"], "meta": "g11u_meta"},
    "11-jahon": {"grade": 11, "subject": "Jahon tarixi", "source": "11-sinf «Jahon tarixi» darsligi (2025)", "modules": ["g11j_1", "g11j_2", "g11j_3", "g11j_4", "g11j_5", "g11j_6"], "meta": "g11j_meta"},
    "11-uzb-2018": {"grade": 11, "subject": "O'zbekiston tarixi (2018 nashri)", "source": "11-sinf «O'zbekiston tarixi» darsligi (2018)", "modules": ["g11u18_1", "g11u18_2", "g11u18_3", "g11u18_4", "g11u18_5", "g11u18_6", "g11u18_7", "g11u18_8", "g11u18_9"], "meta": "g11u18_meta"},
    "11-jahon-2018": {"grade": 11, "subject": "Jahon tarixi (2018 nashri)", "source": "11-sinf «Jahon tarixi» darsligi (2018)", "modules": ["g11j18_1", "g11j18_2", "g11j18_3", "g11j18_4", "g11j18_5", "g11j18_6"], "meta": "g11j18_meta"},
    "6-2017": {"grade": 6, "subject": "Qadimgi dunyo tarixi (2017 nashri)", "source": "6-sinf «Qadimgi dunyo tarixi» darsligi (2017, 5-nashr)", "modules": ["g6b17_1", "g6b17_2", "g6b17_3", "g6b17_4", "g6b17_5", "g6b17_6", "g6b17_7", "g6b17_8"], "meta": "g6b17_meta"},
    "7-uzb-2017": {"grade": 7, "subject": "O'zbekiston tarixi (2017 nashri)", "source": "7-sinf «O'zbekiston tarixi» darsligi (2017)", "modules": ["g7u17_1", "g7u17_2", "g7u17_3", "g7u17_4", "g7u17_5", "g7u17_6", "g7u17_7", "g7u17_8", "g7u17_9"], "meta": "g7u17_meta"},
    "7-jahon-2017": {"grade": 7, "subject": "Jahon tarixi (2017 nashri)", "source": "7-sinf «Jahon tarixi» darsligi (2017)", "modules": ["g7j17_1", "g7j17_2", "g7j17_3", "g7j17_4", "g7j17_5", "g7j17_6", "g7j17_7", "g7j17_8"], "meta": "g7j17_meta"},
    "8-jahon-2019": {"grade": 8, "subject": "Jahon tarixi (2019 nashri)", "source": "8-sinf «Jahon tarixi» darsligi (2019, 4-nashr)", "modules": ["g8j19_1", "g8j19_2", "g8j19_3", "g8j19_4", "g8j19_5", "g8j19_6", "g8j19_7", "g8j19_8", "g8j19_9"], "meta": "g8j19_meta"},
}


MIN_WORDS = 150


def validate(t, book):
    tid = f"{book}-{t['n']}"
    assert t["title"] and len(t["text"]) >= 3, f"{tid}: matn qisqa"
    words = sum(len(p.split()) for p in t["text"] if not p.startswith("## "))
    assert words >= MIN_WORDS, f"{tid}: matn {words} so'z — kamida {MIN_WORDS}"
    qs = t["questions"]
    assert len(qs) >= 8, f"{tid}: kamida 8 savol"
    assert sum(q["kind"] == "tf" for q in qs) >= 3, f"{tid}: kamida 3 ta To'g'ri/Noto'g'ri savol"
    assert sum(q["kind"] == "mcq" for q in qs) >= 3, f"{tid}: kamida 3 ta test"
    seen = set()
    for q in qs:
        assert q["prompt"] not in seen, f"{tid}: takror savol {q['prompt']}"
        seen.add(q["prompt"])
        assert q["explain"], f"{tid}: izoh yo'q — {q['prompt']}"
        if q["kind"] == "tf":
            assert q["answer"] in TF.values(), tid
        else:
            o = q["options"]
            assert len(o) == 4 and len(set(o)) == 4 and all(o), f"{tid}: variantlar {q['prompt']}"
    for row in t["terms"] + t["dates"] + t["people"]:
        assert len(row) == 2 and all(row), f"{tid}: jadval qatori {row}"
    return words


def main():
    out_dir = ROOT / "src/data/dtm/school"
    out_dir.mkdir(parents=True, exist_ok=True)
    for book, cfg in BOOKS.items():
        grade = cfg["grade"]
        chapters, numbers, total_words = [], [], 0
        meta = importlib.import_module(cfg["meta"]) if cfg.get("meta") else None
        pages = getattr(meta, "PAGES", {})
        labels = getattr(meta, "LABELS", {})
        for name in cfg["modules"]:
            mod = importlib.import_module(name)
            # Modulda bitta bob (CHAPTER + TOPICS) yoki bir nechta (CHAPTERS = [(sarlavha, mavzular), ...]).
            for title, mod_topics in getattr(mod, "CHAPTERS", [(getattr(mod, "CHAPTER", ""), getattr(mod, "TOPICS", []))]):
              topics = []
              for t in mod_topics:
                total_words += validate(t, book)
                numbers.append(t["n"])
                extra = {"pages": pages[t["n"]]} if t["n"] in pages else {}
                if t["n"] in labels:
                    extra["label"] = labels[t["n"]]
                topics.append({**t, **extra, "id": f"{book}-{t['n']}", "questions": [place_answer(q) for q in t["questions"]]})
              # Bitta bob bir necha modulga bo'lingan bo'lsa (sarlavha bir xil) — birlashtiriladi.
              if chapters and chapters[-1]["title"] == title:
                  chapters[-1]["topics"].extend(topics)
              else:
                  chapters.append({"title": title, "topics": topics})
        assert len(numbers) == len(set(numbers)), f"{book}: takror mavzu raqami"
        assert numbers == sorted(numbers), f"{book}: mavzular tartibi buzilgan"
        data = {"book": book, "grade": grade, "subject": cfg["subject"], "source": cfg["source"], "chapters": chapters}
        p = out_dir / f"{book}.json"
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        nq = sum(len(t["questions"]) for c in chapters for t in c["topics"])
        print(f"{p.name}: {len(numbers)} mavzu, {nq} savol, {total_words} so'z")


if __name__ == "__main__":
    main()
