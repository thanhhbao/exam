import json, random, re, html, os, sys, importlib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'data')
os.makedirs(OUT, exist_ok=True)

MODS = [('math', 'Toán và tư duy định lượng'), ('programming', 'Lập trình và xử lý dữ liệu'),
        ('ai', 'Kiến thức AI và sản phẩm AI'), ('logic', 'Logic, đạo đức và hành vi')]
PTS_MCQ, PTS_CODE = 1, 3

def balanced_targets(n_q, seed):
    rnd = random.Random(seed)
    base = [l for l in 'ABCD' for _ in range(n_q // 4)] + list('ABCD')[: n_q % 4]
    for _ in range(2000):
        rnd.shuffle(base)
        if all(len(set(base[i:i + 4])) > 1 for i in range(len(base) - 3)):  # no 4 identical in a row
            return base
    return base

def place(q, letter, rnd):
    wrong = q['wrong'][:]
    rnd.shuffle(wrong)
    opts, reasons = {}, {}
    it = iter(wrong)
    for l in 'ABCD':
        if l == letter: opts[l] = q['correct']
        else:
            t, r = next(it); opts[l] = t; reasons[l] = r
    lines = [f"**Đáp án đúng: {letter}.** {q['why']}"]
    for l in 'ABCD':  # one short note on a tempting wrong option (not all three)
        r = reasons.get(l)
        if l != letter and r:
            r = r[0].lower() + r[1:] if len(r) > 1 and r[1].islower() else r
            lines += ['', f"Lưu ý: phương án {l} sai vì {r}"]
            break
    return opts, '\n'.join(lines)

import itertools
# 50-question source exams -> 37 questions: M1 14->9, M4 15->7, M3 16 and 5 coding kept.
M1_GROUPS = [(range(0, 6), 5), (range(6, 11), 5), (range(11, 14), 2)]
M4_GROUPS = [(range(0, 5), 3), (range(5, 10), 3), (range(10, 15), 2)]
TARGET = {'nhận biết': 14, 'hiểu': 14, 'vận dụng': 9}  # existing 37 MCQ (M1 12 + M3 25); 18 new fill up to 22/22/11

def select(items, groups, fixed_levels):
    best, best_score = None, 1e9
    opts = [list(itertools.combinations(g, k)) for g, k in groups]
    for combo in itertools.product(*opts):
        idx = sorted(i for c in combo for i in c)
        lv = dict(fixed_levels)
        for i in idx: lv[items[i]['level']] = lv.get(items[i]['level'], 0) + 1
        sc = sum((lv.get(l, 0) - t) ** 2 for l, t in TARGET.items())
        if sc < best_score: best, best_score = idx, sc
    return best

def _opt(mod):
    try: return importlib.import_module(mod)
    except ModuleNotFoundError: return None

def trim(m, n):
    """Source exam (50q) -> 12 / 5 / 43 / 10: M1 12, M3 = 16 + 9 (extra) + 8 (extra2) + 10 (extra3 theory), M4 = 10 practical (v2)."""
    M3 = list(m.M3)
    ex = _opt(f'exam{n}_extra')
    if ex: M3 += ex.EXTRA
    lv3 = {}
    for q in M3: lv3[q['level']] = lv3.get(q['level'], 0) + 1
    i1 = select(m.M1, M1_GROUPS, lv3)
    M1 = [m.M1[i] for i in i1]
    v2 = _opt(f'exam{n}_v2')
    if not v2: raise SystemExit(f'thiếu exam{n}_v2.py')
    v3 = _opt(f'exam{n}_v3')
    return M1, m.M2, M3 + v2.M3_EXTRA2 + (v3.M3_EXTRA3 if v3 else []), v2.M4_NEW

def build(n):
    m = importlib.import_module(f'exam{n}')
    rnd = random.Random(1000 + n)
    M1, M2, M3, M4 = trim(m, n)
    import revise
    M1, M2, M3, M4, meta = revise.apply(n, m, M1, M2, M3, M4)
    mcq_all = [q for M in (M1, M3, M4) for q in M]
    # rotate letter budget per exam so totals differ slightly but stay balanced
    targets = balanced_targets(len(mcq_all), 77 + n)
    tmap = {q['id']: t for q, t in zip(mcq_all, targets)}
    modules = []
    for (mid, title), items in zip(MODS, (M1, M2, M3, M4)):
        qs = []
        for q in items:
            if q['kind'] == 'mcq':
                opts, expl = place(q, tmap[q['id']], rnd)
                qs.append(dict(id=q['id'], type='multiple_choice', question=q['question'], options=opts,
                               correct_answer=tmap[q['id']], explanation=expl, points=PTS_MCQ))
            else:
                qs.append(dict(id=q['id'], type='coding', title=q['title'], description=q['description'], language='python',
                               starter_code=q['starter'], entry_point=q['entry'], requirements=q['requirements'],
                               constraints=q['constraints'], examples=q['examples'], test_cases=q['tests'],
                               reference_solution=q['ref'], explanation=q['explanation'], points=PTS_CODE))
        modules.append(dict(id=mid, title=title, questions=qs))
    exam = dict(id=f'exam-0{n}', title=f'Đề thi thử số 0{n}', difficulty='Foundation', duration_minutes=100,
                description='Đề ôn thi đầu vào AI thực chiến VinUni: Toán, lập trình Python, kiến thức AI, logic và hành vi.', modules=modules)
    json.dump(exam, open(os.path.join(OUT, f'exam-0{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    exam['_meta'] = meta
    return exam

# ---------------- HTML document ----------------
def esc(s): return html.escape(s, quote=False)

def fmt(text):
    codes = []
    def keep(m):
        codes.append(m.group(1).strip('\n')); return f'\x00{len(codes)-1}\x00'
    t = re.sub(r'```[a-zA-Z]*\n?(.*?)```', keep, text, flags=re.S)
    t = esc(t)
    t = re.sub(r'`([^`\n]+)`', lambda m: f'<code>{m.group(1)}</code>', t)
    t = re.sub(r'\*\*([^*\n]+)\*\*', r'<strong>\1</strong>', t)
    paras = [p for p in re.split(r'\n{2,}', t) if p.strip()]
    out = '\n'.join(f'<p>{p.strip().replace(chr(10), "<br>")}</p>' for p in paras)
    return re.sub(r'\x00(\d+)\x00', lambda m: f'<pre>{esc(codes[int(m.group(1))])}</pre>', out)

def numbering(exam):
    n = 0
    for mod in exam['modules']:
        for q in mod['questions']:
            n += 1; q['_n'] = n

def exam_html(exam):
    h = [f'<section class="exam page-break"><h1>{esc(exam["title"])}</h1>',
         f'<p class="meta">Thời gian: {exam["duration_minutes"]} phút · 50 câu · Không sử dụng tài liệu hoặc công cụ AI.</p>']
    for mi, mod in enumerate(exam['modules'], 1):
        nq = len(mod['questions'])
        kind = 'Tự luận viết code Python' if mod['id'] == 'programming' else 'Trắc nghiệm'
        h.append(f'<h2>Module {mi}: {esc(mod["title"])} <span class="tag">{kind} · {nq} câu</span></h2>')
        for q in mod['questions']:
            if q['type'] == 'multiple_choice':
                h.append(f'<div class="q"><div class="qn">Câu {q["_n"]}.</div><div class="qb">{fmt(q["question"])}<ol class="opts">' +
                         ''.join(f'<li><b>{k}.</b> <span>{fmt(v).replace("<p>", "").replace("</p>", "")}</span></li>' for k, v in q['options'].items()) + '</ol></div></div>')
            else:
                ex = ''.join(f'<div class="ex"><b>Ví dụ {i}</b><pre>Input:  {esc(e["input"])}\nOutput: {esc(e["output"])}</pre></div>' for i, e in enumerate(q['examples'], 1))
                rq = ('<p><b>Yêu cầu:</b></p><ul>' + ''.join(f'<li>{fmt(r).replace("<p>","").replace("</p>","")}</li>' for r in q['requirements']) + '</ul>') if q['requirements'] else ''
                cs = ('<p><b>Ràng buộc:</b></p><ul>' + ''.join(f'<li>{fmt(r).replace("<p>","").replace("</p>","")}</li>' for r in q['constraints']) + '</ul>') if q['constraints'] else ''
                h.append(f'<div class="q code"><div class="qn">Câu {q["_n"]}. <span class="pts">({q["points"]} điểm)</span></div><div class="qb"><p><b>{esc(q["title"])}</b></p>{fmt(q["description"])}{rq}{cs}{ex}'
                         f'<p><b>Code khởi tạo:</b></p><pre>{esc(q["starter_code"])}</pre><div class="answer-box">Bài làm của bạn (Python)</div></div></div>')
    h.append('</section>')
    return '\n'.join(h)

def key_html(exams):
    h = ['<section class="page-break"><h1>Bảng đáp án tổng hợp</h1><p class="meta">Câu tự luận lập trình (Module 2) xem lời giải và code mẫu ở phần sau.</p>']
    for e in exams:
        h.append(f'<h2>{esc(e["title"])}</h2><table class="key"><tr>' )
        cells = []
        for mod in e['modules']:
            for q in mod['questions']:
                cells.append((q['_n'], q['correct_answer'] if q['type'] == 'multiple_choice' else 'Code'))
        for i, (n, a) in enumerate(cells):
            if i and i % 10 == 0: h.append('</tr><tr>')
            h.append(f'<td><span class="kn">{n}</span><span class="ka{" kc" if a == "Code" else ""}">{a}</span></td>')
        h.append('</tr></table>')
        cnt = {l: sum(1 for c in cells if c[1] == l) for l in 'ABCD'}
        h.append(f'<p class="meta">Phân bố đáp án trắc nghiệm: ' + ' · '.join(f'{l}: {c}' for l, c in cnt.items()) + '</p>')
    h.append('</section>')
    return '\n'.join(h)

def sol_html(exam):
    h = [f'<section class="page-break"><h1>Lời giải chi tiết — {esc(exam["title"])}</h1>']
    for mi, mod in enumerate(exam['modules'], 1):
        h.append(f'<h2>Module {mi}: {esc(mod["title"])}</h2>')
        for q in mod['questions']:
            if q['type'] == 'multiple_choice':
                h.append(f'<div class="sol"><div class="qn">Câu {q["_n"]} <span class="tag">{q["level"]} · {esc(q["topic"])}</span></div>{fmt(q["explanation"])}</div>')
            else:
                rows = ''.join(f'<tr><td>{i}{" (ẩn)" if t.get("hidden") else ""}</td><td><code>{esc(json.dumps(t.get("args", []), ensure_ascii=False))}</code></td><td><code>{esc(json.dumps(t["expected"], ensure_ascii=False))}</code></td></tr>' for i, t in enumerate(q['test_cases'], 1))
                h.append(f'<div class="sol"><div class="qn">Câu {q["_n"]} — {esc(q["title"])} <span class="tag">{q["level"]} · {esc(q["topic"])}</span></div>'
                         f'<p><b>Code mẫu:</b></p><pre>{esc(q["reference_solution"])}</pre>{fmt(q["explanation"])}'
                         f'<p><b>Test case đã kiểm tra (reference solution đạt 100%):</b></p><table class="tests"><tr><th>#</th><th>Input (args)</th><th>Expected</th></tr>{rows}</table>'
                         f'<p class="meta">Chấp nhận mọi cách viết khác cho kết quả đúng với toàn bộ test case.</p></div>')
    h.append('</section>')
    return '\n'.join(h)

CSS = """
@page{size:A4;margin:18mm 16mm}
*{box-sizing:border-box}body{font-family:'Inter','Segoe UI',Arial,sans-serif;font-size:11pt;line-height:1.5;color:#111;margin:0 auto;max-width:820px;padding:0 16px}
h1{font-size:20pt;margin:0 0 6px;letter-spacing:-.01em}h2{font-size:13pt;margin:22px 0 8px;padding-bottom:4px;border-bottom:2px solid #4f46e5;color:#312e81}
.page-break{page-break-before:always}.meta{color:#555;font-size:10pt;margin:2px 0 10px}
.tag{font-size:9pt;font-weight:500;color:#4338ca;background:#eef2ff;border-radius:4px;padding:1px 6px;margin-left:6px;white-space:nowrap}
.q{display:flex;gap:8px;margin:10px 0;page-break-inside:avoid}.qn{font-weight:700;white-space:nowrap}.qb{flex:1;min-width:0}.qb p{margin:2px 0}
.opts{list-style:none;padding:0;margin:4px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:2px 18px}.opts li{padding:1px 0}
pre{background:#f5f5f7;border:1px solid #e2e2e8;border-radius:6px;padding:8px 10px;font:9.5pt/1.45 'JetBrains Mono',Menlo,Consolas,monospace;white-space:pre-wrap;margin:6px 0}
code{font:9.5pt 'JetBrains Mono',Menlo,Consolas,monospace;background:#f1f1f5;padding:0 3px;border-radius:3px}pre code{background:none;padding:0}
.q.code{page-break-inside:auto;display:block}.q.code .qn{margin-bottom:2px}.answer-box{height:6.2cm;border:1.5px dashed #9ca3af;border-radius:6px;color:#9ca3af;font-size:9pt;padding:4px 8px;margin-top:6px}
.pts{font-weight:500;color:#555}.ex pre{margin:2px 0}
.cover{height:96vh;display:flex;flex-direction:column;justify-content:center;border-left:8px solid #4f46e5;padding-left:32px}.cover h1{font-size:30pt;line-height:1.15}.cover .sub{font-size:14pt;color:#4338ca;margin:10px 0 28px}
table{border-collapse:collapse;width:100%;margin:6px 0 12px;font-size:10pt}th,td{border:1px solid #d4d4dc;padding:4px 8px;text-align:left;vertical-align:top}th{background:#f5f5f7}
.key td{text-align:center;width:10%;padding:3px}.kn{display:block;font-size:8pt;color:#777}.ka{font-weight:700;font-size:12pt;color:#312e81}.kc{font-size:9pt;color:#777;font-weight:500}
.sol{margin:10px 0 14px;page-break-inside:avoid}.sol .qn{margin-bottom:3px}.sol p{margin:3px 0}.tests td,.tests th{font-size:9pt}
ul{margin:2px 0 4px 18px;padding:0}.katex{font-size:1.04em}
@media print{body{padding:0;max-width:none}}
"""

def doc_html(exams):
    for e in exams: numbering(e)
    today = datetime.date.today().strftime('%d/%m/%Y')
    cover = f'<section class="cover"><div class="meta">AI thực chiến · VinUni</div><h1>BỘ ĐỀ ÔN THI ĐẦU VÀO<br>AI THỰC CHIẾN VINUNI</h1><div class="sub">4 đề thi thử · mức Basic – Foundation</div><p class="meta">Toán và tư duy định lượng · Lập trình và xử lý dữ liệu · Kiến thức AI và sản phẩm AI · Logic, đạo đức và hành vi</p><p class="meta">Phiên bản {today}</p></section>'
    lv = lambda e, l: sum(1 for m in e['modules'] for q in m['questions'] if q['type'] == 'multiple_choice' and q['level'] == l)
    guide = f"""<section class="page-break"><h1>Hướng dẫn làm bài</h1>
<h2>Cấu trúc mỗi đề</h2><table><tr><th>Module</th><th>Hình thức</th><th>Số câu</th><th>Điểm</th></tr>
<tr><td>1. Toán và tư duy định lượng</td><td>Trắc nghiệm</td><td>14</td><td>14</td></tr>
<tr><td>2. Lập trình và xử lý dữ liệu</td><td>Tự luận viết code Python</td><td>5</td><td>15 (3 điểm/bài)</td></tr>
<tr><td>3. Kiến thức AI và sản phẩm AI</td><td>Trắc nghiệm</td><td>16</td><td>16</td></tr>
<tr><td>4. Logic, đạo đức và hành vi</td><td>Trắc nghiệm</td><td>15</td><td>15</td></tr>
<tr><td><b>Tổng cộng</b></td><td></td><td><b>50</b></td><td><b>60 (quy đổi thang 100)</b></td></tr></table>
<h2>Quy định</h2><ul>
<li>Thời gian: <b>90 phút</b> cho mỗi đề. Mỗi câu trắc nghiệm có 4 phương án A, B, C, D và đúng một đáp án tốt nhất.</li>
<li>Câu lập trình: tự viết hàm Python theo đúng tên hàm và tham số đề yêu cầu; chấm bằng test case, mọi cách giải cho kết quả đúng đều được tính điểm, bài đạt một phần số test được điểm tương ứng.</li>
<li>Được dùng thư viện Python cơ bản, NumPy và Pandas. Không sử dụng AI hoặc tài liệu khi làm bài thử nếu muốn đánh giá đúng năng lực.</li>
<li>Gợi ý phân bổ thời gian: Toán 20 phút · Lập trình 30 phút · AI 25 phút · Logic–Hành vi 15 phút.</li>
<li>Làm xong hãy đối chiếu bảng đáp án và đọc kỹ lời giải ở cuối tài liệu, đặc biệt các câu sai: mục tiêu là hiểu bản chất.</li></ul>
<h2>Độ khó (45 câu trắc nghiệm mỗi đề)</h2><table><tr><th>Đề</th><th>Nhận biết</th><th>Hiểu bản chất</th><th>Vận dụng</th></tr>""" + ''.join(f'<tr><td>{e["title"]}</td><td>{lv(e,"nhận biết")}</td><td>{lv(e,"hiểu")}</td><td>{lv(e,"vận dụng")}</td></tr>' for e in exams) + """</table>
<h2>Luyện trên ứng dụng AI Exam Prep</h2><p>Mỗi đề có một file JSON (<code>de-thi-thu-01.json</code> … <code>04</code>). Mở ứng dụng, chọn <b>+ Thêm đề thi</b>, tải file lên để làm bài có tính giờ và chấm code tự động.</p></section>"""
    body = cover + guide + ''.join(exam_html(e) for e in exams) + key_html(exams) + ''.join(sol_html(e) for e in exams)
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Bộ đề ôn thi đầu vào AI thực chiến VinUni</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"><style>{CSS}</style></head><body>{body}
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script>document.addEventListener('DOMContentLoaded',()=>{{renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],throwOnError:false}});document.body.dataset.ready='1'}})</script></body></html>"""

if __name__ == '__main__':
    from lib import run_tests
    from difflib import SequenceMatcher
    from revise_core import GROUP_TARGET
    exams = [build(n) for n in range(1, 5)]
    levels, allq, bad = {}, [], 0
    for e in exams:
        meta = e.pop('_meta'); levels.update({k: {'level': v[0], 'group': v[1]} for k, v in meta.items()})
        qs = [q for m in e['modules'] for q in m['questions']]
        mc = [q for q in qs if q['type'] == 'multiple_choice']; cd = [q for q in qs if q['type'] == 'coding']
        errs = []
        mods = [len(m['questions']) for m in e['modules']]
        if mods != [12, 5, 43, 10] or len(qs) != 70 or len(mc) != 65 or len(cd) != 5 or e['duration_minutes'] != 100: errs.append('cấu trúc')
        if len({q['id'] for q in qs}) != 70: errs.append('id trùng')
        for q in mc:
            if sorted(q['options']) != list('ABCD') or q['correct_answer'] not in q['options'] or q['points'] != 1 or len(set(q['options'].values())) != 4: errs.append(q['id'] + ' MCQ')
        for q in cd:
            r = run_tests(q['reference_solution'], q['entry_point'], q['test_cases'])
            if not all(x['passed'] for x in r) or q['points'] != 3: errs.append(q['id'] + ' code')
        # level per module
        for mod, tgt in zip(e['modules'], [(7, 5), (3, 2), (26, 17), (6, 4)]):
            got = (sum(meta[q['id']][0] == 1 for q in mod['questions']), sum(meta[q['id']][0] == 2 for q in mod['questions']))
            if got != tgt: errs.append(f"{mod['id']} L1/L2 {got} != {tgt}")
        # AI group x level
        for g, (t1, t2) in GROUP_TARGET.items():
            got = (sum(1 for q in e['modules'][2]['questions'] if meta[q['id']] == (1, g)), sum(1 for q in e['modules'][2]['questions'] if meta[q['id']] == (2, g)))
            if got != (t1, t2): errs.append(f'nhóm {g} {got} != {(t1, t2)}')
        dist = {l: sum(q['correct_answer'] == l for q in mc) for l in 'ABCD'}
        L1 = sum(1 for q in qs if meta[q['id']][0] == 1)
        print(e['title'], mods, 'L1/L2', L1, len(qs) - L1, 'đáp án', dist, 'LỖI: ' + '; '.join(errs) if errs else 'OK')
        bad += len(errs); allq += [(e['id'], q) for q in mc]
    json.dump(levels, open(os.path.join(OUT, '..', '..', 'content', 'levels.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('Tổng:', 280, 'câu;', len(allq), 'trắc nghiệm')
    dup = [(a['id'], b['id'], round(r, 2)) for i, (ea, a) in enumerate(allq) for eb, b in allq[i + 1:] if ea != eb
           for r in [SequenceMatcher(None, a['question'], b['question']).ratio()] if r > 0.75]
    print('Câu hỏi giống nhau >75% giữa các đề:', dup or 'không có')
    if bad: raise SystemExit(1)
