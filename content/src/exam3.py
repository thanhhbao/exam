"""ĐỀ THI THỬ SỐ 3 — ngữ cảnh: y tế, chẩn đoán, tài chính, tín dụng, phát hiện gian lận."""
import math
import statistics
import numpy as np
from lib import mcq, coding, verify

NB, HI, VD = 'nhận biết', 'hiểu', 'vận dụng'


def vn(x, d=2):
    """Số thập phân kiểu Việt Nam (dấu phẩy)."""
    return f"{x:.{d}f}".replace('.', ',')


def bm(M):
    return r"\begin{bmatrix}" + r"\\".join("&".join(str(int(x)) for x in row) for row in M) + r"\end{bmatrix}"


# ============================ MODULE 1: TOÁN ============================
M1 = []

# --- 01 identity (NB)
M1.append(mcq(
    'e3-m1-01',
    r"Cho ma trận $A$ cỡ $3\times 3$ và ma trận đơn vị $I$ cùng cỡ. Kết quả của phép nhân $A \cdot I$ là gì?",
    r"Chính ma trận $A$, không thay đổi",
    [(r"Ma trận đơn vị $I$", r"$I$ chỉ là phần tử trung hòa của phép nhân, kết quả không biến thành $I$."),
     (r"Ma trận không (toàn số 0)", r"Ma trận không chỉ xuất hiện khi nhân với ma trận không."),
     (r"Ma trận chuyển vị $A^T$", r"Ma trận đơn vị không hoán đổi hàng và cột của $A$.")],
    r"Ma trận đơn vị có số 1 trên đường chéo chính và 0 ở các vị trí còn lại, nên $A\cdot I = I\cdot A = A$ (giống như nhân một số với 1).",
    NB, 'Linear Algebra: Identity Matrix'))

# --- 02 cosine (HI)
M1.append(mcq(
    'e3-m1-02',
    r"Hai bệnh nhân được biểu diễn bằng hai vector kết quả xét nghiệm $\mathbf{u}$ và $\mathbf{v}$. Cosine similarity giữa chúng xấp xỉ $0{,}98$. Điều này cho biết gì?",
    r"Hai vector gần như cùng hướng, tức hai hồ sơ có xu hướng rất giống nhau",
    [(r"Hai vector gần vuông góc nên hai hồ sơ gần như không liên quan", r"Vuông góc tương ứng với cosine bằng 0."),
     (r"Hai vector gần như ngược hướng nên hai hồ sơ trái ngược nhau", r"Ngược hướng tương ứng với cosine gần $-1$."),
     (r"Hai vector có độ dài gần bằng nhau nên hai hồ sơ giống nhau", r"Cosine chỉ đo góc giữa hai vector, không đo độ dài của chúng.")],
    r"$\cos\theta = \dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}\in[-1,1]$. Giá trị gần $1$ nghĩa là góc $\theta$ rất nhỏ, hai vector gần cùng hướng.",
    HI, 'Linear Algebra: Dot Product / Cosine'))

# --- 03 L1 vs L2 (HI)
v = np.array([2, -3, 6])
l1, l2 = int(np.abs(v).sum()), float(np.linalg.norm(v))
assert l1 == 11 and l2 == 7.0 and v.sum() == 5 and (v ** 2).sum() == 49
M1.append(mcq(
    'e3-m1-03',
    r"Cho vector đặc trưng $\mathbf{v}=[2,-3,6]$. Chuẩn $L_1$ và chuẩn $L_2$ của $\mathbf{v}$ lần lượt là bao nhiêu?",
    r"$\|\mathbf{v}\|_1=11$ và $\|\mathbf{v}\|_2=7$",
    [(r"$\|\mathbf{v}\|_1=7$ và $\|\mathbf{v}\|_2=11$", r"Đã đảo hai chuẩn: $L_1$ là tổng giá trị tuyệt đối, $L_2$ mới có căn bậc hai."),
     (r"$\|\mathbf{v}\|_1=5$ và $\|\mathbf{v}\|_2=7$", r"Tổng có dấu $2-3+6=5$ chưa phải $L_1$; $L_1$ lấy giá trị tuyệt đối từng phần tử."),
     (r"$\|\mathbf{v}\|_1=11$ và $\|\mathbf{v}\|_2=49$", r"$49$ là tổng bình phương; còn phải lấy căn bậc hai để ra $L_2$.")],
    r"$\|\mathbf{v}\|_1=|2|+|-3|+|6|=11$. $\|\mathbf{v}\|_2=\sqrt{2^2+(-3)^2+6^2}=\sqrt{49}=7$.",
    HI, 'Linear Algebra: Vector Norm'))

# --- 04 matrix-vector (VD)
A = np.array([[2, 0, 1], [1, 3, -1]])
x = np.array([1, 2, 3])
Ax = A @ x
assert Ax.tolist() == [5, 4]
M1.append(mcq(
    'e3-m1-04',
    rf"Cho $A={bm(A)}$ và $\mathbf{{x}}={bm(x.reshape(-1, 1))}$. Kết quả của $A\mathbf{{x}}$ là gì?",
    rf"${bm(Ax.reshape(-1, 1))}$",
    [(rf"${bm(np.array([5, 10]).reshape(-1, 1))}$", r"Đã bỏ qua dấu âm của hệ số $-1$ ở hàng 2: $1+6-3=4$ chứ không phải $1+6+3$."),
     (rf"${bm(np.array([4, 5]).reshape(-1, 1))}$", r"Hai phần tử bị đảo vị trí: hàng 1 cho $2\cdot1+0\cdot2+1\cdot3=5$."),
     (r"Không thực hiện được vì $\mathbf{x}$ không phải ma trận vuông", r"Phép nhân chỉ cần số cột của $A$ (3) bằng số phần tử của $\mathbf{x}$ (3), không cần ma trận vuông.")],
    rf"Mỗi phần tử kết quả là tích vô hướng của một hàng của $A$ với $\mathbf{{x}}$. Hàng 1: $2\cdot1+0\cdot2+1\cdot3=5$. Hàng 2: $1\cdot1+3\cdot2+(-1)\cdot3=4$. Kết quả có cỡ $2\times1$.",
    VD, 'Linear Algebra: Matrix-Vector Multiplication'))

# --- 05 subtraction + transpose (VD)
P = np.array([[5, 3], [2, 8]])
Q = np.array([[1, 2], [4, 1]])
R = P - Q.T
assert R.tolist() == [[4, -1], [0, 7]]
M1.append(mcq(
    'e3-m1-05',
    rf"Cho $P={bm(P)}$ và $Q={bm(Q)}$. Kết quả của $P-Q^T$ là gì?",
    rf"${bm(R)}$",
    [(rf"${bm(P - Q)}$", r"Đây là $P-Q$, chưa chuyển vị $Q$ trước khi trừ."),
     (rf"${bm(P + Q.T)}$", r"Đã cộng thay vì trừ."),
     (rf"${bm(Q.T - P)}$", r"Đã đảo thứ tự phép trừ: kết quả phải là $P-Q^T$, không phải $Q^T-P$.")],
    rf"$Q^T={bm(Q.T)}$ (hàng thành cột). Trừ từng phần tử tương ứng: ${bm(R)}$.",
    VD, 'Linear Algebra: Transpose, Matrix Subtraction'))

# --- 06 tensor (NB)
h, w_, c = 64, 48, 3
assert h * w_ * c == 9216
M1.append(mcq(
    'e3-m1-06',
    r"Một ảnh da liễu màu RGB cao $64$ pixel, rộng $48$ pixel thường được lưu thành tensor có shape (cao, rộng, kênh màu) nào?",
    r"$(64, 48, 3)$, tensor bậc 3",
    [(r"$(64, 48)$, ma trận bậc 2", r"Shape này chỉ đủ cho ảnh xám (một kênh), thiếu 3 kênh màu."),
     (r"$(3, 64)$, ma trận bậc 2", r"Shape này không mô tả được đủ chiều cao, chiều rộng và kênh màu."),
     (r"$(9216,)$, vector bậc 1", r"$9216=64\cdot48\cdot3$ là shape sau khi trải phẳng (flatten), không còn là tensor bậc 3 của ảnh.")],
    r"Ảnh màu có ba chiều: chiều cao, chiều rộng và số kênh màu (R, G, B), nên là tensor bậc 3 với shape $(64,48,3)$ (một số thư viện đặt kênh màu lên đầu, nhưng vẫn là bậc 3).",
    NB, 'Linear Algebra: Tensor'))

# --- 07 mode (NB)
days = [2, 5, 3, 7, 3, 5, 3, 9, 8, 3]
assert statistics.mode(days) == 3 and statistics.median(days) == 4 and statistics.mean(days) == 4.8
M1.append(mcq(
    'e3-m1-07',
    rf"Số ngày nằm viện của $10$ bệnh nhân sau một ca phẫu thuật nhỏ: ${', '.join(map(str, days))}$. Mode của dữ liệu này là bao nhiêu?",
    r"$3$",
    [(r"$4$", r"$4$ là Median (trung vị): trung bình của hai giá trị giữa sau khi sắp xếp là $3$ và $5$."),
     (r"$4{,}8$", r"$4{,}8$ là Mean (trung bình cộng) $=48/10$."),
     (r"$5$", r"$5$ xuất hiện $2$ lần, ít hơn giá trị $3$ (xuất hiện $4$ lần).")],
    r"Mode là giá trị xuất hiện nhiều nhất: $3$ xuất hiện $4$ lần. Sắp xếp: $2,3,3,3,3,5,5,7,8,9$ nên Median $=(3+5)/2=4$; Mean $=48/10=4{,}8$.",
    NB, 'Statistics: Mode'))

