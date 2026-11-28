"""ĐỀ THI THỬ SỐ 1 — ngữ cảnh: nhận diện ảnh, email/tin nhắn, điểm học sinh, giá nhà."""
import math
import numpy as np
from lib import mcq, coding, verify

NB, H, VD = 'nhận biết', 'hiểu', 'vận dụng'


def bm(M):
    """ma trận numpy -> LaTeX bmatrix (inline)."""
    rows = [' & '.join(str(int(x)) if float(x).is_integer() else str(x) for x in r) for r in np.asarray(M)]
    return r'\begin{bmatrix}' + r' \\ '.join(rows) + r'\end{bmatrix}'


# =====================================================================================
# MODULE 1 — TOÁN VÀ TƯ DUY ĐỊNH LƯỢNG (14)
# =====================================================================================
M1 = []

# 1. shape
M1.append(mcq(
    'e1-m1-01',
    r"Một bảng dữ liệu giá nhà gồm 5 ngôi nhà (mỗi nhà là một hàng) và 3 đặc trưng: diện tích, số phòng ngủ, tuổi nhà (mỗi đặc trưng là một cột). Bảng được lưu thành ma trận $X$. Shape của $X$ là gì?",
    "(5, 3)",
    [("(3, 5)", "Đây là shape khi đảo vai trò hàng và cột; quy ước phổ biến là mỗi hàng là một mẫu."),
     ("(15,)", "15 là tổng số phần tử của ma trận, không phải shape."),
     ("(5,)", "Shape này chỉ mô tả vector 1 chiều có 5 phần tử, thiếu số cột.")],
    r"Shape được viết dưới dạng (số hàng, số cột). Có 5 nhà nên 5 hàng, 3 đặc trưng nên 3 cột, vậy $X$ có shape $(5, 3)$ và chứa $5 \times 3 = 15$ phần tử.",
    NB, 'Linear Algebra: shape'))

# 2. cộng ma trận
A2 = np.array([[2, 5], [1, 3]]); B2 = np.array([[4, 0], [-2, 6]])
S2 = A2 + B2
assert S2.tolist() == [[6, 5], [-1, 9]]
W2c = np.array([[6, 5], [3, 9]])
M1.append(mcq(
    'e1-m1-02',
    r"Cho hai ma trận $A = " + bm(A2) + r"$ và $B = " + bm(B2) + r"$. Ma trận $A + B$ là:",
    "$" + bm(S2) + "$",
    [("$" + bm(A2 * B2) + "$", "Đây là kết quả nhân từng phần tử (element-wise), không phải phép cộng."),
     ("$" + bm(A2 - B2) + "$", "Đây là kết quả của $A - B$."),
     ("$" + bm(W2c) + "$", r"Phần tử hàng 2, cột 1 bị tính sai: $1 + (-2) = -1$ chứ không phải $3$.")],
    r"Cộng hai ma trận cùng kích thước là cộng các phần tử cùng vị trí: $2+4=6$, $5+0=5$, $1+(-2)=-1$, $3+6=9$.",
    NB, 'Linear Algebra: cộng ma trận'))

# 3. nhân ma trận 2x2
A3 = np.array([[2, 1], [0, 3]]); B3 = np.array([[1, 4], [2, -1]])
P3 = A3 @ B3
assert P3.tolist() == [[4, 7], [6, -3]]
BA3 = B3 @ A3
assert BA3.tolist() == [[2, 13], [4, -1]]
W3 = P3.copy(); W3[1, 1] = 3
M1.append(mcq(
    'e1-m1-03',
    r"Cho $A = " + bm(A3) + r"$ và $B = " + bm(B3) + r"$. Tích ma trận $AB$ bằng:",
    "$" + bm(P3) + "$",
    [("$" + bm(A3 * B3) + "$", "Đây là phép nhân từng phần tử (Hadamard), không phải nhân ma trận."),
     ("$" + bm(BA3) + "$", "Đây là $BA$; nhân ma trận không có tính giao hoán nên $AB \\neq BA$."),
     ("$" + bm(W3) + "$", r"Phần tử hàng 2, cột 2 là $0\cdot4 + 3\cdot(-1) = -3$; đáp án này sai dấu.")],
    r"Phần tử $(i,j)$ của $AB$ là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$. "
    r"$(AB)_{11} = 2\cdot1 + 1\cdot2 = 4$; $(AB)_{12} = 2\cdot4 + 1\cdot(-1) = 7$; $(AB)_{21} = 0\cdot1 + 3\cdot2 = 6$; $(AB)_{22} = 0\cdot4 + 3\cdot(-1) = -3$. "
    r"Vậy $AB = " + bm(P3) + r"$.",
    VD, 'Linear Algebra: nhân ma trận'))

# 4. dot product + bias
w4 = np.array([0.5, -1, 2]); x4 = np.array([4, 3, 1.5]); b4 = 1
z4 = float(w4 @ x4 + b4)
assert z4 == 3.0 and float(w4 @ x4) == 2.0
M1.append(mcq(
    'e1-m1-04',
    r"Một mô hình tuyến tính dự đoán điểm thi theo công thức $z = \mathbf{w}\cdot\mathbf{x} + b$ với $\mathbf{w} = [0.5,\ -1,\ 2]$, $\mathbf{x} = [4,\ 3,\ 1.5]$ và $b = 1$. Giá trị $z$ là:",
    "3",
    [("2", "Đây mới chỉ là tích vô hướng $\\mathbf{w}\\cdot\\mathbf{x}$, chưa cộng bias $b = 1$."),
     ("9", r"Kết quả này có được khi bỏ dấu âm của $-1\cdot3$ (tính $+3$ thay vì $-3$) rồi cộng bias."),
     ("11", r"Đây là $\sum w_i + \sum x_i + b$ (cộng tất cả phần tử thay vì nhân tương ứng rồi cộng).")],
    r"Tích vô hướng: $\mathbf{w}\cdot\mathbf{x} = 0.5\cdot4 + (-1)\cdot3 + 2\cdot1.5 = 2 - 3 + 3 = 2$. Cộng bias: $z = 2 + 1 = 3$.",
    VD, 'Linear Algebra: dot product'))

# 5. shape của X^T X
M1.append(mcq(
    'e1-m1-05',
    r"Ma trận $X$ có shape $(100, 4)$ (100 mẫu, 4 đặc trưng). Tích $X^\top X$ có shape là:",
    "(4, 4)",
    [("(100, 100)", r"Đây là shape của $X X^\top$, không phải $X^\top X$."),
     ("(4, 100)", r"Đây chỉ là shape của $X^\top$, chưa nhân với $X$."),
     ("(100, 4)", "Đây là shape của $X$ ban đầu, phép nhân đã làm thay đổi kích thước.")],
    r"Chuyển vị đổi shape $(100,4)$ thành $(4,100)$. Nhân $(4,100)$ với $(100,4)$: số cột của ma trận trước (100) khớp số hàng của ma trận sau (100), kết quả có shape (số hàng trước, số cột sau) $= (4, 4)$.",
    H, 'Linear Algebra: transpose & shape'))

# 6. identity
M1.append(mcq(
    'e1-m1-06',
    r"Ma trận đơn vị (Identity Matrix) $I$ có tính chất nào sau đây với một ma trận vuông $A$ cùng kích thước?",
    r"$AI = IA = A$",
    [(r"$AI = IA = 0$", "Ma trận không mới cho tích bằng ma trận 0; $I$ không làm mất thông tin của $A$."),
     (r"$AI = A^\top$", "Nhân với $I$ không chuyển vị ma trận."),
     (r"$AI = I$ với mọi $A$", "Tích chỉ bằng $I$ khi $A = I$; nói chung $AI = A$.")],
    r"$I$ có các phần tử bằng 1 trên đường chéo chính và 0 ở các vị trí khác. Nó đóng vai trò như số 1 trong phép nhân số: $AI = IA = A$.",
    NB, 'Linear Algebra: identity'))

# 7. median
sc7 = [9, 5, 7, 10, 6, 6]
assert float(np.median(sc7)) == 6.5 and round(float(np.mean(sc7)), 2) == 7.17
M1.append(mcq(
    'e1-m1-07',
    r"Điểm kiểm tra của 6 học sinh lần lượt là: 9, 5, 7, 10, 6, 6. Trung vị (Median) của dữ liệu là:",
    "6.5",
    [("7.17", "Đây là giá trị trung bình (Mean) $43/6 \\approx 7.17$."),
     ("6", "Đây là Mode (giá trị xuất hiện nhiều nhất), không phải Median."),
     ("8.5", "Kết quả này có được khi lấy hai số ở giữa của dãy chưa sắp xếp (7 và 10).")],
    r"Sắp xếp tăng dần: 5, 6, 6, 7, 9, 10. Có 6 giá trị (chẵn) nên Median là trung bình của hai giá trị ở giữa: $(6 + 7)/2 = 6.5$.",
    NB, 'Statistics: mean/median/mode'))

