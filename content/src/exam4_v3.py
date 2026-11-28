from lib import mcq, verify_mcq

NB, HI, VD = 'nhận biết', 'hiểu', 'vận dụng'

# ---- kiểm tra phép tính bằng Python ----
# Forward Propagation 2 -> 2 -> 1 (ReLU rồi tuyến tính)
_x = [4, 1]
_h1 = max(0, 1 * _x[0] + 2 * _x[1] - 4)
_h2 = max(0, -1 * _x[0] + 2 * _x[1] + 1)
_y = 1.5 * _h1 + 2 * _h2 - 1
assert (_h1, _h2) == (2, 0) and _y == 2
_h2_raw = -1 * _x[0] + 2 * _x[1] + 1
assert _h2_raw == -1
assert 1.5 * _h1 + 2 * _h2_raw - 1 == 0          # quên ReLU
assert 1.5 * _h1 + 2 * _h2 == 3                  # quên bias đầu ra
assert 1.5 * _h1 + 2 * abs(_h2_raw) - 1 == 4     # dùng |.| thay ReLU

# MAE
_act = [30, 28, 35, 32, 29]
_pre = [31, 26, 35, 35, 28]
_e = [p - a for p, a in zip(_pre, _act)]
assert _e == [1, -2, 0, 3, -1]
_mae = sum(abs(e) for e in _e) / 5
_mse = sum(e * e for e in _e) / 5
_rmse = _mse ** 0.5
_me = sum(_e) / 5
assert _mae == 1.4 and _mse == 3.0 and round(_rmse, 2) == 1.73 and abs(_me - 0.2) < 1e-12
assert sum(abs(e) for e in _e) == 7