# --- 08 variance (HI)
claims = [3, 5, 7, 9, 11]
mu = np.mean(claims)
pv, sv, sd_, ss = np.var(claims), np.var(claims, ddof=1), np.std(claims), float(((np.array(claims) - mu) ** 2).sum())
assert (mu, pv, sv, ss) == (7.0, 8.0, 10.0, 40.0) and round(sd_, 2) == 2.83
M1.append(mcq(
    'e3-m1-08',
    r"Số yêu cầu bồi thường mỗi tháng của một công ty bảo hiểm trong $5$ tháng là $3, 5, 7, 9, 11$. Phương sai tổng thể (population variance) là bao nhiêu?",
    r"$8$",
    [(r"$10$", r"$10$ là phương sai mẫu (chia cho $n-1=4$); đề hỏi phương sai tổng thể (chia cho $n=5$)."),
     (r"$2{,}83$", r"$2{,}83\approx\sqrt{8}$ là độ lệch chuẩn (Standard Deviation), không phải phương sai."),
     (r"$40$", r"$40$ là tổng bình phương độ lệch, chưa chia cho $n$.")],
    r"Trung bình $\mu=(3+5+7+9+11)/5=7$. Độ lệch: $-4,-2,0,2,4$ nên tổng bình phương $=16+4+0+4+16=40$. Phương sai tổng thể $\sigma^2=40/5=8$.",
    HI, 'Statistics: Variance'))

# --- 09 conditional probability (HI)
tp, fn_, fp_, tn_ = 45, 5, 30, 120
n_all = tp + fn_ + fp_ + tn_
pos = tp + fp_
assert n_all == 200 and pos == 75
p_ans, p_alt1, p_alt2, p_alt3 = tp / pos, tp / (tp + fn_), tp / n_all, (tp + fn_) / n_all
assert (p_ans, p_alt1, p_alt2, p_alt3) == (0.6, 0.9, 0.225, 0.25)
M1.append(mcq(
    'e3-m1-09',
    r"Một bệnh viện thử nghiệm xét nghiệm trên $200$ người. Trong nhóm có bệnh: $45$ người dương tính, $5$ người âm tính. Trong nhóm không bệnh: $30$ người dương tính, $120$ người âm tính. Chọn ngẫu nhiên một người có kết quả dương tính, xác suất người đó thật sự có bệnh là bao nhiêu?",
    r"$0{,}60$",
    [(r"$0{,}90$", r"$0{,}90=45/50$ là $P(\text{dương tính}\mid\text{có bệnh})$, ngược chiều điều kiện so với đề hỏi."),
     (r"$0{,}225$", r"$0{,}225=45/200$ là xác suất đồng thời (có bệnh và dương tính), chưa giới hạn vào nhóm dương tính."),
     (r"$0{,}25$", r"$0{,}25=50/200$ là $P(\text{có bệnh})$, chưa dùng thông tin kết quả dương tính.")],
    r"Có $45+30=75$ người dương tính, trong đó $45$ người có bệnh. $P(\text{bệnh}\mid\text{dương tính})=\dfrac{45}{75}=0{,}60$.",
    HI, 'Probability: Conditional Probability'))

# --- 10 Bayes (VD)
prior, sens, fpr = 0.02, 0.90, 0.05
num = sens * prior
den = num + fpr * (1 - prior)
post = num / den
assert round(num, 4) == 0.018 and round(den, 4) == 0.067 and round(post * 100, 1) == 26.9
assert round(sens / (sens + fpr) * 100, 1) == 94.7
M1.append(mcq(
    'e3-m1-10',
    r"Một hệ thống phát hiện gian lận thẻ: $2\%$ giao dịch là gian lận. Hệ thống cảnh báo đúng $90\%$ giao dịch gian lận, nhưng cũng cảnh báo nhầm $5\%$ giao dịch hợp lệ. Khi một giao dịch bị cảnh báo, xác suất nó thật sự là gian lận xấp xỉ bao nhiêu?",
    r"Khoảng $26{,}9\%$",
    [(r"Khoảng $90{,}0\%$", r"$90\%$ là $P(\text{cảnh báo}\mid\text{gian lận})$, ngược chiều điều kiện với đề hỏi."),
     (r"Khoảng $94{,}7\%$", r"Đã bỏ qua xác suất tiên nghiệm $2\%$ khi tính $0{,}90/(0{,}90+0{,}05)$."),
     (r"Khoảng $1{,}8\%$", r"$0{,}018=0{,}9\cdot0{,}02$ chỉ là tử số, chưa chia cho tổng xác suất bị cảnh báo.")],
    r"Bayes: $P(G\mid C)=\dfrac{P(C\mid G)P(G)}{P(C\mid G)P(G)+P(C\mid \bar G)P(\bar G)}=\dfrac{0{,}9\cdot0{,}02}{0{,}9\cdot0{,}02+0{,}05\cdot0{,}98}=\dfrac{0{,}018}{0{,}067}\approx0{,}269$. Gian lận hiếm nên phần lớn cảnh báo vẫn là cảnh báo nhầm.",
    VD, "Probability: Bayes' Theorem"))

# --- 11 z-score (NB)
mean_, sd = 620, 40
z = (700 - mean_) / sd
assert z == 2.0 and 700 - mean_ == 80 and 700 / sd == 17.5 and sd / 80 == 0.5
M1.append(mcq(
    'e3-m1-11',
    r"Điểm tín dụng của khách hàng xấp xỉ phân phối chuẩn (Normal Distribution) với trung bình $620$ và độ lệch chuẩn $40$. Khách hàng có $700$ điểm có z-score bằng bao nhiêu?",
    r"$2{,}0$",
    [(r"$80$", r"$80=700-620$ mới là độ lệch so với trung bình, chưa chia cho độ lệch chuẩn."),
     (r"$17{,}5$", r"Đã chia điểm số cho độ lệch chuẩn mà quên trừ đi trung bình."),
     (r"$0{,}5$", r"Đã đảo tỷ số: z-score là (độ lệch)/(độ lệch chuẩn) $=80/40$, không phải $40/80$.")],
    r"$z=\dfrac{x-\mu}{\sigma}=\dfrac{700-620}{40}=2$. Khách hàng cao hơn trung bình $2$ độ lệch chuẩn.",
    NB, 'Statistics: Normal Distribution, z-score'))

# --- 12 derivative (NB)
M1.append(mcq(
    'e3-m1-12',
    r"Cho hàm $f(w)=wx+b$ với $x$ và $b$ là hằng số. Đạo hàm của $f$ theo $w$ là gì?",
    r"$\dfrac{\partial f}{\partial w}=x$",
    [(r"$\dfrac{\partial f}{\partial w}=w$", r"Đây là đạo hàm theo $x$, không phải theo $w$."),
     (r"$\dfrac{\partial f}{\partial w}=b$", r"$b$ là hằng số cộng thêm nên bị triệt tiêu khi đạo hàm theo $w$."),
     (r"$\dfrac{\partial f}{\partial w}=wx$", r"Đây là một phần của chính hàm $f$, chưa phải đạo hàm.")],
    r"Coi $x$ và $b$ là hằng số: $\dfrac{d}{dw}(wx)=x$ và $\dfrac{d}{dw}(b)=0$, nên đạo hàm là $x$. Đây là gradient cơ bản trong hồi quy tuyến tính.",
    NB, 'Calculus: Derivative'))

# --- 13 GD direction (HI)
M1.append(mcq(
    'e3-m1-13',
    r"Tại giá trị hiện tại của tham số $w$, đạo hàm của hàm mất mát là $L'(w)=+3{,}2>0$. Để làm $L$ giảm, Gradient Descent sẽ điều chỉnh $w$ như thế nào?",
    r"Giảm $w$, vì cập nhật đi ngược chiều gradient",
    [(r"Tăng $w$, vì gradient dương cho biết hướng làm $L$ giảm", r"Gradient chỉ hướng làm $L$ tăng nhanh nhất; muốn giảm $L$ phải đi ngược lại."),
     (r"Giữ nguyên $w$, vì gradient khác $0$ nghĩa là đã tối ưu", r"Tại điểm cực tiểu thì gradient bằng $0$; gradient khác $0$ nghĩa là còn có thể cải thiện."),
     (r"Đặt $w=0$, vì $L$ nhỏ nhất khi tham số bằng $0$", r"Giá trị tối ưu của tham số phụ thuộc dữ liệu, không mặc định bằng $0$.")],
    r"Quy tắc cập nhật $w \leftarrow w-\eta\,L'(w)$ với $\eta>0$. Vì $L'(w)>0$ nên $w$ giảm đi, đưa $L$ xuống thấp hơn.",
    HI, 'Optimization: Gradient Descent direction'))

# --- 14 update step (VD)
w0, g, lr = 3.0, 4.0, 0.1
w1 = w0 - lr * g
assert abs(w1 - 2.6) < 1e-12 and w0 + lr * g == 3.4 and w0 - lr == 2.9 and w0 - g == -1.0
M1.append(mcq(
    'e3-m1-14',
    r"Một tham số có giá trị hiện tại $w=3{,}0$, gradient của loss tại điểm này là $4{,}0$ và learning rate $\eta=0{,}1$. Sau một bước Gradient Descent, giá trị mới của $w$ là bao nhiêu?",
    r"$2{,}6$",
    [(r"$3{,}4$", r"Đã cộng $\eta\cdot$gradient thay vì trừ (đi cùng chiều gradient làm loss tăng)."),
     (r"$2{,}9$", r"Đã trừ trực tiếp $\eta=0{,}1$, quên nhân với gradient."),
     (r"$-1{,}0$", r"Đã trừ cả gradient mà quên nhân với learning rate $\eta$.")],
    r"$w_{\text{mới}}=w-\eta\cdot\nabla L=3{,}0-0{,}1\cdot4{,}0=3{,}0-0{,}4=2{,}6$. Nếu $\eta$ quá nhỏ, mỗi bước thay đổi rất ít nên huấn luyện hội tụ rất chậm.",
    VD, 'Optimization: Learning Rate, update step'))