# 8. variance
sc8 = np.array([4, 6, 8, 10])
assert sc8.var() == 5.0 and round(sc8.var(ddof=1), 2) == 6.67 and round(sc8.std(), 2) == 2.24
M1.append(mcq(
    'e1-m1-08',
    r"Điểm của 4 học sinh là 4, 6, 8, 10. Phương sai tổng thể (population variance) $\sigma^2$ bằng:",
    "5",
    [("6.67", "Đây là phương sai mẫu (chia cho $n-1 = 3$), không phải phương sai tổng thể."),
     ("20", r"Đây là tổng bình phương độ lệch $\sum (x_i-\mu)^2$, chưa chia cho $n$."),
     ("2.24", r"Đây là độ lệch chuẩn $\sigma = \sqrt{5}$, không phải phương sai.")],
    r"Trung bình $\mu = (4+6+8+10)/4 = 7$. Độ lệch: $-3, -1, 1, 3$. Bình phương: $9, 1, 1, 9$, tổng $=20$. Phương sai tổng thể $\sigma^2 = 20/4 = 5$.",
    H, 'Statistics: variance'))

# 9. xác suất có điều kiện
M1.append(mcq(
    'e1-m1-09',
    r"Trong 200 email, có 80 email chứa từ \"miễn phí\"; trong 80 email đó có 60 email là spam. Biết một email chứa từ \"miễn phí\", xác suất email đó là spam, $P(\text{spam} \mid \text{miễn phí})$, là:",
    "0.75",
    [("0.30", "Đây là xác suất đồng thời $P(\\text{spam} \\cap \\text{miễn phí}) = 60/200$, chưa điều kiện hóa."),
     ("0.40", "Đây là $P(\\text{miễn phí}) = 80/200$."),
     ("0.60", "Đây là kết quả khi nhầm chiều điều kiện hoặc chia cho tổng số spam nếu có 100 spam; không phải xác suất cần tìm.")],
    r"Xác suất có điều kiện: $P(\text{spam}\mid\text{miễn phí}) = \dfrac{P(\text{spam}\cap\text{miễn phí})}{P(\text{miễn phí})} = \dfrac{60/200}{80/200} = \dfrac{60}{80} = 0.75$. Không gian mẫu thu hẹp còn 80 email chứa từ \"miễn phí\".",
    H, 'Probability: conditional'))
assert 60 / 80 == 0.75

# 10. độc lập
M1.append(mcq(
    'e1-m1-10',
    r"Hai biến cố $A$ và $B$ độc lập với $P(A) = 0.4$ và $P(B) = 0.5$. Xác suất cả hai cùng xảy ra $P(A \cap B)$ là:",
    "0.2",
    [("0.9", "Đây là tổng $P(A)+P(B)$; cộng xác suất không cho xác suất đồng thời."),
     ("0.7", r"Đây là $P(A \cup B) = 0.4 + 0.5 - 0.2$, tức xác suất ít nhất một biến cố xảy ra."),
     ("0.1", "Đây là hiệu $P(B) - P(A)$, không có ý nghĩa xác suất đồng thời.")],
    r"Với hai biến cố độc lập, $P(A\cap B) = P(A)\cdot P(B) = 0.4 \times 0.5 = 0.2$.",
    NB, 'Probability: independence'))
assert round(0.4 * 0.5, 10) == 0.2

# 11. Bayes
pr, ps, ph = 0.1, 0.8, 0.05
num = pr * ps; den = num + (1 - pr) * ph
post = num / den
assert round(post, 2) == 0.64 and round(num, 2) == 0.08
M1.append(mcq(
    'e1-m1-11',
    r"Một bộ lọc spam biết: 10% email là spam; từ \"trúng thưởng\" xuất hiện trong 80% email spam và trong 5% email không phải spam. Khi nhận được một email chứa từ \"trúng thưởng\", xác suất email đó là spam theo Bayes là khoảng:",
    "0.64",
    [("0.80", r"Đây là $P(\text{từ} \mid \text{spam})$ (likelihood), không phải xác suất hậu nghiệm."),
     ("0.08", r"Đây là tử số $P(\text{spam})\cdot P(\text{từ}\mid\text{spam})$, chưa chia cho $P(\text{từ})$."),
     ("0.36", r"Đây là $1 - 0.64$, tức xác suất email không phải spam khi chứa từ này.")],
    r"Định lý Bayes: $P(S\mid T) = \dfrac{P(T\mid S)P(S)}{P(T\mid S)P(S) + P(T\mid \neg S)P(\neg S)} = \dfrac{0.8\cdot0.1}{0.8\cdot0.1 + 0.05\cdot0.9} = \dfrac{0.08}{0.08+0.045} = \dfrac{0.08}{0.125} = 0.64$.",
    VD, 'Probability: Bayes'))

# 12. đạo hàm
f = lambda x: 3 * x ** 2 - 4 * x + 1
assert f(2) == 5 and 6 * 2 - 4 == 8
M1.append(mcq(
    'e1-m1-12',
    r"Cho hàm $f(x) = 3x^2 - 4x + 1$. Giá trị đạo hàm $f'(2)$ bằng:",
    "8",
    [("5", r"Đây là giá trị hàm $f(2) = 12 - 8 + 1$, không phải đạo hàm."),
     ("12", r"Kết quả này bỏ sót số hạng $-4$ của đạo hàm (chỉ tính $6x$ tại $x = 2$)."),
     ("-4", r"Đây chỉ là hệ số của số hạng bậc nhất, bỏ qua $6x$.")],
    r"Đạo hàm từng số hạng: $(3x^2)' = 6x$, $(-4x)' = -4$, hằng số có đạo hàm $0$. Vậy $f'(x) = 6x - 4$ và $f'(2) = 12 - 4 = 8$.",
    H, 'Calculus: derivative'))

# 13. gradient descent 1 bước
w0, lr = 0.0, 0.1
g = 2 * (w0 - 3)
w1 = w0 - lr * g
assert g == -6 and round(w1, 10) == 0.6
M1.append(mcq(
    'e1-m1-13',
    r"Hàm mất mát $L(w) = (w - 3)^2$. Bắt đầu từ $w_0 = 0$ với learning rate $\eta = 0.1$, sau một bước Gradient Descent giá trị $w_1$ là:",
    "0.6",
    [("-0.6", r"Sai dấu: cập nhật là $w - \eta L'(w)$, và $L'(0) = -6$ nên $w$ phải tăng chứ không giảm."),
     ("6.0", r"Kết quả này quên nhân với learning rate: $0 - (-6) = 6$."),
     ("0.3", r"Kết quả này quên hệ số 2 của đạo hàm (dùng $w - 3 = -3$ thay vì $2(w-3) = -6$).")],
    r"Đạo hàm: $L'(w) = 2(w - 3)$, nên $L'(0) = -6$. Cập nhật: $w_1 = w_0 - \eta L'(w_0) = 0 - 0.1\cdot(-6) = 0.6$. Giá trị $w$ tiến gần cực tiểu $w = 3$.",
    VD, 'Optimization: gradient descent step'))

# 14. learning rate quá lớn
M1.append(mcq(
    'e1-m1-14',
    r"Khi huấn luyện bằng Gradient Descent, đặt learning rate quá lớn thường dẫn đến hiện tượng nào?",
    "Loss dao động hoặc tăng dần vì tham số nhảy vượt qua điểm cực tiểu",
    [("Loss giảm rất chậm nhưng luôn hội tụ đến cực tiểu chính xác hơn", "Đây là hậu quả của learning rate quá nhỏ, không phải quá lớn."),
     ("Gradient tự động về 0 ngay sau bước cập nhật đầu tiên", "Learning rate không làm gradient triệt tiêu; gradient phụ thuộc vào hàm mất mát."),
     ("Mô hình tự động giảm learning rate để ổn định", "Với Gradient Descent thuần, learning rate là hằng số do người dùng đặt, không tự điều chỉnh.")],
    r"Mỗi bước cập nhật là $w \leftarrow w - \eta\nabla L$. Nếu $\eta$ quá lớn, bước nhảy vượt qua cực tiểu, có thể qua lại hai phía hoặc làm Loss tăng (phân kỳ).",
    H, 'Optimization: learning rate'))

# =====================================================================================
# MODULE 2 — LẬP TRÌNH VÀ XỬ LÝ DỮ LIỆU (5 coding)
# =====================================================================================
M2 = []

