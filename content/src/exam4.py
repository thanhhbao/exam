"""ĐỀ THI THỬ SỐ 4 — ngữ cảnh: giao thông, nông nghiệp, thời tiết, giáo dục, robot/IoT."""
import numpy as np
from lib import mcq, coding, verify

NB, HI, VD = 'nhận biết', 'hiểu', 'vận dụng'


def bm(M):
    return r"\begin{bmatrix}" + r"\\".join("&".join(str(x) for x in row) for row in M) + r"\end{bmatrix}"


# ======================================================================
# MODULE 1 — TOÁN VÀ TƯ DUY ĐỊNH LƯỢNG (14)
# ======================================================================
A3 = np.array([[1, 2, 0], [3, -1, 2]])
B3 = np.array([[2, 1], [0, 3], [1, -2]])
P3 = A3 @ B3
assert P3.tolist() == [[2, 7], [8, -4]]
Bs = np.array([[5, 0], [2, 1]]); As = np.array([[1, 2], [3, 4]])
H = As * Bs; MM = As @ Bs
assert H.tolist() == [[5, 0], [6, 4]] and MM.tolist() == [[9, 2], [23, 4]]
assert (As + Bs).tolist() == [[6, 2], [5, 5]]

u = np.array([2, -1, 4]); v = np.array([3, 5, 1])
assert int(u @ v) == 5 and int(abs(u) @ abs(v)) == 15 and 6 - 5 - 4 == -3
assert np.linalg.norm([5, 12]) == 13 and 5 + 12 == 17 and 13 ** 2 == 169 and 12 - 5 == 7
rain = [10, 12, 11, 13, 94]
assert np.mean(rain) == 28 and np.median(rain) == 12 and rain[len(rain) // 2] == 11
assert 45 / 60 == 0.75 and 45 / 100 == 0.45 and round(45 / 55, 3) == 0.818 and 55 / 100 == 0.55
assert abs(3 / 10 * 2 / 9 - 1 / 15) < 1e-12 and round(0.3 * 0.3, 2) == 0.09 and round(2 / 9, 3) == 0.222
pD, pA_D, pA_nD = 0.2, 0.9, 0.1
pA = pD * pA_D + (1 - pD) * pA_nD
assert round(pD * pA_D / pA, 2) == 0.69 and round(1 - pD * pA_D / pA, 2) == 0.31 and round(pD * pA_D, 2) == 0.18
w = 1.0
def L_grad(w): return 2 * (w - 5)
traj = [w]
for _ in range(3):
    w = w - 0.1 * L_grad(w); traj.append(round(w, 4))
assert traj == [1.0, 1.8, 2.44, 2.952], traj
w = 1.0
for _ in range(3): w = w - 0.1 * (w - 5)          # quên hệ số 2
assert round(w, 3) == 2.084
w = 1.0
for _ in range(3): w = w + 0.1 * L_grad(w)         # đi cùng chiều gradient
assert round(w, 3) == -1.912
assert 2 * (1 - 4) == -6

M1 = [
    mcq('e4-m1-01',
        r"Một robot nông nghiệp ghi dữ liệu từ 3 cảm biến (nhiệt độ, độ ẩm, ánh sáng) tại 4 thời điểm và lưu trong ma trận $S$ có shape $(3, 4)$. Ma trận chuyển vị $S^T$ có shape nào?",
        r"$(4, 3)$",
        [(r"$(3, 4)$", "Chuyển vị hoán đổi số hàng và số cột nên shape không thể giữ nguyên khi ma trận không vuông."),
         (r"$(12, 1)$", "Đó là kết quả khi duỗi (flatten) ma trận thành một cột, không phải phép chuyển vị."),
         (r"$(4, 4)$", r"Chuyển vị biến $(3, 4)$ thành $(4, 3)$ chứ không tạo ra ma trận vuông.")],
        r"Chuyển vị hoán đổi hàng và cột: ma trận $(m, n)$ trở thành $(n, m)$, nên $(3, 4)$ thành $(4, 3)$.",
        NB, 'Linear Algebra: transpose & shape'),

    mcq('e4-m1-02',
        r"Hai vector vận tốc $\mathbf{u}=[2, -1, 4]$ và $\mathbf{v}=[3, 5, 1]$. Tích vô hướng $\mathbf{u}\cdot\mathbf{v}$ bằng bao nhiêu?",
        r"$5$",
        [(r"$[6, -5, 4]$", "Đây là tích từng phần tử (element-wise); tích vô hướng còn cộng các tích đó lại thành một số."),
         (r"$15$", r"Kết quả này bỏ qua dấu âm của $(-1)\cdot 5$; đúng ra phải là $6-5+4$."),
         (r"$-3$", r"Sai dấu ở số hạng cuối: $4\cdot 1=+4$ chứ không phải $-4$.")],
        r"$\mathbf{u}\cdot\mathbf{v}=2\cdot3+(-1)\cdot5+4\cdot1=6-5+4=5$.",
        HI, 'Linear Algebra: dot product'),

    mcq('e4-m1-03',
        r"Cho $A=" + bm(A3.tolist()) + r"$ (shape $2\times3$) và $B=" + bm(B3.tolist()) + r"$ (shape $3\times2$). Kết quả của $AB$ là?",
        r"$" + bm(P3.tolist()) + r"$",
        [(r"$" + bm(P3.T.tolist()) + r"$", "Đây là ma trận chuyển vị của kết quả đúng: phần tử hàng $i$, cột $j$ của $AB$ là tích hàng $i$ của $A$ với cột $j$ của $B$."),
         (r"$" + bm([[2, 7], [8, 4]]) + r"$", r"Sai dấu ở phần tử cuối: $3\cdot1+(-1)\cdot3+2\cdot(-2)=-4$, không phải $+4$."),
         ("Không nhân được vì hai ma trận có kích thước khác nhau", r"Hai ma trận nhân được khi số cột của $A$ (3) bằng số hàng của $B$ (3); kết quả có shape $2\times2$.")],
        r"Mỗi phần tử $(AB)_{ij}$ là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$. Hàng 1: $1\cdot2+2\cdot0+0\cdot1=2$ và $1\cdot1+2\cdot3+0\cdot(-2)=7$. Hàng 2: $3\cdot2+(-1)\cdot0+2\cdot1=8$ và $3\cdot1+(-1)\cdot3+2\cdot(-2)=-4$. Vậy $AB=" + bm(P3.tolist()) + r"$.",
        VD, 'Linear Algebra: matrix multiplication'),

    mcq('e4-m1-04',
        r"Vector độ lệch vị trí của một robot là $\mathbf{d}=[5, 12]$ (đơn vị: mét). Độ dài (chuẩn L2) $\|\mathbf{d}\|_2$ là bao nhiêu?",
        r"$13$",
        [(r"$17$", "Đây là tổng các trị tuyệt đối (chuẩn L1), không phải chuẩn L2."),
         (r"$169$", "Đây là tổng bình phương, còn thiếu bước lấy căn bậc hai."),
         (r"$7$", "Chuẩn L2 không phải hiệu của các thành phần mà là căn của tổng bình phương.")],
        r"$\|\mathbf{d}\|_2=\sqrt{5^2+12^2}=\sqrt{25+144}=\sqrt{169}=13$.",
        NB, 'Linear Algebra: vector norm'),

    mcq('e4-m1-05',
        r"Cho $A=" + bm(As.tolist()) + r"$ và $B=" + bm(Bs.tolist()) + r"$. Tích từng phần tử (element-wise, Hadamard) $A\odot B$ là?",
        r"$" + bm(H.tolist()) + r"$",
        [(r"$" + bm(MM.tolist()) + r"$", "Đây là kết quả của phép nhân ma trận $AB$, không phải phép nhân từng phần tử."),
         (r"$" + bm((As + Bs).tolist()) + r"$", "Đây là phép cộng ma trận $A+B$."),
         (r"$" + bm(H.T.tolist()) + r"$", "Đây là chuyển vị của kết quả đúng; phép nhân từng phần tử giữ nguyên vị trí các phần tử.")],
        r"Nhân từng cặp phần tử cùng vị trí: $1\cdot5=5$, $2\cdot0=0$, $3\cdot2=6$, $4\cdot1=4$.",
        HI, 'Linear Algebra: element-wise multiplication'),

    mcq('e4-m1-06',
        r"Một lớp fully connected nhận vector đầu vào $\mathbf{x}$ gồm 5 đặc trưng (nhiệt độ, độ ẩm, áp suất, ...) và có 3 neuron. Lớp tính $\mathbf{z}=W\mathbf{x}+\mathbf{b}$ với $\mathbf{x}$ là vector cột. Ma trận trọng số $W$ có shape nào?",
        r"$(3, 5)$",
        [(r"$(5, 3)$", r"Với $\mathbf{x}$ là vector cột $(5,1)$, $W$ phải có 5 cột để nhân được; shape $(5,3)$ chỉ đúng với quy ước $\mathbf{x}W$."),
         (r"$(3, 3)$", "Số cột của $W$ phải khớp số đặc trưng đầu vào (5), không phải số neuron."),
         (r"$(15, 1)$", "Đây là shape khi duỗi 15 trọng số thành một cột, không phải ma trận trọng số của lớp.")],
        r"Mỗi neuron có 5 trọng số (một cho mỗi đặc trưng), nên với 3 neuron ta có 3 hàng và 5 cột: $W$ shape $(3,5)$, nhân với $\mathbf{x}$ shape $(5,1)$ cho $\mathbf{z}$ shape $(3,1)$.",
        HI, 'Linear Algebra: weight matrix in a layer'),

    mcq('e4-m1-07',
        r"Lượng mưa 5 ngày liên tiếp tại một trạm (mm) ghi theo thứ tự: $10, 12, 11, 13, 94$ (ngày cuối có mưa rất lớn). Giá trị nào đại diện tốt hơn cho lượng mưa thông thường?",
        r"Median $=12$ mm, vì không bị kéo lệch bởi giá trị $94$ mm",
        [(r"Mean $=28$ mm, vì dùng mọi giá trị nên luôn đại diện tốt nhất", "Mean nhạy cảm với giá trị ngoại lai: một ngày $94$ mm kéo trung bình lên $28$ mm, cao hơn hẳn bốn ngày còn lại."),
         (r"Median $=11$ mm, vì là phần tử ở giữa dãy theo thứ tự ghi", "Phải sắp xếp dữ liệu trước khi lấy median: $10, 11, 12, 13, 94$ nên median là $12$."),
         (r"Mean $=28$ mm, vì mean và median luôn bằng nhau", "Mean và median chỉ bằng nhau trong trường hợp đặc biệt (ví dụ dữ liệu đối xứng); ở đây $28\neq12$.")],
        r"Sắp xếp: $10, 11, 12, 13, 94$ nên median $=12$; mean $=(10+12+11+13+94)/5=28$. Median ít bị ảnh hưởng bởi giá trị ngoại lai nên phản ánh tốt hơn lượng mưa thông thường.",
        NB, 'Statistics: mean vs median'),

    mcq('e4-m1-08',
        r"Khảo sát 100 học sinh: 60 em dùng ứng dụng luyện toán (trong đó 45 em đạt điểm cao); 40 em không dùng (trong đó 10 em đạt điểm cao). Chọn ngẫu nhiên một em trong nhóm dùng ứng dụng. Xác suất em đó đạt điểm cao là bao nhiêu?",
        r"$0.75$",
        [(r"$0.45$", "Đây là xác suất em được chọn vừa dùng ứng dụng vừa đạt điểm cao trên toàn bộ 100 em, chưa giới hạn trong nhóm dùng ứng dụng."),
         (r"$0.82$", r"Đây là $P(\text{dùng}\mid\text{cao})=45/55$: đã đảo ngược chiều của điều kiện."),
         (r"$0.55$", "Đây là xác suất đạt điểm cao trên toàn bộ 100 em, không điều kiện theo việc dùng ứng dụng.")],
        r"Xác suất có điều kiện: $P(\text{cao}\mid\text{dùng})=\frac{45}{60}=0.75$ (chỉ xét 60 em trong nhóm dùng ứng dụng).",
        HI, 'Probability: conditional probability'),

    mcq('e4-m1-09',
        r"Một hộp có 10 cảm biến độ ẩm, trong đó 3 cái bị lỗi. Lấy lần lượt 2 cảm biến, không hoàn lại. Xác suất cả hai cái đều lỗi là bao nhiêu?",
        r"$\frac{1}{15}\approx 0.067$",
        [(r"$0.09$", "Đây là kết quả khi lấy có hoàn lại ($0.3\times0.3$); ở đây biến cố thứ hai phụ thuộc vào lần lấy đầu."),
         (r"$0.3$", "Đây chỉ là xác suất cái đầu tiên bị lỗi; chưa tính cái thứ hai."),
         (r"$\frac{2}{9}\approx 0.222$", "Đây là xác suất cái thứ hai lỗi khi biết cái đầu đã lỗi; cần nhân thêm xác suất cái đầu lỗi.")],
        r"Không hoàn lại nên hai lần lấy phụ thuộc nhau: $P=\frac{3}{10}\times\frac{2}{9}=\frac{6}{90}=\frac{1}{15}\approx0.067$.",
        HI, 'Probability: dependent events'),

    mcq('e4-m1-10',
        r"Lượng mưa tháng ở hai trạm đều xấp xỉ phân phối Normal với cùng mean $=100$ mm; trạm A có độ lệch chuẩn $5$ mm, trạm B có độ lệch chuẩn $20$ mm. Phát biểu nào đúng?",
        r"Lượng mưa trạm B dao động rộng hơn quanh $100$ mm so với trạm A",
        [(r"Trạm B có lượng mưa trung bình cao hơn trạm A", "Hai trạm có cùng mean; độ lệch chuẩn đo mức độ phân tán chứ không đo giá trị trung bình."),
         (r"Đường cong Normal của trạm A rộng và thấp hơn của trạm B", "Độ lệch chuẩn nhỏ cho đường cong hẹp và cao; trạm A có độ lệch chuẩn nhỏ hơn nên hẹp hơn."),
         (r"Mỗi tháng hai trạm luôn có đúng cùng lượng mưa vì mean bằng nhau", "Mean bằng nhau chỉ nói về giá trị trung tâm, từng tháng vẫn có thể khác nhau, nhiều hay ít tuỳ độ lệch chuẩn.")],
        r"Mean xác định vị trí trung tâm của đường cong Normal, độ lệch chuẩn xác định độ rộng. Độ lệch chuẩn $20>5$ nên dữ liệu của trạm B phân tán rộng hơn.",
        NB, 'Statistics: Normal distribution'),

    mcq('e4-m1-11',
        r"Ở một vùng trồng trọt, 20% số mùa vụ có hạn hán. Cảm biến cảnh báo hạn đúng 90% khi có hạn, nhưng cũng báo nhầm 10% khi không có hạn. Cảm biến vừa báo động. Xác suất thực sự có hạn xấp xỉ bao nhiêu?",
        r"$\approx 0.69$",
        [(r"$0.90$", r"Đây là $P(\text{báo}\mid\text{hạn})$; câu hỏi cần $P(\text{hạn}\mid\text{báo})$, theo chiều ngược lại."),
         (r"$0.18$", r"Đây mới là tử số $P(\text{báo}\mid\text{hạn})P(\text{hạn})$, chưa chia cho xác suất cảnh báo chung."),
         (r"$\approx 0.31$", r"Đây là xác suất không có hạn dù cảm biến báo động, $1-0.69$.")],
        r"Bayes: $P(\text{hạn}\mid\text{báo})=\frac{0.9\times0.2}{0.9\times0.2+0.1\times0.8}=\frac{0.18}{0.26}\approx0.69$.",
        VD, "Probability: Bayes' theorem"),

    mcq('e4-m1-12',
        r"Khi huấn luyện mạng neural, gradient của Loss theo các trọng số cho biết điều gì?",
        r"Hướng làm Loss tăng nhanh nhất; ta đi ngược hướng đó để giảm Loss",
        [(r"Giá trị tối ưu của các trọng số sau khi huấn luyện xong trên toàn bộ tập dữ liệu", "Gradient chỉ là thông tin cục bộ tại điểm hiện tại, không cho biết trực tiếp giá trị tối ưu."),
         (r"Độ chính xác của mô hình trên tập test", "Độ chính xác là Evaluation Metric, không phải ý nghĩa của gradient."),
         (r"Số epoch cần thiết để mô hình hội tụ", "Gradient không cho biết số epoch; số epoch do người huấn luyện chọn hoặc dừng sớm.")],
        r"Gradient là vector các đạo hàm riêng, chỉ về hướng Loss tăng nhanh nhất. Gradient Descent đi ngược hướng này để giảm Loss.",
        NB, 'Calculus: gradient'),

    mcq('e4-m1-13',
        r"Hàm Loss $L(w)=(w-4)^2$. Tại $w=1$, đạo hàm $L'(1)$ và cách điều chỉnh $w$ để giảm Loss là?",
        r"$L'(1)=-6$: cần tăng $w$",
        [(r"$L'(1)=6$: cần giảm $w$", r"Sai dấu: $L'(w)=2(w-4)$ nên $L'(1)=2\cdot(-3)=-6$."),
         (r"$L'(1)=-6$: cần giảm $w$", "Đạo hàm âm nghĩa là Loss đang giảm khi $w$ tăng, vậy phải tăng $w$ (đi ngược dấu đạo hàm)."),
         (r"$L'(1)=-3$: cần tăng $w$", r"Quên hệ số 2 khi đạo hàm: $\frac{d}{dw}(w-4)^2=2(w-4)$.")],
        r"$L'(w)=2(w-4)$ nên $L'(1)=-6<0$: Loss giảm khi $w$ tăng. Cập nhật $w\leftarrow w-\eta L'(w)$ với $-L'(1)>0$ nên $w$ tăng (tiến về điểm cực tiểu $w=4$).",
        HI, 'Calculus: derivative of a loss'),

    mcq('e4-m1-14',
        r"Hàm Loss $L(w)=(w-5)^2$, bắt đầu từ $w_0=1$, learning rate $\eta=0.1$. Sau 3 bước Gradient Descent ($w\leftarrow w-\eta\,L'(w)$), giá trị $w$ là bao nhiêu?",
        r"$2.952$",
        [(r"$2.44$", "Đây là giá trị sau 2 bước; đề yêu cầu 3 bước."),
         (r"$2.084$", r"Quên hệ số 2 trong đạo hàm: $L'(w)=2(w-5)$ chứ không phải $(w-5)$."),
         (r"$-1.912$", "Cộng gradient thay vì trừ nên $w$ đi xa khỏi cực tiểu thay vì tiến lại gần.")],
        r"$L'(w)=2(w-5)$. Bước 1: $w=1-0.1\cdot(-8)=1.8$. Bước 2: $w=1.8-0.1\cdot(-6.4)=2.44$. Bước 3: $w=2.44-0.1\cdot(-5.12)=2.952$.",
        VD, 'Optimization: Gradient Descent steps'),
]

# ======================================================================
# MODULE 2 — LẬP TRÌNH VÀ XỬ LÝ DỮ LIỆU (5 bài tự luận)
# ======================================================================
REF1 = '''def mask_email(email):
    local, domain = email.split("@")
    if len(local) <= 2:
        return "*" * len(local) + "@" + domain
    return local[0] + "*" * (len(local) - 2) + local[-1] + "@" + domain'''

REF2 = '''def average_valid(readings, low, high):
    valid = [v for v in readings.values() if low <= v <= high]
    if not valid:
        return None
    return round(sum(valid) / len(valid), 2)'''

REF3 = '''def gradient_descent(x0, lr, steps):
    x = x0
    for _ in range(steps):
        grad = 2 * (x - 3)
        x = x - lr * grad
    return round(x, 4)'''

REF4 = '''import numpy as np

def cosine_similarity(a, b):
    return round(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))), 4)'''

REF5 = '''import pandas as pd

def top_regions(df, n):
    mean = df.dropna(subset=["san_luong"]).groupby("vung")["san_luong"].mean().reset_index()
    mean = mean.sort_values(["san_luong", "vung"], ascending=[False, True]).head(n)
    return [[v, round(float(m), 1)] for v, m in zip(mean["vung"], mean["san_luong"])]'''

c5_df = [{"vung": "Dong", "san_luong": 5.0}, {"vung": "Dong", "san_luong": 7.0}, {"vung": "Tay", "san_luong": 6.0},
         {"vung": "Tay", "san_luong": None}, {"vung": "Nam", "san_luong": 4.0}]


def _df(rows): return {"$dataframe": rows}


M2 = [
    coding('e4-m2-01', 'Che email học sinh',
           "Để bảo vệ dữ liệu cá nhân, hệ thống cần che bớt địa chỉ email trước khi hiển thị. Viết hàm `mask_email(email)` trả về email đã che: giữ nguyên **ký tự đầu và ký tự cuối** của phần trước `@`, thay các ký tự ở giữa bằng `*`, và giữ nguyên phần tên miền phía sau `@`.",
           'mask_email', 'def mask_email(email):\n    pass',
           [{'input': 'mask_email("nguyen.an@school.edu")', 'output': "n*******n@school.edu"}],
           [{'args': ['nguyen.an@school.edu'], 'expected': 'n*******n@school.edu'},
            {'args': ['hs01@truong.vn'], 'expected': 'h**1@truong.vn'},
            {'args': ['abc@x.com'], 'expected': 'a*c@x.com'},
            {'args': ['minh.tran@edu.vn'], 'expected': 'm*******n@edu.vn', 'hidden': True},
            {'args': ['ab@x.com'], 'expected': '**@x.com', 'hidden': True},
            {'args': ['a@y.org'], 'expected': '*@y.org', 'hidden': True}],
           REF1,
           "Dùng `split('@')` để tách phần local và domain. Nếu phần local dài từ 3 ký tự trở lên, ghép ký tự đầu, `len(local)-2` dấu `*` và ký tự cuối; nếu ngắn hơn thì che toàn bộ.",
           requirements=["Email luôn có đúng một ký tự `@`.", "Nếu phần trước `@` chỉ có 1 hoặc 2 ký tự, thay **toàn bộ** các ký tự đó bằng `*`.", "Phần tên miền giữ nguyên."],
           level=VD, topic='String processing'),

    coding('e4-m2-02', 'Trung bình các số đo hợp lệ',
           "Một trạm IoT gửi số đo nhiệt độ của nhiều cảm biến dưới dạng dictionary `{mã_cảm_biến: nhiệt_độ}`. Một số cảm biến bị nhiễu và cho giá trị vô lý. Viết hàm `average_valid(readings, low, high)` tính **trung bình** các số đo nằm trong đoạn $[low, high]$ (gồm cả hai đầu), làm tròn 2 chữ số thập phân. Nếu không có số đo hợp lệ nào, trả về `None`.",
           'average_valid', 'def average_valid(readings, low, high):\n    pass',
           [{'input': 'average_valid({"s1": 25.5, "s2": 26.0, "s3": -40.0, "s4": 27.5}, 0, 50)', 'output': '26.33'}],
           [{'args': [{"s1": 25.5, "s2": 26.0, "s3": -40.0, "s4": 27.5, "s5": 80.0}, 0, 50], 'expected': 26.33},
            {'args': [{"a": 10, "b": 20}, 10, 20], 'expected': 15.0},
            {'args': [{"a": 100, "b": 200}, 0, 50], 'expected': None},
            {'args': [{"a": 30.0}, 0, 50], 'expected': 30.0, 'hidden': True},
            {'args': [{}, 0, 50], 'expected': None, 'hidden': True},
            {'args': [{"x": 1, "y": 2, "z": 4}, 1, 3], 'expected': 1.5, 'hidden': True}],
           REF2,
           "List comprehension lọc các giá trị trong `readings.values()` thoả `low <= v <= high`. Nếu danh sách rỗng trả `None`, ngược lại lấy `sum/len` rồi `round(..., 2)`.",
           requirements=["Dùng giá trị (value) của dictionary; khoá chỉ là mã cảm biến.", "Cả hai đầu mút `low` và `high` đều được tính là hợp lệ."],
           level=VD, topic='List/Dictionary + list comprehension'),

    coding('e4-m2-03', 'Mô phỏng Gradient Descent',
           "Hàm Loss $f(x)=(x-3)^2$ có đạo hàm $f'(x)=2(x-3)$. Viết hàm `gradient_descent(x0, lr, steps)` bắt đầu từ `x0`, lặp `steps` lần cập nhật $x \\leftarrow x - lr\\cdot f'(x)$, rồi trả về giá trị `x` cuối cùng **làm tròn 4 chữ số thập phân**.",
           'gradient_descent', 'def gradient_descent(x0, lr, steps):\n    pass',
           [{'input': 'gradient_descent(10, 0.5, 1)', 'output': '3.0'}],
           [{'args': [10, 0.5, 1], 'expected': 3.0},
            {'args': [0, 0.25, 2], 'expected': 2.25},
            {'args': [5, 0.1, 3], 'expected': 4.024},
            {'args': [0, 0.1, 0], 'expected': 0.0, 'hidden': True},
            {'args': [3, 0.1, 10], 'expected': 3.0, 'hidden': True},
            {'args': [-1, 0.3, 5], 'expected': 2.959, 'hidden': True}],
           REF3,
           "Mỗi vòng lặp tính gradient `2 * (x - 3)` rồi trừ đi `lr * grad`. Nếu `steps = 0` thì vòng lặp không chạy và trả về `x0`.",
           requirements=["Không dùng thư viện ngoài.", "`steps = 0` thì trả về `x0` (đã làm tròn)."],
           level=VD, topic='Functions + loops (Gradient Descent)'),

    coding('e4-m2-04', 'Độ tương đồng cosine (NumPy)',
           "Hai vector đặc trưng từ cảm biến được biểu diễn bằng `numpy.ndarray`. Viết hàm `cosine_similarity(a, b)` tính độ tương đồng cosine $\\dfrac{a\\cdot b}{\\|a\\|\\,\\|b\\|}$ bằng `np.dot` và `np.linalg.norm`, **làm tròn 4 chữ số thập phân**.",
           'cosine_similarity', 'import numpy as np\n\ndef cosine_similarity(a, b):\n    pass',
           [{'input': 'cosine_similarity(np.array([1, 0]), np.array([1, 1]))', 'output': '0.7071'}],
           [{'args': [{"$ndarray": [1, 0]}, {"$ndarray": [0, 1]}], 'expected': 0.0},
            {'args': [{"$ndarray": [1, 2, 3]}, {"$ndarray": [2, 4, 6]}], 'expected': 1.0},
            {'args': [{"$ndarray": [1, 0]}, {"$ndarray": [1, 1]}], 'expected': 0.7071},
            {'args': [{"$ndarray": [3, 4]}, {"$ndarray": [4, 3]}], 'expected': 0.96, 'hidden': True},
            {'args': [{"$ndarray": [1, 2, 3]}, {"$ndarray": [-1, -2, -3]}], 'expected': -1.0, 'hidden': True},
            {'args': [{"$ndarray": [1, 1, 0]}, {"$ndarray": [0, 1, 1]}], 'expected': 0.5, 'hidden': True}],
           REF4,
           "Tích vô hướng `np.dot(a, b)` chia cho tích hai chuẩn L2. Bọc kết quả bằng `round(float(...), 4)`.",
           requirements=["Dùng NumPy, không dùng vòng lặp Python.", "Không có vector nào là vector 0."],
           level=VD, topic='NumPy: dot product & norm'),

    coding('e4-m2-05', 'Vùng có sản lượng trung bình cao nhất (Pandas)',
           "Bảng dữ liệu `df` (DataFrame) gồm hai cột: `vung` (tên vùng) và `san_luong` (sản lượng lúa của từng thửa ruộng; có thể bị thiếu - `NaN`). Viết hàm `top_regions(df, n)` trả về danh sách `n` vùng có **sản lượng trung bình cao nhất**, dưới dạng `[[tên_vùng, trung_bình], ...]`, trung bình làm tròn 1 chữ số thập phân.\n\nQuy tắc: bỏ các hàng thiếu `san_luong` trước khi tính; sắp xếp giảm dần theo trung bình (chưa làm tròn), nếu bằng nhau thì xếp theo tên vùng tăng dần; nếu có ít hơn `n` vùng thì trả về tất cả các vùng có dữ liệu.",
           'top_regions', 'import pandas as pd\n\ndef top_regions(df, n):\n    pass',
           [{'input': "df = pd.DataFrame({'vung': ['Dong', 'Dong', 'Tay'], 'san_luong': [5.0, 7.0, 6.5]})\ntop_regions(df, 1)", 'output': "[['Tay', 6.5]]"}],
           [{'args': [_df(c5_df), 2], 'expected': [['Dong', 6.0], ['Tay', 6.0]]},
            {'args': [_df([{"vung": "A", "san_luong": 3.5}, {"vung": "A", "san_luong": 4.5}, {"vung": "B", "san_luong": 5.0}]), 1], 'expected': [['B', 5.0]]},
            {'args': [_df([{"vung": "X", "san_luong": None}, {"vung": "Y", "san_luong": 2.0}, {"vung": "Z", "san_luong": 1.0}, {"vung": "Z", "san_luong": 2.0}]), 3], 'expected': [['Y', 2.0], ['Z', 1.5]]},
            {'args': [_df([{"vung": "P", "san_luong": 1.0}, {"vung": "P", "san_luong": 1.0}, {"vung": "P", "san_luong": 2.0}, {"vung": "Q", "san_luong": 1.2}]), 2], 'expected': [['P', 1.3], ['Q', 1.2]], 'hidden': True},
            {'args': [_df([{"vung": "B", "san_luong": 2.0}, {"vung": "A", "san_luong": 2.0}, {"vung": "C", "san_luong": 1.0}]), 2], 'expected': [['A', 2.0], ['B', 2.0]], 'hidden': True},
            {'args': [_df([{"vung": "A", "san_luong": 9.0}, {"vung": "B", "san_luong": 8.0}]), 1], 'expected': [['A', 9.0]], 'hidden': True}],
           REF5,
           "`dropna(subset=['san_luong'])` loại hàng thiếu; `groupby('vung')['san_luong'].mean()` tính trung bình theo vùng; `sort_values` theo trung bình giảm dần và tên vùng tăng dần rồi `head(n)`; cuối cùng làm tròn khi tạo danh sách kết quả.",
           requirements=["Dùng `dropna`, `groupby`, `sort_values`.", "Kết quả là list các cặp `[vùng, trung_bình]` đã sắp xếp."],
           level=VD, topic='Pandas: dropna, groupby, sort_values'),
]

# ======================================================================
# MODULE 3 — KIẾN THỨC AI VÀ SẢN PHẨM AI (16)
# ======================================================================
tp, fp, fn = 40, 10, 20
prec, rec = tp / (tp + fp), tp / (tp + fn)
f1 = 2 * prec * rec / (prec + rec)
assert round(f1, 3) == 0.727 and round((prec + rec) / 2, 3) == 0.733 and prec == 0.8 and round(rec, 3) == 0.667
act = np.array([30, 32, 28, 35]); pred = np.array([29, 34, 28, 32])
mse = np.mean((act - pred) ** 2); rmse = np.sqrt(mse); mae = np.mean(np.abs(act - pred))
assert mse == 3.5 and round(rmse, 2) == 1.87 and mae == 1.5 and np.sum((act - pred) ** 2) == 14

M3 = [
    mcq('e4-m3-01',
        r"Một robot hút bụi tự khám phá căn phòng bằng thử và sai: được cộng điểm khi hút sạch một khu vực và bị trừ điểm khi va vào tường. Qua nhiều lượt, robot tự điều chỉnh hành vi để tổng điểm cao nhất. Đây là loại học nào?",
        "Reinforcement Learning, học qua thưởng và phạt từ môi trường",
        [("Supervised Learning, vì mỗi hành động đều có nhãn đúng cho sẵn", "Robot không được cung cấp nhãn đúng cho từng hành động; nó chỉ nhận tín hiệu thưởng hoặc phạt sau hành động."),
         ("Unsupervised Learning, vì mô hình tự tìm cấu trúc trong dữ liệu không nhãn", "Ở đây có tín hiệu thưởng/phạt và mục tiêu là tối đa hoá điểm, không phải tìm cụm hay cấu trúc dữ liệu."),
         ("Transfer Learning, vì robot tái sử dụng một mô hình đã được huấn luyện từ trước đó", "Đề không nhắc tới việc tái sử dụng mô hình tiền huấn luyện; điểm mấu chốt là học qua thưởng/phạt.")],
        "Reinforcement Learning huấn luyện một agent tương tác với môi trường và học chính sách hành động để tối đa hoá phần thưởng tích luỹ.",
        NB, 'AI Fundamentals: types of learning'),

    mcq('e4-m3-02',
        r"Nhóm huấn luyện mạng neural dự báo mưa. Họ đặt trước learning rate $=0.01$ và batch size $=32$; khi huấn luyện, các trọng số (weights) liên tục được cập nhật; sau đó mô hình đưa ra dự báo cho ngày mai. Phát biểu nào đúng?",
        "Learning rate và batch size là hyperparameters, weights là parameters, dự báo ngày mai là inference",
        [("Weights là hyperparameters vì con người quyết định giá trị khởi tạo của chúng trước khi huấn luyện bắt đầu", "Weights là parameters được học từ dữ liệu qua training; hyperparameters là các thiết lập do người huấn luyện chọn trước."),
         ("Learning rate là parameter vì mô hình học trực tiếp giá trị của nó từ dữ liệu", "Learning rate là hyperparameter do người dùng thiết lập, không được cập nhật bằng gradient như weights."),
         ("Dự báo cho ngày mai vẫn là một phần của training vì dùng dữ liệu mới", "Dự báo bằng mô hình đã huấn luyện là inference; trọng số không bị cập nhật trong bước này.")],
        "Parameters (weights, bias) được học khi training; hyperparameters (learning rate, batch size, ...) được đặt trước. Dùng mô hình đã huấn luyện để dự đoán dữ liệu mới là inference.",
        HI, 'AI Fundamentals: training vs inference, parameters vs hyperparameters'),

    mcq('e4-m3-03',
        r"Phát biểu nào đúng khi so sánh KNN và K-means?",
        "KNN dùng nhãn của các điểm lân cận để dự đoán, K-means chia dữ liệu không nhãn thành K cụm",
        [("Cả hai đều là Unsupervised Learning vì đều dựa trên việc đo khoảng cách giữa các điểm dữ liệu", "KNN là Supervised Learning vì cần nhãn của dữ liệu huấn luyện để dự đoán nhãn mới."),
         ("Chữ K trong cả hai thuật toán đều là số cụm cần tìm", "K trong KNN là số láng giềng gần nhất được tham khảo; chỉ K-means dùng K là số cụm."),
         ("K-means cần nhãn lớp để huấn luyện còn KNN thì không cần nhãn", "Ngược lại: KNN cần nhãn, K-means là thuật toán phân cụm không cần nhãn.")],
        "KNN là thuật toán Supervised (phân loại/hồi quy theo K láng giềng gần nhất có nhãn). K-means là thuật toán Unsupervised dùng để phân cụm dữ liệu không có nhãn.",
        HI, 'ML algorithms: KNN vs K-means'),

    mcq('e4-m3-04',
        r"Random Forest khác một Decision Tree đơn lẻ ở điểm cốt lõi nào?",
        "Nhiều cây được huấn luyện trên các mẫu khác nhau rồi tổng hợp kết quả, nên thường giảm overfitting",
        [("Nó là một cây rất sâu nên luôn chính xác hơn một cây thông thường", "Cây càng sâu càng dễ overfitting; sức mạnh của Random Forest đến từ việc kết hợp nhiều cây chứ không phải một cây sâu."),
         ("Nó chỉ gồm một cây nhưng chọn ngẫu nhiên đặc trưng ở mỗi lần dự đoán", "Random Forest gồm nhiều cây, mỗi cây được huấn luyện độc lập trên mẫu dữ liệu và tập đặc trưng ngẫu nhiên."),
         ("Nó huấn luyện cùng một cây trên cùng dữ liệu nhiều lần rồi lấy trung bình để tăng độ chính xác chung", "Cùng dữ liệu và cùng cách huấn luyện sẽ cho các cây giống nhau; lợi ích nằm ở sự đa dạng giữa các cây.")],
        "Random Forest tạo nhiều cây từ các mẫu bootstrap và tập con đặc trưng ngẫu nhiên, rồi bỏ phiếu (phân loại) hoặc lấy trung bình (hồi quy), nên giảm variance và thường ít overfitting hơn một cây đơn.",
        HI, 'ML algorithms: Decision Tree vs Random Forest'),

    mcq('e4-m3-05',
        r"Logistic Regression thường được dùng cho loại bài toán nào, và đầu ra của nó là gì?",
        r"Phân loại (ví dụ nhị phân); đầu ra là xác suất trong $[0, 1]$ nhờ hàm sigmoid",
        [("Hồi quy giá trị liên tục như giá nông sản, vì tên gọi của mô hình có chứa chữ regression", "Dù tên có chữ regression, Logistic Regression dùng để phân loại; nó dự đoán xác suất thuộc một lớp."),
         ("Phân cụm dữ liệu không nhãn; đầu ra là chỉ số của cụm", "Phân cụm là bài toán Unsupervised như K-means, trong khi Logistic Regression cần nhãn để huấn luyện."),
         ("Phân loại; đầu ra là một số thực bất kỳ trên toàn bộ trục số", "Sigmoid ép đầu ra vào khoảng $(0,1)$ để diễn giải thành xác suất, không phải số thực bất kỳ.")],
        r"Logistic Regression là mô hình phân loại: tính tổ hợp tuyến tính của đặc trưng rồi đưa qua sigmoid $\sigma(z)=\frac{1}{1+e^{-z}}$ để ra xác suất thuộc lớp dương.",
        NB, 'ML algorithms: Logistic Regression'),

    mcq('e4-m3-06',
        r"Trong huấn luyện mạng neural, mục đích chính của Backpropagation là gì?",
        "Tính gradient của Loss theo từng trọng số để cập nhật chúng",
        [("Tính đầu ra dự đoán từ dữ liệu đầu vào", "Đó là Forward Propagation; Backpropagation chạy sau khi đã có Loss."),
         ("Chia dữ liệu thành các tập train, validation và test trước khi huấn luyện mô hình", "Việc chia dữ liệu là bước chuẩn bị, không liên quan đến Backpropagation."),
         ("Tự động tìm learning rate tối ưu cho mô hình", "Learning rate là hyperparameter; Backpropagation chỉ tính gradient, không chọn learning rate.")],
        "Backpropagation dùng quy tắc chuỗi (chain rule) để tính gradient của Loss theo mọi trọng số, từ lớp đầu ra lùi về lớp đầu vào; optimizer dùng gradient đó để cập nhật trọng số.",
        NB, 'Neural Network: Backpropagation'),

    mcq('e4-m3-07',
        r"Camera trong nhà kính cần phân loại ảnh quả cà chua thành 4 mức độ chín (xanh, ngả vàng, chín, quá chín); mỗi ảnh thuộc đúng một mức. Cặp Activation ở lớp đầu ra và Loss function nào phù hợp nhất?",
        "Softmax và Categorical Cross-entropy",
        [("Sigmoid và Mean Squared Error", "Sigmoid cho từng đầu ra độc lập và MSE không phải lựa chọn chuẩn cho phân loại nhiều lớp loại trừ nhau."),
         ("ReLU và Mean Absolute Error", "ReLU không cho xác suất tổng bằng 1 và MAE là Loss của bài toán hồi quy."),
         ("Linear và Binary Cross-entropy", "Binary Cross-entropy dành cho bài toán 2 lớp (hoặc nhiều nhãn độc lập), không phù hợp cho 4 lớp loại trừ nhau.")],
        "Với phân loại nhiều lớp mà mỗi mẫu chỉ thuộc một lớp, lớp đầu ra dùng Softmax (biến các điểm số thành phân phối xác suất có tổng bằng 1) và Loss là Categorical Cross-entropy.",
        VD, 'Activation & Loss selection'),

    mcq('e4-m3-08',
        r"Nhóm huấn luyện mô hình dự báo ngày mưa/không mưa bằng Binary Cross-entropy làm Loss, nhưng báo cáo Accuracy và F1-score. Vì sao không dùng thẳng Accuracy làm Loss để huấn luyện bằng Gradient Descent?",
        "Loss phải khả vi để tính gradient, còn Accuracy đổi theo bước nhảy rời rạc nên khó tối ưu trực tiếp",
        [("Accuracy luôn nhỏ hơn Loss nên không so sánh được", "Hai đại lượng có ý nghĩa và thang đo khác nhau; không có quy tắc Accuracy luôn nhỏ hơn Loss."),
         ("Metric chỉ tính được trên tập train còn Loss chỉ tính được trên tập test sau khi đã huấn luyện xong", "Cả Loss và metric đều có thể tính trên train, validation và test."),
         ("Loss và metric là cùng một khái niệm nên chọn cái nào cũng được", "Loss dùng để tối ưu mô hình; metric dùng để đánh giá/báo cáo và có thể khó tối ưu trực tiếp.")],
        "Loss là hàm mà optimizer tối thiểu hoá nên cần khả vi. Accuracy chỉ đổi khi một dự đoán lật từ sai sang đúng, nên gradient gần như bằng 0 hoặc không xác định. Metric dùng để đánh giá cuối cùng.",
        HI, 'Loss vs Evaluation Metrics'),

    mcq('e4-m3-09',
        r"Khi huấn luyện, Loss trên tập train giảm đều qua 50 epoch, nhưng Loss trên tập validation giảm đến epoch 12 rồi bắt đầu tăng. Cách xử lý phù hợp nhất là gì?",
        "Dùng Early Stopping: dừng gần epoch 12 và giữ trọng số tốt nhất trên validation vì đang overfitting",
        [("Tiếp tục huấn luyện đủ 50 epoch vì Loss train vẫn giảm nghĩa là mô hình đang tốt lên theo từng epoch", "Loss train giảm trong khi Loss validation tăng là dấu hiệu mô hình ghi nhớ dữ liệu train, tức overfitting."),
         ("Tăng learning rate để Loss validation giảm trở lại", "Tăng learning rate không giải quyết overfitting và có thể làm huấn luyện thiếu ổn định."),
         ("Giảm kích thước tập validation để đường Loss validation trông đẹp hơn", "Thay đổi tập validation chỉ che giấu vấn đề; mô hình vẫn tổng quát hoá kém.")],
        "Khi Loss validation bắt đầu tăng còn Loss train vẫn giảm, mô hình đang overfitting. Early Stopping dừng huấn luyện đúng lúc và khôi phục trọng số tốt nhất theo validation.",
        HI, 'Overfitting & Early Stopping'),

    mcq('e4-m3-10',
        r"Một học viên khởi tạo mọi weight của lớp ẩn trong MLP bằng đúng cùng một giá trị (ví dụ toàn số 0.5). Điều gì sẽ xảy ra khi huấn luyện?",
        "Các neuron trong cùng lớp nhận gradient giống hệt nhau nên luôn cập nhật như nhau và không học được đặc trưng khác nhau",
        [("Mô hình hội tụ nhanh hơn vì mọi neuron cùng học một hướng tối ưu", "Các neuron giống hệt nhau chỉ lặp lại cùng một đặc trưng, làm lớp ẩn mất tác dụng chứ không giúp hội tụ nhanh hơn."),
         ("Backpropagation không tính được gradient vì các weight bằng nhau", "Gradient vẫn tính được, nhưng cho giá trị giống nhau ở các neuron đối xứng."),
         ("Mô hình tự phá vỡ sự đối xứng sau vài epoch nhờ Gradient Descent", "Gradient Descent cập nhật các neuron đối xứng giống hệt nhau nên sự đối xứng được giữ nguyên; cần khởi tạo ngẫu nhiên để phá vỡ nó.")],
        "Nếu các weight khởi tạo giống nhau thì các neuron trong cùng lớp nhận đầu vào, đầu ra và gradient như nhau, nên được cập nhật giống hệt nhau mãi mãi. Vì vậy weight thường được khởi tạo ngẫu nhiên (random) để phá vỡ tính đối xứng.",
        HI, 'Weight Initialization'),

    mcq('e4-m3-11',
        r"Hệ thống phát hiện sâu bệnh được kiểm tra trên 200 ảnh lá: TP $=40$, FP $=10$, FN $=20$ (phần còn lại là TN). F1-score xấp xỉ bao nhiêu?",
        r"$\approx 0.727$",
        [(r"$\approx 0.733$", "Đây là trung bình cộng của Precision và Recall; F1 là trung bình điều hoà nên nhỏ hơn."),
         (r"$0.800$", "Đây chỉ là Precision $=40/50$, chưa tính Recall."),
         (r"$\approx 0.667$", "Đây chỉ là Recall $=40/60$, chưa tính Precision.")],
        r"Precision $=\frac{40}{40+10}=0.8$, Recall $=\frac{40}{40+20}\approx0.667$. $F1=\frac{2\cdot P\cdot R}{P+R}=\frac{2\cdot0.8\cdot0.667}{0.8+0.667}\approx0.727$.",
        VD, 'Evaluation Metrics: Precision, Recall, F1'),

    mcq('e4-m3-12',
        r"Mô hình dự báo nhiệt độ (°C) cho 4 ngày: giá trị thực $[30, 32, 28, 35]$, dự báo $[29, 34, 28, 32]$. RMSE xấp xỉ bao nhiêu?",
        r"$\approx 1.87$",
        [(r"$3.5$", "Đây là MSE, chưa lấy căn bậc hai."),
         (r"$1.5$", "Đây là MAE (trung bình trị tuyệt đối sai số), không phải RMSE."),
         (r"$14$", "Đây là tổng bình phương sai số, chưa chia cho số mẫu và chưa lấy căn.")],
        r"Sai số: $-1, 2, 0, -3$; bình phương: $1, 4, 0, 9$; $\text{MSE}=14/4=3.5$; $\text{RMSE}=\sqrt{3.5}\approx1.87$.",
        VD, 'Evaluation Metrics: MSE, RMSE'),

    mcq('e4-m3-13',
        r"Điểm khác biệt cốt lõi giữa RNN và Transformer khi xử lý dữ liệu chuỗi (ví dụ chuỗi lưu lượng xe theo giờ hoặc câu văn) là gì?",
        "RNN đi tuần tự từng bước bằng trạng thái ẩn; Transformer dùng attention để các vị trí nhìn thấy nhau",
        [("RNN dùng attention, còn Transformer dùng phép tích chập", "Ngược lại: Transformer dựa trên cơ chế attention, RNN dựa trên trạng thái ẩn truyền qua các bước."),
         ("Transformer xử lý từng token một theo thứ tự cố định, còn RNN xử lý song song toàn bộ chuỗi cùng một lúc", "Transformer cho phép xử lý song song các vị trí; RNN phải đi tuần tự theo bước thời gian."),
         ("Hai kiến trúc về bản chất giống nhau, chỉ khác tên gọi", "Hai kiến trúc có cơ chế xử lý chuỗi khác nhau (trạng thái ẩn tuần tự so với attention).")],
        "RNN/LSTM đọc chuỗi theo từng bước, giữ thông tin trong trạng thái ẩn. Transformer dùng attention để mô hình hoá quan hệ giữa mọi cặp vị trí, tính toán song song và xử lý tốt phụ thuộc xa.",
        HI, 'Architectures: RNN vs Transformer'),

    mcq('e4-m3-14',
        r"Trong CNN, lớp Max Pooling $2\times2$ với stride $2$ áp dụng lên feature map kích thước $4\times4$ sẽ làm gì?",
        r"Giữ giá trị lớn nhất mỗi vùng $2\times2$, cho feature map $2\times2$",
        [(r"Lấy trung bình mỗi vùng $2\times2$, cho feature map kích thước $2\times2$", "Lấy trung bình là Average Pooling; Max Pooling lấy giá trị lớn nhất."),
         (r"Học thêm các kernel mới và giữ nguyên feature map $4\times4$", "Pooling không có tham số học và làm giảm kích thước feature map."),
         (r"Phóng to feature map lên $8\times8$ bằng cách nội suy", "Pooling thu nhỏ chứ không phóng to feature map.")],
        r"Max Pooling chia feature map thành các vùng $2\times2$ không chồng lấn (stride $2$) và giữ giá trị lớn nhất mỗi vùng, nên $4\times4$ thu về $2\times2$; giảm kích thước và giữ lại đặc trưng nổi bật.",
        NB, 'Architectures: CNN, feature map, pooling'),

    mcq('e4-m3-15',
        r"Một chatbot hỗ trợ học sinh trả lời rất tự tin về một định lý nhưng trích dẫn một tài liệu tham khảo không hề tồn tại. Hiện tượng này gọi là gì?",
        "Hallucination: LLM sinh nội dung nghe hợp lý nhưng sai hoặc không có căn cứ",
        [("Overfitting: mô hình ghi nhớ quá mức dữ liệu train nên lỗi khi gặp dữ liệu mới", "Overfitting là hiện tượng trong huấn luyện mô hình; việc bịa nguồn nghe hợp lý của LLM gọi là hallucination."),
         ("Tokenization: tách văn bản thành các đơn vị nhỏ để mô hình xử lý", "Tokenization là bước tiền xử lý văn bản, không liên quan đến việc bịa nội dung."),
         ("Vượt Context Window nên mô hình chỉ đọc được một phần câu hỏi", "Context Window là giới hạn số token mô hình xem được; việc bịa tài liệu không tồn tại không phải là giới hạn này.")],
        "Hallucination là khi LLM tạo ra thông tin sai hoặc không có thật nhưng trình bày rất thuyết phục. Cần kiểm chứng nội dung quan trọng với nguồn đáng tin cậy.",
        NB, 'LLM: hallucination'),

    mcq('e4-m3-16',
        r"Ứng dụng tưới tiêu thông minh chạy trên thiết bị IoT dùng pin và phải ra quyết định trong vòng 1 giây. Mô hình A đạt 95% accuracy nhưng mất 5 giây mỗi lần dự đoán; mô hình B đạt 91% accuracy và mất 0.3 giây. Cách tiếp cận hợp lý nhất là gì?",
        "Chọn mô hình B vì A không đạt yêu cầu 1 giây, rồi tìm cách nâng độ chính xác của B",
        [("Chọn mô hình A vì accuracy là tiêu chí duy nhất quyết định chất lượng của một sản phẩm AI", "Sản phẩm AI còn phải đáp ứng ràng buộc về tốc độ, chi phí và tài nguyên, không chỉ accuracy."),
         ("Chọn mô hình A và nới yêu cầu thời gian lên 5 giây mà không hỏi người dùng", "Yêu cầu 1 giây xuất phát từ nhu cầu thực tế; tự ý thay đổi có thể làm sản phẩm không dùng được."),
         ("Không dùng mô hình nào vì AI không thể đạt 100% độ chính xác", "Hệ thống AI luôn có sai số; điều quan trọng là chọn đánh đổi phù hợp với bài toán.")],
        "Sản phẩm AI cần cân bằng độ chính xác, tốc độ và chi phí theo yêu cầu thực tế. Mô hình A không đạt yêu cầu về thời gian nên B là lựa chọn khả thi, sau đó có thể cải thiện B hoặc nén A.",
        HI, 'AI Product: trade-offs'),
]

# ======================================================================
# MODULE 4 — LOGIC, ĐẠO ĐỨC VÀ HÀNH VI (15)
# ======================================================================
for obstacle, permitted, weak in [(True, True, False)]:
    stop = (obstacle and not permitted) or weak
assert stop is False
seq1 = [3, 6, 12, 24]; assert 24 * 2 == 48 and 24 + 12 == 36 and 24 + 6 == 30 and 24 * 4 == 96
seq2 = [2, 3, 5, 8, 12]; assert np.diff(seq2).tolist() == [1, 2, 3, 4] and 12 + 5 == 17

M4 = [
    mcq('e4-m4-01',
        r"Dãy số $3, 6, 12, 24, \dots$ Số tiếp theo là?",
        r"$48$",
        [(r"$36$", "Cộng thêm 12 không đúng quy luật: mỗi số bằng số liền trước nhân với 2."),
         (r"$30$", "Cộng thêm 6 không đúng quy luật: các số tăng gấp đôi chứ không tăng một lượng cố định."),
         (r"$96$", "Nhân 4 không khớp: $3\to6\to12\to24$ đều nhân với 2.")],
        r"Mỗi số bằng số liền trước nhân $2$: $24\times2=48$.",
        NB, 'Logic: number sequence'),

    mcq('e4-m4-02',
        r"Dãy số $2, 3, 5, 8, 12, \dots$ Số tiếp theo là?",
        r"$17$",
        [(r"$16$", "Hiệu giữa các số liên tiếp là $1,2,3,4$ nên hiệu tiếp theo là 5, không phải 4."),
         (r"$18$", "Hiệu tiếp theo là 5 chứ không phải 6, nên kết quả không thể là $18$."),
         (r"$24$", r"Dãy không tăng gấp đôi; hiệu giữa các số tăng dần $1,2,3,4,\dots$.")],
        r"Hiệu giữa các số liên tiếp là $1, 2, 3, 4$ nên hiệu tiếp theo là $5$: $12+5=17$.",
        HI, 'Logic: pattern recognition'),

    mcq('e4-m4-03',
        "Robot nông nghiệp dừng lại khi: (có_vật_cản AND NOT được_phép_đi_tiếp) OR pin_yếu. Hiện tại: có_vật_cản = True, được_phép_đi_tiếp = True, pin_yếu = False. Robot sẽ làm gì?",
        "Tiếp tục chạy vì biểu thức có giá trị False",
        [("Dừng lại vì có_vật_cản là True", "Vế trái là (True AND NOT True) = (True AND False) = False, nên vật cản một mình không đủ để dừng."),
         ("Dừng lại vì phép OR luôn cho kết quả True", "OR chỉ True khi ít nhất một vế True; ở đây cả hai vế đều False."),
         ("Không xác định được vì pin_yếu là False", "Mọi giá trị đã cho đủ để tính: False OR False = False.")],
        "NOT được_phép_đi_tiếp = NOT True = False. Vế trái: True AND False = False. Vế phải pin_yếu = False. Kết quả: False OR False = False, nên robot không dừng.",
        VD, 'Logic: AND, OR, NOT'),

    mcq('e4-m4-04',
        "Quy định của trường: \"Học sinh chỉ được dự thi cuối kỳ nếu đã nộp đủ bài tập.\" Minh đã nộp đủ bài tập. Kết luận nào hợp lý?",
        "Chưa thể kết luận Minh được dự thi, vì nộp đủ bài tập mới là điều kiện cần",
        [("Minh chắc chắn được dự thi vì đã đáp ứng điều kiện", "Nộp đủ bài tập chỉ là điều kiện cần; có thể còn các điều kiện khác (ví dụ học phí, chuyên cần)."),
         ("Nếu một học sinh không được dự thi thì chắc chắn bạn đó chưa nộp đủ bài tập", "Có thể học sinh đã nộp đủ nhưng không được dự thi vì lý do khác."),
         ("Minh không được dự thi vì quy định chỉ áp dụng cho người chưa nộp bài", "Quy định áp dụng cho mọi học sinh; việc đã nộp bài không làm mất quyền dự thi.")],
        "\"Chỉ được dự thi nếu đã nộp đủ bài\" nghĩa là nộp đủ bài là điều kiện cần, chưa chắc là điều kiện đủ. Biết Minh đã nộp đủ bài thì chưa đủ thông tin để khẳng định Minh được dự thi.",
        HI, 'Logic: necessary vs sufficient'),

    mcq('e4-m4-05',
        "Một thành phố ghi nhận: các tháng bán được nhiều áo mưa cũng là các tháng có nhiều vụ kẹt xe. Kết luận nào hợp lý nhất?",
        "Chúng có tương quan, có thể do yếu tố thứ ba như mưa; cần thêm bằng chứng mới kết luận nhân quả",
        [("Mua áo mưa gây ra kẹt xe nên cần hạn chế bán áo mưa", "Tương quan không chứng minh nhân quả; việc mua áo mưa không trực tiếp gây kẹt xe."),
         ("Kẹt xe làm người dân mua nhiều áo mưa nên kẹt xe là nguyên nhân", "Không có bằng chứng về chiều nhân quả này; mưa nhiều là giải thích hợp lý hơn."),
         ("Hai đại lượng không liên quan vì áo mưa và giao thông thuộc hai lĩnh vực hoàn toàn khác nhau trong đô thị", "Dữ liệu cho thấy chúng cùng tăng giảm; chúng có tương quan dù không phải nhân quả trực tiếp.")],
        "Hai đại lượng cùng biến thiên (tương quan) không có nghĩa cái này gây ra cái kia. Ở đây mưa nhiều có thể làm tăng cả doanh số áo mưa lẫn tình trạng kẹt xe (yếu tố gây nhiễu).",
        HI, 'Logic: correlation vs causation'),

    mcq('e4-m4-06',
        "Một mô hình chấm bài văn tự động được huấn luyện chủ yếu bằng bài của học sinh thành thị, và thường chấm thấp bài của học sinh vùng núi vì có nhiều từ ngữ địa phương. Nguyên nhân gốc rễ gần nhất là gì?",
        "Dữ liệu huấn luyện thiếu đại diện nên mô hình học thiên lệch (AI bias)",
        [("Mô hình có quá ít neuron nên không phân biệt được từ vựng", "Chấm thấp có hệ thống đối với một nhóm học sinh là dấu hiệu thiên lệch dữ liệu, không chỉ do kích thước mô hình."),
         ("Bài của học sinh vùng núi vốn kém hơn nên đó là kết quả công bằng và khách quan", "Giả định này sai: mô hình đánh giá thấp vì từ ngữ địa phương lạ với dữ liệu huấn luyện, không phải vì chất lượng bài."),
         ("Learning rate chưa tối ưu nên mô hình chấm không ổn định", "Learning rate ảnh hưởng quá trình huấn luyện nhưng không giải thích việc thiên lệch nhắm vào một nhóm cụ thể.")],
        "Khi dữ liệu huấn luyện không đại diện cho mọi nhóm, mô hình học các mẫu thiên lệch và đối xử không công bằng với nhóm ít xuất hiện. Cần bổ sung dữ liệu đa dạng và kiểm tra công bằng theo nhóm.",
        NB, 'AI Ethics: bias & fairness'),

    mcq('e4-m4-07',
        "Một ứng dụng học tập chỉ cần điểm bài tập để gợi ý bài luyện, nhưng nhóm phát triển muốn thu thêm vị trí GPS và danh bạ của học sinh \"phòng khi cần dùng sau này\". Nguyên tắc nào phù hợp nhất?",
        "Chỉ thu thập dữ liệu cần thiết cho mục đích đã thông báo và xin đồng ý khi dùng cho mục đích khác",
        [("Thu thập càng nhiều càng tốt vì dữ liệu nhiều luôn làm mô hình tốt hơn", "Thu thập dữ liệu không cần thiết làm tăng rủi ro quyền riêng tư và vi phạm nguyên tắc dùng dữ liệu đúng mục đích."),
         ("Thu thập trước, đến khi xảy ra rò rỉ dữ liệu thì mới tiến hành xoá hết những dữ liệu đó khỏi hệ thống", "Rò rỉ dữ liệu cá nhân gây hại khó khắc phục; cần phòng ngừa bằng cách không thu thập dữ liệu thừa."),
         ("Chỉ cần học sinh bấm đồng ý chung chung một lần là được dùng cho mọi mục đích", "Đồng ý phải cụ thể và rõ ràng theo từng mục đích; đồng ý chung chung không đủ.")],
        "Nguyên tắc tối thiểu hoá dữ liệu (data minimization) và dùng đúng mục đích: chỉ thu thập những gì cần thiết, thông báo rõ mục đích, và xin phép lại khi dùng cho mục đích mới.",
        NB, 'AI Ethics: data privacy'),

    mcq('e4-m4-08',
        "Nhóm lưu ảnh camera giao thông (có thể đọc được biển số xe) vào thư mục chia sẻ mà ai có đường liên kết cũng mở được \"cho tiện cộng tác\". Nên làm gì?",
        "Phân quyền truy cập theo từng thành viên và làm mờ hoặc ẩn danh dữ liệu nhạy cảm",
        [("Giữ nguyên vì ảnh chụp ở nơi công cộng nên không được xem là dữ liệu nhạy cảm cần bảo vệ", "Biển số xe có thể định danh cá nhân; dữ liệu chụp nơi công cộng vẫn cần được bảo vệ."),
         ("Đổi tên thư mục thành tên khó đoán là đủ an toàn", "Ai có đường liên kết đều truy cập được; tên khó đoán không thay thế kiểm soát quyền truy cập."),
         ("Gửi ảnh qua tin nhắn riêng cho từng người và không cần quản lý ai giữ bản sao", "Phân tán bản sao không kiểm soát làm tăng nguy cơ lộ dữ liệu.")],
        "Bảo mật dữ liệu cần kiểm soát truy cập (chỉ người được phân quyền) và giảm tính nhạy cảm của dữ liệu bằng cách che hoặc ẩn danh thông tin nhận dạng.",
        NB, 'AI Ethics: data security'),

    mcq('e4-m4-09',
        "Giáo viên dùng công cụ AI để soạn bài tập; công cụ đưa ra các mốc lịch sử và công thức có vẻ hợp lý nhưng không kèm nguồn. Giáo viên nên làm gì trước khi phát cho học sinh?",
        "Đối chiếu nội dung quan trọng với giáo trình hoặc nguồn đáng tin cậy rồi mới dùng",
        [("Dùng ngay vì AI được huấn luyện trên lượng dữ liệu rất lớn nên ít sai", "Lượng dữ liệu lớn không đảm bảo đúng; AI vẫn có thể hallucinate."),
         ("Chỉ kiểm tra phần nào trông có vẻ lạ, còn phần viết trơn tru, tự tin thì mặc định là đúng", "Nội dung sai của AI thường rất trôi chảy và thuyết phục nên không thể dựa vào cảm giác."),
         ("Hỏi lại chính công cụ AI đó có chắc chắn đúng không rồi tin vào câu trả lời", "AI có thể tự tin khẳng định cả nội dung sai; cần nguồn kiểm chứng độc lập.")],
        "Nội dung do AI tạo ra có thể sai nhưng nghe hợp lý, nên người dùng chịu trách nhiệm kiểm chứng với nguồn đáng tin cậy, nhất là khi nội dung dùng để dạy học.",
        HI, 'AI Ethics: verifying AI-generated content'),

    mcq('e4-m4-10',
        "Một trường dùng AI phát hiện gian lận trong thi trực tuyến. Hệ thống đề xuất tự động hủy điểm của học sinh bị gắn cờ. Thiết kế có trách nhiệm nhất là gì?",
        "AI chỉ gắn cờ nghi vấn; giáo viên xem bằng chứng và quyết định, học sinh được giải trình",
        [("Hủy điểm tự động nhưng công bố độ chính xác 95% để học sinh yên tâm", "5% còn lại là học sinh bị phạt oan; quyết định ảnh hưởng lớn cần có con người xem xét."),
         ("Tự động hủy điểm khi độ tin cậy trên 99% mà không cần con người xem xét lại từng trường hợp", "Độ tin cậy cao vẫn có thể sai và hậu quả với học sinh nghiêm trọng; cần human-in-the-loop."),
         ("Chỉ dùng AI khi giáo viên bận và không cho học sinh biết đang bị giám sát", "Thiếu minh bạch vi phạm quyền được biết của học sinh và làm giảm niềm tin.")],
        "Với quyết định ảnh hưởng lớn tới con người, cần human-in-the-loop: AI hỗ trợ phát hiện, con người ra quyết định, quy trình minh bạch và có cơ chế phản hồi/giải trình.",
        VD, 'AI Ethics: human-in-the-loop'),

    mcq('e4-m4-11',
        "Trong dự án robot theo dõi độ ẩm của nhóm 4 người, một bạn chậm hoàn thành phần đọc cảm biến, có nguy cơ trễ tiến độ chung. Bạn nên làm gì trước tiên?",
        "Trao đổi riêng, hỏi bạn gặp khó khăn gì và cùng tìm cách hỗ trợ hoặc điều chỉnh phân công",
        [("Âm thầm làm lại toàn bộ phần đó mà không nói với bạn để kịp tiến độ", "Không trao đổi làm bạn không biết vấn đề, gây quá tải cho bạn và không giải quyết gốc rễ."),
         ("Báo ngay với giảng viên rằng bạn đó thiếu trách nhiệm và đề nghị đổi người phụ trách phần này", "Chưa tìm hiểu nguyên nhân đã quy kết; nên trao đổi trực tiếp trước."),
         ("Chờ đến sát hạn xem bạn có tự hoàn thành không", "Chờ đợi làm mất thời gian xử lý, rủi ro trễ tiến độ tăng lên.")],
        "Làm việc nhóm hiệu quả bắt đầu bằng giao tiếp: tìm hiểu khó khăn, hỗ trợ lẫn nhau và điều chỉnh phân công khi cần thay vì quy trách nhiệm hoặc chờ đợi.",
        NB, 'Behavior: teamwork'),

    mcq('e4-m4-12',
        "Hai thành viên trong nhóm bất đồng về việc dùng mô hình nào cho bài toán dự báo mưa. Cách giải quyết hợp lý nhất là gì?",
        "Thống nhất metric và tập validation, chạy so sánh hai mô hình rồi quyết định theo kết quả",
        [("Chọn mô hình của người có nhiều kinh nghiệm và thâm niên hơn trong nhóm vì họ thường đúng hơn", "Kinh nghiệm hữu ích nhưng quyết định nên dựa trên bằng chứng từ dữ liệu."),
         ("Bỏ phiếu nhanh trong nhóm mà không thử nghiệm", "Bỏ phiếu theo cảm tính có thể chọn mô hình kém hơn khi chưa có số liệu so sánh."),
         ("Mỗi người tự làm một mô hình rồi nộp hai báo cáo riêng", "Cách này tránh thay vì giải quyết bất đồng và làm nhóm mất tính thống nhất.")],
        "Ra quyết định dựa trên dữ liệu: thống nhất tiêu chí đánh giá, thử nghiệm công bằng trên cùng tập dữ liệu rồi chọn mô hình tốt hơn theo kết quả.",
        NB, 'Behavior: resolving disagreement with data'),

    mcq('e4-m4-13',
        "Người hướng dẫn nhận xét báo cáo của bạn thiếu phần phân tích các trường hợp mô hình dự đoán sai. Phản ứng phù hợp nhất là gì?",
        "Cảm ơn, hỏi thêm ví dụ cụ thể cần phân tích và bổ sung phần đó vào báo cáo",
        [("Giải thích rằng bạn không có thời gian nên giữ nguyên báo cáo như hiện tại cho kịp", "Viện cớ không giúp cải thiện chất lượng báo cáo và thể hiện thái độ thiếu cầu thị."),
         ("Cho rằng nhận xét không công bằng và bỏ qua vì metric đã cao", "Metric cao không thay thế việc hiểu lỗi của mô hình; phản hồi này có giá trị."),
         ("Xoá các trường hợp sai khỏi báo cáo để khỏi bị nhận xét", "Che giấu lỗi là thiếu trung thực và làm kết quả không đáng tin.")],
        "Tiếp nhận phản hồi tích cực nghĩa là lắng nghe, làm rõ yêu cầu và cải thiện sản phẩm dựa trên góp ý.",
        NB, 'Behavior: receiving feedback'),

    mcq('e4-m4-14',
        "Bạn được giao dự đoán độ ẩm đất, nhưng dữ liệu thiếu khoảng 30% số ngày mà không rõ nguyên nhân. Cách làm hợp lý nhất là gì?",
        "Hỏi người thu thập về nguyên nhân thiếu, thử vài cách xử lý và ghi rõ giả định, hạn chế",
        [("Xoá toàn bộ ngày thiếu rồi báo cáo kết quả như thể dữ liệu đầy đủ", "Bỏ dữ liệu mà không tìm hiểu có thể gây thiên lệch và che giấu giới hạn của kết quả."),
         ("Điền toàn bộ giá trị thiếu bằng 0 cho nhanh và không nhắc đến trong báo cáo", "Điền 0 làm sai lệch dữ liệu (độ ẩm 0 không có thật) và không minh bạch."),
         ("Dừng dự án cho đến khi có dữ liệu hoàn hảo, không tiến hành thêm bước nào khác trong lúc chờ", "Dữ liệu hoàn hảo hiếm khi có; có thể làm tiếp với giả định rõ ràng và đánh giá ảnh hưởng.")],
        "Khi thiếu thông tin, cần chủ động tìm hiểu nguyên nhân, thử các phương án xử lý hợp lý, so sánh kết quả và minh bạch về giả định cũng như hạn chế.",
        HI, 'Behavior: working with missing information'),

    mcq('e4-m4-15',
        "Sau khi nộp báo cáo, bạn phát hiện đã vô tình dùng cả dữ liệu tập test khi chọn mô hình (data leakage) nên kết quả đẹp hơn thực tế. Hạn chót đã qua nhưng bạn vẫn có thể liên hệ người hướng dẫn. Bạn nên làm gì?",
        "Báo ngay cho nhóm và người hướng dẫn, chạy lại đánh giá đúng và cập nhật báo cáo",
        [("Giữ nguyên báo cáo vì chênh lệch kết quả giữa hai cách đánh giá không quá lớn và khó bị phát hiện", "Kết quả bị rò rỉ dữ liệu không phản ánh hiệu năng thật, dù chênh lệch nhỏ vẫn là thiếu trung thực."),
         ("Âm thầm sửa trong phiên bản sau mà không nhắc đến lỗi cũ", "Không thông báo khiến người khác tiếp tục dùng kết quả sai."),
         ("Chờ xem có ai phát hiện ra không rồi mới nhận lỗi", "Chờ bị phát hiện là thiếu trách nhiệm và làm tăng hậu quả.")],
        "Trung thực trong nghiên cứu nghĩa là thừa nhận sai sót ngay khi phát hiện, thông báo cho người liên quan, sửa quy trình đánh giá và báo cáo lại kết quả chính xác.",
        VD, 'Behavior: admitting and fixing mistakes'),
]

if __name__ == "__main__":
    verify(4, M1, M2, M3, M4)
    mc = [q for m in (M1, M3, M4) for q in m]
    longest = sum(1 for q in mc if len(q['correct']) >= max(len(w[0]) for w in q['wrong']))
    print(f"đáp án đúng dài nhất ở {longest}/{len(mc)} câu")
