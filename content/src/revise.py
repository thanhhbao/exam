import copy, importlib
from lib import coding
from revise_core import N, M3, M1L, M4L, CODEL, GROUP_TARGET, m3_labels
from revise_e12 import E1, E2
from revise_e34 import E3, E4
from revise_final import F, CODING_FINAL, REFPATCH

NEW = {1: dict(E1), 2: dict(E2), 3: dict(E3), 4: dict(E4)}
from revise_fix import apply_fix

# ---- Module 4: new Level-1 ethics definitions ------------------------------------------
for n, (slot, q) in {
    1: (10, ("AI Bias (thiên lệch của AI) là gì?",
             "Kết quả của mô hình thiên lệch có hệ thống đối với một nhóm người, thường do dữ liệu hoặc thiết kế mô hình",
             ["Lỗi ngẫu nhiên khiến mô hình dự đoán sai ở một vài mẫu riêng lẻ", "Tham số bias trong mỗi neuron của mạng neuron", "Tình trạng mô hình quá khớp dữ liệu huấn luyện"],
             "AI Bias xảy ra khi mô hình cho kết quả kém công bằng với một nhóm, ví dụ vì dữ liệu huấn luyện thiếu đại diện. Đừng nhầm với tham số bias trong neuron hay với Overfitting. Cần kiểm tra chất lượng theo từng nhóm.", 'Đạo đức: AI Bias')),
    2: (10, ("Data Privacy (quyền riêng tư dữ liệu) là gì?",
             "Bảo vệ thông tin cá nhân, chỉ thu thập và sử dụng đúng mục đích đã thông báo cho người dùng",
             ["Mã hóa dữ liệu để mô hình chạy nhanh hơn", "Xóa toàn bộ dữ liệu ngay sau khi huấn luyện xong mô hình", "Công bố toàn bộ dữ liệu huấn luyện để mọi người cùng kiểm chứng"],
             "Data Privacy yêu cầu thu thập tối thiểu, dùng đúng mục đích, xin phép khi cần và bảo vệ dữ liệu cá nhân như họ tên, số điện thoại, hồ sơ y tế. Công bố dữ liệu cá nhân có thể vi phạm quyền riêng tư.", 'Đạo đức: Data Privacy')),
    3: (10, ("Responsible AI (AI có trách nhiệm) hướng tới điều gì?",
             "Phát triển và sử dụng AI công bằng, minh bạch, an toàn và có người chịu trách nhiệm",
             ["Tối đa hóa Accuracy của mô hình bằng mọi cách", "Chỉ dùng AI cho các nhiệm vụ không liên quan đến con người", "Giao hoàn toàn quyết định cho AI để tránh sai sót của con người"],
             "Responsible AI cân nhắc công bằng (Fairness), minh bạch (Transparency), quyền riêng tư, an toàn và trách nhiệm giải trình. Giao toàn quyền cho AI mà không có giám sát là trái với tinh thần này.", 'Đạo đức: Responsible AI')),
    4: (10, ("Vì sao cần kiểm chứng thông tin do AI tạo ra?",
             "AI có thể tạo nội dung nghe hợp lý nhưng sai (hallucination) nên cần đối chiếu với nguồn đáng tin",
             ["AI luôn đúng nên chỉ cần kiểm chứng khi nội dung quá dài", "Vì nội dung do AI tạo ra không thể sao chép", "Vì kiểm chứng giúp mô hình AI chạy nhanh hơn"],
             "Mô hình sinh văn bản dự đoán nội dung có vẻ hợp lý chứ không đảm bảo đúng sự thật. Số liệu, trích dẫn và kết luận quan trọng cần được đối chiếu với nguồn đáng tin trước khi sử dụng.", 'Đạo đức: Kiểm chứng nội dung AI')),
}.items():
    s, (qq, ok, bad, why, topic) = slot, q
    NEW[n][f'e{n}-m4-{s:02d}'] = N(f'e{n}-m4-{s:02d}', qq, ok, bad, why, 1, 'ETH', topic)