# c1: chuẩn hóa họ tên (chuỗi)
M2.append(coding(
    'e1-m2-01', 'Chuẩn hóa họ tên',
    "Dữ liệu họ tên người dùng nhập vào thường có khoảng trắng thừa và viết hoa/thường lộn xộn. Viết hàm `normalize_name(name)` trả về họ tên đã chuẩn hóa: bỏ khoảng trắng ở hai đầu, gộp nhiều khoảng trắng liên tiếp giữa các từ thành đúng một khoảng trắng, và viết hoa chữ cái đầu mỗi từ (các chữ còn lại viết thường).",
    'normalize_name',
    "def normalize_name(name):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': "normalize_name('  nguyễn   văn an ')", 'output': "'Nguyễn Văn An'"}],
    [{'args': ["  nguyễn   văn an "], 'expected': "Nguyễn Văn An"},
     {'args': ["LÊ THỊ HOA"], 'expected': "Lê Thị Hoa"},
     {'args': ["trần  minh"], 'expected': "Trần Minh"},
     {'args': ["hồ chí   MINH"], 'expected': "Hồ Chí Minh"},
     {'args': ["   "], 'expected': "", 'hidden': True},
     {'args': ["phạm"], 'expected': "Phạm", 'hidden': True}],
    "def normalize_name(name):\n    words = name.split()\n    return \" \".join(w.capitalize() for w in words)",
    "`split()` không đối số tự bỏ khoảng trắng hai đầu và gộp các khoảng trắng liên tiếp. `capitalize()` viết hoa chữ đầu và viết thường phần còn lại, rồi `\" \".join(...)` ghép lại bằng một khoảng trắng. Chuỗi toàn khoảng trắng cho danh sách rỗng nên kết quả là chuỗi rỗng.",
    requirements=["Không dùng thư viện ngoài.", "Chuỗi chỉ gồm khoảng trắng hoặc rỗng trả về chuỗi rỗng `\"\"`."],
    level=H, topic='String processing'))

# c2: đếm tần suất từ (dict)
M2.append(coding(
    'e1-m2-02', 'Đếm tần suất từ trong tin nhắn',
    "Để tìm các từ khóa đáng ngờ trong tin nhắn, hãy viết hàm `word_freq(text)` trả về một `dict` cho biết mỗi từ xuất hiện bao nhiêu lần trong `text`. Từ được tách bằng khoảng trắng, không phân biệt hoa/thường và cần loại bỏ các dấu câu `.` `,` `!` `?` trước khi đếm.",
    'word_freq',
    "def word_freq(text):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': "word_freq('Mua ngay! Mua ngay, giảm giá.')", 'output': "{'mua': 2, 'ngay': 2, 'giảm': 1, 'giá': 1}"}],
    [{'args': ["Mua ngay! Mua ngay, giảm giá."], 'expected': {"mua": 2, "ngay": 2, "giảm": 1, "giá": 1}},
     {'args': ["Hello hello HELLO"], 'expected': {"hello": 3}},
     {'args': ["a b a c b a"], 'expected': {"a": 3, "b": 2, "c": 1}},
     {'args': ["Bạn trúng thưởng? Nhận thưởng ngay!"], 'expected': {"bạn": 1, "trúng": 1, "thưởng": 2, "nhận": 1, "ngay": 1}},
     {'args': [""], 'expected': {}, 'hidden': True},
     {'args': ["  xin   chào,  xin chào.  "], 'expected': {"xin": 2, "chào": 2}, 'hidden': True}],
    "def word_freq(text):\n    for ch in \".,!?\":\n        text = text.replace(ch, \"\")\n    freq = {}\n    for w in text.lower().split():\n        freq[w] = freq.get(w, 0) + 1\n    return freq",
    "Dùng `replace()` để xóa dấu câu, `lower()` để không phân biệt hoa/thường và `split()` để tách từ. `freq.get(w, 0) + 1` cộng dồn số lần xuất hiện vào dictionary. Cũng có thể dùng `collections.Counter`.",
    requirements=["Các khóa của dict là từ viết thường.", "Chuỗi rỗng trả về `{}`."],
    level=H, topic='List & Dictionary'))

# c3: xếp loại điểm
M2.append(coding(
    'e1-m2-03', 'Thống kê xếp loại học lực',
    "Viết hàm `count_grades(scores)` nhận danh sách điểm (thang 10) và trả về `dict` đếm số học sinh theo từng loại: điểm `>= 8.5` là `\"Giỏi\"`, `>= 6.5` là `\"Khá\"`, `>= 5` là `\"Trung bình\"`, còn lại là `\"Yếu\"`. Dict trả về luôn có đủ bốn khóa, loại không có học sinh nào thì giá trị là 0.",
    'count_grades',
    "def count_grades(scores):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': "count_grades([9, 8, 7, 6, 5, 4])", 'output': "{'Giỏi': 1, 'Khá': 2, 'Trung bình': 2, 'Yếu': 1}"}],
    [{'args': [[9, 8, 7, 6, 5, 4]], 'expected': {"Giỏi": 1, "Khá": 2, "Trung bình": 2, "Yếu": 1}},
     {'args': [[8.5, 6.5, 5, 4.9]], 'expected': {"Giỏi": 1, "Khá": 1, "Trung bình": 1, "Yếu": 1}},
     {'args': [[10, 9.5, 9]], 'expected': {"Giỏi": 3, "Khá": 0, "Trung bình": 0, "Yếu": 0}},
     {'args': [[3, 2, 1, 0]], 'expected': {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 4}},
     {'args': [[]], 'expected': {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 0}, 'hidden': True},
     {'args': [[6.4, 6.5, 8.4, 8.5, 7]], 'expected': {"Giỏi": 1, "Khá": 3, "Trung bình": 1, "Yếu": 0}, 'hidden': True}],
    "def count_grades(scores):\n    result = {\"Giỏi\": 0, \"Khá\": 0, \"Trung bình\": 0, \"Yếu\": 0}\n    for s in scores:\n        if s >= 8.5:\n            result[\"Giỏi\"] += 1\n        elif s >= 6.5:\n            result[\"Khá\"] += 1\n        elif s >= 5:\n            result[\"Trung bình\"] += 1\n        else:\n            result[\"Yếu\"] += 1\n    return result",
    "Khởi tạo dict với bốn khóa bằng 0, duyệt từng điểm và dùng chuỗi `if/elif/else` kiểm tra ngưỡng từ cao xuống thấp; nhờ thứ tự này mỗi điểm chỉ rơi vào đúng một loại.",
    requirements=["Ngưỡng tính theo `>=` (ví dụ 8.5 là Giỏi).", "Luôn trả về đủ 4 khóa."],
    level=VD, topic='Functions, loops, conditions'))

# c4: NumPy min-max scaling
_ex4 = str(np.array([0.0, 0.5, 1.0]))
M2.append(coding(
    'e1-m2-04', 'Chuẩn hóa min-max ảnh bằng NumPy',
    "Trước khi đưa vào mô hình, giá trị pixel của ảnh thường được chuẩn hóa về đoạn $[0, 1]$ bằng công thức min-max: $x' = (x - x_{min}) / (x_{max} - x_{min})$, trong đó $x_{min}$, $x_{max}$ là giá trị nhỏ nhất và lớn nhất của **toàn bộ mảng**. Viết hàm `min_max_scale(arr)` nhận một `numpy.ndarray` (1 chiều hoặc 2 chiều) và trả về mảng đã chuẩn hóa có cùng shape. Nếu mọi phần tử bằng nhau thì trả về mảng toàn số 0.",
    'min_max_scale',
    "import numpy as np\n\ndef min_max_scale(arr):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': "min_max_scale(np.array([10, 20, 30]))", 'output': _ex4}],
    [{'args': [{"$ndarray": [10, 20, 30]}], 'expected': [0.0, 0.5, 1.0]},
     {'args': [{"$ndarray": [[0, 51, 102], [153, 204, 255]]}], 'expected': [[0.0, 0.2, 0.4], [0.6, 0.8, 1.0]]},
     {'args': [{"$ndarray": [[50, 100], [150, 250]]}], 'expected': [[0.0, 0.25], [0.5, 1.0]]},
     {'args': [{"$ndarray": [-1, 0, 1]}], 'expected': [0.0, 0.5, 1.0]},
     {'args': [{"$ndarray": [5, 5, 5]}], 'expected': [0.0, 0.0, 0.0], 'hidden': True},
     {'args': [{"$ndarray": [[7, 7], [7, 7]]}], 'expected': [[0.0, 0.0], [0.0, 0.0]], 'hidden': True}],
    "import numpy as np\n\ndef min_max_scale(arr):\n    lo, hi = arr.min(), arr.max()\n    if hi == lo:\n        return np.zeros_like(arr, dtype=float)\n    return (arr - lo) / (hi - lo)",
    "`arr.min()` và `arr.max()` lấy giá trị nhỏ nhất/lớn nhất của toàn mảng. Phép trừ và chia được áp dụng cho từng phần tử (broadcasting) nên không cần vòng lặp và giữ nguyên shape. Cần xử lý riêng trường hợp `hi == lo` để tránh chia cho 0.",
    requirements=["Không dùng vòng lặp Python.", "Giữ nguyên shape của mảng đầu vào."],
    level=VD, topic='NumPy'))

