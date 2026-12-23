# -*- coding: utf-8 -*-
"""O'quv yo'li (src/lib/path) uchun ma'lumot: src/data/path/*.json.

    python -X utf8 scripts/path/make_path_data.py

Manba — ilova (../lingrow_flutter/assets/data) va saytdagi DTM darslari:
  curriculum.json        4 daraja, 52 blok (yengil ro'yxat)
  lessons/<daraja>.json  blok darsi: grammatika + 24 mavzu so'zi
  exams.json             daraja yakuniy imtihonlari
  placement.json         darajani aniqlash testi
  dtm.json               DTM mavzulari ro'yxati (to'liq darslar 4 MB — bosh sahifaga yuklanmaydi)
Ilovada blok/imtihon/lug'at yoki saytda DTM mavzusi o'zgarsa — qayta ishga tushiring.
"""
import json
import re
from pathlib import Path

WEB = Path(__file__).resolve().parents[2]
APP = WEB.parent / 'lingrow_flutter' / 'assets' / 'data'
OUT = WEB / 'src' / 'data' / 'path'
LEVELS = ('beginner', 'elementary', 'intermediate', 'advanced')


def app(name):
    return json.loads((APP / f'{name}.json').read_text(encoding='utf-8'))


def save(name, data):
    path = OUT / f'{name}.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8', newline='\n')
    print(f'{name}.json  {path.stat().st_size // 1024} KB')


def curriculum():
    src = app('curriculum')
    assert [lv['id'] for lv in src['levels']] == list(LEVELS)
    levels = [{
        'id': lv['id'], 'cefr': lv['cefr'], 'goal': lv['goal'],
        'blocks': [{k: b[k] for k in ('id', 'n', 'topic', 'grammar', 'outcome', 'stage') if b.get(k)} for b in lv['blocks']],
    } for lv in src['levels']]
    practice = json.loads((WEB / 'src/data/blocks/practice.json').read_text(encoding='utf-8'))
    ids = {b['id'] for lv in levels for b in lv['blocks']}
    assert ids == set(practice['blocks']), ids ^ set(practice['blocks'])
    save('curriculum', levels)
    return levels


def lessons(levels):
    words = app('block_vocab')
    entry = {}
    for e in app('dictionary'):
        entry.setdefault(e['en'].lower(), e)
    for lv in levels:
        grammar = {g['block']: g for g in app(f"grammar_{lv['id']}")}
        out = {}
        for b in lv['blocks']:
            g = dict(grammar[b['id']])
            g.pop('block')
            for ex in g['exercises']:
                ok = 0 <= ex['answer'] < len(ex['options']) if ex['type'] == 'choice' else ex['answers']
                assert ok, (b['id'], ex['q'])
            found = [entry[w.lower()] for w in words[b['id']]]
            g['words'] = [[e['en'], e['ipaUs'], e['uz'], e['ru']] for e in found]
            out[b['id']] = g
        save(f"lessons/{lv['id']}", out)


def exams():
    src = app('level_exams')
    for lv in src['levels'].values():
        for q in (q for s in lv['sections'] for q in s['questions']):
            assert 0 <= q['correctIndex'] < len(q['options']), q['id']
    save('exams', src)
    save('placement', app('placement'))


def dtm():
    d = WEB / 'src' / 'data' / 'dtm'
    math = []
    for name in ('1', '2', '3', '4', '5', '7'):
        s = json.loads((d / 'math' / f'{name}.json').read_text(encoding='utf-8'))
        math.append({'section': s['section'], 'topics': [[t['n'], t['id'], t['title']] for t in s['topics']]})

    def topic_ids(file):
        return re.findall(r"^ {4}id: '([\w-]+)'", (d / file).read_text(encoding='utf-8'), re.M)

    catalog = re.findall(r"\{ id: '([\w-]+)', grade: (\d+), subject: (?:'([^']+)'|\"([^\"]+)\"), planned",
                         (d / 'school.ts').read_text(encoding='utf-8'))
    history = []
    for book, grade, a, b in catalog:
        data = json.loads((d / 'school' / f'{book}.json').read_text(encoding='utf-8'))
        history.append({'id': book, 'grade': int(grade), 'subject': a or b,
                        'topics': [[t['n'], t['id'], t['title']] for c in data['chapters'] for t in c['topics']]})
    assert len(history) == len(list((d / 'school').glob('*.json')))
    past = re.findall(r"id: '([\w-]+)', subject: '(\w+)', block: '(\w+)'", (d / 'past.ts').read_text(encoding='utf-8'))
    out = {'math': math, 'english': topic_ids('englishLessons.ts'), 'native': topic_ids('nativeLessons.ts'),
           'history': history, 'past': [list(p) for p in past]}
    assert len(out['english']) == 6 and len(out['native']) == 7 and past
    ids = [t[1] for s in math for t in s['topics']] + [t[1] for b in history for t in b['topics']]
    assert len(ids) == len(set(ids)), 'takror id'
    save('dtm', out)


if __name__ == '__main__':
    lv = curriculum()
    lessons(lv)
    exams()
    dtm()
