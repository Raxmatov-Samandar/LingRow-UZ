"""Matematika darslari uchun yozuv yordamchilari va LaTeX tekshirgichi.

"="  — ayniyat: sonlarda ham, harflarning ixtiyoriy qiymatlarida ham to'g'ri bo'lishi shart.
"==" — shartli tenglik (tenglama, belgilash); saytda oddiy "=" bo'lib chiqadi. EX/Q ga root berilsa,
       har "==" ildiz(lar)dan kamida bittasida bajarilishi tekshiriladi.
Tengsizliklar: EX/Q ga sol=[...] berilsa, matndagi har bir x li tengsizlik va oraliq shu to'plamlardan
       biriga aynan teng ekani son o'qidagi nuqtalarda tekshiriladi (IQ buni o'zi qiladi).
"""
import functools, math, random, re
from fractions import Fraction as F

def H(t): return {'t': 'h', 'x': t}
def P(t): return {'t': 'p', 'x': t}
def W(t): return {'t': 'w', 'x': t}
def FM(t): return {'t': 'f', 'x': t}
def L(items): return {'t': 'l', 'items': items}
def TB(head, rows): return {'t': 'tb', 'head': head, 'rows': rows}
def EX(p, steps, a, root=None, sol=None, sys=False):
    """sys=True: savoldagi tengsizliklar — sistema, sol[0] ularning umumiy yechimi ekani ham tekshiriladi."""
    return {'prompt': p, 'steps': steps, 'answer': a, 'root': root, 'sol': sol, 'sys': sys}
def Q(p, right, wrong, explain, check, root=None, sol=None):
    return {'prompt': p, 'right': right, 'wrong': wrong, 'explain': explain, 'check': check, 'root': root, 'sol': sol}
def IQ(p, right, wrong, explain, ineqs, sol=()):
    """Tengsizlik (ro'yxat bo'lsa — sistema): to'g'ri variant yechimlar to'plami bo'yicha topiladi."""
    ineqs = [ineqs] if isinstance(ineqs, str) else ineqs
    want = lambda: tuple(all(holds(i, {'x': x}) for i in ineqs) for x in GRID)
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if xset(o) == want()), sol=[right, *ineqs, *sol])
def DQ(p, right, wrong, explain, expr, sol=()):
    """Aniqlanish sohasi: to'g'ri variant ifoda ma'noga ega bo'lgan nuqtalar bo'yicha topiladi."""
    want = lambda: tuple(at(expr, {'x': x}) is not None for x in GRID)
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if xset(o) == want()), sol=[right, *sol])
def G(exprs, xr, yr, dots=(), asym=(), pi=False, fill=None):
    """Grafik: exprs — x ning LaTeX ifodalari, dots — [x, y] nuqtalar (grafikda yotishi tekshiriladi), asym — vertikal asimptotalar.
    pi=True: x o'qining birligi π/2 (xr, dots, asym ham shu birlikda).
    fill=(a, b): birinchi chiziq bilan ikkinchisi (bo'lmasa Ox) orasi [a; b] da bo'yaladi."""
    X = (lambda u: float(u) * math.pi / 2) if pi else F
    for x, y in dots: assert any(at(e, {'x': X(x)}) == F(y) for e in exprs), f'nuqta grafikda emas: {x}, {y}'
    lines = []
    for e in exprs:
        pts = []   # None — uzilish (aniqlanmagan yoki chizmadan tashqaridagi qism)
        d = 20 if pi else 10
        for k in range(xr[0] * d, xr[1] * d + 1):
            y = at(e, {'x': X(F(k, d))})
            if y is not None and yr[0] <= y <= yr[1]: pts.append([k / d, round(float(y), 3)])
            elif pts and pts[-1]: pts.append(None)
        lines.append({'x': f'$y={e}$', 'pts': pts if pts[-1] else pts[:-1]})
    g = {'t': 'g', 'xr': list(xr), 'yr': list(yr), 'lines': lines, 'dots': [[float(x), float(y)] for x, y in dots]}
    if pi: g['pi'] = True
    if fill: g['fill'] = list(fill)
    return {**g, 'asym': list(asym)} if asym else g
def C(pts):
    """Birlik aylana: pts — [gradus, yozuv]."""
    return {'t': 'c', 'pts': [[d, x] for d, x in pts]}
def topic(n, title, theory, examples, questions):
    return {'id': f'math-{n}', 'n': n, 'title': title, 'theory': theory, 'examples': examples, 'questions': questions}

def only(it):
    """Yechim yagona ekanini ham tekshiradi."""
    xs = list(it)
    assert len(xs) == 1, f'yagona yechim emas: {xs[:5]}'
    return xs[0]

def tx(v):
    """Sonning LaTeX yozuvi: butun, chekli o'nli yoki oddiy kasr."""
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    if 1000 % v.denominator == 0: return f'{float(v):g}'.replace('.', '{,}')
    return ('-' if v < 0 else '') + r'\frac{%d}{%d}' % (abs(v.numerator), v.denominator)
def va(xs): return ' va '.join(f'${tx(x)}$' for x in xs)
def pt(x, y): return f'$({tx(x)};{tx(y)})$'