# c5: Pandas fillna + lọc
M2.append(coding(
    'e1-m2-05', 'Làm sạch dữ liệu giá nhà',
    "Bảng dữ liệu `df` gồm hai cột: `id` (mã căn nhà) và `price` (giá, tỷ đồng) — cột `price` có thể bị thiếu (NaN). Viết hàm `clean_and_filter(df, limit)` thực hiện: (1) điền các giá trị thiếu của `price` bằng **giá trung bình** của cột `price` (tính trên các giá trị có sẵn), (2) trả về **danh sách** `id` của các căn nhà có `price <= limit`, giữ nguyên thứ tự ban đầu.",
    'clean_and_filter',
    "import pandas as pd\n\ndef clean_and_filter(df, limit):\n    # Viết code của bạn ở đây\n    pass",
    [{'input': "clean_and_filter(pd.DataFrame({'id': [1, 2, 3, 4], 'price': [2.0, None, 4.0, 6.0]}), 3.5)", 'output': "[1]"}],
    [{'args': [{"$dataframe": [{"id": 1, "price": 2.0}, {"id": 2, "price": None}, {"id": 3, "price": 4.0}, {"id": 4, "price": 6.0}]}, 3.5], 'expected': [1]},
     {'args': [{"$dataframe": [{"id": 1, "price": 2.0}, {"id": 2, "price": None}, {"id": 3, "price": 4.0}, {"id": 4, "price": 6.0}]}, 4], 'expected': [1, 2, 3]},
     {'args': [{"$dataframe": [{"id": 10, "price": 3.0}, {"id": 11, "price": 5.0}, {"id": 12, "price": 7.0}]}, 5], 'expected': [10, 11]},
     {'args': [{"$dataframe": [{"id": 1, "price": 8.0}, {"id": 2, "price": 9.0}]}, 1], 'expected': []},
     {'args': [{"$dataframe": [{"id": 5, "price": None}, {"id": 6, "price": 3.0}, {"id": 7, "price": None}, {"id": 8, "price": 9.0}]}, 6], 'expected': [5, 6, 7], 'hidden': True},
     {'args': [{"$dataframe": [{"id": 1, "price": 1.5}, {"id": 2, "price": 2.5}]}, 2.0], 'expected': [1], 'hidden': True}],
    "import pandas as pd\n\ndef clean_and_filter(df, limit):\n    df = df.copy()\n    df['price'] = df['price'].fillna(df['price'].mean())\n    return df.loc[df['price'] <= limit, 'id'].tolist()",
    "`Series.mean()` bỏ qua NaN khi tính trung bình nên `fillna(df['price'].mean())` điền đúng giá trị. Lọc bằng mặt nạ boolean `df['price'] <= limit`, chọn cột `id` rồi `tolist()`. Dùng `copy()` để không làm thay đổi DataFrame gốc (không bắt buộc).",
    requirements=["Thứ tự `id` trong kết quả giống thứ tự dòng trong bảng.", "Có thể không cần sửa DataFrame gốc."],
    level=VD, topic='Pandas'))

# =====================================================================================
# MODULE 3 — KIẾN THỨC AI VÀ SẢN PHẨM AI (16)
# =====================================================================================
M3 = []

# 1. AI ⊃ ML ⊃ DL
M3.append(mcq(
    'e1-m3-01',
    "Mối quan hệ nào giữa Artificial Intelligence (AI), Machine Learning (ML) và Deep Learning (DL) là đúng?",
    "Deep Learning là một nhánh của Machine Learning, và Machine Learning là một nhánh của AI",
    [("Machine Learning là một nhánh của Deep Learning, và Deep Learning là một nhánh của AI", "Thứ tự bao hàm bị đảo: DL nằm trong ML, không phải ngược lại."),
     ("AI và Machine Learning là hai lĩnh vực tách biệt, không có phần chung", "ML là một cách tiếp cận để tạo ra AI nên hai khái niệm có bao hàm nhau."),
     ("Deep Learning là khái niệm rộng nhất, bao trùm AI và Machine Learning", "AI mới là khái niệm rộng nhất.")],
    "AI là mục tiêu tạo ra hệ thống có hành vi thông minh. Machine Learning là cách tiếp cận học từ dữ liệu. Deep Learning là nhánh của ML dùng mạng neuron nhiều tầng. Vì vậy DL ⊂ ML ⊂ AI.",
    NB, 'AI Fundamentals'))

# 2. feature / label
M3.append(mcq(
    'e1-m3-02',
    "Một bộ dữ liệu dự đoán giá nhà có các cột: diện tích (m²), số phòng ngủ, quận, giá bán (tỷ đồng). Mục tiêu là dự đoán giá bán. Nhận định nào đúng?",
    "Diện tích, số phòng ngủ, quận là feature; giá bán là label",
    [("Giá bán là feature; diện tích là label", "Giá bán là đại lượng cần dự đoán nên là label, không phải đầu vào."),
     ("Quận là label vì không phải là một con số", "Label được xác định bởi mục tiêu dự đoán, không phụ thuộc vào kiểu dữ liệu của cột."),
     ("Cả bốn cột đều là feature, bài toán không có label", "Bài toán dự đoán giá bán từ dữ liệu có giá thật nên có label (giá bán).")],
    "Feature là các thuộc tính đầu vào mô tả mẫu (diện tích, số phòng ngủ, quận). Label (ground truth) là giá trị cần dự đoán và đã biết trong dữ liệu huấn luyện, ở đây là giá bán.",
    NB, 'AI Fundamentals: feature/label'))

# 3. classification / regression / clustering
M3.append(mcq(
    'e1-m3-03',
    "Ghép mỗi bài toán với loại bài toán Machine Learning phù hợp: (1) dự đoán giá một căn nhà bằng Linear Regression; (2) phân loại ảnh là \"mèo\" hay \"chó\" bằng KNN; (3) nhóm các ảnh chưa gắn nhãn thành các cụm giống nhau bằng K-means.",
    "(1) Regression, (2) Classification, (3) Clustering",
    [("(1) Classification, (2) Regression, (3) Clustering", "Giá nhà là giá trị liên tục nên là Regression; nhãn mèo/chó là giá trị rời rạc nên là Classification."),
     ("(1) Regression, (2) Clustering, (3) Classification", "Ảnh đã có nhãn mèo/chó nên là Classification; gom ảnh chưa có nhãn mới là Clustering."),
     ("(1) Clustering, (2) Classification, (3) Regression", "Dự đoán giá nhà không phải gom cụm, và gom ảnh không nhãn không phải Regression.")],
    "Regression dự đoán giá trị liên tục (giá nhà). Classification dự đoán nhãn rời rạc (mèo/chó). Clustering gom dữ liệu chưa gắn nhãn theo độ tương đồng. Hai bài toán đầu là Supervised Learning (có nhãn), bài toán thứ ba là Unsupervised Learning.",
    H, 'ML: regression/classification/clustering'))

# 4. supervised/unsupervised với Decision Tree
M3.append(mcq(
    'e1-m3-04',
    "Trường hợp nào sau đây là Supervised Learning?",
    "Huấn luyện Decision Tree trên 5.000 email đã được gắn nhãn \"spam\" hoặc \"không spam\"",
    [("Dùng K-means chia 5.000 email thành 3 nhóm chủ đề mà không có nhãn", "Không có nhãn, mô hình tự tìm cấu trúc nhóm nên là Unsupervised Learning."),
     ("Dùng PCA giảm 100 đặc trưng của ảnh xuống còn 10 đặc trưng", "PCA giảm chiều dữ liệu và không dùng nhãn, thuộc Unsupervised Learning."),
     ("Cho một agent tự thử nhiều hành động trong trò chơi và nhận điểm thưởng", "Học qua phần thưởng là Reinforcement Learning, không phải học từ nhãn có sẵn.")],
    "Supervised Learning học từ các cặp (feature, label). Decision Tree chia dữ liệu bằng các điều kiện trên feature ở mỗi nút để dự đoán nhãn spam/không spam, nên cần dữ liệu có nhãn. K-means và PCA không cần nhãn.",
    NB, 'ML: supervised vs unsupervised'))