# ============================ MODULE 2: LẬP TRÌNH ============================
M2 = []

# --- c1: xử lý chuỗi
M2.append(coding(
    'e3-m2-01',
    'Làm sạch ghi chú bệnh án',
    "Viết hàm `clean_words(text)` nhận một chuỗi ghi chú và trả về **danh sách các từ** sau khi làm sạch: chuyển toàn bộ về chữ thường, thay các dấu câu `. , ! ? ; :` bằng khoảng trắng, rồi tách thành từ.",
    'clean_words',
    "def clean_words(text):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': 'clean_words("Bệnh nhân SỐT cao, ho khan!")', 'output': "['bệnh', 'nhân', 'sốt', 'cao', 'ho', 'khan']"}],
    [
        {'args': ["Bệnh nhân SỐT cao, ho khan!"], 'expected': ['bệnh', 'nhân', 'sốt', 'cao', 'ho', 'khan']},
        {'args': ["Fraud? No; fraud!"], 'expected': ['fraud', 'no', 'fraud']},
        {'args': ["x-ray, Chest;X-RAY"], 'expected': ['x-ray', 'chest', 'x-ray']},
        {'args': ["  Hello,World  "], 'expected': ['hello', 'world'], 'hidden': True},
        {'args': [""], 'expected': [], 'hidden': True},
        {'args': ["...!!!"], 'expected': [], 'hidden': True},
    ],
    "def clean_words(text):\n    text = text.lower()\n    for ch in \".,!?;:\":\n        text = text.replace(ch, \" \")\n    return text.split()",
    "`lower()` đưa về chữ thường; vòng lặp `replace()` biến từng dấu câu thành khoảng trắng để các từ không dính nhau (ví dụ `Hello,World`); `split()` không đối số tự bỏ qua khoảng trắng thừa và trả về `[]` với chuỗi rỗng.",
    requirements=["Giữ nguyên dấu gạch nối `-` (ví dụ `x-ray`).", "Chuỗi chỉ có dấu câu hoặc rỗng trả về `[]`."],
    level=NB, topic='Python: String Processing'))

# --- c2: dict
M2.append(coding(
    'e3-m2-02',
    'Gộp thống kê giao dịch',
    "Viết hàm `merge_counts(d1, d2)` nhận hai dictionary có khóa là phương thức thanh toán và giá trị là số liệu (số lượng hoặc số tiền). Trả về dictionary **mới** gộp cả hai: khóa xuất hiện ở cả hai dictionary thì **cộng dồn** giá trị.",
    'merge_counts',
    "def merge_counts(d1, d2):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': 'merge_counts({"a": 1, "b": 2}, {"b": 3, "c": 4})', 'output': "{'a': 1, 'b': 5, 'c': 4}"}],
    [
        {'args': [{"a": 1, "b": 2}, {"b": 3, "c": 4}], 'expected': {"a": 1, "b": 5, "c": 4}},
        {'args': [{}, {"x": 2}], 'expected': {"x": 2}},
        {'args': [{"visa": 3, "momo": 1}, {"visa": 2, "momo": 4, "cash": 1}], 'expected': {"visa": 5, "momo": 5, "cash": 1}},
        {'args': [{}, {}], 'expected': {}, 'hidden': True},
        {'args': [{"a": 1}, {}], 'expected': {"a": 1}, 'hidden': True},
        {'args': [{"a": 0.5}, {"a": 0.25}], 'expected': {"a": 0.75}, 'hidden': True},
    ],
    "def merge_counts(d1, d2):\n    result = dict(d1)\n    for key, value in d2.items():\n        result[key] = result.get(key, 0) + value\n    return result",
    "Sao chép `d1` để không làm thay đổi dữ liệu gốc, sau đó duyệt `d2`. `result.get(key, 0)` trả về giá trị đang có hoặc `0` nếu khóa chưa tồn tại, rồi cộng thêm `value`.",
    requirements=["Không làm thay đổi `d1` và `d2`.", "Thứ tự khóa không quan trọng."],
    level=HI, topic='Python: Dictionary'))

# --- c3: metrics
M2.append(coding(
    'e3-m2-03',
    'Tính Accuracy, Precision, Recall',
    "Viết hàm `classification_metrics(y_true, y_pred)` nhận hai danh sách nhãn thật và nhãn dự đoán (`1` là dương tính/có bệnh, `0` là âm tính). Trả về dictionary có ba khóa `accuracy`, `precision`, `recall`, mỗi giá trị làm tròn đến 4 chữ số thập phân bằng `round(x, 4)`. Nếu mẫu số bằng 0 thì chỉ số đó bằng `0.0`.",
    'classification_metrics',
    "def classification_metrics(y_true, y_pred):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': 'classification_metrics([1, 0, 1, 1, 0, 0, 1], [1, 0, 0, 1, 0, 0, 0])', 'output': "{'accuracy': 0.7143, 'precision': 1.0, 'recall': 0.5}"}],
    [
        {'args': [[1, 0, 1, 1, 0, 0, 1], [1, 0, 0, 1, 0, 0, 0]], 'expected': {"accuracy": 0.7143, "precision": 1.0, "recall": 0.5}},
        {'args': [[1, 0, 1], [0, 0, 0]], 'expected': {"accuracy": 0.3333, "precision": 0.0, "recall": 0.0}},
        {'args': [[1, 1, 0], [1, 1, 0]], 'expected': {"accuracy": 1.0, "precision": 1.0, "recall": 1.0}},
        {'args': [[0, 0, 0], [0, 1, 0]], 'expected': {"accuracy": 0.6667, "precision": 0.0, "recall": 0.0}, 'hidden': True},
        {'args': [[0, 0], [0, 0]], 'expected': {"accuracy": 1.0, "precision": 0.0, "recall": 0.0}, 'hidden': True},
        {'args': [[1, 0, 0, 1, 0], [1, 1, 1, 1, 0]], 'expected': {"accuracy": 0.6, "precision": 0.5, "recall": 1.0}, 'hidden': True},
    ],
    "def classification_metrics(y_true, y_pred):\n    tp = fp = fn = tn = 0\n    for t, p in zip(y_true, y_pred):\n        if t == 1 and p == 1:\n            tp += 1\n        elif t == 0 and p == 1:\n            fp += 1\n        elif t == 1 and p == 0:\n            fn += 1\n        else:\n            tn += 1\n    total = tp + fp + fn + tn\n    accuracy = (tp + tn) / total if total else 0.0\n    precision = tp / (tp + fp) if tp + fp else 0.0\n    recall = tp / (tp + fn) if tp + fn else 0.0\n    return {\"accuracy\": round(accuracy, 4), \"precision\": round(precision, 4), \"recall\": round(recall, 4)}",
    "Duyệt từng cặp `(nhãn thật, dự đoán)` để đếm TP, FP, FN, TN. Accuracy $=(TP+TN)/\\text{tổng}$, Precision $=TP/(TP+FP)$, Recall $=TP/(TP+FN)$. Dùng điều kiện `if mẫu số` để tránh chia cho 0.",
    requirements=["Dùng `1` làm lớp dương tính.", "Mẫu số bằng 0 thì chỉ số đó là `0.0`."],
    level=VD, topic='Python: Functions, Loops, Conditions'))

# --- c4: numpy
M2.append(coding(
    'e3-m2-04',
    'Lọc giao dịch gần đây vượt hạn mức',
    "Cho `amounts` là mảng NumPy 1 chiều chứa số tiền các giao dịch (theo thứ tự thời gian), một hạn mức `limit` và số nguyên `k >= 1`. Viết hàm `flag_recent(amounts, limit, k)` chỉ xét **k giao dịch cuối cùng** (slicing) và trả về dictionary gồm: `count` (số giao dịch **lớn hơn** `limit`), `flagged` (danh sách các giao dịch đó theo thứ tự ban đầu) và `mean_flagged` (trung bình của chúng làm tròn 2 chữ số, hoặc `0.0` nếu không có giao dịch nào).",
    'flag_recent',
    "import numpy as np\n\ndef flag_recent(amounts, limit, k):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': 'flag_recent(np.array([120, 50, 900, 30, 700, 45, 1500, 60]), 500, 5)', 'output': "{'count': 2, 'flagged': [700, 1500], 'mean_flagged': 1100.0}"}],
    [
        {'args': [{"$ndarray": [120, 50, 900, 30, 700, 45, 1500, 60]}, 500, 5], 'expected': {"count": 2, "flagged": [700, 1500], "mean_flagged": 1100.0}},
        {'args': [{"$ndarray": [120, 50, 900, 30, 700, 45, 1500, 60]}, 500, 8], 'expected': {"count": 3, "flagged": [900, 700, 1500], "mean_flagged": 1033.33}},
        {'args': [{"$ndarray": [120, 50, 900, 30, 700, 45, 1500, 60]}, 5000, 5], 'expected': {"count": 0, "flagged": [], "mean_flagged": 0.0}},
        {'args': [{"$ndarray": [10, 20, 30]}, 15, 100], 'expected': {"count": 2, "flagged": [20, 30], "mean_flagged": 25.0}, 'hidden': True},
        {'args': [{"$ndarray": [100, 2000]}, 500, 1], 'expected': {"count": 1, "flagged": [2000], "mean_flagged": 2000.0}, 'hidden': True},
        {'args': [{"$ndarray": [500, 500, 501]}, 500, 3], 'expected': {"count": 1, "flagged": [501], "mean_flagged": 501.0}, 'hidden': True},
    ],
    "import numpy as np\n\ndef flag_recent(amounts, limit, k):\n    recent = amounts[-k:]\n    flagged = recent[recent > limit]\n    mean = round(float(flagged.mean()), 2) if flagged.size > 0 else 0.0\n    return {\"count\": int(flagged.size), \"flagged\": flagged.tolist(), \"mean_flagged\": mean}",
    "`amounts[-k:]` lấy `k` phần tử cuối (nếu `k` lớn hơn độ dài thì lấy cả mảng). `recent > limit` tạo mask boolean và `recent[mask]` giữ các phần tử thỏa điều kiện. Cần kiểm tra mảng rỗng trước khi tính `mean()`.",
    requirements=["Dùng slicing và boolean mask của NumPy.", "So sánh **lớn hơn** (không bao gồm bằng `limit`).", "`flagged` là danh sách Python (có thể dùng `.tolist()`)."],
    level=VD, topic='NumPy: Indexing, Slicing, Boolean Mask'))