class NotNumeric(Exception): pass
class Undefined(NotNumeric): pass   # shu nuqtada ma'nosi yo'q (manfiy son ildizi)

# Harflarga beriladigan tasodifiy (o'zgarmas urug'li) aniq qiymatlar; m, n, k — ko'rsatkich bo'lgani uchun butun.
def _point(seed):
    r = random.Random(seed)
    pool = [F(p, q) for p in range(-13, 14) for q in (1, 2, 3, 5) if p and F(p, q).denominator == q]
    env = dict(zip('abcdefghijlopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', r.sample(pool, 49)))
    env.update(zip('mnk', r.sample(range(2, 8), 3)))
    env.update(zip(('x_1', 'x_2', 'y_1', 'y_2'), r.sample(pool, 4)))
    env = {k: abs(v) for k, v in env.items()} if seed > 4 else env
    r = random.Random(seed + 100)   # burchaklar (radian); oxirgi ikki nuqtada — o'tkir
    return {**env, **{c: F(r.randint(1, 29), 20) if seed > 4 else r.choice(pool) for c in 'αβφ'}}
POINTS = [_point(s) for s in (1, 2, 3, 4, 5, 6)]   # oxirgi ikkitasi musbat — ildizli ayniyatlar uchun

_GREEK = {'\\alpha': 'α', '\\beta': 'β', '\\varphi': 'φ', '\\pi': 'π', '^\\circ': '°'}
def _trig(f, v):
    v = float(v)
    if f in ('\\sin', '\\cos'): return (math.sin if f == '\\sin' else math.cos)(v)
    if f in ('\\tg', '\\ctg'):
        a, b = math.sin(v), math.cos(v)
        if f == '\\ctg': a, b = b, a
        if abs(b) < 1e-12: raise Undefined(v)
        return a / b
    if f == '\\arctg': return math.atan(v)
    if f == '\\arcctg': return math.pi / 2 - math.atan(v)
    if abs(v) > 1 + 1e-12: raise Undefined(v)
    return (math.asin if f == '\\arcsin' else math.acos)(max(-1, min(1, v)))
TRIG = ('\\arcsin', '\\arccos', '\\arctg', '\\arcctg', '\\sin', '\\cos', '\\tg', '\\ctg')

@functools.lru_cache(4096)
def _tokens(s):
    s = s.replace('\\left.', '⟦').replace('\\right|_', '⟧')   # Nyuton–Leybnis qavsi: F(x)|_a^b
    for a, b in _GREEK.items(): s = s.replace(a, b)
    s = s.replace('\\,', '').replace('{,}', '.').replace('\\left', '').replace('\\right', '').replace('\\cdot', '*')
    # \log_2 8 va 2^3 da bir belgili asos/ko'rsatkich qavsga olinadi — bo'shliq o'chganda keyingi son bilan qo'shilmasin
    s = re.sub(r'(\\log_|\\int_|⟧|\^)(\w)', r'\1{\2}', s)
    s = re.sub(r'\s+', '', s)
    out = re.findall(r'\d+\.\d*\(\d+\)|\d+\.\d+|\d+|\\frac|\\sqrt|\\%|\\log_|\\lg|\\ln|\\int_|\\int|[⟦⟧\']|\\arc(?:sin|cos|tg|ctg)|\\sin|\\cos|\\tg|\\ctg|°|[αβφπ]|[a-zA-Z]_\d|[a-zA-Z]_[a-z]|[a-zA-Z]_\{[^}]*\}|[a-zA-Z]|[-+*:^(){}\[\]|]', s)
    if ''.join(out) != s: raise NotNumeric(s)
    return out

def _num(t):
    if '(' not in t: return F(t)
    whole, a, b = re.fullmatch(r'(\d+)\.(\d*)\((\d+)\)', t).groups()   # davriy kasr: 0{,}1(6)
    return int(whole) + (F(int(a + b) - int(a or 0), (10 ** len(b) - 1) * 10 ** len(a)))

