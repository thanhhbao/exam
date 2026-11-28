import math
import numpy as np
from lib import mcq, verify_mcq

EXTRA = []

# 17. Naive Bayes
EXTRA.append(mcq(
    'e1-m3-17',
    "Thuật toán Naive Bayes thường được dùng để phân loại email spam. Phát biểu nào mô tả đúng nguyên lý của nó?",
    r"Dùng định lý Bayes để tính xác suất mỗi lớp, với giả định các feature độc lập với nhau khi đã biết lớp",
    [(r"Tìm siêu phẳng chia hai lớp bằng cách cực tiểu hóa Loss Function qua nhiều epoch Gradient Descent trên toàn bộ tập email", "Đó là cách của các mô hình như Logistic Regression; Naive Bayes tính xác suất từ số liệu thống kê."),
     (r"Bỏ phiếu theo nhãn của k email gần nhất trong tập huấn luyện", "Đó là nguyên lý của KNN, không phải Naive Bayes."),
     (r"Chia dữ liệu bằng chuỗi điều kiện if-else trên từng feature để tạo thành cây", "Đó là Decision Tree.")],
    r"Naive Bayes áp dụng $P(\text{lớp}\mid x) \propto P(x\mid \text{lớp})\,P(\text{lớp})$ và giả định \"ngây thơ\" rằng các feature (ví dụ từng từ trong email) độc lập có điều kiện. Nhờ vậy mô hình huấn luyện rất nhanh, hiệu quả với dữ liệu văn bản.",
    'nhận biết', 'ML: Naive Bayes'))

# 18. Softmax
z = np.array([2.0, 1.0, 0.1]); sm = np.exp(z) / np.exp(z).sum()
assert np.isclose(sm.sum(), 1.0) and np.allclose(sm.round(2), [0.66, 0.24, 0.10]) and sm.argmax() == 0
EXTRA.append(mcq(
    'e1-m3-18',
    "Một mạng phân loại ảnh thành 3 lớp (mèo, chó, chim) có output layer trả về các điểm số thô (logit) là $[2.0,\\ 1.0,\\ 0.1]$. Sau khi qua Softmax, kết quả như thế nào?",
    r"Ba xác suất không âm có tổng bằng 1, xấp xỉ $[0.66,\ 0.24,\ 0.10]$, lớp đầu tiên có xác suất cao nhất",
    [(r"Ba số độc lập trong $(0,1)$, mỗi số là xác suất riêng của một lớp và tổng không nhất thiết bằng 1", "Đó là hành vi của Sigmoid áp dụng riêng từng điểm số; Softmax chuẩn hóa để tổng bằng 1."),
     (r"Giữ nguyên các điểm số và chỉ đưa số lớn nhất về 1, các số còn lại về 0", "Đó là one-hot/argmax cứng; Softmax cho phân phối xác suất liên tục."),
     (r"Ba số bằng nhau $\approx 0.33$ vì Softmax làm phẳng mọi chênh lệch giữa các lớp", "Softmax giữ thứ tự và khuếch đại chênh lệch bằng hàm mũ nên lớp có logit cao nhất xác suất cao nhất.")],
    r"Softmax tính $p_i = e^{z_i}/\sum_j e^{z_j}$, cho phân phối xác suất trên các lớp loại trừ nhau (tổng bằng 1). Ở đây $p \approx [0.66, 0.24, 0.10]$, nên mô hình dự đoán lớp đầu tiên (mèo).",
    'hiểu', 'Neural Network: Softmax'))

# 19. Vanishing Gradient
assert 0.25 ** 10 < 1e-6
EXTRA.append(mcq(
    'e1-m3-19',
    "Vanishing Gradient là hiện tượng gì khi huấn luyện mạng neuron rất sâu?",
    r"Gradient truyền ngược về các layer đầu trở nên rất nhỏ nên các layer này gần như không học được",
    [(r"Gradient trở nên rất lớn khiến weight cập nhật quá mạnh, Loss tăng vọt hoặc thành NaN trong quá trình huấn luyện", "Đó là Exploding Gradient, hiện tượng ngược lại."),
     (r"Mô hình quên dần kiến thức cũ khi được huấn luyện tiếp trên một tập dữ liệu hoàn toàn mới, dù gradient vẫn bình thường", "Đó là hiện tượng quên (catastrophic forgetting), không liên quan đến gradient."),
     (r"Training Loss rất thấp nhưng Validation Loss cao do mô hình ghi nhớ dữ liệu huấn luyện thay vì khái quát hóa", "Đó là Overfitting.")],
    r"Khi Backpropagation nhân nhiều đạo hàm nhỏ qua nhiều layer (ví dụ đạo hàm Sigmoid không quá $0.25$, nên sau 10 layer chỉ còn khoảng $0.25^{10}\approx 10^{-6}$), gradient ở các layer đầu gần bằng 0. ReLU và Residual Connection giúp giảm vấn đề này.",
    'hiểu', 'Neural Network: Vanishing Gradient'))