# --- c5: pandas
M2.append(coding(
    'e3-m2-05',
    'Đếm chẩn đoán sau khi loại bản ghi trùng',
    "Cho `csv_text` là chuỗi nội dung một file CSV hồ sơ bệnh nhân (có cột `diagnosis`). Viết hàm `diagnosis_counts(csv_text)`: đọc dữ liệu bằng `pd.read_csv` (dùng `io.StringIO` để đọc từ chuỗi), loại bỏ các dòng **trùng hoàn toàn ở mọi cột**, rồi trả về dictionary đếm số lần xuất hiện của mỗi giá trị trong cột `diagnosis`.",
    'diagnosis_counts',
    "import io\nimport pandas as pd\n\ndef diagnosis_counts(csv_text):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': r'diagnosis_counts("patient_id,diagnosis\n1,flu\n1,flu\n2,cold\n3,flu\n4,cold\n5,cold\n6,cold")', 'output': "{'cold': 4, 'flu': 2}"}],
    [
        {'args': ["patient_id,diagnosis\n1,flu\n1,flu\n2,cold\n3,flu\n4,cold\n5,cold\n6,cold"], 'expected': {"cold": 4, "flu": 2}},
        {'args': ["patient_id,diagnosis\n10,asthma\n11,asthma\n10,asthma"], 'expected': {"asthma": 2}},
        {'args': ["id,age,diagnosis\n1,30,flu\n2,30,flu\n3,45,cold\n3,45,cold"], 'expected': {"flu": 2, "cold": 1}},
        {'args': ["id,diagnosis\n1,flu"], 'expected': {"flu": 1}, 'hidden': True},
        {'args': ["id,diagnosis\n7,flu\n7,flu\n7,flu"], 'expected': {"flu": 1}, 'hidden': True},
        {'args': ["id,diagnosis\n1,flu\n2,flu\n3,flu"], 'expected': {"flu": 3}, 'hidden': True},
    ],
    "import io\nimport pandas as pd\n\ndef diagnosis_counts(csv_text):\n    df = pd.read_csv(io.StringIO(csv_text))\n    df = df.drop_duplicates()\n    return df[\"diagnosis\"].value_counts().to_dict()",
    "`io.StringIO` biến chuỗi thành đối tượng giống file để `read_csv` đọc. `drop_duplicates()` mặc định xét mọi cột nên chỉ loại các dòng giống hệt nhau. `value_counts()` đếm tần suất và `to_dict()` đổi kết quả sang dictionary.",
    requirements=["Dòng được coi là trùng khi **tất cả** các cột giống nhau.", "Thứ tự khóa trong dictionary không quan trọng."],
    level=VD, topic='Pandas: read_csv, drop_duplicates, value_counts'))


# ============================ MODULE 3: KIẾN THỨC AI ============================
M3 = []

# 01 Generative AI vs classification (NB)
M3.append(mcq(
    'e3-m3-01',
    r"Trong lĩnh vực y tế, một mô hình phân loại (classification) và một mô hình Generative AI khác nhau cơ bản ở điểm nào?",
    r"Mô hình phân loại gán nhãn có sẵn cho đầu vào, còn Generative AI tạo ra nội dung mới",
    [(r"Generative AI không cần dữ liệu huấn luyện, còn mô hình phân loại thì luôn cần dữ liệu có nhãn", r"Generative AI cũng được huấn luyện trên lượng dữ liệu rất lớn."),
     (r"Mô hình phân loại luôn là Neural Network, còn Generative AI chỉ dùng thuật toán thống kê cổ điển", r"Phân loại có nhiều thuật toán (Decision Tree, SVM...), còn Generative AI hiện đại phần lớn dựa trên Neural Network."),
     (r"Generative AI luôn cho kết quả đúng vì nó tự tạo ra dữ liệu mới, còn mô hình phân loại có thể sai", r"Generative AI vẫn có thể sinh nội dung sai hoặc bịa đặt (hallucination).")],
    r"Mô hình phân loại ánh xạ đầu vào tới một nhãn đã định nghĩa trước (ví dụ: bình thường / bất thường). Generative AI học phân phối của dữ liệu để sinh ra nội dung mới (ví dụ: bản tóm tắt bệnh án).",
    NB, 'AI Fundamentals: Generative AI'))

# 02 Label + regression (NB)
M3.append(mcq(
    'e3-m3-02',
    r"Một bảng hồ sơ bảo hiểm có cột 'số tiền bồi thường thực tế (triệu đồng)' được dùng làm giá trị cần dự đoán. Trong Supervised Learning, cột này là gì và bài toán thuộc loại nào?",
    r"Là Label (Ground Truth) dạng số liên tục, nên đây là bài toán Regression",
    [(r"Là Feature đầu vào, nên đây là bài toán Clustering", r"Cột cần dự đoán là đầu ra (label), không phải feature đầu vào."),
     (r"Là Label dạng nhóm rời rạc, nên đây là bài toán Classification", r"Số tiền là giá trị liên tục chứ không phải một số ít nhóm rời rạc."),
     (r"Là Label, nhưng vì chưa có đáp án trước nên là Unsupervised Learning", r"Đã có giá trị thực tế làm đáp án, nên đây là học có giám sát.")],
    r"Giá trị thực tế dùng để so sánh với dự đoán gọi là Label hay Ground Truth. Khi cần dự đoán một đại lượng số liên tục thì đó là Regression; dự đoán nhóm rời rạc là Classification.",
    NB, 'AI Fundamentals: Label, Ground Truth, Regression'))

# 03 SVM (HI)
M3.append(mcq(
    'e3-m3-03',
    r"Phòng tín dụng cần phân loại hồ sơ vay thành 'rủi ro' và 'an toàn' trên dữ liệu có thể tách bằng một đường thẳng. SVM (Support Vector Machine) chọn đường phân tách như thế nào?",
    r"Chọn siêu phẳng có margin lớn nhất, xa nhất các điểm gần nhất của mỗi lớp",
    [(r"Chọn đường đi qua trung bình cộng của mọi điểm dữ liệu của hai nhóm rồi chia đều hai bên", r"SVM không dựa vào trung bình của toàn bộ dữ liệu mà dựa vào các điểm sát ranh giới (support vector)."),
     (r"Chọn đường chứa nhiều điểm dữ liệu nhất nằm ngay trên nó để giảm số điểm bị phân loại sai", r"Mục tiêu là tối đa hóa khoảng cách (margin), không phải số điểm nằm trên đường."),
     (r"Chọn đường song song với trục của đặc trưng đầu tiên rồi dịch dần cho đến khi hết lỗi", r"Hướng của đường phân tách được học từ dữ liệu, không cố định theo trục.")],
    r"Với dữ liệu tách được, có vô số đường phân tách. SVM chọn siêu phẳng cách đều và xa nhất các điểm gần nhất của hai lớp (support vectors); margin lớn thường giúp mô hình khái quát hóa tốt hơn.",
    HI, 'Machine Learning: SVM'))

# 04 Naive Bayes (HI)
M3.append(mcq(
    'e3-m3-04',
    r"Một hệ thống phân loại ghi chú bệnh án bằng Naive Bayes dựa trên tần suất xuất hiện của từ. Giả định 'naive' (ngây thơ) của thuật toán này là gì?",
    r"Các đặc trưng độc lập có điều kiện với nhau khi đã biết nhãn của lớp",
    [(r"Mọi đặc trưng đều phân phối chuẩn với cùng một phương sai", r"Không bắt buộc; chỉ một biến thể (Gaussian Naive Bayes) mới giả định phân phối chuẩn."),
     (r"Mọi lớp đều có xác suất tiên nghiệm (prior) bằng nhau", r"Prior được ước lượng từ dữ liệu và có thể khác nhau giữa các lớp."),
     (r"Dữ liệu huấn luyện hoàn toàn không có nhiễu hay giá trị thiếu", r"Đây không phải giả định đặc trưng của Naive Bayes.")],
    r"Naive Bayes dùng định lý Bayes và giả định các đặc trưng độc lập có điều kiện theo nhãn, nên $P(x_1,\dots,x_n\mid y)=\prod_i P(x_i\mid y)$. Giả định này hiếm khi đúng hoàn toàn nhưng giúp thuật toán đơn giản, nhanh và thường vẫn hiệu quả với văn bản.",
    HI, 'Machine Learning: Naive Bayes'))