# ---- Module 4: reuse short original items (slot <- original number) ------------------------
M4_FROM = {
    1: {1: 4, 2: 2, 3: 3, 5: 8, 6: 5, 7: 10, 9: 11},
    2: {1: 1, 2: 4, 3: 3, 4: 9, 6: 5, 7: 11, 9: 12},
    3: {1: 4, 2: 1, 3: 5, 4: 3, 5: 8, 8: 11, 9: 14},
    4: {1: 4, 2: 1, 3: 3, 5: 8, 6: 5, 7: 11, 9: 13},
}

apply_fix(NEW)  # run after all NEW items (incl. M4 definitions) exist
for _n, _d in F.items():
    NEW[_n].update(_d)  # final corrections override everything above

# ---- Module 2: four Level-1 coding exercises rewritten to 1-5 lines ------------------------
CODING = {
 'e1-m2-03': coding('e1-m2-03', 'Đếm số học sinh đạt',
   "Viết hàm `count_passed(scores)` nhận một danh sách điểm và trả về số học sinh có điểm từ 5 trở lên.",
   'count_passed', "def count_passed(scores):\n    pass",
   [{'input': 'count_passed([3, 5, 8, 9, 4])', 'output': '3'}],
   [{'args': [[3, 5, 8, 9, 4]], 'expected': 3}, {'args': [[10]], 'expected': 1}, {'args': [[]], 'expected': 0}, {'args': [[5, 5, 5]], 'expected': 3},
    {'args': [[0, 1, 2, 4]], 'expected': 0, 'hidden': True}, {'args': [[4.9, 5.0, 7.5]], 'expected': 2, 'hidden': True}],
   "def count_passed(scores):\n    count = 0\n    for s in scores:\n        if s >= 5:\n            count += 1\n    return count",
   "Dùng biến `count` làm bộ đếm, duyệt từng điểm bằng vòng lặp `for` và dùng `if` để chỉ cộng khi điểm từ 5 trở lên. Danh sách rỗng cho kết quả 0 vì vòng lặp không chạy.",
   requirements=["Điểm bằng 5 được tính là đạt.", "Danh sách rỗng trả về `0`."], level='nhận biết', topic='Python: for + if'),
 'e2-m2-02': coding('e2-m2-02', 'Đếm số lần xuất hiện của từng thể loại phim',
   "Viết hàm `count_genres(genres)` nhận một danh sách tên thể loại và trả về `dict` cho biết mỗi thể loại xuất hiện bao nhiêu lần.",
   'count_genres', "def count_genres(genres):\n    pass",
   [{'input': "count_genres(['hanh dong', 'hai', 'hanh dong'])", 'output': "{'hanh dong': 2, 'hai': 1}"}],
   [{'args': [['hanh dong', 'hai', 'hanh dong']], 'expected': {'hanh dong': 2, 'hai': 1}}, {'args': [['a']], 'expected': {'a': 1}}, {'args': [[]], 'expected': {}},
    {'args': [['x', 'x', 'x']], 'expected': {'x': 3}}, {'args': [['tinh cam', 'hai', 'tinh cam', 'hai', 'kinh di']], 'expected': {'tinh cam': 2, 'hai': 2, 'kinh di': 1}, 'hidden': True},
    {'args': [['A', 'a']], 'expected': {'A': 1, 'a': 1}, 'hidden': True}],
   "def count_genres(genres):\n    counts = {}\n    for g in genres:\n        counts[g] = counts.get(g, 0) + 1\n    return counts",
   "Tạo `dict` rỗng, duyệt từng thể loại và dùng `counts.get(g, 0)` để lấy số lần hiện tại (mặc định 0) rồi cộng thêm 1. Phân biệt chữ hoa và chữ thường vì `'A'` và `'a'` là hai chuỗi khác nhau.",
   requirements=["Không phân biệt thứ tự của các khóa trong dict.", "Danh sách rỗng trả về `{}`."], level='nhận biết', topic='Python: dict đếm'),
 'e2-m2-03': coding('e2-m2-03', 'Tổng các số chẵn',
   "Viết hàm `sum_even(nums)` trả về tổng các số chẵn trong danh sách `nums`. Nếu không có số chẵn nào thì trả về `0`.",
   'sum_even', "def sum_even(nums):\n    pass",
   [{'input': 'sum_even([1, 2, 3, 4])', 'output': '6'}],
   [{'args': [[1, 2, 3, 4]], 'expected': 6}, {'args': [[]], 'expected': 0}, {'args': [[1, 3, 5]], 'expected': 0}, {'args': [[2, 4, 6]], 'expected': 12},
    {'args': [[0, 7, 10]], 'expected': 10, 'hidden': True}, {'args': [[-2, -3, 4]], 'expected': 2, 'hidden': True}],
   "def sum_even(nums):\n    total = 0\n    for n in nums:\n        if n % 2 == 0:\n            total += n\n    return total",
   "Phép `n % 2 == 0` kiểm tra n có chia hết cho 2 hay không. Vòng lặp `for` duyệt từng số, chỉ cộng số chẵn vào `total`. Số 0 và số âm chẵn cũng được tính.",
   requirements=["Số 0 được tính là số chẵn.", "Danh sách rỗng trả về `0`."], level='nhận biết', topic='Python: for + if'),
 'e3-m2-03': coding('e3-m2-03', 'Đếm số chẩn đoán đúng',
   "Viết hàm `count_correct(y_true, y_pred)` nhận hai danh sách cùng độ dài (nhãn thật và nhãn dự đoán) và trả về số vị trí mà dự đoán trùng với nhãn thật.",
   'count_correct', "def count_correct(y_true, y_pred):\n    pass",
   [{'input': 'count_correct([1, 0, 1, 1], [1, 1, 1, 0])', 'output': '2'}],
   [{'args': [[1, 0, 1, 1], [1, 1, 1, 0]], 'expected': 2}, {'args': [[], []], 'expected': 0}, {'args': [[1, 1], [1, 1]], 'expected': 2}, {'args': [[0, 0, 0], [1, 1, 1]], 'expected': 0},
    {'args': [['a', 'b', 'c'], ['a', 'x', 'c']], 'expected': 2, 'hidden': True}, {'args': [[1], [0]], 'expected': 0, 'hidden': True}],
   "def count_correct(y_true, y_pred):\n    count = 0\n    for t, p in zip(y_true, y_pred):\n        if t == p:\n            count += 1\n    return count",
   "`zip(y_true, y_pred)` ghép từng cặp (nhãn thật, nhãn dự đoán) cùng vị trí. Mỗi khi hai giá trị bằng nhau ta tăng `count`. Chia số này cho tổng số mẫu sẽ cho Accuracy.",
   requirements=["Hai danh sách luôn có cùng độ dài.", "Hai danh sách rỗng trả về `0`."], level='nhận biết', topic='Python: zip + if'),
}