def value(s, env=None):
    """LaTeX ifodaning aniq qiymati (Fraction); env — harflar qiymati."""
    env = env or {}
    tk = s if isinstance(s, list) else _tokens(s); i = 0   # ro'yxat — ifodaning bir bo'lagi (hosila, integral ichi)
    if not tk: raise NotNumeric(s)
    trig = 'π' in tk or '°' in tk or any(t in TRIG for t in tk)
    def peek(): return tk[i] if i < len(tk) else None
    def eat(x=None):
        nonlocal i
        c = peek()
        if c is None or (x and c != x): raise NotNumeric(s)
        i += 1
        return c
    def set_i(j):
        nonlocal i
        i = j
    def bounds():
        eat('{'); lo = expr(); eat('}'); eat('^'); eat('{'); hi = expr(); eat('}')
        return lo, hi
    def expr():
        sign = 1
        if peek() == '-': eat(); sign = -1
        v = sign * term()
        while peek() in ('+', '-'): v = v + term() if eat() == '+' else v - term()
        return v
    def implicit(): return peek() is not None and (peek() in ('(', '[', '\\frac', '\\sqrt', '\\log_', '\\lg', '\\ln', '\\int', '\\int_', '⟦', *TRIG) or peek()[0].isalpha())
    def term():
        v = power(); div = False
        while peek() in ('*', ':') or implicit():
            if implicit():
                assert not div, f'":" dan keyingi ko\'paytma qavssiz (ikki xil o\'qiladi): {s}'
                v = v * power(); continue
            if eat() == '*': v = v * power(); div = False
            else: v = v / power(); div = True
        return v
    def power():
        v = atom()
        if peek() == '^':
            eat()
            if peek() == '{': eat(); e = expr(); eat('}')
            else:
                c = eat(); e = letter(c) if c.isalpha() else F(c)
            v = powr(v, e)
        return v
    def targ():   # sin 2x, sin\frac{x}{2}, sin(x+1): argument qavs yoki son, harf, kasrlar ko'paytmasi
        if peek() in ('(', '|', '\\sqrt') or peek() in TRIG: return atom()
        v = power()
        while peek() is not None and (peek() == '\\frac' or peek()[0].isalpha()): v = v * power()
        return v
    def letter(c):
        if c == 'π': return math.pi
        if c == 'e': return math.e
        if c in DEFS:   # f(2), f'(x), u'v: ta'rifi DEFS da
            var, body, called = DEFS[c]; k = primes(); x = env.get(var)
            if called and peek() == '(': eat(); x = expr(); eat(')')
            f = lambda t: value(body, {**env, var: t})
            for _ in range(k): f = (lambda g: lambda t: deriv(g, t))(f)
            return f(x)
        if c not in env: raise NotNumeric(s)
        return F(env[c]) if isinstance(env[c], int) else env[c]
    def primes():
        k = 0
        while peek() == "'": eat(); k += 1
        return k
    def atom():
        c = eat(); a = i
        if c in '([':
            v = expr(); eat(')' if c == '(' else ']'); body = tk[a:i-1]; k = primes()
            if k:   # (x^3)' — qavs ichining hosilasi
                var = 't' if 't' in body and 'x' not in body else 'x'
                f = lambda t: value(body, {**env, var: t})
                for _ in range(k): f = (lambda g: lambda t: deriv(g, t))(f)
                v = f(env[var])
            return v
        if c == '⟦':
            v = None; b = tk.index('⟧', a); body = tk[a:b]; set_i(b + 1)
            lo, hi = bounds(); var = 't' if 't' in body and 'x' not in body else 'x'
            return value(body, {**env, var: hi}) - value(body, {**env, var: lo})
        if c in ('\\int', '\\int_'):
            if c == '\\int_': lo, hi = bounds()
            a = i; b = next((j for j in range(a, len(tk) - 1) if tk[j] == 'd' and tk[j+1] in ('x', 't')), None)
            if b is None: raise NotNumeric(s)
            body, var = tk[a:b], tk[b+1]; set_i(b + 2)
            f = lambda t: value(body, {**env, var: t}) if body else 1
            if c == '\\int_': return quadr(f, lo, hi, '|' in body)
            if '_x0' not in env: raise NotNumeric(s)
            return f(env['_x0']) * (env[var] - env['_x0'])   # hosilasi x0 da integral ostidagi funksiyaga teng
        if c == '\\ln':
            k = 1
            if peek() == '^': eat(); eat('{'); k = int(expr()); eat('}')
            v = power()
            if v <= 0: raise Undefined(v)
            return (_ln(v) if v != 1 else F(0)) ** k
        if c == '|': v = abs(expr()); eat('|'); return v
        if c == '\\frac': return frac()
        if c == '\\sqrt':
            n = 2
            if peek() == '[': eat(); n = int(expr()); eat(']')
            eat('{'); v = expr(); eat('}'); return rootn(v, n)
        if c in ('\\log_', '\\lg'):   # argument — bitta ko'paytuvchi: \\log_2 x^3, \\log_2(x+1); \\log_2^2 x — logarifm kvadrati
            b = 10
            if c == '\\log_': eat('{'); b = expr(); eat('}')
            k = 1
            if peek() == '^': eat(); eat('{'); k = int(expr()); eat('}')
            return log(power(), b) ** k
        if c in TRIG:
            k = 1
            if peek() == '^': eat(); eat('{'); k = int(expr()); eat('}')
            return _trig(c, targ()) ** k
        if c[0].isalpha(): return letter(c)
        if not c[0].isdigit(): raise NotNumeric(s)
        v = _num(c)
        if peek() == '\\frac': eat(); v += frac()   # aralash son
        if peek() == '\\%': eat(); v /= 100
        if peek() == '°': eat(); v = float(v) * math.pi / 180
        return v
    def frac():
        eat('{'); a = expr(); eat('}'); eat('{'); b = expr(); eat('}')
        if trig and abs(b) < 1e-12: raise ZeroDivisionError
        return a / b if isinstance(a, float) else F(a) / b
    v = expr()
    if i != len(tk): raise NotNumeric(s)
    return v if isinstance(v, float) else F(v)