# 05 PCA (HI)
M3.append(mcq(
    'e3-m3-05',
    r"Bộ dữ liệu xét nghiệm có $50$ đặc trưng tương quan mạnh với nhau và chưa có nhãn. PCA (Principal Component Analysis) có thể được dùng để làm gì?",
    r"Giảm số chiều của dữ liệu nhưng vẫn giữ lại phần lớn phương sai",
    [(r"Dự đoán nhãn bệnh bằng cách học từ các nhãn đã được gán sẵn trong dữ liệu", r"PCA là kỹ thuật không giám sát và không dùng nhãn."),
     (r"Chọn ra $5$ cột gốc có giá trị lớn nhất rồi xóa $45$ cột còn lại khỏi dữ liệu", r"PCA tạo các thành phần mới là tổ hợp tuyến tính của các cột gốc, không đơn thuần là chọn cột."),
     (r"Tăng số chiều của dữ liệu để các nhóm dễ tách tuyến tính hơn sau khi biến đổi", r"PCA dùng để giảm chiều chứ không làm tăng số chiều.")],
    r"PCA tìm các hướng (thành phần chính) có phương sai lớn nhất và chiếu dữ liệu lên một số ít hướng đó, giúp giảm chiều, giảm dư thừa do tương quan và hỗ trợ trực quan hóa.",
    HI, 'Machine Learning: PCA'))

# 06 MLP parameters (VD)
n_in, h1, h2, n_out = 8, 5, 3, 1
total = (n_in * h1 + h1) + (h1 * h2 + h2) + (h2 * n_out + n_out)
assert total == 67 and n_in * h1 + h1 * h2 + h2 * n_out == 58 and n_in + h1 + h2 + n_out == 17 and n_in * h1 + h1 == 45
M3.append(mcq(
    'e3-m3-06',
    r"Một MLP chẩn đoán có $8$ đặc trưng đầu vào, hidden layer thứ nhất gồm $5$ neuron, hidden layer thứ hai gồm $3$ neuron và $1$ neuron đầu ra. Các lớp là Fully Connected và có bias. Tổng số parameters (weights và biases) là bao nhiêu?",
    r"$67$",
    [(r"$58$", r"$58$ chỉ gồm các weights ($40+15+3$), chưa tính $9$ bias."),
     (r"$17$", r"$17$ là tổng số neuron (kể cả đầu vào), không phải số parameters."),
     (r"$45$", r"$45=8\cdot5+5$ chỉ là parameters của lớp ẩn thứ nhất, thiếu hai lớp còn lại.")],
    r"Mỗi lớp có $(\text{số đầu vào}\times\text{số neuron})+\text{số neuron}$ parameters. Lớp 1: $8\cdot5+5=45$. Lớp 2: $5\cdot3+3=18$. Lớp đầu ra: $3\cdot1+1=4$. Tổng: $45+18+4=67$.",
    VD, 'Neural Network: Parameters (Weight, Bias)'))

# 07 non-linearity (HI)
M3.append(mcq(
    'e3-m3-07',
    r"Nếu một MLP nhiều lớp chỉ dùng activation tuyến tính (Linear) ở mọi lớp ẩn, điều gì xảy ra?",
    r"Toàn mạng chỉ tương đương một phép biến đổi tuyến tính duy nhất",
    [(r"Mạng vẫn học được ranh giới phi tuyến miễn là có đủ nhiều lớp chồng lên nhau", r"Hợp của các phép biến đổi tuyến tính vẫn là một phép biến đổi tuyến tính, dù thêm bao nhiêu lớp."),
     (r"Mạng không thể huấn luyện được vì không thể tính gradient cho các lớp tuyến tính", r"Gradient của hàm tuyến tính tính được bình thường."),
     (r"Đầu ra của mạng luôn bị giới hạn trong khoảng từ $0$ đến $1$ ở mọi mẫu dữ liệu", r"Activation tuyến tính không giới hạn đầu ra trong khoảng $[0,1]$.")],
    r"Tích của các ma trận trọng số vẫn là một ma trận, nên nhiều lớp tuyến tính chồng lên nhau chỉ tương đương một lớp tuyến tính. Activation phi tuyến (ReLU, Tanh...) giúp mạng biểu diễn được các quan hệ phức tạp.",
    HI, 'Neural Network: Non-linearity'))

# 08 Dying ReLU (HI)
M3.append(mcq(
    'e3-m3-08',
    r"Một neuron dùng ReLU luôn nhận đầu vào âm với mọi mẫu dữ liệu, nên đầu ra luôn bằng $0$, gradient bằng $0$ và neuron không còn được cập nhật. Hiện tượng này gọi là gì?",
    r"Dying ReLU",
    [(r"Vanishing Gradient", r"Vanishing Gradient là gradient nhỏ dần qua nhiều lớp (thường với Sigmoid/Tanh), không phải một neuron ReLU bị kẹt ở $0$."),
     (r"Overfitting", r"Overfitting là mô hình khớp quá mức với tập huấn luyện, không liên quan đến việc neuron ngừng cập nhật."),
     (r"Data Leakage", r"Data Leakage là rò rỉ thông tin từ tập kiểm tra vào quá trình huấn luyện.")],
    r"ReLU$(x)=\max(0,x)$ có gradient $0$ khi $x<0$. Nếu một neuron bị đẩy vào vùng âm với mọi dữ liệu, gradient bằng $0$ nên nó không thể phục hồi; đây là hiện tượng Dying ReLU.",
    HI, 'Activation Function: Dying ReLU'))

# 09 Categorical CE (VD)
M3.append(mcq(
    'e3-m3-09',
    r"Một mô hình phân loại ảnh da liễu thành $3$ lớp loại trừ nhau (lành tính, nghi ngờ, ác tính) và đầu ra qua Softmax. Loss function nào phù hợp nhất?",
    r"Categorical Cross-entropy",
    [(r"Binary Cross-entropy với một neuron đầu ra Sigmoid", r"Cấu hình này chỉ dành cho bài toán nhị phân, không biểu diễn được $3$ lớp loại trừ nhau."),
     (r"Mean Squared Error (MSE) với nhãn mã hóa thành số $0,1,2$", r"MSE là loss của Regression và coi nhãn như đại lượng có thứ tự, không phù hợp cho phân loại nhiều lớp."),
     (r"Mean Absolute Error (MAE) trên xác suất dự đoán", r"MAE cũng là loss của Regression, không đo trực tiếp sai lệch giữa hai phân phối xác suất như cross-entropy.")],
    r"Softmax cho ra phân phối xác suất trên $K$ lớp loại trừ nhau; loss chuẩn đi cùng là Categorical Cross-entropy $L=-\sum_k y_k\log \hat y_k$ với nhãn one-hot.",
    VD, 'Loss Function: Categorical Cross-entropy'))

# 10 Batch Normalization (NB)
M3.append(mcq(
    'e3-m3-10',
    r"Batch Normalization thường được dùng để làm gì khi huấn luyện mạng nơ-ron?",
    r"Chuẩn hóa đầu ra của một lớp theo mini-batch để huấn luyện ổn định hơn",
    [(r"Chia tập dữ liệu thành nhiều batch có kích thước bằng nhau trước khi huấn luyện", r"Việc chia dữ liệu thành batch là bước chuẩn bị dữ liệu, không phải Batch Normalization."),
     (r"Tắt ngẫu nhiên một phần neuron trong mỗi bước huấn luyện để tránh phụ thuộc", r"Đó là Dropout."),
     (r"Tăng số lượng mẫu huấn luyện bằng cách xoay, lật hoặc cắt ảnh gốc", r"Đó là Data Augmentation.")],
    r"Batch Normalization chuẩn hóa các giá trị trong một mini-batch về trung bình xấp xỉ $0$ và phương sai xấp xỉ $1$ (kèm tham số học được), giúp gradient ổn định và thường cho phép dùng learning rate lớn hơn.",
    NB, 'Training: Batch Normalization'))

# 11 Specificity (VD)
TP, FN, FP, TN = 40, 10, 30, 920
spec = TN / (TN + FP)
rec = TP / (TP + FN)
prec = TP / (TP + FP)
acc = (TP + TN) / (TP + TN + FP + FN)
assert round(spec * 100, 2) == 96.84 and rec == 0.8 and round(prec * 100, 2) == 57.14 and acc == 0.96
M3.append(mcq(
    'e3-m3-11',
    r"Một mô hình sàng lọc bệnh cho Confusion Matrix: TP $=40$, FN $=10$, FP $=30$, TN $=920$. Specificity của mô hình là bao nhiêu?",
    r"Khoảng $96{,}84\%$",
    [(r"$80{,}00\%$", r"$80\%=40/(40+10)$ là Recall (độ nhạy), không phải Specificity."),
     (r"Khoảng $57{,}14\%$", r"$57{,}14\%=40/(40+30)$ là Precision."),
     (r"$96{,}00\%$", r"$96\%=(40+920)/1000$ là Accuracy.")],
    r"Specificity $=\dfrac{TN}{TN+FP}=\dfrac{920}{920+30}=\dfrac{920}{950}\approx0{,}9684$. Chỉ số này cho biết tỷ lệ người không bệnh được xác định đúng là âm tính.",
    VD, 'Evaluation Metrics: Specificity, Confusion Matrix'))

