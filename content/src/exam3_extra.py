from lib import mcq, verify_mcq
import math

EXTRA = []

# 17 K-means (NB)
EXTRA.append(mcq(
    'e3-m3-17',
    r"Ngân hàng chưa có nhãn nào và muốn chia khách hàng thành $K=3$ nhóm theo hành vi chi tiêu bằng K-means. Thuật toán hoạt động theo nguyên lý nào?",
    r"Lặp lại việc gán mỗi điểm vào centroid gần nhất rồi cập nhật centroid bằng trung bình của cụm",
    [(r"Học từ các nhãn nhóm đã gán sẵn để dự đoán nhóm của khách hàng mới theo từng bước", r"K-means là thuật toán Unsupervised Learning, không dùng nhãn trong quá trình học."),
     (r"Tự động xác định số cụm tối ưu từ dữ liệu mà không cần người dùng chọn trước giá trị $K$", r"Giá trị $K$ phải được chọn trước (ví dụ bằng Elbow method)."),
     (r"Xây dựng cây phân cấp bằng cách gộp dần các điểm gần nhau cho tới khi còn một cụm duy nhất", r"Đó là Hierarchical Clustering, không phải K-means.")],
    r"K-means khởi tạo $K$ centroid, gán mỗi điểm vào centroid gần nhất, rồi tính lại centroid là trung bình các điểm trong cụm; lặp lại tới khi hội tụ. Đây là thuật toán không giám sát và cần chọn $K$ trước.",
    'nhận biết', 'Machine Learning: K-means, Clustering'))

# 18 Leaky ReLU (HI)
EXTRA.append(mcq(
    'e3-m3-18',
    r"Để giảm nguy cơ neuron ReLU bị kẹt ở đầu ra $0$ khi đầu vào âm, người ta thường thay ReLU bằng Leaky ReLU. Leaky ReLU khác ReLU ở điểm nào?",
    r"Với đầu vào âm vẫn cho đầu ra khác $0$ (một độ dốc nhỏ), nên gradient không bị triệt tiêu hoàn toàn",
    [(r"Giới hạn đầu ra trong khoảng từ $0$ đến $1$ nên gradient luôn ổn định ở mọi đầu vào", r"Khoảng $(0,1)$ là của Sigmoid; Leaky ReLU không bị chặn trên."),
     (r"Bỏ hẳn phần đầu vào dương và chỉ giữ lại phần đầu vào âm của mỗi neuron", r"Với đầu vào dương Leaky ReLU vẫn giữ nguyên giá trị như ReLU."),
     (r"Chuyển hàm thành tuyến tính trên toàn miền nên mạng sâu hơn vẫn học được quan hệ phi tuyến", r"Leaky ReLU vẫn là hàm phi tuyến (hai đoạn tuyến tính có độ dốc khác nhau).")],
    r"Leaky ReLU$(x)=x$ nếu $x\ge0$ và $\alpha x$ nếu $x<0$ với $\alpha$ nhỏ (ví dụ $0{,}01$). Gradient ở vùng âm bằng $\alpha\neq0$ nên neuron vẫn có thể phục hồi, giảm hiện tượng Dying ReLU.",
    'hiểu', 'Activation Function: Leaky ReLU'))

# 19 Forward propagation (VD)
x = [2, -1, 3]; w = [0.5, -1, 0.2]; b = -3
z = sum(wi * xi for wi, xi in zip(w, x)) + b
a = max(0, z)
assert abs(sum(wi * xi for wi, xi in zip(w, x)) - 2.6) < 1e-9 and abs(z + 0.4) < 1e-9 and a == 0
EXTRA.append(mcq(
    'e3-m3-19',
    r"Một neuron chấm điểm tín dụng nhận $x=(2,\,-1,\,3)$, weights $w=(0{,}5,\,-1,\,0{,}2)$, bias $b=-3$ và dùng activation ReLU. Đầu ra của neuron trong Forward Propagation là bao nhiêu?",
    r"$0$",
    [(r"$-0{,}4$", r"$-0{,}4$ là $z=w\cdot x+b$ trước activation; ReLU đưa giá trị âm về $0$."),
     (r"$2{,}6$", r"$2{,}6=w\cdot x$ chưa cộng bias $-3$."),
     (r"$0{,}4$", r"ReLU không đổi dấu giá trị âm; nó chặn giá trị âm về $0$.")],
    r"$z=w\cdot x+b=0{,}5\cdot2+(-1)(-1)+0{,}2\cdot3-3=2{,}6-3=-0{,}4$. Sau đó $\text{ReLU}(-0{,}4)=\max(0,-0{,}4)=0$.",
    'vận dụng', 'Neural Network: Forward Propagation'))

