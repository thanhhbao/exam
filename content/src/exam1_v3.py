from lib import mcq, verify_mcq

# ---- tính toán kiểm chứng ----
relu = lambda z: max(0, z)
x = (2, 3)
h1 = relu(1*x[0] + (-1)*x[1] + 0.5)      # -0.5 -> 0
h2 = relu(0.5*x[0] + 1*x[1] + 0)         # 4
y = 2*h1 + 0.5*h2 + 1
assert (h1, h2, y) == (0, 4, 3)
y_norelu = 2*(-0.5) + 0.5*4 + 1
assert y_norelu == 2
y_nobias = 2*h1 + 0.5*h2
assert y_nobias == 2
y_h1only = 2*(1*x[0] + (-1)*x[1] + 0.5) + 0.5*h2 + 1   # = y_norelu
y_wrong_sum = h1 + h2 + 1                 # quên trọng số lớp ra
assert y_wrong_sum == 5
y_signflip = 2*abs(-0.5) + 0.5*4 + 1      # ReLU hiểu nhầm thành giá trị tuyệt đối
assert y_signflip == 4

err = [1, -1, 2, -2, 10]
mse = sum(e*e for e in err)/5
mae = sum(abs(e) for e in err)/5
assert (mse, mae) == (22.0, 3.2)
err0 = err[:4]
mse0 = sum(e*e for e in err0)/4
mae0 = sum(abs(e) for e in err0)/4
assert (mse0, mae0) == (2.5, 1.5)
assert mse/mse0 == 8.8 and abs(mae/mae0 - 3.2/1.5) < 1e-9   # MSE x8.8, MAE x2.13