# 12 Accuracy trap (NB)
M3.append(mcq(
    'e3-m3-12',
    r"Tỷ lệ người mắc một bệnh hiếm là $1\%$. Một mô hình sàng lọc luôn dự đoán 'khỏe mạnh' cho mọi người. Nhận định nào đúng?",
    r"Accuracy đạt $99\%$ nhưng Recall của lớp bệnh bằng $0$ nên không phát hiện được ai",
    [(r"Accuracy $99\%$ chứng tỏ mô hình rất tốt vì chỉ sai rất ít", r"Với dữ liệu mất cân bằng, Accuracy cao có thể chỉ do mô hình đoán theo lớp đa số."),
     (r"Precision của lớp bệnh bằng $100\%$ vì mô hình không bao giờ dự đoán nhầm người khỏe là bệnh", r"Mô hình không dự đoán trường hợp bệnh nào nên Precision của lớp bệnh không xác định được, và không thể kết luận mô hình tốt."),
     (r"Recall của lớp bệnh bằng $99\%$ vì mô hình đúng với $99\%$ số người", r"Recall chỉ tính trên số người thực sự mắc bệnh, và mô hình bỏ sót tất cả.")],
    r"Mô hình đúng với $99\%$ người khỏe nên Accuracy $=99\%$. Nhưng nó bỏ sót toàn bộ người bệnh nên Recall $=0/(\text{số người bệnh})=0$. Với dữ liệu mất cân bằng cần xem Recall, Precision, F1.",
    NB, 'Evaluation Metrics: Accuracy limitation, Imbalanced Dataset'))

# 13 Conv output size (VD)
inp, ker, stride, pad = 28, 5, 2, 1
out = (inp + 2 * pad - ker) // stride + 1
assert out == 13 and (inp + 2 * pad - ker) / stride == 12.5 and (inp - ker + 1) == 24
M3.append(mcq(
    'e3-m3-13',
    r"Một ảnh X-quang đầu vào cỡ $28\times28$ đi qua một lớp Convolution với kernel $5\times5$, stride $=2$, padding $=1$. Feature Map đầu ra có cỡ bao nhiêu?",
    r"$13\times13$",
    [(r"$12\times12$", r"Đã làm tròn xuống $12{,}5$ nhưng quên cộng $1$ ở cuối công thức."),
     (r"$14\times14$", r"Đã làm tròn lên khi chia; công thức dùng phép làm tròn xuống (floor)."),
     (r"$24\times24$", r"Đã bỏ qua stride và padding ($28-5+1=24$ chỉ đúng khi stride $=1$, padding $=0$).")],
    r"Cỡ đầu ra mỗi chiều: $\left\lfloor\dfrac{W+2P-K}{S}\right\rfloor+1=\left\lfloor\dfrac{28+2-5}{2}\right\rfloor+1=\lfloor12{,}5\rfloor+1=13$.",
    VD, 'CNN: Convolution output size, Stride, Padding'))

# 14 Encoder vs Decoder (NB)
M3.append(mcq(
    'e3-m3-14',
    r"Trong kiến trúc Transformer, vai trò chính của Encoder và Decoder là gì?",
    r"Encoder biến chuỗi đầu vào thành biểu diễn ngữ cảnh; Decoder sinh chuỗi đầu ra từng bước",
    [(r"Encoder sinh chuỗi đầu ra từng token; Decoder nén toàn bộ chuỗi đầu vào thành một vector", r"Vai trò bị đảo ngược: nén và hiểu đầu vào là việc của Encoder."),
     (r"Encoder chỉ lưu trọng số của mô hình; Decoder chỉ lưu lại dữ liệu huấn luyện đã dùng", r"Cả hai đều là các khối tính toán có trọng số học được, không phải nơi lưu trữ."),
     (r"Hai khối này chỉ được thiết kế cho xử lý ảnh nên không áp dụng được cho văn bản", r"Transformer ban đầu được thiết kế cho văn bản (dịch máy), sau đó mở rộng sang nhiều dạng dữ liệu.")],
    r"Encoder đọc toàn bộ chuỗi đầu vào bằng self-attention để tạo biểu diễn ngữ cảnh. Decoder sinh từng token đầu ra, dùng cross-attention để nhìn vào biểu diễn của Encoder và các token đã sinh trước đó.",
    NB, 'Transformer: Encoder, Decoder'))

# 15 LoRA (HI)
M3.append(mcq(
    'e3-m3-15',
    r"So với Full Fine-tuning, LoRA (một kỹ thuật Parameter-Efficient Fine-tuning) khác ở điểm nào?",
    r"Đóng băng trọng số gốc, chỉ huấn luyện thêm một số ít tham số bổ sung (ma trận hạng thấp)",
    [(r"Vẫn cập nhật toàn bộ tham số của mô hình nhưng chỉ cần dùng ít dữ liệu huấn luyện hơn so với trước đây", r"Đó vẫn là Full Fine-tuning; điểm đặc trưng của LoRA là không cập nhật toàn bộ tham số."),
     (r"Không huấn luyện gì mà chỉ viết lại prompt để mô hình trả lời theo phong cách mong muốn", r"Đó là Prompt Engineering, không thay đổi tham số mô hình."),
     (r"Xóa bớt các lớp và neuron ít quan trọng để mô hình nhỏ hơn rồi huấn luyện lại", r"Việc cắt bỏ thành phần của mô hình là pruning, một kỹ thuật khác.")],
    r"LoRA đóng băng trọng số của mô hình tiền huấn luyện và thêm các ma trận hạng thấp nhỏ để học phần điều chỉnh. Nhờ ít tham số cần huấn luyện nên tiết kiệm bộ nhớ và chi phí so với Full Fine-tuning.",
    HI, 'LLM: LoRA, PEFT'))

# 16 Data labeling (NB)
M3.append(mcq(
    'e3-m3-16',
    r"Một bệnh viện thuê nhiều người gán nhãn ảnh X-quang, nhưng các nhãn thường mâu thuẫn nhau. Điều này ảnh hưởng thế nào đến mô hình và nên xử lý ra sao?",
    r"Nhãn nhiễu làm mô hình học sai; cần hướng dẫn gán nhãn rõ ràng và kiểm tra chéo",
    [(r"Không ảnh hưởng vì mô hình sâu có khả năng tự sửa các nhãn sai trong lúc huấn luyện", r"Mô hình học theo nhãn được cung cấp nên nhãn sai làm giảm chất lượng; nó không tự sửa được mọi lỗi."),
     (r"Chỉ làm huấn luyện chậm hơn chứ không ảnh hưởng đến độ chính xác của mô hình", r"Nhãn nhiễu có thể làm mô hình học sai và giảm độ chính xác."),
     (r"Nên tăng learning rate để mô hình bỏ qua các nhãn sai trong quá trình học", r"Learning rate không giúp phân biệt nhãn đúng với nhãn sai.")],
    r"Chất lượng nhãn (Data Labeling) quyết định trần chất lượng của mô hình học có giám sát: 'garbage in, garbage out'. Hướng dẫn gán nhãn thống nhất, đo mức đồng thuận giữa người gán nhãn và rà soát nhãn khó giúp cải thiện dữ liệu.",
    NB, 'AI Product: Data Labeling'))


# ============================ MODULE 4: LOGIC, ĐẠO ĐỨC, HÀNH VI ============================
M4 = []

# --- L1 sequence (NB)
s1 = [4, 9, 19, 39]
nxt = s1[-1] * 2 + 1
assert all(s1[i + 1] == s1[i] * 2 + 1 for i in range(3)) and nxt == 79
assert s1[-1] * 2 == 78 and s1[-1] + 30 == 69 and s1[-1] + 20 == 59
M4.append(mcq(
    'e3-m4-01',
    r"Số tiền dư nợ qua các kỳ: $4,\ 9,\ 19,\ 39,\ ?$. Số tiếp theo là bao nhiêu?",
    r"$79$",
    [(r"$78$", r"Chỉ nhân đôi ($39\cdot2$) mà quên cộng thêm $1$ như các bước trước."),
     (r"$69$", r"Chênh lệch giữa các số là $5,10,20$ (gấp đôi), không tăng đều $10$ mỗi lần."),
     (r"$59$", r"Chênh lệch tiếp theo là $40$ (gấp đôi $20$), không giữ nguyên $20$.")],
    r"Quy luật: số sau $=2\times$ số trước $+1$ ($4\to9\to19\to39$). Vậy $39\times2+1=79$. Cách khác: chênh lệch $5,10,20,40$ nên $39+40=79$.",
    NB, 'Logic: Sequence'))

# --- L2 sequence (HI)
s2 = [5, 8, 13, 20, 29]
d = [s2[i + 1] - s2[i] for i in range(4)]
assert d == [3, 5, 7, 9] and s2[-1] + 11 == 40 and s2[-1] + 9 == 38 and s2[-1] + 10 == 39 and s2[-1] + 13 == 42
M4.append(mcq(
    'e3-m4-02',
    r"Điểm rủi ro của một chuỗi giao dịch tăng theo dãy: $5,\ 8,\ 13,\ 20,\ 29,\ ?$. Số tiếp theo là bao nhiêu?",
    r"$40$",
    [(r"$38$", r"Chênh lệch tăng dần $3,5,7,9$ nên bước tiếp theo là $11$, không giữ nguyên $9$."),
     (r"$39$", r"Chênh lệch đang tăng đều $2$ mỗi bước, không tăng thêm $1$."),
     (r"$42$", r"Chênh lệch tiếp theo là $11$ chứ không phải $13$; đã bỏ qua một số lẻ.")],
    r"Hiệu liên tiếp là $3,5,7,9$ (các số lẻ liên tiếp), nên hiệu tiếp theo là $11$ và số cần tìm là $29+11=40$. (Dãy cũng có dạng $n^2+4$.)",
    HI, 'Logic: Pattern'))

# --- L3 AND/OR/NOT (NB)


def approved(income_ok, bad_debt, guarantor):
    return (income_ok and not bad_debt) or guarantor


