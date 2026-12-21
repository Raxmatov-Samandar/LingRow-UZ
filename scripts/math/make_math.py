"""DTM Matematika darslari generatori: python -X utf8 scripts/math/make_math.py
Har javob mustaqil hisob bilan, matndagi har bir sonli tenglik aniq kasrlarda tekshiriladi; xato bo'lsa to'xtaydi."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from mathlib import value, NotNumeric, check_text, check_chain
import b1

OUT = Path(__file__).resolve().parents[2] / 'src/data/dtm/math'
SECTIONS = {1: b1.TOPICS}

def opt_value(s):
    try: return value(s.strip('$'))
    except NotNumeric: return s

def build(tp, stats):
    w = tp['id']
    for b in tp['theory']:
        if b['t'] == 'f': check_chain(b['x'], w, stats)
        for s in [b.get('x', '')] * (b['t'] != 'f') + b.get('items', []) + [c for r in b.get('rows', []) for c in r]: check_text(s, w, stats)
    for e in tp['examples']:
        for s in [e['prompt'], *e['steps'], e['answer']]: check_text(s, w, stats)
    assert len(tp['questions']) == 10, w
    # To'g'ri javob o'rni: har mavzuda A–D teng taqsimlanadi, urug' o'zgarmas — qayta generatsiyada tartib saqlanadi.
    rnd = random.Random(w); slots = [0, 1, 2, 3] * 2 + rnd.sample(range(4), 2); rnd.shuffle(slots)
    qs = []
    for i, (q, slot) in enumerate(zip(tp['questions'], slots), 1):
        at = f'{w} savol {i}'
        check_text(q['prompt'], at, stats); check_text(q['explain'], at, stats)
        right, wrong = opt_value(q['right']), [opt_value(x) for x in q['wrong']]
        assert q['check']() == right, f"{at}: hisob {q['check']()} != javob {right}"
        assert len(wrong) == 3 and len({right, *wrong}) == 4, f'{at}: variantlar takror'
        opts = list(q['wrong']); opts.insert(slot, q['right'])
        qs.append({'prompt': q['prompt'], 'options': opts, 'answer': slot, 'explain': q['explain']})
    return {**tp, 'questions': qs}

for n, topics in SECTIONS.items():
    stats = {'ok': 0, 'skip': []}
    data = {'section': n, 'topics': [build(t, stats) for t in topics]}
    (OUT / f'{n}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"{n}-bo'lim: {len(topics)} mavzu, {sum(len(t['questions']) for t in topics)} savol; {stats['ok']} tenglik tekshirildi")
    print('Harfli (qo\'lda ko\'riladi):', *stats['skip'], sep='\n  ')