NUM = [False]
DEFS = {}   # nom → (o'zgaruvchi, ifoda, f(x) ko'rinishidami); savol matnidagi "f(x)=..." dan olinadi
def define(texts, base=None):
    """Matnlardagi "$f(x)=...$" va "$y=...$" ta'riflarini DEFS ga yozadi."""
    DEFS.clear(); DEFS.update(base or {}); _SETS.clear(); NUM[0] = bool(base)
    for t in texts:
        for m in re.findall(r'\$([^$]*)\$', t):
            d = re.match(r"([a-zA-Z])\(([xt])\)=([^=<>]+)$|(y)=([^=<>]+)$", m)
            if d: DEFS[d[1] or 'y'] = (d[2], d[3], True) if d[1] else ('x', d[5], False)

def deriv(f, x):
    """Sonli hosila: 8-tartibli markaziy ayirma. Ko'phad va kasrlarda Fraction bilan amalda aniq."""
    W = ((1, F(4, 5)), (2, F(-1, 5)), (3, F(4, 105)), (4, F(-1, 280)))
    f0 = f(x)
    def d(h):
        ps = [(f(x + k * h), f(x - k * h), w) for k, w in W]
        if any(isinstance(v, float) for p in ps for v in p[:2]): return sum(float(w) * float(a - b) for a, b, w in ps) / float(h)
        return sum(w * (a - b) for a, b, w in ps) / h
    if not isinstance(f0, float) and not isinstance(x, float):
        try: v = d(F(1, 1000))
        except (Undefined, ZeroDivisionError): v = 0.0
        if not isinstance(v, float): return v if v.denominator < 10 ** 12 else float(v)
    x = float(x); h = .02
    for _ in range(9):
        try:
            a, b = d(h), d(h / 3)
            if abs(a - b) <= 1e-9 * max(1, abs(a)): return a
        except (Undefined, ZeroDivisionError): pass
        h /= 4
    raise Undefined(x)

_TS_NODES = [(math.tanh(math.pi / 2 * math.sinh(k / 12)), math.pi / 24 * math.cosh(k / 12) / math.cosh(math.pi / 2 * math.sinh(k / 12)) ** 2) for k in range(-37, 38)]
def quadr(f, a, b, split=False):
    """Aniq integral (tanh-sinh). split: |...| bor — butun va yarim nuqtalarda bo'linadi."""
    a, b = float(a), float(b)
    if a > b: return -quadr(f, b, a, split)
    cuts = [a, *(k / 2 for k in range(math.floor(a * 2) + 1, math.ceil(b * 2)) if split), b]; tot = 0.0
    for u, v in zip(cuts, cuts[1:]):
        for t, w in _TS_NODES:
            x = (u + v) / 2 + (v - u) / 2 * t
            if u < x < v: tot += w * (v - u) / 2 * float(f(x))
    return tot

def root2(v):
    """Kvadrat ildiz: aniq chiqsa Fraction, bo'lmasa float."""
    if isinstance(v, float) and -1e-12 < v < 0: return 0.0   # 1-sin^2 kabi ayirmaning yaxlitlash xatosi
    if v < 0: raise Undefined(v)
    if isinstance(v, float): return math.sqrt(v)
    p, q = math.isqrt(F(v).numerator), math.isqrt(F(v).denominator)
    return F(p, q) if F(p, q) ** 2 == v else math.sqrt(v)

def rootn(v, n):
    """n-darajali ildiz (toq n da manfiy son ham mumkin); aniq chiqsa Fraction."""
    if n == 2: return root2(v)
    if v < 0:
        if n % 2 == 0: raise Undefined(v)
        return -rootn(-v, n)
    if isinstance(v, float): return v ** (1 / n)
    p, q = (round(x ** (1 / n)) for x in (F(v).numerator, F(v).denominator))
    return F(p, q) if F(p, q) ** n == v else float(v) ** (1 / n)

def powr(v, e):
    """v^e: kasr ko'rsatkich faqat manfiy bo'lmagan asosda; aniq chiqsa Fraction."""
    n = norm(e)
    if not isinstance(n, float) and F(n).denominator == 1: return (v if isinstance(v, float) else F(v)) ** int(n)
    if v < 0: raise Undefined(v)
    if v == 0:
        if e < 0: raise ZeroDivisionError
        return F(0)
    r = v if isinstance(n, float) else rootn(v, F(n).denominator)
    if not isinstance(n, float) and not isinstance(r, float): return r ** F(n).numerator
    return math.exp(min(700, float(e) * _ln(v)))

def _ln(v): return math.log(v) if isinstance(v, float) else math.log(F(v).numerator) - math.log(F(v).denominator)
def log(v, b):
    if v <= 0 or b <= 0 or b == 1: raise Undefined(v)
    x = _ln(v) / _ln(b); f = F(x).limit_denominator(12)
    exact = not isinstance(v, float) and not isinstance(b, float) and abs(f - x) < 1e-9 and F(v) ** f.denominator == F(b) ** f.numerator
    return f if exact else x

def norm(v):
    if not isinstance(v, float): return v
    f = F(v).limit_denominator(1000)
    return f if abs(float(f) - v) < 1e-10 * max(1, abs(v)) else round(v, 8)