M3_EXTRA3 = [
mcq('e1-m3-34',
    r"Trong Support Vector Machine (SVM), margin và support vectors là gì?",
    r"Margin là khoảng cách từ siêu phẳng phân tách tới điểm gần nhất của mỗi lớp; support vectors là các điểm gần đó",
    [(r"Margin là số điểm bị phân loại sai trên tập train; support vectors là chính các điểm sai đó, được mô hình gán thêm trọng số",
      r"Margin là khoảng cách tới ranh giới chứ không phải số lỗi, và support vectors không phải là các điểm bị phân loại sai."),
     (r"Margin là độ chính xác trên tập validation; support vectors là toàn bộ điểm của tập huấn luyện được mô hình lưu lại",
      r"Margin đo khoảng cách hình học, và chỉ một số ít điểm sát ranh giới mới là support vectors."),
     (r"Margin là hệ số bias của siêu phẳng; support vectors là các điểm nằm xa ranh giới nhất vì chúng dễ phân loại nhất",
      r"Support vectors ngược lại: là các điểm nằm gần ranh giới nhất và quyết định vị trí của siêu phẳng.")],
    r"SVM chọn siêu phẳng có margin (khoảng cách tới điểm gần nhất của hai lớp) lớn nhất. Những điểm gần ranh giới đó gọi là support vectors, chỉ chúng quyết định vị trí của siêu phẳng.",
    'nhận biết', 'SVM'),

mcq('e1-m3-35',
    r"PCA (Principal Component Analysis) giảm chiều dữ liệu bằng cách nào?",
    r"Chiếu dữ liệu lên các thành phần chính, là những hướng giữ lại phần lớn phương sai của dữ liệu",
    [(r"Chọn ngẫu nhiên một số đặc trưng gốc và loại bỏ phần còn lại mà không quan tâm tới phương sai của dữ liệu",
      r"PCA tạo ra các hướng mới dựa trên phương sai, không chọn ngẫu nhiên đặc trưng gốc."),
     (r"Dùng nhãn lớp để chọn các đặc trưng phân biệt các lớp tốt nhất, nên PCA thuộc nhóm supervised learning",
      r"PCA là unsupervised, không dùng nhãn khi tìm các thành phần chính."),
     (r"Gom dữ liệu thành các cụm rồi dùng tâm cụm làm đặc trưng mới thay cho toàn bộ các đặc trưng ban đầu",
      r"Đó là ý tưởng của clustering như K-Means, không phải của PCA.")],
    r"PCA tìm các hướng (principal components) mà dữ liệu biến thiên nhiều nhất, rồi chiếu dữ liệu lên vài hướng đầu. Nhờ vậy số chiều giảm nhưng vẫn giữ phần lớn phương sai (thông tin), và không cần nhãn.",
    'nhận biết', 'PCA'),

mcq('e1-m3-36',
    r"LSTM và GRU khác nhau chủ yếu ở điểm nào?",
    r"GRU chỉ có hai cổng và không có cell state riêng, nên đơn giản và ít tham số hơn LSTM có ba cổng",
    [(r"GRU có nhiều cổng hơn LSTM nên có nhiều tham số hơn và thường huấn luyện chậm hơn, bù lại chính xác hơn",
      r"Ngược lại: LSTM có ba cổng cùng cell state, còn GRU chỉ có hai cổng nên nhẹ hơn."),
     (r"GRU không có cổng nào nên thực chất là RNN thường, còn LSTM là kiến trúc duy nhất có cổng để nhớ lâu",
      r"GRU có cổng update và reset; chính các cổng này giúp giảm vanishing gradient."),
     (r"LSTM chỉ dùng cho dữ liệu dạng ảnh còn GRU chỉ dùng cho dữ liệu dạng văn bản, hai loại không thể thay nhau",
      r"Cả hai đều xử lý dữ liệu dạng chuỗi và có thể thay thế nhau trong nhiều bài toán.")],
    r"LSTM có ba cổng (input, forget, output) và cell state riêng; GRU rút gọn còn hai cổng (update, reset). Vì ít cổng hơn nên GRU có ít tham số hơn, thường huấn luyện nhanh hơn, còn chất lượng nhiều bài toán khá gần nhau.",
    'hiểu', 'LSTM/GRU'),

mcq('e1-m3-37',
    r"Autoencoder được cấu tạo và huấn luyện theo cách nào?",
    r"Encoder nén đầu vào thành bottleneck, decoder tái tạo lại đầu vào; mạng học bằng cách giảm sai khác tái tạo",
    [(r"Encoder dự đoán nhãn của đầu vào, decoder biến nhãn đó thành đầu ra; mạng học nhờ nhãn do con người gán sẵn",
      r"Autoencoder không cần nhãn; mục tiêu học là tái tạo lại chính đầu vào."),
     (r"Bottleneck có nhiều neuron hơn đầu vào để lưu mọi chi tiết, nên mạng chỉ việc sao chép đầu vào sang đầu ra",
      r"Bottleneck thường hẹp hơn đầu vào, buộc mạng học biểu diễn nén thay vì sao chép."),
     (r"Encoder và decoder được huấn luyện riêng rẽ với hai loss khác nhau, rồi mới ghép lại ở bước cuối cùng",
      r"Hai phần được huấn luyện chung từ đầu đến cuối với một loss tái tạo.")],
    r"Autoencoder gồm encoder (nén đầu vào), bottleneck (biểu diễn nhỏ) và decoder (dựng lại đầu vào). Nó học không cần nhãn bằng cách giảm loss tái tạo giữa đầu ra và đầu vào, nên bottleneck buộc mạng giữ lại thông tin quan trọng nhất.",
    'hiểu', 'Autoencoder'),

mcq('e1-m3-38',
    r"Một mạng nhỏ nhận $\mathbf{x} = (2,\ 3)$. Hidden layer có hai neuron ReLU: $h_1$ với $w = (1,\ -1),\ b = 0{,}5$ và $h_2$ với $w = (0{,}5,\ 1),\ b = 0$. Output (tuyến tính) là $y = 2h_1 + 0{,}5h_2 + 1$. Giá trị $y$ khi thực hiện Forward Propagation là:",
    r"$y = 3$",
    [(r"$y = 2$",
      r"Đây là kết quả khi quên ReLU: $h_1 = -0{,}5$ bị giữ nguyên thay vì bị đưa về 0."),
     (r"$y = 5$",
      r"Kết quả này bỏ qua các trọng số của lớp ra, tức tính $h_1 + h_2 + 1$ thay vì $2h_1 + 0{,}5h_2 + 1$."),
     (r"$y = 4$",
      r"Kết quả này coi ReLU như lấy giá trị tuyệt đối, đổi $-0{,}5$ thành $0{,}5$; thực tế ReLU đưa số âm về 0.")],
    r"Forward Propagation tính từng lớp từ đầu vào đến đầu ra: $h_1 = \text{ReLU}(2 - 3 + 0{,}5) = \text{ReLU}(-0{,}5) = 0$ và $h_2 = \text{ReLU}(1 + 3) = 4$. Suy ra $y = 2\cdot 0 + 0{,}5\cdot 4 + 1 = 3$. (Backpropagation là bước sau đó, dùng sai số ở đầu ra để tính gradient và cập nhật weight.)",
    'vận dụng', 'Forward Propagation'),

mcq('e1-m3-39',
    r"Khác biệt cốt lõi giữa SGD, Momentum và Adam là gì?",
    r"Momentum cộng dồn gradient trước đó để đi mượt hơn; Adam thêm learning rate thích nghi cho từng tham số",
    [(r"SGD thuần dùng toàn bộ dữ liệu ở mỗi bước, còn Momentum và Adam chỉ dùng đúng một mẫu ở mỗi bước cập nhật",
      r"Cả ba đều có thể dùng mini-batch; khác biệt nằm ở cách dùng gradient, không phải lượng dữ liệu."),
     (r"Adam không dùng gradient mà cập nhật weight ngẫu nhiên rồi giữ lại những thay đổi nào làm loss giảm xuống",
      r"Adam vẫn dựa trên gradient, chỉ điều chỉnh bước đi theo lịch sử của gradient."),
     (r"Momentum giữ learning rate cố định nhỏ nhất có thể, còn SGD thuần tự điều chỉnh learning rate theo từng tham số",
      r"Việc thích nghi learning rate theo từng tham số là đặc điểm của Adam, không phải SGD thuần.")],
    r"SGD thuần cập nhật theo gradient hiện tại. Momentum thêm 'đà' từ các gradient trước nên ít dao động. Adam kết hợp đà đó với learning rate thích nghi cho từng tham số, nên thường hội tụ nhanh và ổn định.",
    'hiểu', 'Optimizer'),

mcq('e1-m3-40',
    r"Tanh khác Sigmoid ở điểm nào về đầu ra?",
    r"Tanh cho đầu ra trong $(-1, 1)$ và đối xứng quanh 0; Sigmoid cho đầu ra trong $(0, 1)$",
    [(r"Tanh cho đầu ra trong $(0, 1)$ còn Sigmoid cho đầu ra trong $(-1, 1)$ và đối xứng quanh 0",
      r"Hai khoảng bị đổi chỗ: Sigmoid là $(0, 1)$, còn Tanh là $(-1, 1)$."),
     (r"Cả hai đều cho đầu ra trong $(0, 1)$, khác nhau chỉ ở độ dốc của đường cong quanh điểm 0",
      r"Chỉ Sigmoid cho đầu ra trong $(0, 1)$; Tanh có thể trả về giá trị âm."),
     (r"Tanh cho đầu ra không bị chặn, có thể lớn tùy ý, còn Sigmoid bị chặn trong khoảng $(0, 1)$",
      r"Tanh cũng bị chặn, giá trị luôn nằm giữa $-1$ và $1$.")],
    r"Sigmoid nén đầu vào về $(0, 1)$ nên hay dùng cho xác suất. Tanh nén về $(-1, 1)$ và có $\tanh(0) = 0$, tức đầu ra có tâm quanh 0 nên thường thuận lợi hơn cho hidden layer.",
    'nhận biết', 'Activation'),

mcq('e1-m3-41',
    r"Mô hình dự đoán giá nhà có sai số (dự đoán trừ thực tế, đơn vị tỷ đồng) trên 5 căn là $[1,\ -1,\ 2,\ -2,\ 10]$, trong đó căn cuối là outlier. Kết luận nào đúng?",
    r"MSE = 22 và MAE = 3,2; MSE nhạy với outlier hơn vì sai số được bình phương nên $10^2 = 100$ chi phối kết quả",
    [(r"MSE = 3,2 và MAE = 22; MAE nhạy với outlier hơn vì cộng trực tiếp các giá trị sai số",
      r"Hai giá trị bị đổi chỗ: MSE là trung bình bình phương (22), MAE là trung bình trị tuyệt đối (3,2)."),
     (r"MSE = 22 và MAE = 3,2; MAE nhạy với outlier hơn vì nó lấy trị tuyệt đối của mọi sai số",
      r"Số đúng nhưng nhận xét sai: chính phép bình phương khiến MSE phóng đại sai số lớn."),
     (r"MSE = 4,4 và MAE = 3,2; hai chỉ số nhạy với outlier ngang nhau vì đều dùng cùng 5 sai số",
      r"MSE phải là $(1+1+4+4+100)/5 = 22$, không phải 4,4; và MSE nhạy với outlier hơn nhiều so với MAE.")],
    r"MSE $= (1+1+4+4+100)/5 = 22$ còn MAE $= (1+1+2+2+10)/5 = 3{,}2$. Bỏ căn outlier thì MSE giảm từ 22 xuống 2,5 (gấp 8,8 lần) còn MAE chỉ giảm từ 3,2 xuống 1,5, nên MSE nhạy với outlier hơn nhiều vì bình phương làm sai số lớn bị khuếch đại.",
    'vận dụng', 'MSE/MAE'),

mcq('e1-m3-42',
    r"L1 và L2 regularization khác nhau thế nào về tác động lên weight?",
    r"L1 đưa nhiều weight về đúng 0 (weight thưa); L2 chỉ co weight nhỏ lại, hiếm khi bằng đúng 0",
    [(r"L2 đưa nhiều weight về đúng 0 (weight thưa), còn L1 chỉ co các weight nhỏ lại mà hiếm khi bằng đúng 0",
      r"Hai loại bị nhầm: chính L1 mới tạo weight bằng đúng 0, L2 chỉ làm weight nhỏ đi."),
     (r"Cả L1 và L2 đều làm weight tăng lên để mô hình khớp dữ liệu train tốt hơn và giảm lỗi trên tập train",
      r"Regularization phạt weight lớn nên giữ weight nhỏ, nhằm giảm overfitting chứ không làm weight tăng."),
     (r"L1 và L2 chỉ thay đổi learning rate của mô hình mà không ảnh hưởng gì tới độ lớn của các weight",
      r"Cả hai cộng một số hạng phạt dựa trên độ lớn weight vào loss, nên tác động trực tiếp lên weight.")],
    r"L1 cộng tổng $|w|$ vào loss nên có xu hướng đẩy nhiều weight về đúng 0, tương đương bỏ bớt đặc trưng. L2 cộng tổng $w^2$ nên co đều các weight về gần 0 nhưng hiếm khi bằng đúng 0. Cả hai giúp giảm overfitting.",
    'nhận biết', 'Regularization'),

mcq('e1-m3-43',
    r"BatchNorm và LayerNorm khác nhau thế nào?",
    r"BatchNorm chuẩn hóa theo thống kê của cả batch; LayerNorm chuẩn hóa theo từng mẫu, được dùng trong Transformer/RNN",
    [(r"BatchNorm chuẩn hóa theo từng mẫu riêng lẻ, còn LayerNorm chuẩn hóa theo cả batch nên cần batch đủ lớn mới ổn định",
      r"Hai cách bị đảo ngược: BatchNorm dùng thống kê của batch, LayerNorm dùng thống kê trong từng mẫu."),
     (r"Cả hai đều chuẩn hóa theo cả batch nên kết quả của một câu phụ thuộc vào các câu khác trong cùng batch",
      r"Chỉ BatchNorm phụ thuộc batch; LayerNorm tính riêng cho từng mẫu nên không bị ảnh hưởng."),
     (r"BatchNorm thay thế hàm kích hoạt, còn LayerNorm thay thế lớp tuyến tính (fully connected) trong mạng",
      r"Cả hai chỉ là lớp chuẩn hóa, không thay thế hàm kích hoạt hay lớp tuyến tính.")],
    r"BatchNorm tính trung bình và phương sai của từng đặc trưng trên cả batch, nên phụ thuộc kích thước batch. LayerNorm tính ngay trên các đặc trưng của từng mẫu, không phụ thuộc batch, nên hợp với Transformer và RNN có độ dài chuỗi thay đổi.",
    'hiểu', 'Normalization'),
]

if __name__ == "__main__":
    verify_mcq(M3_EXTRA3, 10, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 2})