# 20 Adam vs SGD (HI)
EXTRA.append(mcq(
    'e3-m3-20',
    r"Khi huấn luyện mô hình phát hiện gian lận, nhóm dùng Adam thay vì SGD thuần (Stochastic Gradient Descent với một learning rate cố định). Điểm khác biệt chính của Adam là gì?",
    r"Kết hợp momentum và learning rate thích nghi riêng cho từng parameter dựa trên lịch sử gradient",
    [(r"Tính gradient trên toàn bộ dữ liệu ở mỗi bước nên luôn hội tụ đúng điểm cực tiểu toàn cục", r"Đó là Batch Gradient Descent; Adam vẫn dùng mini-batch và không đảm bảo cực tiểu toàn cục."),
     (r"Không cần tính gradient mà cập nhật weights bằng các bước ngẫu nhiên có hướng dẫn", r"Adam vẫn dựa trên gradient của hàm loss."),
     (r"Tự động chọn kiến trúc mạng phù hợp nên không cần thiết kế số lớp hay số neuron", r"Optimizer chỉ cập nhật parameters, không thay đổi kiến trúc mạng.")],
    r"Adam duy trì trung bình trượt của gradient (momentum) và của bình phương gradient để điều chỉnh bước cập nhật riêng cho từng parameter. SGD thuần dùng một learning rate chung cho mọi parameter.",
    'hiểu', 'Optimization: Adam vs SGD'))