def at(s, env):
    """Qiymat yoki None (shu nuqtada ifoda ma'noga ega emas)."""
    try: return norm(value(s, env))
    except (Undefined, ZeroDivisionError): return None

def same(xs):
    # Hosila va integral sonli hisoblanadi — shu mavzularda (define asosiy funksiyalar bilan chaqirilgan) nisbiy xato 2e-8 gacha.
    if NUM[0]: return all(abs(float(a) - float(b)) <= 2e-8 * max(1, abs(float(a))) for a, b in zip(xs, xs[1:]))
    return all(abs(a - b) <= 1e-9 * max(1, abs(a)) if isinstance(a, float) or isinstance(b, float) else a == b for a, b in zip(xs, xs[1:]))

# --- Tengsizliklar ---
GRID = [F(k, 6) for k in range(-150, 151)]
OPS = {'<': lambda a, b: a < b, '>': lambda a, b: a > b, '\\le': lambda a, b: a <= b, '\\ge': lambda a, b: a >= b}
_OP = re.compile(r'(\\le(?!ft)|\\ge|<|>)')
def holds(chain, env):
    p = _OP.split(chain.strip('$'))
    vs = [at(x, env) for x in p[::2]]
    return None not in vs and all(OPS[o.strip()](a, b) for a, o, b in zip(vs, p[1::2], vs[1:]))

def _inside(iv, x):
    a, b = iv.strip()[1:-1].split(';')
    lo = '\\infty' in a or (x > value(a) or iv.strip()[0] == '[' and x == value(a))
    hi = '\\infty' in b or (x < value(b) or iv.strip()[-1] == ']' and x == value(b))
    return lo and hi

_SETS = {}
def xset(o):
    """Variant yoki tengsizlikning GRID dagi to'plami: "$x<3$", "$x<1$ yoki $x>5$", "$[2;5)\\cup(7;+\\infty)$"."""
    if o not in _SETS:
        def one(p, x):
            p = p.strip('$ ')
            if ';' in p: return any(_inside(i, x) for i in p.split('\\cup'))
            if '==' in p: l, r_ = p.split('=='); return at(l, {'x': x}) == at(r_, {'x': x}) is not None
            return holds(p, {'x': x})
        if o == "Yechimi yo'q": _SETS[o] = (False,) * len(GRID)
        elif o == "Istalgan son": _SETS[o] = (True,) * len(GRID)
        else: _SETS[o] = tuple(any(one(p, x) for p in o.split(' yoki ')) for x in GRID)
    return _SETS[o]

def agree(a, b):
    """Ikki "iz" bir xil ifodami: ikkalasi ham aniqlangan nuqtalarda solishtiriladi (kamida ikkita)."""
    if isinstance(a, str) or isinstance(b, str): return a == b
    a = a if isinstance(a, tuple) else (a,) * len(POINTS)
    b = b if isinstance(b, tuple) else (b,) * len(POINTS)
    ps = [p for p in zip(a, b) if None not in p]
    return len(ps) >= 2 and all(same(p) for p in ps)

def E(s):
    """Ifodaning "izi": sonli bo'lsa — qiymati, harfli bo'lsa — bir nechta nuqtadagi qiymatlari."""
    vs = tuple(at(s, p) for p in POINTS)
    assert sum(v is not None for v in vs) >= 2, s
    return vs[0] if len(set(vs)) == 1 else vs

def lin(eq):
    """Chiziqli tenglama "l==r" → l-r = a·x+b dagi (a, b)."""
    l, r = eq.strip('$').split('==')
    f = lambda x: value(l, {'x': F(x)}) - value(r, {'x': F(x)})
    assert f(2) - f(1) == f(1) - f(0), f'chiziqli emas: {eq}'
    return f(1) - f(0), f(0)

def solve(eq):
    a, b = lin(eq)
    return -b / a

def roots(eq, lo=-30, hi=30):
    """Tenglamaning [lo; hi] dagi ildizlari, qadam 1/2 (kvadrat tenglamalarni to'liq tekshirish uchun)."""
    l, r = eq.split('==')
    return [F(k, 2) for k in range(2 * lo, 2 * hi + 1) if value(l, {'x': F(k, 2)}) == value(r, {'x': F(k, 2)})]

def rts(eq):
    """Irratsional/darajali tenglamaning GRID dagi ildizlari (aniqlanish sohasi hisobga olinadi)."""
    l, r = eq.split('==')
    def ok(x):   # nisbiy solishtirish: 3^(-20) kabi juda kichik qiymatlar teng deb olinmasin
        try: a, b = value(l, {'x': x}), value(r, {'x': x})
        except (Undefined, ZeroDivisionError): return False
        return a == b or (isinstance(a, float) or isinstance(b, float)) and abs(a - b) <= 1e-10 * max(abs(a), abs(b))
    return [x for x in GRID if ok(x)]

