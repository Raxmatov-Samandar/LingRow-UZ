"""Tarix darslari (maktab darsliklari asosida) uchun yordamchilar.

Matn va savollar LingRow uchun o'z so'zlarimiz bilan yozilgan; faktlar (sana, shaxs, atama)
darslikdan olingan, darslik matni ko'chirilmaydi.
"""
import zlib

TF = {"T": "To'g'ri", "F": "Noto'g'ri", "N": "Berilmagan"}


def topic(n, title, text, questions, terms=(), dates=(), people=()):
    """text — abzaslar ro'yxati; '## Sarlavha' bilan boshlangan qator — kichik sarlavha."""
    return {"n": n, "title": title, "text": list(text), "terms": [list(t) for t in terms],
            "dates": [list(d) for d in dates], "people": [list(p) for p in people], "questions": list(questions)}


def tf(prompt, ans, explain):
    assert ans in TF, ans
    return {"kind": "tf", "prompt": prompt, "answer": TF[ans], "explain": explain}


def mcq(prompt, options, explain):
    """options[0] — to'g'ri javob; generator o'rnini barqaror aralashtiradi."""
    return {"kind": "mcq", "prompt": prompt, "options": list(options), "answer": 0, "explain": explain}


def place_answer(q):
    """To'g'ri javobni savol matnidan (crc32) olingan o'ringa qo'yadi — qayta ishga tushirsa ham bir xil."""
    if q["kind"] != "mcq":
        return q
    opts = q["options"]
    right = opts[q["answer"]]
    rest = [o for i, o in enumerate(opts) if i != q["answer"]]
    pos = zlib.crc32(q["prompt"].encode("utf-8")) % len(opts)
    rest.insert(pos, right)
    return {**q, "options": rest, "answer": pos}
