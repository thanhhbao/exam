from lib import mcq, verify_mcq
import math

# ---- tính toán kiểm chứng ----
# Q4: ảnh 64x64, kernel 5x5, stride 2, padding 2
_n, _k, _s, _p = 64, 5, 2, 2
FM = (_n + 2 * _p - _k) // _s + 1
assert FM == 32
assert (_n - _k) // 1 + 1 == 60                      # stride 1, padding 0
assert (_n - _k) // _s + 1 == 30                     # quên padding
assert math.ceil((_n + 2 * _p - _k) / _s) + 1 == 33  # làm tròn lên (sai)

# Q8: Cross-entropy nhị phân, nhãn thật = "mua", mô hình gán P(mua)=0,2
p_true = 0.2
ce = -math.log(p_true)
assert round(ce, 2) == 1.61
assert round(-math.log(0.8), 2) == 0.22              # nhầm dùng xác suất lớp sai
assert -math.log(0.01) > 4.6 and -math.log(0.2) < 1.7  # phạt tăng rất nhanh khi p -> 0
assert round(-math.log(0.9), 2) == 0.11

M3_EXTRA3 = [
    mcq('e2-m3-34',
        r"Linear Regression là mô hình giải quyết loại bài toán nào và biểu diễn dự đoán ra sao?",
        r"Hồi quy: dự đoán giá trị liên tục bằng đường/mặt phẳng tuyến tính $\hat{y}=w^\top x+b$",
        [(r"Phân loại: dự đoán xác suất của lớp bằng đường cong chữ S của hàm sigmoid trên đầu ra", "Đó là Logistic Regression; Linear Regression cho đầu ra là một số thực liên tục."),
         (r"Gom cụm: chia dữ liệu không nhãn thành các nhóm bằng cách tối thiểu khoảng cách tới tâm cụm", "Gom cụm là việc của K-Means, một bài toán không giám sát, khác với hồi quy."),
         (r"Hồi quy: dự đoán giá trị liên tục bằng một cây quyết định gồm nhiều phép chia theo ngưỡng", "Mô tả này thuộc về Decision Tree Regression, không phải đường/mặt phẳng tuyến tính.")],
        r"Linear Regression học trọng số $w$ và bias $b$ sao cho đường (hoặc mặt phẳng khi có nhiều feature) khớp dữ liệu nhất. Đầu ra là số thực liên tục, như doanh thu hay giá sản phẩm.",
        'nhận biết', 'Linear Regression'),

    mcq('e2-m3-35',
        r"Giả định 'naive' cốt lõi của Naive Bayes là gì?",
        r"Biết lớp $y$, các feature độc lập có điều kiện: $P(x_1,\dots,x_n\mid y)=\prod_i P(x_i\mid y)$",
        [(r"Các feature hoàn toàn độc lập với nhãn lớp $y$, nên chúng không mang thông tin để dự đoán", "Nếu feature độc lập với nhãn thì không thể dự đoán; mô hình dùng chính quan hệ giữa feature và lớp."),
         (r"Các lớp độc lập với nhau nên xác suất tiên nghiệm của mọi lớp luôn phải bằng nhau", "Giả định nằm ở các feature trong cùng một lớp, và xác suất của lớp vẫn được ước lượng từ dữ liệu."),
         (r"Mọi feature đều phải theo phân phối chuẩn thì mới tính được xác suất của từng lớp", "Phân phối chuẩn chỉ là lựa chọn của biến thể Gaussian Naive Bayes, không phải giả định cốt lõi.")],
        r"Biết lớp rồi, Naive Bayes xem các feature không ảnh hưởng lẫn nhau, nên chỉ cần nhân các xác suất riêng lẻ. Giả định này hiếm khi đúng hoàn toàn nhưng làm mô hình rất đơn giản và nhanh.",
        'hiểu', 'Naive Bayes'),

    mcq(
        'e2-m3-36',
        "PCA thuộc nhóm thuật toán học máy nào, và nó dựa vào thông tin gì của dữ liệu?",
        "Unsupervised Learning: không cần nhãn, chỉ dựa vào phương sai và cấu trúc của chính các feature",
        [("Supervised Learning: cần nhãn để tìm hướng chiếu phân biệt tốt nhất giữa các lớp",
          "Hướng chiếu của PCA tối đa hóa phương sai và không dùng nhãn."),
         ("Reinforcement Learning: học qua phần thưởng nhận được sau mỗi lần chiếu dữ liệu",
          "PCA không có agent hay phần thưởng; đây là phép biến đổi tuyến tính trên dữ liệu."),
         ("Supervised Learning: cần biết giá trị mục tiêu để tính trung bình có trọng số của feature",
          "PCA chỉ dùng ma trận feature, không cần biến mục tiêu.")],
        "PCA tìm các hướng (thành phần chính) có phương sai lớn nhất trong chính dữ liệu đầu vào nên không cần nhãn, thuộc Unsupervised Learning. Vì vậy nó dùng để giảm chiều hoặc khám phá cấu trúc dữ liệu.",
        'nhận biết', 'PCA'),
    mcq('e2-m3-37',
        r"Một CNN nhận ảnh poster phim kích thước $64\times64$, dùng một filter $5\times5$ với stride $=2$ và padding $=2$. Kích thước feature map đầu ra theo mỗi chiều là bao nhiêu? (Công thức: $\lfloor (n+2p-k)/s\rfloor+1$)",
        r"$32$",
        [(r"$60$", "Đây là kết quả khi stride $=1$ và không padding; đề đã dùng stride $=2$ và padding $=2$."),
         (r"$30$", r"Đã quên cộng padding: $\lfloor(64-5)/2\rfloor+1=30$, trong khi đề có padding $=2$."),
         (r"$33$", "Đã làm tròn lên thay vì xuống: $(64+4-5)/2=31{,}5$ phải lấy phần nguyên là $31$.")],
        r"Áp dụng $\lfloor(64+2\cdot2-5)/2\rfloor+1=\lfloor31{,}5\rfloor+1=32$, nên feature map có kích thước $32\times32$. Filter trượt qua ảnh theo từng bước stride, và phần lẻ ở cuối bị bỏ đi (làm tròn xuống).",
        'vận dụng', 'CNN'),

    mcq('e2-m3-38',
        r"GRU khác LSTM thế nào về cấu trúc cổng?",
        r"GRU có 2 cổng (update, reset) và không có cell state riêng; LSTM có 3 cổng cùng cell state",
        [(r"GRU có 3 cổng giống LSTM nhưng thêm cell state thứ hai nên có nhiều tham số hơn hẳn LSTM", "GRU gộp và đơn giản hoá cấu trúc nên ít tham số hơn, không có thêm cell state."),
         (r"GRU không có cổng nào mà chỉ cập nhật hidden state bằng một phép nhân ma trận đơn giản", "GRU vẫn có cổng (update và reset); mạng RNN thuần mới không có cổng."),
         (r"GRU thay các cổng bằng cơ chế attention để nhìn lại toàn bộ chuỗi cùng một lúc song song", "GRU vẫn xử lý tuần tự từng bước; attention là cơ chế của Transformer.")],
        r"LSTM dùng 3 cổng (forget, input, output) cùng cell state riêng, còn GRU gộp thành 2 cổng (update, reset) và chỉ dùng hidden state. Nhờ vậy GRU gọn và huấn luyện nhanh hơn.",
        'hiểu', 'GRU vs LSTM'),

    mcq('e2-m3-39',
        r"Autoencoder huấn luyện chỉ trên dữ liệu bình thường được dùng để phát hiện bất thường (anomaly detection) như thế nào?",
        r"Mẫu có lỗi tái tạo (reconstruction error) cao được xem là bất thường",
        [(r"Mẫu có lỗi tái tạo rất thấp được xem là bất thường vì mô hình nhớ chính xác nó", "Lỗi thấp nghĩa là mẫu giống dữ liệu bình thường mà mô hình đã học nên tái tạo tốt."),
         (r"Decoder gán trực tiếp nhãn 'bất thường' cho mẫu dựa trên các nhãn đã học trước đó", "Autoencoder học không giám sát để tái tạo đầu vào, decoder không xuất ra nhãn lớp."),
         (r"Mẫu làm lớp bottleneck tự động tăng thêm số chiều khi gặp dữ liệu lạ được xem là bất thường", "Kiến trúc cố định sau khi huấn luyện, bottleneck không đổi số chiều theo dữ liệu.")],
        r"Autoencoder nén dữ liệu thành vector nhỏ rồi tái tạo lại. Vì chỉ học dữ liệu bình thường, nó tái tạo tốt mẫu quen thuộc nhưng kém với mẫu lạ, nên lỗi tái tạo cao là dấu hiệu bất thường.",
        'hiểu', 'Autoencoder'),

    mcq('e2-m3-40',
        r"Phát biểu nào về hàm kích hoạt ReLU là đúng?",
        r"$f(x)=\max(0,x)$: tính nhanh, nhưng neuron có thể 'chết' (Dying ReLU) nếu luôn nhận đầu vào âm",
        [(r"$f(x)=\max(0,x)$: đầu ra luôn nằm trong khoảng $(0,1)$ nên có thể hiểu trực tiếp như xác suất", "Đầu ra của ReLU không bị chặn trên, khoảng $(0,1)$ là của sigmoid."),
         (r"$f(x)=\min(0,x)$: giữ lại các giá trị âm và đưa mọi giá trị dương về 0 để mạng ổn định", "ReLU giữ phần dương và đưa phần âm về 0, ngược với công thức này."),
         (r"$f(x)=\max(0,x)$: gradient luôn bằng 0 ở mọi $x$ nên mạng không thể học bằng backpropagation", "Với $x>0$ gradient bằng 1; chỉ với $x<0$ gradient mới bằng 0.")],
        r"ReLU giữ nguyên giá trị dương và đưa giá trị âm về 0, nên rất rẻ để tính và gradient truyền tốt ở vùng dương. Hạn chế là neuron luôn nhận đầu vào âm sẽ có gradient bằng 0 và ngừng học (Dying ReLU).",
        'nhận biết', 'ReLU'),

    mcq('e2-m3-41',
        r"Mô hình phân loại nhị phân dự đoán khách có mua sản phẩm hay không. Với một khách thực tế có mua, mô hình gán $P(\text{mua})=0{,}2$. Cross-entropy loss (logarit tự nhiên) của dự đoán này xấp xỉ bao nhiêu, và vì sao loss phạt nặng khi dự đoán sai mà tự tin?",
        r"$\approx 1{,}61$; vì $-\ln(p)$ tăng rất nhanh khi xác suất của lớp đúng tiến gần 0",
        [(r"$\approx 0{,}22$; vì loss luôn tính theo xác suất mà mô hình gán cho lớp được dự đoán nhiều nhất", r"Đã lấy $-\ln(0{,}8)$ của lớp sai; loss phải dùng xác suất gán cho lớp đúng là $0{,}2$."),
         (r"$\approx 0{,}20$; vì loss chính bằng xác suất mà mô hình đã gán cho lớp thật của mẫu này", r"Loss là $-\ln(p)$ chứ không phải chính $p$; giá trị $0{,}2$ chưa qua logarit."),
         (r"$\approx 0{,}80$; vì loss bằng xác suất mà mô hình đã gán cho lớp sai của mẫu này đây", r"Loss không phải xác suất của lớp sai; kết quả đúng phải là $-\ln(0{,}2)$.")],
        r"Loss bằng $-\ln(0{,}2)\approx1{,}61$. Hàm $-\ln(p)$ rất nhỏ khi $p$ gần 1 nhưng tăng vọt khi $p$ gần 0 (ví dụ $p=0{,}01$ cho loss $\approx4{,}6$), nên mô hình tự tin mà sai bị phạt rất nặng và buộc phải sửa.",
        'vận dụng', 'Cross-entropy'),

    mcq('e2-m3-42',
        r"So sánh L1 regularization (Lasso) với L2, đặc điểm nào đúng của L1?",
        r"Phạt $\lambda\sum|w_i|$, đẩy nhiều weight về đúng 0 (weight thưa) nên giống như tự chọn feature",
        [(r"Phạt $\lambda\sum w_i^2$ và thường cho nhiều weight bằng đúng 0 hơn so với L2 do dạng bình phương", "Phạt tổng bình phương là L2, và L2 chỉ co nhỏ weight chứ hiếm khi làm chúng bằng đúng 0."),
         (r"Chỉ co weight xuống thật nhỏ nhưng gần như không bao giờ bằng 0, còn L2 mới tạo ra weight thưa", "Mô tả này bị đảo ngược; chính L1 tạo ra weight thưa còn L2 thì không."),
         (r"Chỉ dùng được cho bài toán phân loại, còn L2 mới dùng được cho bài toán hồi quy tuyến tính", "Cả L1 và L2 đều dùng được cho hồi quy lẫn phân loại; Lasso là Linear Regression kèm L1.")],
        r"L1 phạt tổng trị tuyệt đối của weight, nên đẩy nhiều weight về đúng 0 và cho ra mô hình thưa (tự bỏ bớt feature). L2 phạt tổng bình phương, chỉ làm weight nhỏ đi đều mà hiếm khi bằng 0.",
        'nhận biết', 'L1 regularization'),

    mcq('e2-m3-43',
        r"Layer Normalization (LayerNorm) trong Transformer khác Batch Normalization ở điểm nào?",
        r"LayerNorm chuẩn hóa các feature của từng mẫu riêng, không phụ thuộc batch size",
        [(r"LayerNorm chuẩn hóa từng feature bằng trung bình và phương sai tính trên cả batch như BatchNorm", "Cách tính trên cả batch chính là Batch Normalization; LayerNorm tính trên feature của một mẫu."),
         (r"LayerNorm chỉ chạy lúc huấn luyện và bị tắt hoàn toàn khi suy luận (inference) của mô hình", "LayerNorm dùng cùng một cách tính ở huấn luyện và suy luận vì không dựa vào thống kê batch."),
         (r"LayerNorm chuẩn hóa trọng số của mô hình về độ dài bằng 1 để chống overfitting như regularization", "LayerNorm chuẩn hóa giá trị kích hoạt (activation), không phải trọng số, nhằm ổn định huấn luyện.")],
        r"LayerNorm tính trung bình và độ lệch chuẩn trên các feature của chính từng mẫu, nên kết quả không phụ thuộc các mẫu khác trong batch. Nhờ vậy nó ổn định với batch nhỏ và chuỗi dài ngắn khác nhau, phù hợp với Transformer.",
        'hiểu', 'LayerNorm'),
]

if __name__ == "__main__":
    verify_mcq(M3_EXTRA3, 10, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 2})