# --- Trigonometriya ---
class Roots(list): pass    # trigonometrik tenglama ildizlari (root= uchun)
class TSol(list): pass     # trigonometrik tengsizlik yechimlari (sol= uchun)
LO, HI = -16.05, 16.05   # 5π gacha: 2πn o'rniga 3πn yozilsa ham seziladi
def family(o, lo=LO, hi=HI):
    """"$\\pm\\frac{\\pi}{3}+2\\pi n$ va $\\pi n$" — butun n larda [lo; hi] ga tushadigan qiymatlar."""
    out = []
    if o in ("Ildizi yo'q", "Yechimi yo'q"): return out
    for p in o.split(' va '):
        p = p.replace('Faqat ', '').strip('$ ')
        for q in ([p.replace('\\pm', '', 1) if p.startswith('\\pm') else p.replace('\\pm', '+'), p.replace('\\pm', '-')] if '\\pm' in p else [p]):
            has_n = re.search(r'(?<![a-z\\])n', q)
            out += [float(value(q, {'n': F(n)})) for n in (range(-45, 46) if has_n else [0])]
    out = sorted(v for v in out if lo <= v <= hi)
    return [v for i, v in enumerate(out) if i == 0 or v - out[i-1] > 1e-7]

_RT = {}
def troots(eq, lo=LO, hi=HI):
    """Trigonometrik tenglamaning [lo; hi] dagi hamma ildizlari: |l-r| ning nolga teng minimumlari."""
    if (eq, lo, hi) in _RT: return _RT[eq, lo, hi]
    l, r = eq.split('==')
    def f(x):
        try: return abs(float(value(l, {'x': x})) - float(value(r, {'x': x})))
        except (Undefined, ZeroDivisionError): return 1e9
    N = round((hi - lo) / .01) + 4
    xs = [lo - .0169 + i * .01 for i in range(N)]; ys = [f(x) for x in xs]; out = []
    for i in range(1, N - 1):
        if ys[i] < .8 and ys[i] <= ys[i-1] and ys[i] <= ys[i+1]:
            a, b = xs[i-1], xs[i+1]
            for _ in range(60):
                c, d = a + (b - a) / 3, b - (b - a) / 3
                if f(c) < f(d): b = d
                else: a = c
            x = (a + b) / 2; s = round(x * 360 / math.pi) * math.pi / 360
            if abs(x - s) < 1e-5: x = s if f(s) < 1e-9 else None
            elif f(x) > 1e-9: x = None
            if x is not None and lo - 1e-9 <= x <= hi + 1e-9 and (not out or x - out[-1] > 1e-6): out.append(x)
    _RT[eq, lo, hi] = out
    return out
def inr(eq, a, b): return [x for x in troots(eq, -7.05, 7.05) if float(value(a)) - 1e-9 <= x <= float(value(b)) + 1e-9]
def close(a, b): return len(a) == len(b) and all(abs(x - y) < 1e-7 for x, y in zip(a, b))
def S(*eqs): return Roots({'x': x} for e in eqs for x in troots(e))

def TQ(p, right, wrong, explain, eq, *more):
    """Trigonometrik tenglama: umumiy yechim ildizlar to'plami bo'yicha topiladi. more — izohdagi chet ildizli tenglamalar."""
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if close(family(o), troots(eq))), S(eq, *more))
def LQ(p, right, wrong, explain, eq, a, b):
    """Berilgan oraliqdagi ildizlar ro'yxati."""
    def chk():
        o = only(o for o in [right, *wrong] if close(family(o), inr(eq, a, b)))
        return E(o.strip('$')) if ' va ' not in o and not o.startswith('Faqat') else o
    return Q(p, right, wrong, explain, chk, S(eq))
def TE(p, steps, a, eq, *more, on=None):
    assert close(family(a), inr(eq, *on) if on else troots(eq)), f'misol javobi: {p}'
    return EX(p, steps, a, S(eq, *more))

TGRID = [k * math.pi / 24 for k in range(-48, 49)] + [k * math.pi / 24 + .05 for k in range(-48, 48)]
_TS = {}
def tset(o):
    """Trigonometrik tengsizlik yoki "$\\left(2\\pi n;\\pi+2\\pi n\\right)$" ko'rinishidagi to'plam TGRID nuqtalarida."""
    if o in _TS: return _TS[o]
    def mark(p):
        p = p.strip('$ ')
        if '\\ne' in p:
            bad = family(p.split('\\ne')[1], -10, 10)
            return [all(abs(x - b) > 1e-9 for b in bad) for x in TGRID]
        m = re.fullmatch(r'(.*\\pi n)(<|\\le )x(<|\\le(?: |(?=\\)))(.*)', p)   # a+2πn<x<b+2πn → oraliq
        if m: p = ('(' if m[2] == '<' else '[') + m[1] + ';' + m[4] + (')' if m[3] == '<' else ']')
        if ';' in p:
            res = [False] * len(TGRID)
            for iv in p.replace('\\left', '').replace('\\right', '').split('\\cup'):
                iv = iv.strip(); a, b = iv[1:-1].split(';'); L_, R_ = iv[0] == '[', iv[-1] == ']'
                for n in range(-25, 26):
                    u, v = float(value(a, {'n': F(n)})), float(value(b, {'n': F(n)}))
                    for i, x in enumerate(TGRID):
                        if u + 1e-9 < x < v - 1e-9 or L_ and abs(x - u) <= 1e-9 or R_ and abs(x - v) <= 1e-9: res[i] = True
            return res
        return [holds(p, {'x': x}) for x in TGRID]
    if o == "Yechimi yo'q": r = [False] * len(TGRID)
    elif o == "Istalgan son": r = [True] * len(TGRID)
    else: r = [any(v) for v in zip(*(mark(p) for p in o.split(' yoki ')))]
    _TS[o] = tuple(r)
    return _TS[o]