profiles = {
    'p1': (True, False, False),
    'p2': (True, True, False),
    'p3': (False, True, True),
    'p4': (False, False, True),
}
res = {k: approved(*v) for k, v in profiles.items()}
assert res == {'p1': True, 'p2': False, 'p3': True, 'p4': True}
M4.append(mcq(
    'e3-m4-03',
    r"Quy tắc duyệt vay tự động: **(thu nhập đạt yêu cầu VÀ KHÔNG có nợ xấu) HOẶC có người bảo lãnh**. Hồ sơ nào dưới đây KHÔNG được duyệt tự động?",
    r"Thu nhập đạt, có nợ xấu, không có người bảo lãnh",
    [(r"Thu nhập đạt, không có nợ xấu, không có người bảo lãnh", r"Thỏa vế đầu (thu nhập đạt VÀ không có nợ xấu) nên được duyệt."),
     (r"Thu nhập không đạt, có nợ xấu, có người bảo lãnh", r"Thỏa vế sau (có người bảo lãnh); phép HOẶC chỉ cần một vế đúng."),
     (r"Thu nhập không đạt, không có nợ xấu, có người bảo lãnh", r"Có người bảo lãnh nên vế sau đúng; hồ sơ được duyệt.")],
    r"Hồ sơ này có vế đầu sai (có nợ xấu nên NOT nợ xấu sai) và vế sau sai (không có người bảo lãnh), nên cả biểu thức HOẶC sai. Ba hồ sơ còn lại đều có ít nhất một vế đúng.",
    NB, 'Logic: AND, OR, NOT'))

# --- L4 necessary vs sufficient (HI)
M4.append(mcq(
    'e3-m4-04',
    r"Quy định: một khoản vay chỉ được duyệt nếu hồ sơ có CCCD hợp lệ VÀ điểm tín dụng đạt ngưỡng. Phát biểu nào đúng?",
    r"Có CCCD hợp lệ là điều kiện cần nhưng chưa đủ để khoản vay được duyệt",
    [(r"Có CCCD hợp lệ là điều kiện đủ để khoản vay được duyệt", r"Vẫn cần thêm điều kiện điểm tín dụng đạt ngưỡng, nên chưa đủ."),
     (r"Điểm tín dụng đạt ngưỡng một mình là điều kiện đủ để được duyệt", r"Thiếu CCCD hợp lệ thì vẫn không được duyệt, nên chưa đủ."),
     (r"Không có CCCD hợp lệ vẫn có thể được duyệt nếu điểm tín dụng rất cao", r"CCCD hợp lệ là điều kiện bắt buộc (điều kiện cần) theo quy định.")],
    r"Điều kiện cần: thiếu nó thì kết quả không thể xảy ra. Điều kiện đủ: có nó là chắc chắn xảy ra. CCCD hợp lệ là bắt buộc (cần) nhưng phải kèm điểm tín dụng đạt ngưỡng mới được duyệt, nên chưa đủ.",
    HI, 'Logic: Necessary and Sufficient Conditions'))

# --- L5 critical thinking (HI)
M4.append(mcq(
    'e3-m4-05',
    r"Báo cáo nội bộ cho biết: 'Sau khi triển khai mô hình phát hiện gian lận, số vụ gian lận giảm $30\%$, vậy mô hình rất hiệu quả.' Bước nào nên làm trước tiên để đánh giá kết luận này?",
    r"Kiểm tra yếu tố khác thay đổi cùng lúc (mùa vụ, chính sách) và so với nhóm đối chứng",
    [(r"Chấp nhận kết luận ngay vì con số giảm $30\%$ là bằng chứng đủ rõ ràng và dễ hiểu", r"Hai sự việc xảy ra liên tiếp chưa chứng minh quan hệ nhân quả."),
     (r"Yêu cầu bổ sung thêm nhiều mô hình khác vào hệ thống để kết quả chắc chắn hơn", r"Thêm mô hình không trả lời được câu hỏi liệu mức giảm có do mô hình hay không."),
     (r"Chỉ đối chiếu với ý kiến của nhóm phát triển mô hình vì họ hiểu rõ hệ thống nhất", r"Ý kiến cá nhân, nhất là của người có lợi ích liên quan, không thay thế cho bằng chứng đối chứng.")],
    r"Tương quan theo thời gian chưa chứng minh nguyên nhân. Cần loại trừ các yếu tố gây nhiễu (confounder) và dùng nhóm đối chứng hoặc so sánh trước/sau trong cùng điều kiện để kết luận.",
    HI, 'Logic: Critical Thinking, Cause and Effect'))

# --- E1 bias (HI)
M4.append(mcq(
    'e3-m4-06',
    r"Mô hình chấm điểm tín dụng từ chối nhóm khách hàng ở một khu vực với tỷ lệ cao hơn hẳn nhóm khác dù thu nhập và lịch sử trả nợ tương đương. Nhận định và hướng xử lý nào hợp lý nhất?",
    r"Dữ liệu có thể mang thiên kiến hoặc đặc trưng đại diện cho khu vực; cần kiểm tra fairness",
    [(r"Đây là kết quả khách quan của thuật toán nên không cần kiểm tra thêm vì mô hình học từ dữ liệu thật", r"Mô hình học từ dữ liệu của con người nên có thể kế thừa và khuếch đại thiên kiến (AI Bias)."),
     (r"Chỉ cần tăng số epoch huấn luyện cho đến khi mức chênh lệch giữa hai nhóm khách hàng biến mất", r"Huấn luyện lâu hơn không loại bỏ thiên kiến nằm trong dữ liệu."),
     (r"Xóa cột khu vực khỏi dữ liệu là đủ để loại bỏ hoàn toàn thiên kiến trong mô hình", r"Các đặc trưng khác (địa chỉ, mã bưu chính, nghề nghiệp...) vẫn có thể đóng vai trò proxy cho khu vực.")],
    r"AI Bias có thể đến từ dữ liệu lịch sử thiên lệch, thiếu đại diện hoặc đặc trưng proxy. Cách xử lý gồm đo lường fairness theo nhóm, rà soát dữ liệu và đặc trưng, rồi điều chỉnh và theo dõi lại.",
    HI, 'AI Ethics: Bias, Fairness'))

# --- E2 explainability (NB)
M4.append(mcq(
    'e3-m4-07',
    r"Khái niệm Explainability (khả năng giải thích) của một hệ thống AI nói đến điều gì?",
    r"Khả năng giải thích để con người hiểu vì sao mô hình đưa ra một quyết định cụ thể",
    [(r"Tốc độ mô hình đưa ra dự đoán cho một yêu cầu mới của người dùng khi đang vận hành", r"Đó là độ trễ (latency), không phải khả năng giải thích."),
     (r"Việc mô hình đạt độ chính xác cao trên tập kiểm tra sau khi huấn luyện xong", r"Độ chính xác cao không cho biết mô hình quyết định dựa trên lý do gì."),
     (r"Việc mã hóa dữ liệu để người ngoài không thể đọc được nội dung dữ liệu gốc", r"Đó là bảo mật dữ liệu, không phải khả năng giải thích.")],
    r"Explainability giúp người dùng, bác sĩ hoặc cơ quan quản lý hiểu và kiểm tra lý do đằng sau quyết định của mô hình, đặc biệt quan trọng trong y tế và tài chính.",
    NB, 'AI Ethics: Explainability'))

# --- E3 transparency (NB)
M4.append(mcq(
    'e3-m4-08',
    r"Một ngân hàng dùng AI hỗ trợ xét duyệt hồ sơ vay. Hành động nào thể hiện nguyên tắc Transparency (minh bạch)?",
    r"Thông báo cho khách hàng AI có tham gia quyết định và giải thích các yếu tố chính",
    [(r"Giữ kín việc dùng AI để khách hàng không lo ngại và không đặt câu hỏi về quy trình", r"Che giấu việc dùng AI đi ngược nguyên tắc minh bạch."),
     (r"Chỉ công bố độ chính xác của mô hình trong nội bộ ngân hàng cho các bộ phận liên quan", r"Minh bạch cần hướng tới người chịu ảnh hưởng của quyết định, không chỉ nội bộ."),
     (r"Cho mọi nhân viên truy cập toàn bộ dữ liệu cá nhân của khách hàng để dễ kiểm tra", r"Việc này vi phạm nguyên tắc bảo mật dữ liệu cá nhân, không phải là minh bạch.")],
    r"Transparency nghĩa là cởi mở về việc AI được dùng ở đâu, dựa trên dữ liệu nào và ảnh hưởng thế nào đến quyết định, đồng thời vẫn bảo vệ dữ liệu cá nhân.",
    NB, 'AI Ethics: Transparency'))

# --- E4 responsibility (HI)
M4.append(mcq(
    'e3-m4-09',
    r"Một bác sĩ làm theo gợi ý của công cụ AI mà không kiểm chứng và dẫn đến chẩn đoán sai. Theo nguyên tắc sử dụng AI có trách nhiệm, nhận định nào phù hợp nhất?",
    r"Người dùng chuyên môn vẫn chịu trách nhiệm quyết định cuối và cần kiểm chứng gợi ý",
    [(r"Hoàn toàn thuộc về mô hình AI vì chính mô hình đã đưa ra gợi ý chẩn đoán đó", r"AI là công cụ hỗ trợ, không thể là chủ thể chịu trách nhiệm pháp lý và đạo đức."),
     (r"Hoàn toàn thuộc về người gán nhãn dữ liệu đã tham gia xây dựng tập huấn luyện", r"Việc kiểm chứng và quyết định cuối cùng vẫn thuộc về người dùng chuyên môn."),
     (r"Không ai phải chịu trách nhiệm vì sai sót này là lỗi nằm ở thuật toán của công cụ", r"Không thể bỏ trống trách nhiệm; cần có người hoặc tổ chức chịu trách nhiệm rõ ràng.")],
    r"AI chỉ hỗ trợ ra quyết định. Người dùng, đặc biệt trong lĩnh vực rủi ro cao như y tế, có trách nhiệm đánh giá gợi ý, đối chiếu với chuyên môn và chịu trách nhiệm về quyết định cuối cùng.",
    HI, 'AI Ethics: Responsibility'))