# 21 Epoch / batch / iteration (VD)
N, B, E = 2400, 64, 10
ipe = math.ceil(N / B)
assert ipe == 38 and ipe * E == 380 and (N // B) * E == 370 and N / B * E == 375 and N * E == 24000
EXTRA.append(mcq(
    'e3-m3-21',
    r"Tập huấn luyện gồm $2400$ giao dịch, batch size $=64$ (batch cuối nhỏ hơn vẫn được dùng để cập nhật). Huấn luyện $10$ epoch thì tổng số iteration (số lần cập nhật weights) là bao nhiêu?",
    r"$380$",
    [(r"$370$", r"Đã làm tròn xuống $37{,}5$ thành $37$ iteration mỗi epoch, bỏ sót batch cuối nhỏ hơn."),
     (r"$375$", r"Số iteration phải là số nguyên mỗi epoch; $37{,}5$ phải làm tròn lên $38$ vì batch cuối vẫn là một lần cập nhật."),
     (r"$24000$", r"$24000=2400\times10$ là tổng số mẫu được duyệt qua, không phải số lần cập nhật.")],
    r"Một epoch duyệt hết dữ liệu: $\lceil2400/64\rceil=\lceil37{,}5\rceil=38$ iteration. Với $10$ epoch: $38\times10=380$ iteration.",
    'vận dụng', 'Training: Epoch, Batch, Iteration'))

# 22 Dropout at inference (HI)
EXTRA.append(mcq(
    'e3-m3-22',
    r"Một mạng chẩn đoán dùng Dropout trong lúc huấn luyện. Khi triển khai để dự đoán cho bệnh nhân thực tế (inference), Dropout được xử lý ra sao?",
    r"Tắt Dropout và dùng toàn bộ neuron, với giá trị được điều chỉnh tỷ lệ để khớp lúc huấn luyện",
    [(r"Giữ nguyên việc tắt ngẫu nhiên neuron để mỗi lần dự đoán đều khác nhau và đa dạng hơn", r"Dropout chỉ áp dụng khi huấn luyện; inference cần kết quả ổn định và dùng toàn bộ neuron."),
     (r"Tắt ngẫu nhiên nhiều neuron hơn lúc huấn luyện để mô hình chạy nhanh và tiết kiệm bộ nhớ hơn", r"Dropout là kỹ thuật regularization, không phải kỹ thuật tăng tốc inference."),
     (r"Biến Dropout thành bước cập nhật weights bổ sung để mô hình tiếp tục học từ bệnh nhân mới", r"Inference không cập nhật weights và Dropout không phải bước học.")],
    r"Dropout tắt ngẫu nhiên một tỷ lệ neuron ở mỗi bước huấn luyện để giảm Overfitting. Khi inference, mọi neuron đều hoạt động (đã điều chỉnh tỷ lệ) nên đầu ra ổn định, lặp lại được.",
    'hiểu', 'Training: Dropout'))

# 23 Bias-Variance (NB)
EXTRA.append(mcq(
    'e3-m3-23',
    r"Một mô hình dự đoán vỡ nợ có sai số rất thấp trên tập huấn luyện nhưng cao hơn nhiều trên tập kiểm tra. Theo Bias–Variance, mô hình đang gặp vấn đề gì?",
    r"Variance cao (Overfitting): mô hình quá nhạy với dữ liệu huấn luyện",
    [(r"Bias cao (Underfitting): mô hình quá đơn giản nên không nắm được quy luật trong dữ liệu", r"Bias cao thường gây sai số cao ngay cả trên tập huấn luyện, trái với mô tả."),
     (r"Cả Bias lẫn Variance đều thấp nên sự chênh lệch chỉ là ngẫu nhiên và có thể bỏ qua", r"Chênh lệch lớn giữa train và test là dấu hiệu rõ của Variance cao."),
     (r"Không có vấn đề, vì sai số trên tập huấn luyện thấp chứng tỏ mô hình khái quát hóa tốt", r"Khái quát hóa được đánh giá trên dữ liệu chưa thấy, tức là tập kiểm tra.")],
    r"Sai số train thấp nhưng test cao là dấu hiệu Variance cao (Overfitting): mô hình ghi nhớ cả nhiễu của dữ liệu huấn luyện. Cách xử lý gồm thêm dữ liệu, regularization hoặc đơn giản hóa mô hình.",
    'nhận biết', 'Evaluation: Bias-Variance, Overfitting'))

# 24 Tokenization & Embedding (NB)
EXTRA.append(mcq(
    'e3-m3-24',
    r"Khi một LLM xử lý câu hỏi về hồ sơ vay, văn bản trước hết được Tokenization rồi chuyển qua Embedding. Hai bước này làm gì?",
    r"Tokenization tách văn bản thành các token; Embedding ánh xạ mỗi token thành một vector số",
    [(r"Tokenization ánh xạ token thành vector; Embedding tách văn bản thành các token", r"Thứ tự bị đảo ngược: tách token đến trước, rồi mới ánh xạ sang vector."),
     (r"Tokenization dịch văn bản sang tiếng Anh; Embedding nén văn bản gốc thành một tệp nhỏ hơn", r"Không bước nào liên quan đến dịch hay nén tệp; chúng biến văn bản thành dạng số."),
     (r"Tokenization xóa các từ không quan trọng; Embedding sinh ra câu trả lời cuối cùng", r"Câu trả lời được sinh ra bởi các lớp Transformer, không phải bởi bước Embedding.")],
    r"Tokenization chia văn bản thành các token (từ, mảnh từ hoặc ký tự) có ID. Embedding ánh xạ mỗi token thành một vector số nhiều chiều để mô hình xử lý; các token có nghĩa gần nhau thường có vector gần nhau.",
    'nhận biết', 'Architectures: Tokenization, Embedding'))

# 25 Prompt Engineering vs Fine-tuning (HI)
EXTRA.append(mcq(
    'e3-m3-25',
    r"Phòng tuân thủ của ngân hàng muốn LLM tóm tắt báo cáo giao dịch theo một mẫu cố định. Trường hợp nào nên chọn Fine-tuning thay vì chỉ Prompt Engineering?",
    r"Đã thử prompt kỹ nhưng kết quả vẫn không ổn định, và có hàng nghìn ví dụ chất lượng để dạy mô hình phong cách riêng",
    [(r"Mới thử một prompt đầu tiên, kết quả chưa hoàn hảo và chưa có dữ liệu mẫu nào", r"Nên cải thiện prompt (thêm hướng dẫn, ví dụ few-shot) trước vì rẻ và nhanh; Fine-tuning cần dữ liệu."),
     (r"Chỉ cần đổi giọng văn của một vài câu trả lời trong một cuộc trò chuyện duy nhất", r"Việc nhỏ và tức thời như vậy xử lý bằng prompt là đủ."),
     (r"Muốn mô hình trả lời được về số liệu mới nhất mỗi ngày mà không cần thay đổi nguồn dữ liệu", r"Fine-tuning không cập nhật tri thức liên tục; kiến thức mới cần được cung cấp qua ngữ cảnh hoặc dữ liệu.")],
    r"Prompt Engineering nhanh, rẻ, không đổi tham số nên thử trước. Fine-tuning phù hợp khi prompt không đủ ổn định và có đủ dữ liệu chất lượng để dạy mô hình hành vi, định dạng hoặc phong cách riêng.",
    'hiểu', 'LLM: Prompt Engineering vs Fine-tuning'))

if __name__ == "__main__":
    verify_mcq(EXTRA, 9, {'nhận biết': 3, 'hiểu': 4, 'vận dụng': 2})