def apply(n, m, M1, M2, M3list, M4):
    """Return revised lists + meta {qid: (level, group)}."""
    new = NEW[n]
    def sub(lst, kind):
        out = []
        for q in lst:
            if q['id'] in new: q = new[q['id']]
            out.append(q)
        return out
    M1 = sub(M1, 'm1'); M3list = sub(M3list, 'm3')
    # M4: v2 scenario items stay in kept slots; replaced slots get originals / new items
    M4 = sub(M4, 'm4')
    for slot, orig in M4_FROM[n].items():
        if f'e{n}-m4-{slot:02d}' in new: continue
        src = copy.deepcopy(next(q for q in m.M4 if q['id'] == f'e{n}-m4-{orig:02d}'))
        src['id'] = f'e{n}-m4-{slot:02d}'
        M4 = [src if q['id'] == src['id'] else q for q in M4]
    M2 = [CODING_FINAL.get(q['id'], CODING.get(q['id'], q)) for q in M2]
    M2 = [dict(q, ref=REFPATCH[q['id']][0], explanation=REFPATCH[q['id']][1]) if q['id'] in REFPATCH else q for q in M2]
    meta = {}
    lab = m3_labels(n)
    for q in M3list: meta[q['id']] = (lab[q['id']][1], lab[q['id']][0])
    for q in M1: meta[q['id']] = (M1L[n][int(q['id'].split('-')[2])], 'MATH')
    for q in M4: meta[q['id']] = (M4L[n][int(q['id'].split('-')[2])], 'BEH')
    for q in M2: meta[q['id']] = (CODEL[int(q['id'].split('-')[2])], 'CODE')
    return M1, M2, M3list, M4, meta