# 5. KNN
M3.append(mcq(
    'e1-m3-05',
    "Phát biểu nào về thuật toán K-Nearest Neighbors (KNN) là đúng?",
    "Dự đoán dựa trên nhãn của k điểm huấn luyện gần nhất, nên cần chuẩn hóa thang đo của các feature",
    [("Học bộ trọng số bằng Gradient Descent trên Loss Function giống Neural Network qua nhiều epoch huấn luyện", "KNN không tối ưu tham số bằng Gradient Descent; nó lưu dữ liệu và so khoảng cách khi dự đoán."),
     ("Là thuật toán Clustering vì gom các điểm gần nhau vào một nhóm", "KNN dùng nhãn có sẵn để phân loại hoặc hồi quy nên là Supervised Learning."),
     ("Tăng k bằng số mẫu huấn luyện luôn cho độ chính xác cao nhất", "Khi k bằng số mẫu, mọi điểm đều bị dự đoán thành lớp chiếm đa số, thường làm mô hình kém đi.")],
    "KNN tính khoảng cách từ điểm mới tới các điểm huấn luyện và bỏ phiếu theo nhãn của k điểm gần nhất. Vì dùng khoảng cách, feature có thang đo lớn (ví dụ diện tích) sẽ lấn át feature nhỏ (số phòng) nếu không chuẩn hóa.",
    H, 'ML: KNN'))

# 6. weight / bias
M3.append(mcq(
    'e1-m3-06',
    "Trong một artificial neuron tính $y = f(\\mathbf{w}\\cdot\\mathbf{x} + b)$, weight và bias là gì?",
    "Các tham số được học khi huấn luyện: weight nhân với input, bias được cộng thêm",
    [("Các hyperparameter do người dùng cố định, không thay đổi khi huấn luyện", "Weight và bias là parameter được cập nhật tự động; hyperparameter như learning rate mới do người dùng đặt."),
     ("Weight là giá trị đầu ra còn bias là giá trị đầu vào của neuron", "Đầu vào là $\\mathbf{x}$ và đầu ra là $y$."),
     ("Bias quyết định số epoch, weight quyết định batch size", "Epoch và batch size là hyperparameter của quá trình huấn luyện, không liên quan đến bias hay weight.")],
    "Weight $\\mathbf{w}$ quyết định mức độ ảnh hưởng của từng input; bias $b$ dịch chuyển ngưỡng kích hoạt. Cả hai được cập nhật bằng Backpropagation và Gradient Descent trong quá trình training.",
    NB, 'Neural Network: weight & bias'))

# 7. ReLU vs Sigmoid
M3.append(mcq(
    'e1-m3-07',
    "Xây dựng mạng neuron nhiều tầng để phân loại email là spam hay không spam (đầu ra là một xác suất). Lựa chọn Activation Function nào là hợp lý?",
    "ReLU ở các hidden layer và Sigmoid ở output layer",
    [("Sigmoid ở các hidden layer và ReLU ở output layer", "ReLU có đầu ra không giới hạn trên nên không biểu diễn được xác suất trong $[0, 1]$."),
     ("Softmax ở mọi hidden layer và Sigmoid ở output layer", "Softmax dùng cho output nhiều lớp; ở hidden layer nó không phải lựa chọn thông thường."),
     ("Linear ở mọi layer, kể cả hidden layer", "Mạng chỉ gồm các tầng tuyến tính sẽ tương đương một phép biến đổi tuyến tính duy nhất, mất khả năng học quan hệ phi tuyến.")],
    "ReLU $f(x)=\\max(0,x)$ đơn giản, tính nhanh và giảm vấn đề Vanishing Gradient nên phổ biến ở hidden layer. Sigmoid $\\sigma(x)=1/(1+e^{-x})$ đưa đầu ra về $(0,1)$ nên phù hợp với xác suất của phân loại nhị phân.",
    H, 'Activation Function'))

# 8. MSE vs CE
M3.append(mcq(
    'e1-m3-08',
    "Nên chọn Loss Function nào cho hai bài toán: (1) dự đoán giá nhà (số thực) và (2) phân loại ảnh chữ số viết tay thành 10 lớp?",
    "(1) Mean Squared Error, (2) Categorical Cross-entropy",
    [("(1) Categorical Cross-entropy, (2) Mean Squared Error", "Đảo ngược: Cross-entropy dùng cho phân loại, MSE dùng cho hồi quy."),
     ("(1) Binary Cross-entropy, (2) Mean Absolute Error", "Binary Cross-entropy chỉ dành cho 2 lớp, và MAE là hàm cho hồi quy."),
     ("(1) Mean Squared Error, (2) Mean Squared Error", "MSE không phải lựa chọn tiêu chuẩn cho phân loại nhiều lớp với đầu ra xác suất.")],
    "Hồi quy (giá trị liên tục) dùng MSE hoặc MAE. Phân loại nhiều lớp dùng Categorical Cross-entropy kết hợp Softmax để đo độ lệch giữa phân phối xác suất dự đoán và nhãn thật.",
    H, 'Loss Function'))

# 9. epoch / iteration
N9, B9, E9 = 2000, 50, 10
it9 = N9 // B9
assert N9 % B9 == 0 and it9 == 40 and it9 * E9 == 400
M3.append(mcq(
    'e1-m3-09',
    "Một tập huấn luyện có 2000 ảnh, batch size là 50 và huấn luyện trong 10 epoch. Tổng số lần cập nhật tham số (iteration) trong toàn bộ quá trình là:",
    "400",
    [("40", "Đây là số iteration của một epoch, chưa nhân với 10 epoch."),
     ("200", "Đây là $2000/10$, chia nhầm cho số epoch."),
     ("20000", "Đây là $2000 \\times 10$, tức số lượt ảnh được đưa vào, không phải số lần cập nhật.")],
    "Một epoch là một lượt duyệt hết dữ liệu. Số iteration mỗi epoch $= 2000/50 = 40$. Với 10 epoch, tổng số iteration $= 40 \\times 10 = 400$ (mỗi iteration cập nhật tham số một lần).",
    VD, 'Training: epoch/batch/iteration'))

# 10. Dropout
M3.append(mcq(
    'e1-m3-10',
    "Kỹ thuật Dropout hoạt động như thế nào khi huấn luyện mạng neuron?",
    "Ngẫu nhiên bỏ qua một tỷ lệ neuron ở mỗi lần huấn luyện để giảm Overfitting",
    [("Xóa vĩnh viễn các neuron có weight nhỏ sau khi huấn luyện xong", "Đó là kỹ thuật cắt tỉa (pruning), không phải Dropout."),
     ("Tăng learning rate cho các neuron ít được kích hoạt", "Dropout không điều chỉnh learning rate của từng neuron."),
     ("Thêm neuron mới khi Loss ngừng giảm để tăng sức chứa mô hình", "Dropout làm giảm chứ không tăng số neuron hoạt động trong một lần huấn luyện.")],
    "Ở mỗi bước huấn luyện, Dropout tắt ngẫu nhiên một phần neuron (ví dụ 20–50%), buộc mạng không phụ thuộc quá vào một số neuron nhất định. Đây là một dạng Regularization giúp giảm Overfitting; khi dự đoán (inference) thì dùng toàn bộ neuron.",
    NB, 'Regularization: Dropout'))

# 11. precision
TP, FP, FN, TN = 40, 10, 20, 130
prec = TP / (TP + FP); rec = TP / (TP + FN); acc = (TP + TN) / (TP + TN + FP + FN); spec = TN / (TN + FP)
assert (round(prec, 2), round(rec, 2), round(acc, 2), round(spec, 2)) == (0.8, 0.67, 0.85, 0.93)
M3.append(mcq(
    'e1-m3-11',
    "Bộ lọc spam được thử trên 200 email và thu được: TP = 40, FP = 10, FN = 20, TN = 130 (spam là lớp dương). Precision của bộ lọc là:",
    "0.80",
    [("0.67", "Đây là Recall $= TP/(TP+FN) = 40/60$."),
     ("0.85", "Đây là Accuracy $= (TP+TN)/200 = 170/200$."),
     ("0.93", "Đây là Specificity $= TN/(TN+FP) = 130/140$.")],
    "Precision $= \\dfrac{TP}{TP + FP} = \\dfrac{40}{40 + 10} = 0.80$: trong các email được dự đoán là spam thì 80% thật sự là spam.",
    VD, 'Metrics: precision'))

