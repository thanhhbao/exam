"""Shared helpers for writing and verifying the 4 practice exams.

Usage in src/examN.py:
    from lib import mcq, coding, verify
    M1 = [mcq(...), ...]      # 14
    M2 = [coding(...), ...]   # 5
    M3 = [...]                # 16
    M4 = [...]                # 15
    if __name__ == "__main__": verify(N, M1, M2, M3, M4)
Run:  content/.venv/bin/python content/src/examN.py
"""
import json, re, sys, os, math

ROOT = os.path.dirname(os.path.abspath(__file__))

def _load_harness():
    js = open(os.path.join(ROOT, '../../public/pyodide-worker.js'), encoding='utf-8').read()
    body = js.split('const HARNESS = `', 1)[1].split('\n`\n', 1)[0]
    body = body.replace('\\\\', '\\').replace('\\`', '`')
    g = {}
    exec(compile(body, 'harness', 'exec'), g)
    return g
_H = _load_harness()   # the very same grader the web app runs in Pyodide

LEVELS = ('nhận biết', 'hiểu', 'vận dụng')

def mcq(id, question, correct, wrong, why, level, topic):
    """correct: text of the right option. wrong: list of EXACTLY 3 (text, reason_it_is_wrong).
    why: why the correct option is right (may use $math$, `code`). Never mention option letters (A/B/C/D):
    the assembler shuffles positions. level in LEVELS. topic: short tag."""
    return dict(kind='mcq', id=id, question=question, correct=correct, wrong=wrong, why=why, level=level, topic=topic)

def coding(id, title, description, entry, starter, examples, tests, ref, explanation,
           requirements=None, constraints=None, level='vận dụng', topic=''):
    """tests: list of {'args': [...], 'expected': ..., 'hidden': bool}; >=5 tests, >=2 hidden.
    examples: [{'input': "f(1, 2)", 'output': "3"}]  (single-line input is auto-verified against ref)."""
    return dict(kind='coding', id=id, title=title, description=description, entry=entry, starter=starter,
                examples=examples, tests=tests, ref=ref, explanation=explanation,
                requirements=requirements or [], constraints=constraints or [], level=level, topic=topic)

def run_tests(code, entry, tests):
    out = json.loads(_H['aep_test'](code, entry, json.dumps(tests)))
    return out

def verify(n, M1, M2, M3, M4, expect=(14, 5, 16, 15)):
    errs = []
    mods = (M1, M2, M3, M4)
    for i, (m, c) in enumerate(zip(mods, expect), 1):
        if len(m) != c: errs.append(f'M{i}: {len(m)} câu, cần {c}')
    ids = [q['id'] for m in mods for q in m]
    if len(set(ids)) != len(ids): errs.append('id trùng')
    for q in M2:
        if q['kind'] != 'coding': errs.append(f"{q['id']}: M2 phải là coding")
    for q in M1 + M3 + M4:
        if q['kind'] != 'mcq': errs.append(f"{q['id']}: phải là mcq"); continue
        if len(q['wrong']) != 3: errs.append(f"{q['id']}: cần đúng 3 phương án sai")
        if q['level'] not in LEVELS: errs.append(f"{q['id']}: level sai")
        texts = [q['correct']] + [w[0] for w in q['wrong']]
        if len(set(texts)) != 4: errs.append(f"{q['id']}: phương án trùng nhau")
        blob = q['why'] + ''.join(w[1] for w in q['wrong'])
        if re.search(r'\b(phương án|đáp án)\s+[ABCD]\b', blob): errs.append(f"{q['id']}: lời giải nhắc tới chữ cái A–D")
        if re.search(r'(tất cả|cả hai|cả A|đều đúng).{0,12}(trên|A|B|C|D)', ' '.join(texts), re.I): errs.append(f"{q['id']}: phương án kiểu 'tất cả các đáp án trên'")
    for q in M2:
        if q['kind'] != 'coding': continue
        t = q['tests']
        if len(t) < 5 or sum(1 for x in t if x.get('hidden')) < 2: errs.append(f"{q['id']}: cần >=5 test, >=2 hidden")
        res = run_tests(q['ref'], q['entry'], t)
        for k, r in enumerate(res):
            if not r['passed']: errs.append(f"{q['id']}: reference FAIL test {k}: {r}")
        st = run_tests(q['starter'], q['entry'], t)
        if all(r['passed'] for r in st): errs.append(f"{q['id']}: starter_code đã pass hết test")
        g = {}
        try: exec(q['ref'], g)
        except Exception as e: errs.append(f"{q['id']}: ref lỗi {e}")
        for ex in q['examples']:
            if '\n' in ex['input']: continue
            try:
                v = eval(ex['input'], g)
                if ex['output'].strip() not in (repr(v), str(v)):
                    errs.append(f"{q['id']}: ví dụ {ex['input']!r} cho {v!r}, đề ghi {ex['output']!r}")
            except Exception as e: errs.append(f"{q['id']}: ví dụ lỗi {ex['input']!r}: {e}")
    lv = {l: sum(1 for m in (M1, M3, M4) for q in m if q['level'] == l) for l in LEVELS}
    print(f'Đề {n}: counts', [len(m) for m in mods], 'mức độ (45 MCQ):', lv)
    if errs:
        print('LỖI:'); [print(' -', e) for e in errs]; sys.exit(1)
    print('OK: tất cả reference solution pass, ví dụ khớp, cấu trúc hợp lệ.')


def verify_mcq(items, expect, need_levels):
    """Kiểm tra danh sách mcq bổ sung. need_levels: {'nhận biết': a, 'hiểu': b, 'vận dụng': c}."""
    errs = []
    if len(items) != expect: errs.append(f'cần {expect} câu, có {len(items)}')
    ids = [q['id'] for q in items]
    if len(set(ids)) != len(ids): errs.append('id trùng')
    for q in items:
        if q.get('kind') != 'mcq': errs.append(f"{q['id']}: phải là mcq"); continue
        if len(q['wrong']) != 3: errs.append(f"{q['id']}: cần đúng 3 phương án sai")
        texts = [q['correct']] + [w[0] for w in q['wrong']]
        if len(set(texts)) != 4: errs.append(f"{q['id']}: phương án trùng nhau")
        if q['level'] not in LEVELS: errs.append(f"{q['id']}: level sai")
        blob = q['why'] + ''.join(w[1] for w in q['wrong'])
        if re.search(r'\b(phương án|đáp án)\s+[ABCD]\b', blob): errs.append(f"{q['id']}: lời giải nhắc chữ cái A–D")
        if re.search(r'tất cả các (đáp án|phương án)|cả [ABCD]\b', ' '.join(texts), re.I): errs.append(f"{q['id']}: phương án kiểu 'tất cả đáp án trên'")
    got = {l: sum(1 for q in items if q.get('level') == l) for l in LEVELS}
    if got != need_levels: errs.append(f'mức độ {got}, cần {need_levels}')
    longest = sum(1 for q in items if len(q['correct']) > max(len(w[0]) for w in q['wrong']))
    print(f'{len(items)} câu, mức độ {got}, đáp án đúng dài nhất: {longest}/{len(items)}')
    if errs:
        print('LỖI:'); [print(' -', e) for e in errs]; sys.exit(1)
    print('OK')
