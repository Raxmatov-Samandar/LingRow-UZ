"""Matematika darslari uchun yozuv yordamchilari va LaTeX tenglik tekshirgichi."""
import re
from fractions import Fraction as F

def H(t): return {'t': 'h', 'x': t}
def P(t): return {'t': 'p', 'x': t}
def W(t): return {'t': 'w', 'x': t}
def FM(t): return {'t': 'f', 'x': t}
def L(items): return {'t': 'l', 'items': items}
def TB(head, rows): return {'t': 'tb', 'head': head, 'rows': rows}
def EX(p, steps, a): return {'prompt': p, 'steps': steps, 'answer': a}
def Q(p, right, wrong, explain, check): return {'prompt': p, 'right': right, 'wrong': wrong, 'explain': explain, 'check': check}
def topic(n, title, theory, examples, questions):
    return {'id': f'math-{n}', 'n': n, 'title': title, 'theory': theory, 'examples': examples, 'questions': questions}

def only(it):
    """Yechim yagona ekanini ham tekshiradi."""
    xs = list(it)
    assert len(xs) == 1, f'yagona yechim emas: {xs[:5]}'
    return xs[0]

class NotNumeric(Exception): pass

def _tokens(s):
    s = s.replace('\\,', '').replace('{,}', '.').replace('\\left', '').replace('\\right', '').replace('\\cdot', '*')
    s = re.sub(r'\s+', '', s)
    out = re.findall(r'\d+\.\d+|\d+|\\frac|[-+*:^(){}\[\]]', s)
    if ''.join(out) != s: raise NotNumeric(s)
    return out

def value(s):
    """Sonli LaTeX ifodaning aniq qiymati (Fraction). Harf qatnashsa — NotNumeric."""
    tk = _tokens(s); i = 0
    if not tk: raise NotNumeric(s)
    def peek(): return tk[i] if i < len(tk) else None
    def eat(x=None):
        nonlocal i
        c = peek()
        if c is None or (x and c != x): raise NotNumeric(s)
        i += 1
        return c
    def expr():
        sign = -1 if peek() == '-' else 1
        if peek() == '-': eat()
        v = sign * term()
        while peek() in ('+', '-'): v = v + term() if eat() == '+' else v - term()
        return v
    def term():
        v = power()
        while peek() in ('*', ':', '('): 
            if peek() == '(': v = v * power(); continue
            v = v * power() if eat() == '*' else v / power()
        return v
    def power():
        v = atom()
        if peek() == '^':
            eat()
            if peek() == '{': eat(); e = expr(); eat('}')
            else: e = F(eat())
            v = v ** int(e)
        return v
    def atom():
        c = eat()
        if c in '([': v = expr(); eat(')' if c == '(' else ']'); return v
        if c == '\\frac': return frac()
        if not c[0].isdigit(): raise NotNumeric(s)
        v = F(c)
        if peek() == '\\frac': eat(); v += frac()   # aralash son
        return v
    def frac():
        eat('{'); a = expr(); eat('}'); eat('{'); b = expr(); eat('}'); return a / b
    v = expr()
    if i != len(tk): raise NotNumeric(s)
    return v

def check_text(s, where, stats):
    """Matndagi har bir $...=...$ zanjirining hamma bo'laklari teng ekanini tekshiradi."""
    assert s.count('$') % 2 == 0, f'{where}: $ juft emas: {s}'
    for m in re.findall(r'\$([^$]*)\$', s): check_chain(m, where, stats)

def check_chain(m, where, stats):
    for part in re.split(r'\\qquad', m):
        part = part.strip().rstrip(',')
        op = '>' if '>' in part and '=' not in part else '='
        if op not in part: continue
        sides = part.split(op)
        try: vals = [value(x) for x in sides]
        except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
        ok = all(a == b if op == '=' else a > b for a, b in zip(vals, vals[1:]))
        assert ok, f'{where}: XATO tenglik {part} -> {[str(v) for v in vals]}'
        stats['ok'] += 1