# 12. overfitting
M3.append(mcq(
    'e1-m3-12',
    "Khi huấn luyện một mạng nhận diện ảnh, Training Loss giảm đều từ 0.90 xuống 0.05 sau 30 epoch. Validation Loss giảm xuống 0.40 ở epoch 8 rồi tăng dần lên 0.90 ở epoch 30. Chẩn đoán hợp lý nhất là:",
    "Overfitting từ khoảng epoch 8; nên dùng Early Stopping quanh epoch có Validation Loss thấp nhất",
    [("Underfitting; cần giảm độ phức tạp của mô hình và huấn luyện ít epoch hơn", "Training Loss rất thấp cho thấy mô hình khớp tốt dữ liệu train, không phải Underfitting."),
     ("Mô hình tốt vì Training Loss thấp là tiêu chí duy nhất cần quan tâm", "Mục tiêu là khái quát hóa; Validation Loss tăng cho thấy khả năng khái quát hóa đang giảm."),
     ("Learning rate quá nhỏ nên Validation Loss không cải thiện", "Training Loss vẫn giảm tốt nên vấn đề không nằm ở learning rate quá nhỏ.")],
    "Khoảng cách giữa Training Loss (rất thấp) và Validation Loss (tăng) là dấu hiệu điển hình của Overfitting: mô hình ghi nhớ dữ liệu train. Early Stopping dừng huấn luyện tại epoch có Validation Loss nhỏ nhất (khoảng epoch 8).",
    H, 'Overfitting / Early Stopping'))

# 13. CNN output size
def conv_out(n, k, s=1, p=0): return (n + 2 * p - k) // s + 1
c13 = conv_out(28, 3); p13 = conv_out(c13, 2, 2)
assert (c13, p13) == (26, 13)
M3.append(mcq(
    'e1-m3-13',
    "Ảnh xám kích thước 28×28 đi qua một lớp Convolution (kernel 3×3, stride 1, padding 0) rồi một lớp Max Pooling 2×2 với stride 2. Kích thước của feature map cuối cùng là:",
    "13 × 13",
    [("26 × 26", "Đây là kích thước sau lớp Convolution, chưa tính Max Pooling."),
     ("14 × 14", "Kết quả này bỏ qua việc Convolution (không padding) làm giảm kích thước từ 28 xuống 26."),
     ("12 × 12", "Công thức Pooling đã thiếu \"+1\": $\\lfloor(26-2)/2\\rfloor + 1 = 13$.")],
    "Công thức: $\\text{out} = \\lfloor (n + 2p - k)/s \\rfloor + 1$. Convolution: $(28 + 0 - 3)/1 + 1 = 26$. Max Pooling: $(26 - 2)/2 + 1 = 13$. Feature map cuối có kích thước $13 \\times 13$.",
    VD, 'CNN: feature map size'))

# 14. RNN vs Transformer
M3.append(mcq(
    'e1-m3-14',
    "Điểm khác biệt chính giữa RNN và Transformer khi xử lý một câu văn là gì?",
    "RNN đọc từng token theo thứ tự nên khó song song hóa; Transformer dùng Attention để liên hệ mọi vị trí trong câu cùng lúc",
    [("RNN dùng Self-Attention để nhìn toàn bộ câu cùng lúc còn Transformer dùng vòng lặp hồi quy xử lý từng token theo thứ tự", "Đảo ngược: RNN có vòng lặp hồi quy, Transformer dựa trên Attention."),
     ("Hai kiến trúc xử lý các token song song như nhau, chỉ khác số lượng lớp", "RNN phải tính trạng thái ẩn bước trước mới tính được bước sau nên không song song theo chuỗi."),
     ("Transformer chỉ dùng được cho ảnh còn RNN chỉ dùng được cho văn bản", "Cả hai có thể dùng cho nhiều loại dữ liệu; Transformer nổi bật trong NLP.")],
    "RNN duy trì trạng thái ẩn và cập nhật tuần tự theo từng token, khó song song hóa và khó nắm các phụ thuộc xa. Transformer dùng cơ chế Attention để mỗi token tham chiếu trực tiếp tới mọi token khác và có thể tính song song.",
    H, 'Architectures: RNN vs Transformer'))

# 15. LLM pretrain vs fine-tune
M3.append(mcq(
    'e1-m3-15',
    "Với một Large Language Model (LLM), sự khác nhau giữa Pretraining và Fine-tuning là gì?",
    "Pretraining học tổng quát từ lượng văn bản rất lớn; Fine-tuning huấn luyện tiếp mô hình đó trên dữ liệu nhỏ hơn cho một tác vụ cụ thể",
    [("Pretraining dùng dữ liệu nhỏ cho tác vụ cụ thể; Fine-tuning học tổng quát từ văn bản rất lớn", "Đảo ngược vai trò của hai giai đoạn."),
     ("Fine-tuning huấn luyện lại mô hình từ weight ngẫu nhiên và bỏ hoàn toàn kết quả của Pretraining để tránh nhiễm kiến thức cũ từ dữ liệu ban đầu", "Fine-tuning bắt đầu từ weight đã pretrain để tận dụng tri thức học được."),
     ("Pretraining chỉ thay đổi nội dung prompt mà không cập nhật weight của mô hình", "Pretraining cập nhật weight; việc chỉ thay đổi prompt là Prompt Engineering.")],
    "Pretraining cho mô hình hiểu ngôn ngữ chung từ dữ liệu khổng lồ. Fine-tuning (một dạng Transfer Learning) tiếp tục huấn luyện trên dữ liệu chuyên biệt, ví dụ phân loại tin nhắn theo lĩnh vực, để mô hình thích nghi với tác vụ đó.",
    NB, 'LLM: pretraining vs fine-tuning'))

# 16. MVP
M3.append(mcq(
    'e1-m3-16',
    "Một nhóm muốn làm ứng dụng nhận diện hóa đơn bằng ảnh. Cách tiếp cận nào phù hợp với tư duy MVP (Minimum Viable Product)?",
    "Làm bản đơn giản cho một loại hóa đơn phổ biến, cho người dùng thật thử và thu phản hồi để cải tiến",
    [("Thu thập đủ mọi loại hóa đơn của nhiều năm và hoàn thiện mô hình hoàn chỉnh trước khi cho bất kỳ người dùng nào dùng thử", "Chờ hoàn hảo trước khi thử sẽ chậm và rủi ro làm sai nhu cầu thật."),
     ("Chọn mô hình lớn nhất có thể rồi mới xác định bài toán cần giải", "Cần xác định bài toán và nhu cầu trước khi chọn mô hình."),
     ("Chỉ phát hành khi độ chính xác trên tập train đạt 100%", "Độ chính xác trên tập train không phản ánh chất lượng thực tế và 100% thường là dấu hiệu Overfitting.")],
    "MVP là phiên bản tối thiểu nhưng đủ dùng để kiểm chứng giá trị với người dùng thật. Cách làm đúng là bắt đầu nhỏ (một loại hóa đơn), đo chất lượng trên dữ liệu thật, rồi mở rộng dần theo phản hồi.",
    NB, 'AI Product: MVP'))

# =====================================================================================
# MODULE 4 — LOGIC, ĐẠO ĐỨC VÀ HÀNH VI (15)
# =====================================================================================
M4 = []

# --- Logic (5)
seq1 = [3]
for _ in range(4): seq1.append(seq1[-1] * 2 + 1)
assert seq1 == [3, 7, 15, 31, 63]
M4.append(mcq(
    'e1-m4-01',
    "Tìm số tiếp theo của dãy: 3, 7, 15, 31, ...",
    "63",
    [("62", "Nhân đôi 31 nhưng quên cộng 1."),
     ("47", "Cộng thêm 16 như một quy luật cố định nhưng các khoảng cách tăng gấp đôi, không cố định."),
     ("65", "Không khớp quy luật nhân 2 cộng 1.")],
    "Mỗi số bằng số liền trước nhân 2 rồi cộng 1: $3\\to7\\to15\\to31\\to63$. Hiệu giữa các số liên tiếp là 4, 8, 16, 32.",
    H, 'Logic: dãy số'))

seq2 = [2]
for d in range(1, 5): seq2.append(seq2[-1] + d)
assert seq2 == [2, 3, 5, 8, 12] and seq2[-1] + 5 == 17
M4.append(mcq(
    'e1-m4-02',
    "Tìm số tiếp theo của dãy: 2, 3, 5, 8, 12, ...",
    "17",
    [("16", "Cộng thêm 4 như bước trước, nhưng phần cộng thêm tăng dần mỗi bước."),
     ("18", "Cộng thêm 6 là bỏ qua một bước trong quy luật tăng dần."),
     ("20", "Nhân 5/3 xấp xỉ không phải quy luật của dãy.")],
    "Hiệu giữa các số liên tiếp là 1, 2, 3, 4 nên hiệu tiếp theo là 5. Vậy số tiếp theo là $12 + 5 = 17$.",
    NB, 'Logic: quy luật'))