M3_EXTRA3 = [
    mcq('e4-m3-34',
        r"Phát biểu nào về SVM (Support Vector Machine) với margin, support vectors và kernel là đúng?",
        "Margin lớn nhất, chỉ support vectors quyết định ranh giới; kernel giúp tách dữ liệu phi tuyến",
        [("SVM chọn ranh giới đi qua tâm của mỗi lớp, mọi điểm dữ liệu đều đóng góp như nhau; kernel dùng để giảm số mẫu cần lưu",
          "Vị trí ranh giới chỉ do các support vectors gần nó quyết định, và kernel không phải để giảm số mẫu."),
         ("SVM chọn ranh giới có margin nhỏ nhất để bám sát từng điểm huấn luyện; kernel dùng để chuẩn hóa dữ liệu về khoảng 0 đến 1",
          "SVM tối đa hóa margin để tổng quát tốt hơn, còn kernel không phải bước chuẩn hóa."),
         ("Dữ liệu không tách tuyến tính thì SVM bắt buộc phải thêm nhiều lớp ẩn, vì kernel chỉ hoạt động với dữ liệu tách tuyến tính được",
          "Kernel chính là cách SVM xử lý dữ liệu phi tuyến mà không cần lớp ẩn.")],
        r"Margin là khoảng cách từ ranh giới tới các điểm gần nhất của hai lớp; SVM chọn ranh giới có margin lớn nhất, và chỉ các điểm gần nhất (support vectors) quyết định nó. Khi dữ liệu không tách tuyến tính, kernel (như RBF) ngầm ánh xạ dữ liệu sang không gian khác, nơi có thể tách được.",
        HI, 'SVM'),
    mcq('e4-m3-35',
        r"So với RNN thuần, LSTM được thiết kế để làm gì?",
        "Giữ thông tin dài hạn tốt hơn nhờ cell state và các cổng nhớ/quên",
        [("Chạy nhanh hơn RNN thuần vì bỏ hẳn việc xử lý chuỗi theo từng bước thời gian",
          "LSTM vẫn xử lý tuần tự từng bước và thường tốn tính toán hơn RNN thuần."),
         ("Xử lý ảnh tốt hơn nhờ các bộ lọc tích chập trượt trên từng vùng của ảnh",
          "Bộ lọc tích chập là của CNN, không phải đặc trưng của LSTM."),
         ("Loại bỏ hoàn toàn nhu cầu huấn luyện bằng Backpropagation Through Time",
          "LSTM vẫn được huấn luyện bằng Backpropagation Through Time, chỉ là gradient ổn định hơn.")],
        "RNN thuần dễ \"quên\" thông tin xa vì gradient bị mờ dần khi đi qua nhiều bước. LSTM thêm cell state cùng các cổng (forget, input, output) để chọn giữ hay bỏ thông tin, nên nhớ được phụ thuộc dài hạn tốt hơn.",
        NB, 'LSTM'),
    mcq('e4-m3-36',
        r"Phát biểu nào mô tả đúng GRU (Gated Recurrent Unit)?",
        "Kiểu RNN có cổng với update gate và reset gate, cấu trúc gọn hơn LSTM",
        [("Mạng chỉ gồm các lớp tích chập và pooling để trích xuất đặc trưng không gian",
          "Tích chập và pooling là đặc trưng của CNN, không phải của GRU."),
         ("Mạng có input gate, forget gate và output gate cùng một cell state riêng biệt",
          "Đó là mô tả của LSTM; GRU chỉ có update gate và reset gate, không có cell state riêng."),
         ("Mạng gồm một bộ mã hóa và một bộ giải mã, dùng Self-Attention để xử lý song song toàn chuỗi",
          "Đó là kiến trúc Transformer, không phải GRU.")],
        "GRU cũng là RNN có cổng như LSTM nhưng gọn hơn: update gate quyết định giữ bao nhiêu trạng thái cũ, reset gate quyết định bỏ bao nhiêu quá khứ khi tính thông tin mới. Ít tham số hơn nên thường huấn luyện nhanh hơn.",
        NB, 'GRU'),
    mcq('e4-m3-37',
        r"Trong Autoencoder, vì sao lớp bottleneck có ít nơ-ron hơn đầu vào lại hữu ích?",
        "Nó buộc mạng nén dữ liệu, chỉ giữ biểu diễn gọn thay vì chép nguyên đầu vào",
        [("Bottleneck hẹp giúp mạng gán nhãn lớp cho từng ảnh, nên Autoencoder là mô hình học có giám sát",
          "Autoencoder học tái tạo chính đầu vào nên không cần nhãn, thuộc nhóm học không giám sát."),
         ("Bottleneck hẹp làm mạng huấn luyện nhanh hơn nên đầu ra luôn giống đầu vào hơn so với lớp giữa rộng",
          "Lớp hẹp ép mất thông tin nên bản tái tạo thường chỉ gần đúng, và mục đích chính là biểu diễn gọn."),
         ("Bottleneck hẹp để thêm nhiễu ngẫu nhiên vào ảnh, giống cách Dropout tắt nơ-ron lúc huấn luyện",
          "Thêm nhiễu là ý tưởng của denoising Autoencoder ở đầu vào, không phải vai trò của bottleneck.")],
        "Autoencoder gồm encoder nén đầu vào thành mã ngắn (bottleneck) và decoder dựng lại đầu vào. Vì mã ngắn hơn nhiều, mạng không thể chép nguyên ảnh mà phải học cách nén, giữ lại đặc trưng cốt lõi; có thể dùng để nén hoặc khử nhiễu.",
        HI, 'Autoencoder'),
    mcq('e4-m3-38',
        r"Trong bước Forward Propagation, một mạng nhỏ dự đoán lượng nước tưới có kiến trúc 2→2→1: lớp ẩn dùng ReLU, đầu ra tuyến tính. Đầu vào $x=(4,1)$. Lớp ẩn: $h_1=\mathrm{ReLU}(1\cdot x_1+2\cdot x_2-4)$, $h_2=\mathrm{ReLU}(-1\cdot x_1+2\cdot x_2+1)$. Đầu ra: $y=1{,}5\,h_1+2\,h_2-1$. Giá trị $y$ là bao nhiêu?",
        "2",
        [("0", "Giá trị này có khi quên áp ReLU: $h_2=-1$ bị giữ nguyên thay vì thành 0."),
         ("3", "Giá trị này có khi quên cộng bias $-1$ ở đầu ra."),
         ("4", "Giá trị này có khi lấy trị tuyệt đối của $h_2$ thay vì ReLU.")],
        r"Forward Propagation tính từng lớp: $h_1=\mathrm{ReLU}(4+2-4)=2$; $h_2=\mathrm{ReLU}(-4+2+1)=\mathrm{ReLU}(-1)=0$. Đầu ra $y=1{,}5\cdot2+2\cdot0-1=2$.",
        VD, 'Forward Propagation'),
    mcq('e4-m3-39',
        r"So với SGD thuần, Momentum cải thiện quá trình tối ưu ở điểm nào?",
        "Tích lũy hướng đi các bước trước nên giảm dao động và đi nhanh hơn",
        [("Tăng dao động để mô hình thoát điểm cực tiểu, vì Momentum luôn đảo chiều bước cập nhật",
          "Momentum cộng dồn hướng cũ nên làm mượt bước đi, không đảo chiều hay cố tăng dao động."),
         ("Tự động tăng số mẫu trong mỗi batch để gradient chính xác hơn",
          "Momentum không đổi kích thước batch; nó chỉ dùng thêm vận tốc từ các bước trước."),
         ("Thay thế gradient bằng một hằng số cố định để mọi bước cập nhật có độ lớn bằng nhau",
          "Momentum vẫn dùng gradient, chỉ cộng thêm phần \"quán tính\" từ các bước trước.")],
        "SGD thuần chỉ nhìn gradient hiện tại nên bước đi nhiễu và dao động. Momentum giống quả bóng lăn có quán tính: nó cộng dồn gradient các bước trước, các thành phần ngược chiều triệt tiêu nhau còn hướng nhất quán được tăng tốc.",
        HI, 'SGD và Momentum'),
    mcq('e4-m3-40',
        r"Điểm cốt lõi của bộ tối ưu Adam là gì?",
        "Kết hợp momentum với learning rate thích nghi riêng cho từng tham số",
        [("Dùng một learning rate cố định chung cho mọi tham số và không bao giờ dùng gradient cũ",
          "Adam điều chỉnh learning rate cho từng tham số và có dùng trung bình của gradient cũ."),
         ("Chỉ tính gradient trên một mẫu duy nhất mỗi lần cập nhật để tiết kiệm bộ nhớ",
          "Đó là SGD thuần với batch bằng 1, không phải điểm đặc trưng của Adam."),
         ("Giải trực tiếp nghiệm đóng của bài toán nên không cần lặp nhiều epoch",
          "Adam vẫn là phương pháp lặp bằng gradient, không giải nghiệm đóng.")],
        "Adam theo dõi trung bình gradient (như momentum) và trung bình bình phương gradient (để chia learning rate riêng cho từng tham số). Tham số có gradient lớn bị giảm bước, tham số gradient nhỏ được giữ bước lớn hơn.",
        NB, 'Adam'),
    mcq('e4-m3-41',
        r"Vì sao ReLU thường được ưa chuộng hơn Sigmoid/Tanh ở các lớp ẩn?",
        "Tính toán đơn giản ($\\max(0,x)$) và ít bị vanishing gradient hơn khi đầu vào dương",
        [("Đầu ra luôn nằm trong khoảng 0 đến 1 nên có thể đọc trực tiếp như xác suất",
          "Khoảng 0 đến 1 là của Sigmoid; ReLU không bị chặn trên."),
         ("Đạo hàm bằng 0 ở mọi điểm nên mạng không bao giờ cập nhật sai trọng số",
          "Đạo hàm ReLU bằng 1 khi $x>0$ và 0 khi $x<0$, không phải 0 ở mọi điểm."),
         ("Hàm này trơn và có đạo hàm liên tục ở mọi điểm, kể cả tại $x=0$",
          "ReLU có điểm gấp tại $x=0$ nên không khả vi ở đó; ưu điểm của nó không nằm ở tính trơn.")],
        r"ReLU là $\max(0,x)$ nên rất rẻ để tính. Với $x>0$ đạo hàm bằng 1, gradient không bị co nhỏ qua nhiều lớp, còn Sigmoid/Tanh bão hòa ở hai đầu và đạo hàm gần 0, gây vanishing gradient.",
        NB, 'ReLU'),
    mcq('e4-m3-42',
        r"Một mô hình dự đoán nhiệt độ ($^\circ$C) trong nhà kính cho 5 giờ liên tiếp. Nhiệt độ thực tế là $[30,28,35,32,29]$, dự đoán là $[31,26,35,35,28]$. MAE của mô hình là bao nhiêu?",
        "1,4",
        [("0,2", "Đây là trung bình sai số có dấu; các sai số âm và dương triệt tiêu nhau vì chưa lấy trị tuyệt đối."),
         ("7", "Đây mới là tổng sai số tuyệt đối, chưa chia cho số mẫu 5."),
         ("1,73", "Đây là RMSE ($\\sqrt{3}$), có bình phương rồi khai căn, không phải MAE.")],
        r"MAE là trung bình trị tuyệt đối sai số: sai số là $1,-2,0,3,-1$, trị tuyệt đối $1,2,0,3,1$ có tổng 7, chia 5 được $1{,}4$. (MSE là 3 và RMSE khoảng $1{,}73$, lớn hơn MAE vì phạt nặng sai số lớn.)",
        VD, 'MAE'),
    mcq('e4-m3-43',
        r"Câu nào phân biệt đúng vai trò của Dropout, BatchNorm và LayerNorm?",
        "Dropout tắt ngẫu nhiên neuron khi train; BatchNorm chuẩn hóa theo batch; LayerNorm theo từng mẫu",
        [("Dropout chuẩn hóa theo batch; BatchNorm tắt ngẫu nhiên neuron khi train; LayerNorm chuẩn hóa theo từng mẫu",
          "Hai vai trò đầu bị đảo: Dropout là tắt ngẫu nhiên neuron, BatchNorm mới là chuẩn hóa theo batch."),
         ("Cả ba đều tắt ngẫu nhiên neuron, chỉ khác nhau ở xác suất tắt được chọn cho mỗi lớp",
          "Chỉ Dropout tắt neuron ngẫu nhiên; BatchNorm và LayerNorm chuẩn hóa giá trị kích hoạt."),
         ("Dropout chuẩn hóa theo từng mẫu; BatchNorm và LayerNorm cùng tính trung bình trên toàn bộ tập dữ liệu huấn luyện",
          "Cả hai lớp chuẩn hóa tính thống kê trên batch hoặc trên từng mẫu, không tính trên toàn tập, và Dropout không chuẩn hóa.")],
        "Dropout làm nhiễu có chủ ý bằng cách tắt ngẫu nhiên neuron lúc train để giảm overfitting. BatchNorm và LayerNorm là chuẩn hóa giá trị kích hoạt cho huấn luyện ổn định: BatchNorm dùng trung bình và độ lệch chuẩn của cả batch, LayerNorm tính riêng cho từng mẫu.",
        HI, 'Dropout/BatchNorm/LayerNorm'),
]

if __name__ == "__main__":
    verify_mcq(M3_EXTRA3, 10, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 2})
