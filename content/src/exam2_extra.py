from lib import mcq, verify_mcq

# ── Tính toán kiểm chứng ──
# MAE vs MSE
_err_a = [1, 1, 1, 1]
_err_b = [0, 0, 0, 4]
_mae = lambda e: sum(abs(x) for x in e) / len(e)
_mse = lambda e: sum(x * x for x in e) / len(e)
assert _mae(_err_a) == _mae(_err_b) == 1.0
assert _mse(_err_a) == 1.0 and _mse(_err_b) == 4.0

# Early Stopping, patience = 3
_val = [0.90, 0.70, 0.55, 0.50, 0.52, 0.53, 0.55, 0.56]
_best, _best_ep, _wait, _stop = float('inf'), 0, 0, None
for _i, _v in enumerate(_val, 1):
    if _v < _best:
        _best, _best_ep, _wait = _v, _i, 0
    else:
        _wait += 1
        if _wait == 3:
            _stop = _i
            break
assert _best_ep == 4 and _stop == 7

EXTRA = [
 mcq("e2-m3-17",
     r"Một cửa hàng muốn phân loại đánh giá sản phẩm thành “hài lòng” và “không hài lòng” bằng SVM (Support Vector Machine). Ý tưởng cốt lõi của SVM cho bài toán phân loại hai lớp là gì?",
     "Tìm siêu phẳng phân tách hai lớp sao cho khoảng cách (margin) tới các điểm gần nhất của mỗi lớp là lớn nhất",
     [("Chia dữ liệu thành các nhánh bằng chuỗi câu hỏi Có/Không trên từng đặc trưng cho tới khi các nút lá thuần nhất", "Đó là cách hoạt động của Decision Tree, không phải SVM."),
      ("Gán nhãn cho điểm mới theo đa số nhãn của K điểm huấn luyện gần nó nhất trong không gian đặc trưng", "Đó là thuật toán K-Nearest Neighbors, không tìm đường biên có margin lớn nhất."),
      ("Tìm các tâm cụm sao cho tổng khoảng cách từ mỗi điểm tới tâm cụm của nó là nhỏ nhất, không cần nhãn", "Đó là K-means (học không giám sát); SVM cần nhãn lớp để huấn luyện.")],
     r"SVM chọn đường/siêu phẳng biên quyết định có margin lớn nhất; các điểm nằm sát biên được gọi là support vectors và quyết định vị trí biên. Với dữ liệu không tách tuyến tính, SVM có thể dùng kernel để ánh xạ lên không gian chiều cao hơn.",
     "hiểu", "ML: SVM, margin"),
 mcq("e2-m3-18",
     r"Một mạng Perceptron nhiều lớp (MLP) dự đoán điểm đánh giá phim gồm Input layer, các Hidden layer và Output layer. Phát biểu nào mô tả đúng về các thành phần này?",
     "Mỗi nơ-ron tính tổng có trọng số cộng bias rồi qua activation; weights và bias được học",
     [("Input layer chứa các trọng số được học, còn Hidden layer chỉ có nhiệm vụ lưu lại dữ liệu đầu vào", "Input layer chỉ nhận dữ liệu; trọng số nằm ở các kết nối giữa các lớp, và Hidden layer thực hiện tính toán."),
      ("Bias là siêu tham số do người dùng chọn trước khi huấn luyện, còn weights được đặt cố định bằng 1", "Cả weights và bias đều là tham số học được từ dữ liệu qua gradient descent."),
      ("Output layer luôn có đúng một nơ-ron và không bao giờ dùng weights hay hàm kích hoạt", "Số nơ-ron đầu ra phụ thuộc bài toán (ví dụ nhiều lớp thì nhiều nơ-ron), và đầu ra cũng có weights.")],
     r"Mỗi nơ-ron tính $z=\sum_i w_i x_i + b$ rồi áp dụng hàm kích hoạt $a=f(z)$. Weights điều chỉnh độ mạnh của từng đầu vào, bias dịch ngưỡng kích hoạt; cả hai được cập nhật khi huấn luyện, còn số lớp/nơ-ron là hyperparameter.",
     "nhận biết", "NN: MLP, weights & bias"),
 mcq("e2-m3-19",
     r"Một bạn xếp chồng 10 lớp Dense dự đoán sở thích âm nhạc nhưng không dùng activation nào (hoặc chỉ dùng hàm tuyến tính). Vì sao mạng này không mạnh hơn một lớp tuyến tính duy nhất?",
     "Hợp của các phép tuyến tính vẫn là phép tuyến tính, nên chồng nhiều lớp không tăng khả năng biểu diễn",
     [("Mạng sâu không có activation sẽ không thể tính được gradient nên không thể huấn luyện bằng backpropagation", "Gradient vẫn tính được với phép tuyến tính; vấn đề là khả năng biểu diễn bị giới hạn."),
      ("Các lớp Dense chỉ hoạt động khi đầu ra của mỗi lớp được chuẩn hóa về khoảng từ 0 đến 1 bằng activation", "Lớp Dense không đòi hỏi đầu ra nằm trong 0–1; lý do cần activation là tính phi tuyến."),
      ("Số tham số của mạng nhiều lớp tuyến tính luôn bằng 0 nên mô hình không có gì để học", "Mỗi lớp vẫn có weights và bias; chỉ là tổ hợp của chúng tương đương một phép tuyến tính.")],
     r"Với $f(x)=W_2(W_1x+b_1)+b_2=(W_2W_1)x+(W_2b_1+b_2)$ vẫn là hàm tuyến tính theo $x$. Activation phi tuyến (ReLU, Tanh, Sigmoid…) cho phép mạng học các ranh giới và quan hệ phức tạp.",
     "hiểu", "NN: activation phi tuyến"),
 mcq("e2-m3-20",
     r"Hai mô hình dự đoán thời gian giao hàng (ngày) cho 4 đơn. Sai số tuyệt đối của mô hình A là $[1,1,1,1]$, của mô hình B là $[0,0,0,4]$. Cả hai có cùng MAE. Kết luận nào đúng khi so sánh MSE?",
     r"MSE của A là $1$, của B là $4$; MSE phạt nặng hơn mô hình có một sai số lớn",
     [(r"MSE của A và B bằng nhau vì MAE của chúng bằng nhau", "MAE bằng nhau không kéo theo MSE bằng nhau, vì MSE bình phương sai số nên nhạy với sai số lớn."),
      (r"MSE của A là $4$, của B là $1$; MSE phạt nặng hơn mô hình có sai số đều", "Tính ngược: MSE của A là $(1+1+1+1)/4=1$, của B là $(0+0+0+16)/4=4$."),
      (r"MSE của B là $2$, bằng căn bậc hai của giá trị bình phương trung bình", "$2$ là RMSE của B; MSE là trung bình của các bình phương nên bằng $4$.")],
     r"$MSE_A=(1+1+1+1)/4=1$; $MSE_B=(0+0+0+16)/4=4$. MSE bình phương sai số nên rất nhạy với outlier; MAE tuyến tính theo sai số nên bền hơn với outlier.",
     "vận dụng", "Loss: MAE vs MSE"),
 mcq("e2-m3-21",
     r"Khi huấn luyện, người ta theo dõi validation loss từng epoch: $0{,}90;\ 0{,}70;\ 0{,}55;\ 0{,}50;\ 0{,}52;\ 0{,}53;\ 0{,}55;\ 0{,}56$. Dùng Early Stopping với patience $=3$ và khôi phục trọng số tốt nhất. Điều gì xảy ra?",
     "Dừng sau epoch 7 vì 3 epoch liên tiếp không cải thiện, và dùng trọng số của epoch 4",
     [("Dừng ngay sau epoch 5 vì validation loss bắt đầu tăng, rồi dùng trọng số của epoch 5", "Patience $=3$ cho phép chờ 3 epoch không cải thiện trước khi dừng, và epoch 5 không phải epoch tốt nhất."),
      ("Chạy hết epoch 8 rồi dùng trọng số của epoch 8 vì đó là epoch cuối cùng được huấn luyện", "Early Stopping đã dừng ở epoch 7, và epoch cuối có loss cao hơn epoch tốt nhất."),
      ("Dừng sau epoch 7 nhưng giữ trọng số của epoch 7 vì đó là lần cập nhật gần nhất", "Epoch 7 có validation loss $0{,}55$, kém hơn epoch 4 ($0{,}50$); khôi phục trọng số tốt nhất là epoch 4.")],
     "Epoch 4 có validation loss thấp nhất ($0{,}50$). Các epoch 5, 6, 7 đều không vượt qua $0{,}50$ nên đạt patience $=3$ và quá trình dừng; mô hình được khôi phục về trọng số epoch 4. Early Stopping hạn chế overfitting khi training loss vẫn giảm nhưng validation loss tăng.",
     "hiểu", "Training: Early Stopping"),
 mcq("e2-m3-22",
     r"Mô hình đề xuất sản phẩm có độ chính xác thấp trên cả tập training lẫn tập validation, và hai con số này gần nhau. Chẩn đoán và hướng khắc phục hợp lý nhất là gì?",
     "Underfitting: mô hình quá đơn giản hoặc chưa học đủ; cần mô hình mạnh hơn, thêm đặc trưng hoặc huấn luyện lâu hơn",
     [("Overfitting: mô hình ghi nhớ dữ liệu huấn luyện; cần tăng regularization và giảm độ phức tạp của mô hình", "Overfitting có điểm số train cao nhưng validation thấp rõ rệt; ở đây cả hai đều thấp."),
      ("Data leakage: thông tin của tập validation lọt vào training; cần xáo trộn lại dữ liệu và chia tập từ đầu", "Data leakage thường làm điểm validation cao bất thường, không làm cả hai tập đều thấp."),
      ("Mô hình đã tối ưu; hai điểm số gần nhau chứng tỏ mô hình tổng quát hóa tốt nên không cần thay đổi gì", "Điểm số gần nhau nhưng đều thấp thể hiện mô hình chưa học được quy luật của dữ liệu.")],
     "Underfitting (high bias): lỗi cao trên cả train và validation. Khắc phục bằng mô hình phức tạp hơn, thêm/cải thiện đặc trưng, giảm regularization hoặc huấn luyện lâu hơn. Overfitting thì ngược lại: train tốt, validation kém.",
     "nhận biết", "Training: underfitting vs overfitting"),
 mcq("e2-m3-23",
     r"Nhóm dữ liệu dự đoán khách có hủy đơn hay không. Họ đưa cột “đã_hoàn_tiền” (chỉ được điền sau khi đơn bị hủy) vào đặc trưng, mô hình đạt gần 100% trên tập kiểm tra nhưng thất bại khi chạy thật. Nguyên nhân là gì?",
     "Data leakage: đặc trưng chỉ có sau khi biết nhãn, nên không tồn tại lúc dự đoán thực tế",
     [("Underfitting: mô hình quá đơn giản nên không học được quy luật hủy đơn", "Underfitting cho điểm thấp; ở đây điểm kiểm tra gần như tuyệt đối."),
      ("Vanishing gradient: gradient co về 0 ở các lớp đầu nên mô hình bỏ lỡ các đặc trưng quan trọng", "Vanishing gradient làm mô hình khó học, không làm điểm kiểm tra cao bất thường."),
      ("Class imbalance: số đơn bị hủy quá ít so với đơn thành công nên mô hình chỉ dự đoán lớp đa số", "Mất cân bằng lớp thường làm mô hình thiên về lớp đa số, không tạo ra kết quả gần hoàn hảo nhờ một cột chứa đáp án.")],
     "Cột “đã_hoàn_tiền” gần như chứa đáp án của nhãn nhưng chỉ tồn tại sau sự kiện. Đây là data leakage: điểm trên tập kiểm tra cao giả tạo, còn lúc dự đoán thật thì không có cột đó. Cách phòng: chỉ dùng đặc trưng có sẵn tại thời điểm dự đoán và chia tập train/test trước khi tiền xử lý.",
     "hiểu", "Metrics: Data Leakage"),
 mcq("e2-m3-24",
     r"Ứng dụng mua sắm muốn khoanh ô chữ nhật quanh từng chiếc áo, giày, túi trong ảnh khách chụp và gán nhãn cho từng ô. Bài toán nào phù hợp nhất?",
     "Object Detection: xác định vị trí bằng bounding box và loại của từng đối tượng",
     [("Image Classification: gán một nhãn duy nhất cho cả bức ảnh mà không chỉ ra vị trí", "Classification chỉ cho nhãn toàn ảnh, không có ô bao quanh từng vật thể."),
      ("Semantic Segmentation: gán nhãn lớp cho từng pixel mà không có bounding box riêng cho mỗi đối tượng", "Segmentation cho mặt nạ theo pixel và không tách riêng từng đối tượng cùng lớp; yêu cầu ở đây là bounding box."),
      ("Image Generation: sinh ra ảnh mới có chứa quần áo theo mô tả bằng văn bản của khách", "Image Generation tạo ảnh mới, không phát hiện đối tượng trong ảnh có sẵn.")],
     "Image Classification: một nhãn cho cả ảnh. Object Detection: bounding box và nhãn cho từng đối tượng (ví dụ YOLO). Semantic Segmentation: nhãn lớp cho từng pixel. Yêu cầu khoanh ô chữ nhật quanh từng món đồ là Object Detection.",
     "nhận biết", "Architectures: Classification vs Detection vs Segmentation"),
 mcq("e2-m3-25",
     r"Một Foundation Model được huấn luyện trước trên lượng dữ liệu rất lớn rồi được điều chỉnh để phân loại bình luận sản phẩm với ít dữ liệu hơn nhiều. Cách làm này gọi là gì và vì sao hiệu quả?",
     "Transfer Learning: tái sử dụng tri thức tổng quát đã học từ pretraining nên cần ít dữ liệu và chi phí hơn",
     [("Reinforcement Learning: mô hình học bằng cách nhận phần thưởng mỗi lần phân loại đúng một bình luận", "Việc điều chỉnh một mô hình đã pretrain trên nhãn có sẵn không dựa trên phần thưởng từ môi trường."),
      ("Clustering: mô hình tự gom bình luận thành nhóm mà không dùng bất kỳ tri thức hay nhãn nào từ trước", "Clustering là học không giám sát; ở đây mô hình dùng tri thức đã pretrain và nhãn của tác vụ mới."),
      ("Data augmentation: tạo thêm bình luận giả từ bình luận cũ để mô hình có đủ dữ liệu huấn luyện", "Data augmentation là tăng dữ liệu; câu hỏi nói về việc chuyển tri thức từ mô hình đã pretrain.")],
     "Foundation Model được pretrain trên dữ liệu khổng lồ nên học được biểu diễn tổng quát (ngôn ngữ, hình ảnh…). Transfer Learning/fine-tuning chuyển tri thức đó sang tác vụ mới, nhờ vậy cần ít dữ liệu gắn nhãn và ít tính toán hơn so với huấn luyện từ đầu.",
     "nhận biết", "LLM: Foundation Model & Transfer Learning"),
]

if __name__ == "__main__":
    verify_mcq(EXTRA, 9, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 1})