M4.append(mcq(
    'e1-m4-03',
    "Hệ thống gắn nhãn \"cần duyệt\" cho email nếu: (email có đường link) AND (NOT người gửi nằm trong danh bạ). Email nào sau đây sẽ bị gắn nhãn \"cần duyệt\"?",
    "Email có link, người gửi không nằm trong danh bạ",
    [("Email có link, người gửi nằm trong danh bạ", "Điều kiện NOT (người gửi trong danh bạ) không thỏa nên không bị gắn nhãn."),
     ("Email không có link, người gửi không nằm trong danh bạ", "Thiếu điều kiện có link nên phép AND cho kết quả sai."),
     ("Email không có link, người gửi nằm trong danh bạ", "Cả hai vế của AND đều không thỏa.")],
    "Phép AND chỉ đúng khi cả hai vế đúng: có link và NOT (trong danh bạ) tức là người gửi không có trong danh bạ.",
    NB, 'Logic: AND/OR/NOT'))

M4.append(mcq(
    'e1-m4-04',
    "Quy tắc của hệ thống: \"Nếu email là spam thì nó bị chuyển vào thư rác\". Một email đã bị chuyển vào thư rác. Kết luận nào là hợp lý?",
    "Chưa thể chắc chắn đó là spam vì có thể còn nguyên nhân khác dẫn tới việc chuyển vào thư rác",
    [("Chắc chắn đó là spam, vì quy tắc nói rằng spam thì bị chuyển vào thư rác nên chiều ngược lại cũng đúng", "Đây là lỗi đảo mệnh đề: quy tắc chỉ nói spam là điều kiện đủ, không nói đó là điều kiện cần."),
     ("Chắc chắn đó không phải spam vì spam phải bị chặn hoàn toàn", "Quy tắc không nói gì về việc chặn hoàn toàn."),
     ("Chắc chắn email đó chứa đường link", "Quy tắc không liên quan tới đường link.")],
    "Quy tắc \"spam ⇒ vào thư rác\" cho biết spam là điều kiện đủ để vào thư rác, nhưng không phải điều kiện cần. Email có thể vào thư rác vì lý do khác (ví dụ người dùng tự chuyển), nên từ kết quả không suy ngược chắc chắn ra nguyên nhân.",
    H, 'Logic: điều kiện cần và đủ'))

M4.append(mcq(
    'e1-m4-05',
    "Dữ liệu cho thấy vào mùa hè, doanh số kem và số vụ đuối nước đều tăng. Kết luận nào hợp lý nhất?",
    "Hai đại lượng cùng tăng do cùng chịu ảnh hưởng của thời tiết nóng; chưa đủ để kết luận cái này gây ra cái kia",
    [("Bán kem gây ra các vụ đuối nước, vì vậy cần hạn chế hoặc cấm bán kem ở khu vực bơi lội để giảm số vụ tai nạn mùa hè", "Tương quan không đồng nghĩa với quan hệ nhân quả."),
     ("Đuối nước làm tăng nhu cầu ăn kem của người dân", "Không có bằng chứng cho chiều nhân quả này."),
     ("Hai đại lượng không liên quan vì không thể cùng tăng một cách tự nhiên", "Dữ liệu cho thấy chúng cùng tăng (có tương quan), chỉ khác là nguyên nhân chung là yếu tố thứ ba.")],
    "Đây là ví dụ kinh điển của tương quan khác nhân quả: yếu tố thứ ba (thời tiết nóng, nhiều người đi bơi) làm cả hai đại lượng cùng tăng. Cần thiết kế phân tích khác để kiểm chứng nhân quả.",
    H, 'Logic: nguyên nhân – kết quả'))

# --- Đạo đức AI (5)
M4.append(mcq(
    'e1-m4-06',
    "Một mô hình nhận diện khuôn mặt được huấn luyện chủ yếu trên ảnh của một nhóm người nên nhận diện sai nhiều hơn ở các nhóm khác. Hướng xử lý hợp lý nhất là:",
    "Bổ sung dữ liệu đa dạng hơn và đánh giá độ chính xác riêng cho từng nhóm trước khi triển khai",
    [("Tăng số epoch và thời gian huấn luyện để mô hình học kỹ hơn trên dữ liệu hiện có, hy vọng lỗi tự giảm dần", "Dữ liệu thiên lệch vẫn gây bias dù huấn luyện lâu hơn, thậm chí làm bias rõ hơn."),
     ("Chấp nhận vì accuracy tổng thể trên toàn bộ tập test vẫn cao", "Accuracy tổng thể có thể che khuất sai số lớn ở nhóm thiểu số."),
     ("Loại các ảnh khó nhận diện khỏi tập test để kết quả đẹp hơn", "Loại dữ liệu khó khỏi tập test che giấu vấn đề thay vì giải quyết.")],
    "Bias thường bắt nguồn từ dữ liệu huấn luyện thiếu đại diện. Cần cải thiện độ đa dạng của dữ liệu và đo hiệu năng theo từng nhóm để đảm bảo công bằng (Fairness) trước khi sử dụng.",
    H, 'AI Ethics: bias & fairness'))

M4.append(mcq(
    'e1-m4-07',
    "Nhóm của bạn muốn dùng email thật của khách hàng để huấn luyện bộ lọc spam. Cách làm đúng đắn nhất là:",
    "Chỉ dùng khi có cơ sở hợp lệ, ẩn danh hóa thông tin nhận dạng và dùng đúng mục đích đã thông báo cho khách hàng",
    [("Dùng toàn bộ vì dữ liệu đã nằm trong hệ thống của công ty", "Dữ liệu cá nhân phải được dùng đúng mục đích và có cơ sở hợp lệ, không chỉ vì công ty đang lưu trữ."),
     ("Gửi nguyên văn email cho đội ngoài công ty để gắn nhãn nhanh hơn mà không che bất kỳ thông tin cá nhân nào trong nội dung", "Chia sẻ dữ liệu cá nhân chưa được bảo vệ làm tăng nguy cơ lộ thông tin."),
     ("Chỉ che tên người gửi nhưng giữ nguyên số điện thoại và địa chỉ trong nội dung", "Số điện thoại và địa chỉ vẫn nhận dạng được cá nhân nên chưa đạt yêu cầu ẩn danh.")],
    "Data Privacy yêu cầu dùng dữ liệu cá nhân có mục đích rõ ràng, tối thiểu cần thiết, được bảo vệ và ẩn danh hóa các thông tin nhận dạng như tên, số điện thoại, địa chỉ.",
    H, 'AI Ethics: data privacy'))

M4.append(mcq(
    'e1-m4-08',
    "Explainability (khả năng giải thích) của một hệ thống AI có nghĩa là gì?",
    "Có thể giải thích vì sao mô hình đưa ra một dự đoán cụ thể để con người hiểu và kiểm tra",
    [("Mô hình có thể chạy nhanh và mượt mà ngay cả trên thiết bị có cấu hình thấp như điện thoại", "Đó là hiệu năng/tốc độ, không phải khả năng giải thích."),
     ("Mô hình đạt độ chính xác cao trên tập test", "Độ chính xác cao không đồng nghĩa với việc có thể giải thích quyết định."),
     ("Công bố toàn bộ dữ liệu huấn luyện lên Internet", "Công khai dữ liệu có thể vi phạm quyền riêng tư và không phải là giải thích dự đoán.")],
    "Explainability giúp người dùng và người kiểm tra hiểu lý do của quyết định (ví dụ yếu tố nào ảnh hưởng nhất đến một dự đoán), từ đó phát hiện sai sót, bias và xây dựng niềm tin.",
    NB, 'AI Ethics: explainability'))

M4.append(mcq(
    'e1-m4-09',
    "Bạn dùng chatbot AI để viết báo cáo; chatbot đưa ra một số liệu thống kê và trích dẫn một bài báo. Bạn nên làm gì trước khi đưa vào báo cáo?",
    "Đối chiếu số liệu và bài báo với nguồn gốc đáng tin cậy; không xác minh được thì không đưa vào báo cáo",
    [("Dùng luôn vì chatbot trả lời rất tự tin, có số liệu chi tiết và trích dẫn bài báo cụ thể nên khả năng cao là chính xác", "AI có thể bịa số liệu và nguồn (hallucination) dù giọng văn rất chắc chắn."),
     ("Dùng và ghi chú \"theo AI\" để không phải chịu trách nhiệm về nội dung", "Ghi chú không loại bỏ trách nhiệm xác minh thông tin của người dùng."),
     ("Chỉ kiểm tra chính tả và văn phong rồi đưa vào", "Văn phong tốt không đảm bảo thông tin đúng.")],
    "Nội dung do AI tạo ra có thể sai hoặc bịa (hallucination). Người dùng chịu trách nhiệm kiểm chứng số liệu và nguồn trích dẫn bằng tài liệu gốc trước khi sử dụng.",
    VD, 'AI Ethics: kiểm chứng nội dung AI'))