# 20. Binary Cross-entropy
bce = -math.log(0.9); bce_bad = -math.log(0.1)
assert round(bce, 3) == 0.105 and round(bce_bad, 2) == 2.30
EXTRA.append(mcq(
    'e1-m3-20',
    "Một mạng neuron có output layer Sigmoid dự đoán xác suất một tin nhắn là lừa đảo (nhãn 1) hay bình thường (nhãn 0). Loss Function nào phù hợp nhất?",
    r"Binary Cross-entropy $-[y\log p + (1-y)\log(1-p)]$",
    [(r"Mean Squared Error, vì xác suất là một số thực", "MSE dành cho hồi quy; với xác suất và nhãn 0/1, Cross-entropy phạt mạnh dự đoán tự tin nhưng sai."),
     (r"Categorical Cross-entropy với Softmax cho 10 lớp", "Bài toán chỉ có 2 lớp với một đầu ra Sigmoid."),
     (r"Mean Absolute Error, vì nhãn chỉ nhận giá trị 0 hoặc 1", "MAE là hàm cho hồi quy và không phạt đủ mạnh khi dự đoán sai tự tin.")],
    r"Binary Cross-entropy là Loss chuẩn cho phân loại nhị phân với output Sigmoid. Nếu nhãn thật là 1 và mô hình dự đoán $p=0.9$ thì Loss $=-\ln 0.9\approx 0.105$, còn $p=0.1$ thì Loss $\approx 2.30$: dự đoán sai tự tin bị phạt rất nặng.",
    'nhận biết', 'Loss: Binary Cross-entropy'))

# 21. Batch size
EXTRA.append(mcq(
    'e1-m3-21',
    "Khi huấn luyện bằng mini-batch Gradient Descent, so sánh batch size nhỏ (ví dụ 8) với batch size rất lớn (ví dụ toàn bộ tập dữ liệu) thì nhận định nào đúng?",
    r"Batch nhỏ cho gradient nhiễu hơn nhưng cập nhật nhiều lần hơn mỗi epoch; batch lớn ổn định hơn nhưng tốn bộ nhớ hơn",
    [(r"Batch nhỏ luôn cho ước lượng gradient chính xác hơn vì mỗi lần cập nhật chỉ cần xét rất ít ảnh nên ít bị sai lệch", "Ít mẫu hơn thì ước lượng gradient nhiễu hơn, không chính xác hơn."),
     (r"Batch size chỉ là cách đặt tên cho dữ liệu, không ảnh hưởng đến bộ nhớ sử dụng hay số lần cập nhật tham số mỗi epoch", "Batch size quyết định số mẫu nạp cùng lúc (bộ nhớ) và số lần cập nhật mỗi epoch."),
     (r"Batch lớn luôn giúp mô hình khái quát hóa tốt hơn nên nên chọn càng lớn càng tốt", "Batch rất lớn không đảm bảo khái quát hóa tốt hơn và còn bị giới hạn bởi bộ nhớ.")],
    r"Gradient trên một batch là ước lượng của gradient toàn bộ dữ liệu: batch nhỏ thì ước lượng nhiễu hơn, nhưng có nhiều lần cập nhật hơn trong một epoch. Batch lớn cho ước lượng mượt hơn nhưng cần nhiều bộ nhớ hơn và ít lần cập nhật hơn.",
    'hiểu', 'Training: Batch Size'))

# 22. Batch Normalization
EXTRA.append(mcq(
    'e1-m3-22',
    "Batch Normalization trong mạng neuron làm gì?",
    r"Chuẩn hóa đầu ra của một layer theo từng mini-batch (về mean 0, variance 1) rồi scale và shift bằng tham số học được",
    [(r"Ngẫu nhiên tắt một phần neuron ở mỗi bước huấn luyện để giảm Overfitting, và khi dự đoán dùng toàn bộ neuron", "Đó là Dropout."),
     (r"Chia dữ liệu thành các batch có kích thước bằng nhau trước khi huấn luyện", "Việc chia batch là bước chuẩn bị dữ liệu, không phải chuẩn hóa activation."),
     (r"Chuẩn hóa dữ liệu đầu vào một lần duy nhất trước khi huấn luyện rồi giữ cố định", "Đó là bước tiền xử lý (normalization/standardization); Batch Normalization diễn ra bên trong mạng ở mỗi bước.")],
    r"Batch Normalization chuẩn hóa activation của layer theo thống kê của mini-batch hiện tại, sau đó dùng hai tham số học được ($\gamma$, $\beta$) để scale và shift. Nhờ vậy việc huấn luyện ổn định hơn và thường chấp nhận learning rate lớn hơn.",
    'nhận biết', 'Regularization: Batch Normalization'))