def _all(ineqs): return tuple(all(v) for v in zip(*(tset(i) for i in ineqs)))
def TI(p, right, wrong, explain, ineqs, sol=()):
    ineqs = [ineqs] if isinstance(ineqs, str) else ineqs
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if tset(o) == _all(ineqs)), sol=TSol([right, *ineqs, *sol]))
def TIE(p, steps, a, ineqs, sol=()):
    ineqs = [ineqs] if isinstance(ineqs, str) else ineqs
    assert tset(a) == _all(ineqs), f'misol javobi: {p}'
    return EX(p, steps, a, sol=TSol([a, *ineqs, *sol]))
def _dom(expr): return tuple(at(expr, {'x': x}) is not None for x in TGRID)
def TD(p, right, wrong, explain, expr):
    """Trigonometrik funksiyaning aniqlanish sohasi."""
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if tset(o) == _dom(expr)))

def vrange(expr):
    vs = [v for k in range(-1440, 1441) if (v := at(expr, {'x': k * math.pi / 720})) is not None]
    return min(vs), max(vs)
def RQ(p, right, wrong, explain, expr):
    """Qiymatlar to'plami $[a;b]$: eng kichik va eng katta qiymat hisoblab topiladi."""
    def chk():
        m = vrange(expr)
        return only(o for o in [right, *wrong] if all(abs(float(value(a)) - float(b)) < 1e-4 for a, b in zip(o.strip('$')[1:-1].split(';'), m)))
    return Q(p, right, wrong, explain, chk)
def period(expr, T):
    xs = [.137 + k * .2173 for k in range(60)]
    ps = [(at(expr, {'x': x}), at(expr, {'x': x + T})) for x in xs]
    return all((a is None) == (b is None) and (a is None or abs(a - b) < 1e-6 * max(1, abs(a))) for a, b in ps)
def PQ(p, right, wrong, explain, expr):
    """Eng kichik musbat davr."""
    def chk():
        good = [o for o in [right, *wrong] if period(expr, float(value(o.strip('$'))))]
        best = min(good, key=lambda o: float(value(o.strip('$')))); T = float(value(best.strip('$')))
        assert not any(period(expr, T / k) for k in range(2, 9)), f'kichikroq davr bor: {expr}'
        return E(best.strip('$'))
    return Q(p, right, wrong, explain, chk)

def EQ(expr, right, wrong, explain, pre='Hisoblang: '):
    return Q(f'{pre}${expr}$', right, wrong, explain, lambda: E(expr))