M4.append(mcq(
    'e1-m4-10',
    "Human-in-the-loop trong hệ thống AI có nghĩa là gì?",
    "Con người tham gia kiểm tra, chỉnh sửa hoặc quyết định cuối cùng ở các bước quan trọng",
    [("AI vận hành tự động hoàn toàn, không có sự can thiệp của con người", "Đây là tự động hóa hoàn toàn, trái với Human-in-the-loop."),
     ("Con người chỉ gắn nhãn dữ liệu ban đầu rồi không tham gia nữa", "Human-in-the-loop yêu cầu con người tham gia liên tục ở các bước cần thiết."),
     ("Mô hình được chạy lặp lại nhiều vòng trên máy chủ mà không cần ai theo dõi", "Đây là mô tả quá trình lặp tự động, không phải sự tham gia của con người.")],
    "Human-in-the-loop giữ con người trong vòng kiểm soát: xem xét kết quả, sửa lỗi và đưa ra quyết định cuối cùng, đặc biệt với các quyết định có hậu quả lớn đến con người.",
    NB, 'AI Ethics: human-in-the-loop'))

# --- Hành vi (5)
M4.append(mcq(
    'e1-m4-11',
    "Mentor góp ý rằng báo cáo của bạn chỉ dùng Accuracy để đánh giá mô hình trên dữ liệu mất cân bằng. Bạn hơi khó chịu. Phản ứng hợp lý nhất là:",
    "Hỏi thêm ví dụ cụ thể, kiểm tra lại bằng Precision/Recall và cập nhật báo cáo",
    [("Giải thích dài dòng rằng Accuracy là đủ để giữ nguyên báo cáo", "Bảo vệ cách làm cũ mà không xem xét góp ý làm mất cơ hội cải thiện."),
     ("Im lặng, không thay đổi gì và hy vọng mentor quên đi", "Né tránh phản hồi không giúp báo cáo tốt hơn."),
     ("Nhờ một đồng nghiệp khác sửa hộ phần đánh giá", "Bạn cần chủ động hiểu và tự cải thiện phần việc của mình.")],
    "Tiếp nhận phản hồi tốt là tìm hiểu lý do, kiểm chứng bằng dữ liệu và điều chỉnh sản phẩm. Với dữ liệu mất cân bằng, Accuracy có thể gây hiểu nhầm nên cần thêm Precision/Recall.",
    NB, 'Behavior: tiếp nhận phản hồi'))

M4.append(mcq(
    'e1-m4-12',
    "Trong nhóm, hai bạn bất đồng về việc chọn mô hình A hay mô hình B cho bài toán. Cách giải quyết hợp lý nhất là:",
    "Thống nhất tiêu chí đánh giá, chạy thử hai mô hình trên cùng tập validation rồi quyết định dựa trên số liệu",
    [("Bỏ phiếu theo ai thuyết phục hay nói to hơn", "Quyết định theo sức thuyết phục cảm tính thay vì bằng chứng."),
     ("Giao cho trưởng nhóm tự chọn mô hình mà họ quen thuộc nhất, vì đó là người chịu trách nhiệm cuối cùng về kết quả", "Chọn theo sự quen thuộc có thể bỏ qua mô hình tốt hơn."),
     ("Mỗi người làm riêng một mô hình rồi nộp hai bản mà không so sánh", "Không giải quyết bất đồng và gây lãng phí công sức.")],
    "Giải quyết bất đồng dựa trên dữ liệu: thống nhất metric, so sánh công bằng trên cùng tập validation và thời gian/tài nguyên, rồi chọn phương án có bằng chứng tốt hơn.",
    H, 'Behavior: bất đồng trong nhóm'))

M4.append(mcq(
    'e1-m4-13',
    "Bạn được giao dự đoán doanh thu tháng sau nhưng yêu cầu không nói rõ đơn vị tiền tệ và khoảng thời gian dữ liệu cần dùng. Bạn nên làm gì?",
    "Ghi lại các giả định, hỏi người giao việc để làm rõ và tiến hành trước phần không phụ thuộc vào thông tin còn thiếu",
    [("Dừng toàn bộ công việc và chờ cho đến khi người giao việc cung cấp đầy đủ mọi thông tin cần thiết rồi mới bắt đầu làm", "Chờ đợi hoàn toàn gây chậm tiến độ, trong khi một phần công việc vẫn có thể làm."),
     ("Tự đoán theo cách dễ nhất và không báo cho ai về các giả định", "Giả định không được công khai dễ dẫn đến kết quả sai mà không ai phát hiện."),
     ("Làm theo cách nhanh nhất rồi nộp để người khác tự phát hiện lỗi", "Đẩy trách nhiệm kiểm tra cho người khác không phải cách làm chuyên nghiệp.")],
    "Khi thiếu thông tin, nên chủ động làm rõ, công khai các giả định và vẫn tiến hành các phần chắc chắn để tiết kiệm thời gian.",
    NB, 'Behavior: thiếu thông tin'))

M4.append(mcq(
    'e1-m4-14',
    "Sau khi gửi báo cáo, bạn phát hiện mình đã chuẩn hóa dữ liệu trên toàn bộ tập dữ liệu trước khi chia train/test (gây Data Leakage), nên kết quả báo cáo cao hơn thực tế. Bạn nên làm gì?",
    "Báo ngay cho nhóm và người nhận, chạy lại đúng quy trình và gửi số liệu đã chỉnh sửa kèm giải thích",
    [("Giữ nguyên vì chênh lệch kết quả có vẻ không lớn", "Không thể bỏ qua sai sót khi chưa đo được mức ảnh hưởng thực."),
     ("Đợi xem có ai phát hiện ra lỗi hay không", "Chờ bị phát hiện thay vì chủ động thừa nhận làm mất niềm tin."),
     ("Âm thầm sửa lại file nguồn và chạy lại mà không thông báo cho ai, báo cáo cũ vẫn tiếp tục được mọi người sử dụng", "Người đang dùng báo cáo cũ vẫn bị thông tin sai dẫn dắt.")],
    "Thừa nhận và sửa chữa sai sót kịp thời là biểu hiện của sự trung thực và trách nhiệm. Data Leakage làm kết quả đánh giá không còn đáng tin, nên cần chạy lại và thông báo số liệu mới.",
    VD, 'Behavior: thừa nhận sai sót'))

runs = [78, 80, 79, 92, 81]
assert float(np.mean(runs)) == 82.0
M4.append(mcq(
    'e1-m4-15',
    "Bạn chạy một thí nghiệm 5 lần và thu được accuracy: 78%, 80%, 79%, 92%, 81%. Cách trình bày kết quả nào trung thực nhất?",
    "Báo cáo cả 5 kết quả (hoặc trung bình kèm độ lệch chuẩn) và nêu rõ lần 92% là bất thường",
    [("Chỉ báo cáo 92% vì đây là kết quả tốt nhất", "Chọn lọc kết quả đẹp nhất gây hiểu sai về hiệu năng thực tế."),
     ("Bỏ lần 78% và báo trung bình 4 lần còn lại", "Loại kết quả không thuận lợi mà không có lý do chính đáng là thao túng dữ liệu."),
     ("Báo trung bình 82% rồi xóa lần chạy thấp nhất khỏi bảng kết quả, sau đó tính lại trung bình cho đẹp hơn", "Việc xóa lần thấp nhất làm sai lệch trung bình thực tế.")],
    "Trung thực trong báo cáo nghĩa là trình bày đầy đủ kết quả, không chọn lọc. Trung bình 5 lần là $(78+80+79+92+81)/5 = 82\\%$; nên nêu rõ độ biến thiên và nghi vấn về lần 92%.",
    H, 'Behavior: trung thực khi báo cáo'))


# ----- kiểm tra độ dài đáp án đúng (không để thường xuyên dài nhất)
if __name__ == "__main__":
    longest = sum(1 for q in M1 + M3 + M4 if len(q['correct']) > max(len(w[0]) for w in q['wrong']))
    print(f"Câu có đáp án đúng dài nhất (chặt): {longest}/45")
    verify(1, M1, M2, M3, M4)
