import math
import numpy as np
from lib import mcq, verify_mcq

NB, HI, VD = 'nhận biết', 'hiểu', 'vận dụng'

# ---- kiểm tra số liệu ----
assert float(np.tanh(0)) == 0.0 and -1 < np.tanh(-3) < 0 < np.tanh(3) < 1 and round(float(np.tanh(3)), 3) == 0.995
assert float(1 / (1 + np.exp(0))) == 0.5 and max(0, -2) == 0
p = [0.7, 0.2, 0.1]
cce = -math.log(p[1])
assert round(cce, 3) == 1.609 and round(-math.log(0.7), 3) == 0.357 and round(-math.log(0.1), 3) == 2.303
w, g, lr = 3.0, 4.0, 0.1
assert round(w - lr * g, 2) == 2.6 and round(w + lr * g, 2) == 3.4 and round(lr * g, 2) == 0.4 and w - g == -1.0

EXTRA = [
    mcq('e4-m3-17',
        r"Một nhà kính lắp cảm biến đo 50 đại lượng (nhiệt độ, độ ẩm, CO2, ánh sáng, ...) và nhiều đại lượng tương quan mạnh với nhau. Kỹ sư dùng PCA trước khi huấn luyện. Mục đích chính của PCA là gì?",
        "Giảm số chiều bằng cách chiếu dữ liệu lên vài thành phần chính, giữ phần lớn phương sai",
        [("Chọn ra vài cảm biến gốc quan trọng nhất rồi bỏ hẳn toàn bộ các cảm biến còn lại khỏi hệ thống", "PCA không chọn lại đặc trưng gốc; nó tạo các thành phần chính mới là tổ hợp tuyến tính của mọi đặc trưng."),
         ("Dự đoán nhãn của từng mẫu dựa trên các nhãn đã biết trong dữ liệu huấn luyện của hệ thống cảm biến", "PCA là kỹ thuật Unsupervised, không dùng nhãn và không tự đưa ra dự đoán nhãn."),
         ("Tăng số chiều của dữ liệu để các lớp dễ tách biệt hơn trước khi phân loại", "PCA làm ngược lại: giảm số chiều và loại bớt thông tin dư thừa giữa các đặc trưng tương quan.")],
        "PCA tìm các hướng có phương sai lớn nhất và chiếu dữ liệu lên một số ít hướng đó. Nó hữu ích khi có nhiều đặc trưng tương quan hoặc cần trực quan hoá, nén dữ liệu.",
        NB, 'ML: PCA, dimensionality reduction'),

    mcq('e4-m3-18',
        r"Khi so sánh các Activation function, phát biểu nào về Tanh là đúng?",
        r"Đầu ra nằm trong $(-1, 1)$ và đối xứng quanh 0, khác Sigmoid có đầu ra trong $(0, 1)$",
        [(r"Đầu ra nằm trong $(0, 1)$ giống hệt Sigmoid nên cũng dùng được như xác suất", "Tanh cho giá trị âm lẫn dương trong $(-1,1)$; đoạn $(0,1)$ là khoảng của Sigmoid."),
         (r"Đầu ra nằm trong $[0, +\infty)$ và bằng 0 với mọi đầu vào âm, giống ReLU", "Đó là tính chất của ReLU; Tanh chặn đầu ra trong $(-1,1)$ và cho giá trị âm."),
         (r"Đầu ra là số thực bất kỳ vì Tanh là hàm tuyến tính", r"Tanh là hàm phi tuyến và bão hoà ở $\pm1$ khi đầu vào có độ lớn lớn.")],
        r"$\tanh(0)=0$ và $\tanh(3)\approx0.995$, $\tanh(-3)\approx-0.995$, nên đầu ra nằm trong $(-1,1)$ và có tâm tại 0. Sigmoid có $\sigma(0)=0.5$ nên không đối xứng quanh 0.",
        NB, 'Neural Network: Tanh vs Sigmoid vs ReLU'),

    mcq('e4-m3-19',
        r"Một nhóm xây dựng ba mạng neural: (a) dự đoán ngày mai có mưa hay không; (b) phân loại ảnh thành 5 loại cây trồng, mỗi ảnh đúng một loại; (c) dự đoán nhiệt độ ngày mai theo °C. Cách chọn Activation ở lớp đầu ra nào đúng?",
        "(a) Sigmoid với 1 nơ-ron; (b) Softmax với 5 nơ-ron; (c) Linear với 1 nơ-ron",
        [("(a) Softmax với 1 nơ-ron; (b) Sigmoid với 5 nơ-ron; (c) ReLU với 1 nơ-ron", "Softmax cho 1 nơ-ron luôn ra 1 nên vô nghĩa; bài (b) loại trừ nhau cần Softmax; nhiệt độ có thể âm nên ReLU sẽ cắt mất."),
         ("(a) Linear với 1 nơ-ron; (b) Linear với 5 nơ-ron; (c) Sigmoid với 1 nơ-ron", "Bài phân loại cần đầu ra là xác suất, còn Sigmoid giới hạn trong $(0,1)$ nên không biểu diễn được nhiệt độ như 35 hoặc -2."),
         ("(a) Tanh với 1 nơ-ron; (b) Tanh với 5 nơ-ron; (c) Softmax với 1 nơ-ron", "Tanh cho giá trị trong $(-1,1)$ nên không diễn giải thành xác suất; Softmax không dùng cho hồi quy một giá trị.")],
        "Phân loại nhị phân dùng Sigmoid (xác suất lớp dương), phân loại nhiều lớp loại trừ nhau dùng Softmax (tổng xác suất bằng 1), hồi quy giá trị thực dùng Linear (không giới hạn khoảng).",
        HI, 'Neural Network: output activation by task'),

    mcq('e4-m3-20',
        r"Hệ thống camera giao thông phân loại biển báo thành 3 loại. Với một ảnh có nhãn thật là loại 2, mô hình dự đoán xác suất $[0.7,\ 0.2,\ 0.1]$. Giá trị Categorical Cross-entropy cho ảnh này xấp xỉ bao nhiêu (dùng logarit tự nhiên)?",
        r"$\approx 1.609$",
        [(r"$\approx 0.357$", r"Đây là $-\ln 0.7$, tức xác suất của lớp dự đoán cao nhất chứ không phải của lớp thật."),
         (r"$\approx 2.303$", r"Đây là $-\ln 0.1$, lấy nhầm xác suất của loại 3 thay vì loại 2."),
         (r"$0.2$", r"Đây là xác suất của lớp thật; Cross-entropy phải lấy $-\ln$ của xác suất đó.")],
        r"Với nhãn one-hot, $\text{CCE}=-\sum_k y_k\ln p_k=-\ln p_{\text{lớp thật}}=-\ln 0.2\approx1.609$. Đây là Loss chuẩn cho phân loại nhiều lớp loại trừ nhau; dự đoán càng tự tin sai thì Loss càng lớn.",
        VD, 'Loss: Categorical Cross-entropy'),

    mcq('e4-m3-21',
        r"Trong Gradient Descent, một trọng số hiện là $w=3.0$, gradient của Loss theo $w$ là $4.0$ và learning rate $=0.1$. Sau một bước cập nhật, $w$ bằng bao nhiêu?",
        r"$2.6$",
        [(r"$3.4$", "Bước này cộng thay vì trừ; Gradient Descent đi ngược hướng gradient để giảm Loss."),
         (r"$0.4$", "Đây chỉ là bước cập nhật $\text{lr}\times\text{gradient}$, chưa trừ khỏi giá trị $w$ hiện tại."),
         (r"$-1.0$", "Đây là $w-\text{gradient}$, bỏ qua việc nhân với learning rate.")],
        r"Công thức cập nhật: $w_{\text{mới}}=w-\text{lr}\cdot\frac{\partial L}{\partial w}=3.0-0.1\times4.0=2.6$. Learning rate co giãn độ dài của bước đi theo hướng ngược gradient.",
        HI, 'Optimization: Gradient Descent update rule'),

    mcq('e4-m3-22',
        r"Về Regularization trong học máy, phát biểu nào đúng?",
        "L2 phạt tổng bình phương trọng số làm chúng nhỏ lại; L1 phạt tổng trị tuyệt đối và có thể đưa một số trọng số về đúng 0",
        [("L1 phạt tổng bình phương trọng số còn L2 phạt tổng trị tuyệt đối, và cả hai đều tăng độ phức tạp của mô hình", "Hai dạng phạt bị đảo ngược, và Regularization nhằm hạn chế độ phức tạp chứ không tăng nó."),
         ("Regularization chỉ có tác dụng khi mô hình đang underfitting vì nó giúp mô hình trở nên mạnh và phức tạp hơn", "Regularization thường dùng để giảm overfitting; với underfitting nên tăng độ phức tạp mô hình."),
         ("L1 và L2 giúp mô hình ghi nhớ dữ liệu train tốt hơn bằng cách cho trọng số tăng tự do", "Hai thành phần phạt này giữ trọng số nhỏ để mô hình tổng quát hoá tốt hơn, không khuyến khích ghi nhớ.")],
        "Regularization thêm một thành phần phạt vào Loss để hạn chế độ lớn của trọng số và giảm overfitting. L1 ($\\sum|w|$) có xu hướng tạo trọng số thưa, L2 ($\\sum w^2$) làm trọng số nhỏ đều.",
        NB, 'Regularization: L1 vs L2'),

    mcq('e4-m3-23',
        r"Một nhóm dự báo mưa chia dữ liệu thành train, validation và test. Vai trò đúng của tập test là gì?",
        "Chỉ dùng ở bước cuối để ước lượng generalization trên dữ liệu mô hình chưa từng thấy",
        [("Dùng để thử nhiều giá trị hyperparameters khác nhau và chọn ra bộ cho kết quả tốt nhất", "Việc chọn hyperparameters thuộc về tập validation; dùng test để chọn sẽ làm kết quả cuối bị lạc quan."),
         ("Gộp vào tập train ở mỗi epoch để mô hình học thêm nhiều dữ liệu hơn", "Nếu test tham gia huấn luyện thì nó không còn là dữ liệu chưa thấy và mất khả năng đánh giá độc lập."),
         ("Không cần thiết vì accuracy cao trên tập train đã chứng minh mô hình tổng quát tốt", "Accuracy cao trên train có thể do overfitting; chỉ dữ liệu chưa thấy mới đo được khả năng tổng quát hoá.")],
        "Train dùng để học trọng số, validation để chọn mô hình và hyperparameters, test để đánh giá độc lập một lần cuối. Generalization là khả năng hoạt động tốt trên dữ liệu mới.",
        NB, 'Metrics: Train/Validation/Test, generalization'),

    mcq('e4-m3-24',
        r"Trong kiến trúc Transformer Encoder–Decoder dùng để dịch một câu, phát biểu nào đúng về Self-Attention và Cross-Attention?",
        "Self-Attention lấy Query, Key, Value từ cùng một chuỗi; Cross-Attention lấy Query từ decoder, Key và Value từ encoder",
        [("Cross-Attention có Query, Key, Value cùng từ một chuỗi; Self-Attention lấy Query từ decoder còn Key, Value từ encoder", "Hai khái niệm bị đảo ngược: Self-Attention lấy cả ba từ cùng một chuỗi, Cross-Attention nối hai chuỗi khác nhau."),
         ("Cross-Attention chỉ nằm trong encoder để các từ câu nguồn nhìn thấy nhau", "Việc các từ trong cùng câu nhìn nhau là Self-Attention; Cross-Attention nằm ở decoder để nhìn sang đầu ra encoder."),
         ("Cả hai đều chỉ xử lý từng token độc lập mà không tính quan hệ giữa các vị trí", "Cả hai đều tính trọng số attention giữa các vị trí, đó là điểm mạnh của Transformer.")],
        "Self-Attention cho mỗi vị trí nhìn các vị trí khác trong cùng chuỗi. Cross-Attention ở decoder dùng Query của câu đang sinh để truy cập thông tin từ đầu ra encoder (câu nguồn).",
        HI, 'Architectures: Self-Attention vs Cross-Attention'),

    mcq('e4-m3-25',
        r"Một trường muốn dùng LLM để trả lời theo phong cách và quy chế riêng của trường. Phát biểu nào phân biệt đúng Pretraining, Fine-tuning và Prompt Engineering?",
        "Pretraining học tri thức chung từ dữ liệu rất lớn; Fine-tuning cập nhật tiếp trọng số trên dữ liệu chuyên biệt; Prompt Engineering chỉ đổi đầu vào",
        [("Prompt Engineering cập nhật lại trọng số của mô hình mỗi lần người dùng gửi một câu lệnh mới vào khung chat", "Prompt chỉ là đầu vào lúc inference; trọng số của mô hình không thay đổi khi viết prompt."),
         ("Fine-tuning khởi tạo trọng số ngẫu nhiên rồi huấn luyện lại từ đầu chỉ trên vài trăm mẫu dữ liệu của trường", "Fine-tuning bắt đầu từ mô hình đã pretrain rồi tinh chỉnh; huấn luyện từ đầu là việc của Pretraining."),
         ("Pretraining là bước người dùng viết hướng dẫn trong khung chat để định hướng câu trả lời", "Viết hướng dẫn trong khung chat là Prompt Engineering; Pretraining là giai đoạn huấn luyện quy mô lớn của nhà phát triển.")],
        "Pretraining tạo mô hình nền (foundation model) tốn kém, Fine-tuning điều chỉnh mô hình đó cho miền hẹp bằng cách cập nhật trọng số, còn Prompt Engineering là cách rẻ nhất vì chỉ thiết kế đầu vào.",
        HI, 'LLM: Pretraining vs Fine-tuning vs Prompt Engineering'),
]

if __name__ == "__main__":
    verify_mcq(EXTRA, 9, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 1})