# --- E5 human-in-the-loop (HI)
M4.append(mcq(
    'e3-m4-10',
    r"Hệ thống phát hiện gian lận cho một giao dịch chuyển khoản lớn điểm rủi ro $0{,}55$ (vùng không chắc chắn). Thiết kế Human-in-the-loop hợp lý là gì?",
    r"Chuyển ca không chắc chắn, ảnh hưởng lớn cho nhân viên thẩm định rồi dùng kết quả cải thiện mô hình",
    [(r"Tự động chặn mọi giao dịch có điểm rủi ro trên $0{,}5$ ngay lập tức mà không cần con người xem xét lại", r"Bỏ qua con người ở ca không chắc chắn có thể chặn nhầm khách hàng hợp lệ."),
     (r"Tự động cho qua mọi giao dịch có điểm rủi ro dưới $0{,}6$ để không làm chậm trải nghiệm của khách hàng", r"Rủi ro bỏ sót gian lận lớn ở đúng ca cần cẩn trọng."),
     (r"Cho nhân viên kiểm tra thủ công toàn bộ giao dịch mỗi ngày thay cho việc dùng mô hình", r"Cách này không còn tận dụng mô hình và không khả thi khi khối lượng giao dịch lớn.")],
    r"Human-in-the-loop dùng con người ở những điểm quan trọng: ca không chắc chắn hoặc hậu quả lớn. Phản hồi của người thẩm định còn là dữ liệu quý để cải thiện mô hình.",
    HI, 'AI Ethics: Human-in-the-loop'))

# --- B1 feedback (NB)
M4.append(mcq(
    'e3-m4-11',
    r"Đồng nghiệp chỉ ra rằng notebook của bạn có lỗi khi chia dữ liệu train và test. Phản ứng phù hợp nhất là gì?",
    r"Cảm ơn, kiểm tra lại, sửa lỗi, chạy lại kết quả và thông báo cho nhóm",
    [(r"Giữ nguyên vì kết quả hiện tại trông đã đủ tốt và nhóm đang cần tiến độ", r"Kết quả tốt có thể do lỗi chia dữ liệu; không sửa là không trung thực với kết quả."),
     (r"Tranh luận ngay rằng đồng nghiệp chưa hiểu rõ cách chia dữ liệu của bạn", r"Phản ứng phòng thủ không kiểm tra lại khiến lỗi tồn tại và làm xấu không khí làm việc."),
     (r"Sửa lặng lẽ và không nhắc rằng các kết quả cũ trước đó có thể đã bị sai", r"Nhóm cần biết các kết quả đã chia sẻ trước đó có thể không đáng tin.")],
    r"Tiếp nhận phản hồi tốt nghĩa là kiểm chứng, sửa lỗi và minh bạch với nhóm, đặc biệt khi lỗi có thể ảnh hưởng đến kết luận đã công bố.",
    NB, 'Behavior: Receiving Feedback'))

# --- B2 missing info (HI)
M4.append(mcq(
    'e3-m4-12',
    r"Bạn được giao dự đoán khách hàng 'rời bỏ dịch vụ' nhưng đề bài chưa định nghĩa thế nào là 'rời bỏ', và hạn chót còn $2$ ngày. Bạn nên làm gì?",
    r"Hỏi người giao việc để làm rõ định nghĩa, tạm ghi lại giả định và làm trước phần độc lập",
    [(r"Tự chọn một định nghĩa bất kỳ cho 'rời bỏ' rồi làm tiếp và nộp bài mà không nói gì với ai cả", r"Giả định ngầm có thể làm sai mục tiêu và người nhận không biết để kiểm tra."),
     (r"Chờ đến khi nhận được định nghĩa đầy đủ mới bắt đầu bất kỳ phần việc nào của bài toán", r"Chờ đợi lãng phí thời gian khi nhiều phần việc vẫn làm trước được."),
     (r"Chuyển việc cho người khác vì đề bài chưa rõ và bạn không muốn chịu rủi ro làm sai", r"Né tránh không giải quyết được vấn đề và đẩy khó khăn cho người khác.")],
    r"Khi thiếu thông tin, nên chủ động làm rõ yêu cầu, ghi lại giả định để người khác kiểm tra, đồng thời vẫn tiến hành những phần không bị ảnh hưởng để đảm bảo tiến độ.",
    HI, 'Behavior: Missing Information'))

# --- B3 honesty (NB)
M4.append(mcq(
    'e3-m4-13',
    r"Sau nhiều lần thử, mô hình của bạn chỉ đạt Recall $0{,}62$, thấp hơn mục tiêu $0{,}80$ của nhóm, và sắp đến hạn nộp báo cáo. Cách xử lý trung thực nhất là gì?",
    r"Báo cáo đúng Recall $0{,}62$ trên tập test, nêu rõ hạn chế và hướng cải thiện tiếp theo",
    [(r"Chọn riêng một tập con của tập test cho kết quả tốt hơn để đạt mục tiêu", r"Chọn dữ liệu có lợi để báo cáo là cherry-picking, làm sai lệch kết quả."),
     (r"Báo cáo kết quả trên tập train vì cao hơn và không nhắc tập test", r"Kết quả trên tập train không phản ánh khả năng khái quát hóa."),
     (r"Bỏ chỉ số Recall khỏi báo cáo và chỉ nêu các chỉ số đẹp hơn", r"Che giấu chỉ số quan trọng khiến người đọc đánh giá sai mô hình.")],
    r"Trung thực trong nghiên cứu nghĩa là báo cáo đầy đủ và đúng kết quả, kể cả khi chưa đạt kỳ vọng, kèm giới hạn và kế hoạch cải thiện.",
    NB, 'Behavior: Research Honesty'))

# --- B4 learning (NB)
M4.append(mcq(
    'e3-m4-14',
    r"Lần đầu dùng pandas, bạn gặp lỗi `ValueError` mà chưa hiểu nguyên nhân. Cách học hiệu quả nhất là gì?",
    r"Đọc kỹ thông báo lỗi, tra tài liệu, tái hiện lỗi trên ví dụ nhỏ rồi mới hỏi nếu vẫn kẹt",
    [(r"Sao chép mã từ bất kỳ nguồn nào cho đến khi hết lỗi mà không tìm hiểu", r"Hết lỗi không có nghĩa là hiểu; lần sau bạn sẽ gặp lại vấn đề tương tự."),
     (r"Chờ người khác giải thích mà không tự thử trước", r"Tự thử trước giúp hiểu sâu hơn và tôn trọng thời gian của người hỗ trợ."),
     (r"Bỏ pandas và tự viết lại bằng vòng lặp thuần Python cho xong", r"Né tránh công cụ thay vì học cách dùng sẽ hạn chế khả năng của bạn về lâu dài.")],
    r"Thông báo lỗi chứa nhiều gợi ý. Đọc lỗi, tra tài liệu và thu nhỏ vấn đề trên ví dụ nhỏ là cách học chủ động; khi vẫn kẹt, hỏi kèm mô tả những gì đã thử.",
    NB, 'Behavior: Learning'))

# --- B5 data-driven decision (VD)
ra, pa, rb, pb = 0.85, 0.40, 0.70, 0.80
f1a, f1b = 2 * pa * ra / (pa + ra), 2 * pb * rb / (pb + rb)
assert round(f1a, 2) == 0.54 and round(f1b, 2) == 0.75 and f1b > f1a and ra > rb
M4.append(mcq(
    'e3-m4-15',
    rf"Nhóm cần chọn mô hình sàng lọc sơ bộ. Mô hình A: Recall $={vn(ra)}$, Precision $={vn(pa)}$. Mô hình B: Recall $={vn(rb)}$, Precision $={vn(pb)}$. Bỏ sót người bệnh gây hậu quả nặng, còn kiểm tra lần hai các ca bị báo nhầm thì rẻ. Quyết định nào dựa trên dữ liệu và bối cảnh hợp lý nhất?",
    r"Chọn A vì Recall cao hơn giúp giảm bỏ sót; ca báo nhầm sẽ được loại bằng kiểm tra lần hai",
    [(rf"Chọn B vì F1-score của B ({vn(f1b)}) cao hơn A ({vn(f1a)})", r"F1 coi Precision và Recall quan trọng như nhau, trong khi bài toán này ưu tiên giảm bỏ sót (Recall)."),
     (r"Chọn B vì Precision cao hơn nên có ít ca báo nhầm hơn và tiết kiệm chi phí kiểm tra", r"Báo nhầm có chi phí thấp, còn bỏ sót có hậu quả nặng, nên Precision không phải ưu tiên hàng đầu."),
     (r"Chọn theo ý kiến của thành viên nhiều kinh nghiệm nhất trong nhóm, không cần dùng số liệu", r"Kinh nghiệm hữu ích nhưng quyết định cần dựa trên số liệu và mục tiêu bài toán.")],
    rf"Với sàng lọc, chi phí bỏ sót lớn hơn nhiều so với chi phí báo nhầm, nên ưu tiên Recall: A có Recall ${vn(ra)}$ so với ${vn(rb)}$ của B. Precision thấp của A được bù bằng bước kiểm tra lần hai rẻ. F1 của B ({vn(f1b)}) cao hơn nhưng không phản ánh sự bất đối xứng của chi phí.",
    VD, 'Behavior: Data-driven Decision'))


if __name__ == "__main__":
    verify(3, M1, M2, M3, M4)
    # Thống kê phụ: độ dài đáp án đúng so với các phương án nhiễu
    allq = M1 + M3 + M4
    longest = sum(1 for q in allq if len(q['correct']) > max(len(w[0]) for w in q['wrong']))
    print(f'Đáp án đúng dài nhất: {longest}/{len(allq)} câu')
