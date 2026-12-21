"""DTM Matematika darslari generatori: python -X utf8 scripts/math/make_math.py [-v]
Har javob mustaqil hisob bilan, matndagi har bir tenglik aniq kasrlarda tekshiriladi (qoidasi — mathlib.py);
xato bo'lsa to'xtaydi. -v: dastur tekshira olmagan formulalar ro'yxati (qo'lda ko'rish uchun)."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from mathlib import E, NotNumeric, check_text, check_chain
import b1, b1_2, b1_3

OUT = Path(__file__).resolve().parents[2] / 'src/data/dtm/math'
SECTIONS = {1: b1.TOPICS + b1_2.TOPICS + b1_3.TOPICS}

def opt_value(s):
    if s.count('$') != 2 or s[0] != '$' or s[-1] != '$' or '=' in s: return s
    try: return E(s.strip('$'))
    except NotNumeric: return s

def show(x):
    """Shartli tenglik belgisi "==" saytda "=" bo'lib chiqadi."""
    if isinstance(x, str): return x.replace('==', '=')
    if isinstance(x, list): return [show(v) for v in x]
    if isinstance(x, dict): return {k: show(v) for k, v in x.items() if k != 'root'}
    return x

def build(tp, stats):
    w = tp['id']
    for b in tp['theory']:
        if b['t'] == 'f': check_chain(b['x'], w, stats); continue
        for s in [b.get('x', '')] + b.get('items', []) + [c for r in b.get('rows', []) for c in r]: check_text(s, w, stats)
    assert len(tp['examples']) == 4, w
    for i, e in enumerate(tp['examples'], 1):
        for s in [e['prompt'], *e['steps'], e['answer']]: check_text(s, f'{w} misol {i}', stats, e['root'])
    assert len(tp['questions']) == 10, w
    assert len({q['prompt'] for q in tp['questions']}) == 10, f'{w}: takror savol'
    # To'g'ri javob o'rni: har mavzuda A–D teng taqsimlanadi, urug' o'zgarmas — qayta generatsiyada tartib saqlanadi.
    rnd = random.Random(w); slots = [0, 1, 2, 3] * 2 + rnd.sample(range(4), 2); rnd.shuffle(slots)
    qs = []
    for i, (q, slot) in enumerate(zip(tp['questions'], slots), 1):
        at = f'{w} savol {i}'
        check_text(q['prompt'], at, stats, q['root']); check_text(q['explain'], at, stats, q['root'])
        right, wrong = opt_value(q['right']), [opt_value(x) for x in q['wrong']]
        got = q['check']()
        assert got == right, f"{at}: hisob {got} != javob {q['right']}"
        assert len(wrong) == 3 and len({right, *wrong}) == 4, f'{at}: variantlar takror'
        opts = list(q['wrong']); opts.insert(slot, q['right'])
        qs.append({'prompt': q['prompt'], 'options': opts, 'answer': slot, 'explain': q['explain']})
    return show({**tp, 'questions': qs})

for n, topics in SECTIONS.items():
    stats = {'ok': 0, 'skip': []}
    data = {'section': n, 'topics': [build(t, stats) for t in topics]}
    assert [t['n'] for t in topics] == list(range(topics[0]['n'], topics[0]['n'] + len(topics)))
    (OUT / f'{n}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"{n}-bo'lim: {len(topics)} mavzu, {sum(len(t['questions']) for t in topics)} savol; "
          f"{stats['ok']} tenglik tekshirildi, {len(stats['skip'])} tasi qo'lda ko'riladi")
    if '-v' in sys.argv: print(*stats['skip'], sep='\n')