# 23. MAE / MSE / RMSE
y_true = np.array([3.0, 5.0, 2.0, 4.0]); y_pred = np.array([2.5, 5.5, 3.0, 3.0])
err = y_true - y_pred
mae = np.abs(err).mean(); mse = (err ** 2).mean(); rmse = np.sqrt(mse); sse = (err ** 2).sum()
assert (mae, mse, sse) == (0.75, 0.625, 2.5) and round(rmse, 2) == 0.79
EXTRA.append(mcq(
    'e1-m3-23',
    "Mô hình dự đoán giá bốn căn nhà (tỷ đồng): giá thật là $[3,\\ 5,\\ 2,\\ 4]$, giá dự đoán là $[2.5,\\ 5.5,\\ 3,\\ 3]$. RMSE của mô hình xấp xỉ bao nhiêu?",
    r"0.79 tỷ đồng",
    [(r"0.75 tỷ đồng", "Đây là MAE $=(0.5+0.5+1+1)/4$, chưa bình phương và lấy căn."),
     (r"0.63 tỷ đồng", "Đây là MSE $=2.5/4=0.625$, chưa lấy căn bậc hai."),
     (r"2.50 tỷ đồng", "Đây là tổng bình phương sai số, chưa chia cho số mẫu và chưa lấy căn.")],
    r"Sai số: $[0.5, -0.5, -1, 1]$. $\text{MSE}=(0.25+0.25+1+1)/4=0.625$ và $\text{RMSE}=\sqrt{0.625}\approx 0.79$. RMSE cùng đơn vị với giá nhà nên dễ diễn giải hơn MSE.",
    'vận dụng', 'Metrics: MAE/MSE/RMSE'))

# 24. CNN weight sharing
EXTRA.append(mcq(
    'e1-m3-24',
    "Khi xử lý ảnh, vì sao một lớp Convolution trong CNN thường có ít tham số hơn nhiều so với lớp Fully Connected cùng kích thước ảnh đầu vào?",
    r"Một kernel nhỏ được dùng chung (weight sharing) khi trượt qua toàn bộ ảnh, và mỗi giá trị đầu ra chỉ nối với một vùng cục bộ",
    [(r"Convolution loại bỏ một nửa số pixel của ảnh trước khi tính toán để giảm số tham số", "Convolution xử lý toàn bộ ảnh; số tham số thấp là nhờ kernel dùng chung, không phải bỏ pixel."),
     (r"Convolution chỉ hoạt động trên ảnh đen trắng nên cần ít weight hơn ảnh màu", "CNN vẫn xử lý ảnh màu (nhiều channel); số tham số phụ thuộc kích thước kernel."),
     (r"Convolution không có weight mà chỉ cộng các pixel lân cận với nhau", "Kernel chính là các weight có thể học được trong quá trình huấn luyện.")],
    r"Fully Connected nối mỗi pixel với mọi neuron nên cần rất nhiều weight. Convolution dùng một kernel nhỏ (ví dụ 3x3) với cùng bộ weight trượt qua mọi vị trí của ảnh, mỗi đầu ra chỉ nhìn một vùng cục bộ, nên số tham số giảm mạnh.",
    'hiểu', 'Architectures: CNN weight sharing'))

# 25. Context Window & Hallucination
EXTRA.append(mcq(
    'e1-m3-25',
    "Hai khái niệm Context Window và Hallucination của một Large Language Model (LLM) được mô tả đúng như thế nào?",
    r"Context Window là số token tối đa xử lý trong một lần; Hallucination là nội dung nghe hợp lý nhưng sai",
    [(r"Context Window là số tham số của mô hình; Hallucination là lỗi khi mô hình dừng trả lời giữa chừng", "Số tham số là kích thước mô hình, và Hallucination là nội dung bịa chứ không phải dừng giữa chừng."),
     (r"Context Window là lượng dữ liệu dùng để huấn luyện; Hallucination chỉ xảy ra khi người dùng nhập sai chính tả", "Context Window giới hạn đầu vào của một lần xử lý, không phải dữ liệu huấn luyện; Hallucination không do lỗi chính tả."),
     (r"Context Window là độ dài tối đa của câu trả lời; Hallucination là hiện tượng mô hình lặp lại nguyên văn câu hỏi của người dùng", "Context Window tính cả phần đầu vào lẫn đầu ra, và Hallucination là sinh thông tin sai nghe có vẻ đáng tin.")],
    r"Context Window giới hạn số token mô hình nhìn thấy trong một lần (cả prompt lẫn câu trả lời); phần vượt quá sẽ không được xét tới. Hallucination là khi mô hình sinh ra thông tin sai nhưng trình bày tự tin, nên cần kiểm chứng kết quả quan trọng.",
    'nhận biết', 'LLM: Context Window & Hallucination'))

if __name__ == "__main__":
    verify_mcq(EXTRA, 9, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 1})