def SQ(expr, right, wrong, explain): return EQ(expr, right, wrong, explain, 'Soddalashtiring: ')
def AN(quarter, c='α', **kw):
    """Berilgan chorakdagi burchak: AN(2, sin='3/5')."""
    (f, v), = kw.items(); v = float(F(v))
    base = {'sin': math.asin, 'cos': math.acos, 'tg': math.atan}[f](v)
    fn = {'sin': math.sin, 'cos': math.cos, 'tg': math.tan}[f]
    xs = {round(x % (2 * math.pi), 13) for b in (base, -base, math.pi - base, math.pi + base) for x in [b]}
    return {c: only(x for x in xs if abs(fn(x) - v) < 1e-9 and int(x // (math.pi / 2)) + 1 == quarter)}
def CQ(p, right, wrong, explain, env, target):
    """Shartli hisoblash: target ning env dagi qiymati."""
    return Q(p, right, wrong, explain, lambda: norm(value(target, env)), env)

def quad(eq):
    """Kvadrat tenglamaning haqiqiy ildizlari (o'sish tartibida)."""
    l, r = eq.strip('$').split('==')
    f = lambda x: value(l, {'x': F(x)}) - value(r, {'x': F(x)})
    c = f(0); a = (f(1) + f(-1)) / 2 - c; b = f(1) - a - c
    assert a and all(f(k) == a*k*k + b*k + c for k in (2, 5, -7)), f'kvadrat tenglama emas: {eq}'
    d = b*b - 4*a*c
    return [] if d < 0 else sorted({(-b + s * root2(d)) / (2*a) for s in (1, -1)})

def sys2(e1, e2):
    """Ikki noma'lumli chiziqli sistema: (x, y)."""
    rows = []
    for e in (e1, e2):
        l, r = e.split('==')
        f = lambda x, y: value(l, {'x': F(x), 'y': F(y)}) - value(r, {'x': F(x), 'y': F(y)})
        c = f(0, 0); a, b = f(1, 0) - c, f(0, 1) - c
        assert f(3, -5) == 3*a - 5*b + c, f'chiziqli emas: {e}'
        rows.append((a, b, -c))
    (a, b, c), (d, e, g) = rows
    D = a*e - b*d
    return (c*e - b*g) / D, (a*g - c*d) / D

def check_text(s, where, stats, root=None, sol=None):
    """Matndagi har bir $...$ ichidagi tengliklarni tekshiradi."""
    assert s.count('$') % 2 == 0, f'{where}: $ juft emas: {s}'
    assert '==' not in re.sub(r'\$[^$]*\$', '', s), f'{where}: == formuladan tashqarida: {s}'
    for m in re.findall(r'\$([^$]*)\$', s): check_chain(m, where, stats, root, sol)

def check_chain(m, where, stats, root=None, sol=None):
    for part in re.split(r'\\qquad', m):
        part = part.strip().rstrip(',')
        if part in OPS: continue   # belgining o'zi
        if '==' in part:
            sides = part.split('==')
            if root is None: stats['skip'].append(f'{where}: {part}'); continue
            envs = root if isinstance(root, list) else [root]
            if isinstance(root, Roots) and not root:   # ildizsiz tenglama: haqiqatan yo'qligini tekshiramiz
                assert not troots(part), f'{where}: ildizi bor: {part}'
                stats['ok'] += 1; continue
            if sides[0].strip() == 'y' and not any('y' in e for e in envs):   # funksiya ta'rifi
                stats['skip'].append(f'{where}: {part}'); continue
            if isinstance(root, Roots) and ('\\pm' in part or re.search(r'\\pi (?:[nk]\b)|\{\\pi n\}', part)):
                l, r = sides; vals = family(r, -70, 70)
                hit = [any(abs(float(value(l, e)) - v) < 1e-7 for v in vals) for e in envs]
                assert any(hit), f'{where}: ildizlar mos emas: {part}'
                mine = [e['x'] for e in envs]; l0 = float(value(l, {'x': 0})); k = float(value(l, {'x': 1})) - l0   # l(x) chiziqli
                xs = [(v - l0) / k for v in vals]
                assert all(any(abs(x - m) < 1e-7 for m in mine) for x in xs if LO < x < HI), f'{where}: ortiqcha ildiz: {part}'
                stats['ok'] += 1; continue
            def fits(r):
                rows = [[at(x, {**p, **r}) for x in sides] for p in POINTS]
                return all(None not in v and same(v) for v in rows)
            try: ok = any(fits(r) for r in envs)
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            assert ok, f'{where}: ildizda bajarilmaydi: {part}'
            if isinstance(root, Roots) and len(sides) == 2 and re.search(r'\\(?:sin|cos|tg|ctg)', part):
                mine = [e['x'] for e in envs]
                assert all(any(abs(x - m) < 1e-6 for m in mine) for x in troots(part)), f'{where}: boshqa ildizi ham bor: {part}'
            stats['ok'] += 1; continue
        if sol and (_OP.search(part) and 'x' in part or re.match(r'(?:\\left)?[(\[][^;]*;[^;]*[)\]]', part)):
            xs = tset if isinstance(sol, TSol) else xset
            try: got = xs(part)
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            assert any(got == xs(o) for o in sol), f'{where}: yechim boshqa: {part}'
            stats['ok'] += 1; continue
        if '\\int ' in part or '\\int\\' in part or '\\int(' in part:   # aniqmas integral: tomonlarning hosilasi solishtiriladi
            rows = []
            for p in POINTS:
                try: rows.append([deriv(lambda x: value(s, {**p, 'x': x, '_x0': p['x']}), p['x']) for s in part.split('=')])
                except (Undefined, ZeroDivisionError): pass
            assert len(rows) >= 2, f'{where}: tekshirib bo\'lmadi: {part}'
            for v in rows: assert same(v), f'{where}: XATO {part} -> {v}'
            stats['ok'] += 1; continue
        if '=' in part:
            try: rows = [[at(x, p) for x in part.split('=')] for p in POINTS]
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            if '\\arc' in part and sum(None not in v for v in rows) < 2:   # arksinus uchun harflar [-1; 1] ga siqiladi
                rows = [[at(x, {k: v / 9 for k, v in p.items()}) for x in part.split('=')] for p in POINTS]
            rows = [v for v in rows if None not in v]
            assert len(rows) >= 2, f'{where}: tekshirib bo\'lmadi: {part}'
            for v in rows: assert same(v), f'{where}: XATO {part} -> {[str(x) for x in v]}'
            stats['ok'] += 1
        elif _OP.search(part):
            if root and not isinstance(root, Roots) and re.search(r'\\(alpha|beta)', part):
                assert any(holds(part, {**POINTS[0], **r}) for r in (root if isinstance(root, list) else [root])), f'{where}: shart bajarilmaydi: {part}'
                stats['ok'] += 1; continue
            try: ok = [holds(part, p) for p in POINTS]
            except NotNumeric: ok = [False, True]
            if all(ok): stats['ok'] += 1; continue
            assert any(c.isalpha() for c in re.sub(r'\\[a-z]+', '', part)), f'{where}: XATO {part}'
            stats['skip'].append(f'{where}: {part}')
