from revise_core import N

# ============================ EXAM 3 ============================
E3 = {}
def c(q): E3[q['id']] = q

c(N('e3-m1-02', "Ma trận chuyển vị (Transpose) của một ma trận là gì?",
    "Ma trận thu được khi đổi hàng thành cột và cột thành hàng",
    ["Ma trận thu được khi nhân mọi phần tử với $-1$", "Ma trận có các phần tử trên đường chéo chính bằng $1$ và các phần tử khác bằng $0$", "Ma trận thu được khi cộng ma trận với chính nó"],
    "Chuyển vị của ma trận $A$ kích thước $m\\times n$ là $A^\\top$ kích thước $n\\times m$, với $(A^\\top)_{ij}=A_{ji}$. Phương án thứ hai mô tả ma trận đơn vị (Identity Matrix).", 1, 'MATH'))
c(N('e3-m1-04', "Tích vô hướng (Dot Product) của hai vector $[1,\\,2,\\,3]$ và $[4,\\,5,\\,6]$ bằng bao nhiêu?",
    "$32$",
    ["$[4,\\,10,\\,18]$", "$15$", "$21$"],
    "Nhân từng cặp phần tử rồi cộng lại: $1\\cdot4+2\\cdot5+3\\cdot6=4+10+18=32$. Kết quả của tích vô hướng là một số, còn $[4,10,18]$ là kết quả của phép nhân từng phần tử (element-wise).", 1, 'MATH'))

c(N('e3-m3-01', "Deep Learning là gì?",
    "Nhánh của Machine Learning dùng mạng neuron nhiều lớp để tự học đặc trưng từ dữ liệu",
    ["Nhánh của AI chỉ dựa trên các quy tắc if-else do chuyên gia viết sẵn", "Thuật toán duy nhất dùng để phân cụm dữ liệu chưa có nhãn", "Kỹ thuật chỉ dùng để giảm số chiều của dữ liệu"],
    "Deep Learning dùng mạng neuron có nhiều Hidden Layer, mỗi lớp học các đặc trưng ở mức trừu tượng cao hơn lớp trước. Nó nằm trong Machine Learning, và Machine Learning nằm trong AI.", 1, 'F'))
c(N('e3-m3-03', "Ground Truth là gì?",
    "Nhãn hoặc giá trị thật của dữ liệu, dùng làm chuẩn để huấn luyện và đánh giá mô hình",
    ["Giá trị dự đoán mà mô hình đưa ra cho một mẫu", "Giá trị của hyperparameter được chọn trước khi huấn luyện", "Tập dữ liệu dùng để kiểm tra lần cuối sau khi huấn luyện"],
    "Ground Truth là đáp án đúng, thường do con người gán hoặc đo đạc. Mô hình so sánh dự đoán với Ground Truth để tính Loss và các Metrics.", 1, 'F'))
c(N('e3-m3-04', "Trọng số (weight) của một mạng neuron thuộc loại đại lượng nào?",
    "Parameter: giá trị mô hình tự học trong quá trình huấn luyện",
    ["Hyperparameter: giá trị người dùng đặt trước khi huấn luyện", "Feature: thông tin đầu vào mô tả mỗi mẫu", "Label: đáp án thật của mỗi mẫu"],
    "Weight và bias là Parameter, được cập nhật bằng Gradient Descent. Learning rate, batch size hay số layer là Hyperparameter vì do người xây dựng mô hình chọn.", 1, 'F'))
c(N('e3-m3-26', "Với KNN, chọn K quá nhỏ (ví dụ K = 1) thường gây ra vấn đề gì?",
    "Mô hình nhạy với nhiễu và dễ Overfitting vì chỉ dựa vào rất ít láng giềng",
    [("Mô hình dự đoán quá mượt nên dễ Underfitting", "Đó là vấn đề của K quá lớn, không phải K quá nhỏ."), "Mô hình không thể đưa ra dự đoán vì thiếu láng giềng", "Mô hình huấn luyện rất lâu vì phải học nhiều weight"],
    "Với K nhỏ, một điểm nhiễu nằm gần cũng có thể quyết định nhãn dự đoán nên ranh giới quyết định lởm chởm và dễ Overfitting. Tăng K làm dự đoán ổn định hơn nhưng quá lớn lại làm mất chi tiết.", 2, 'M'))
c(N('e3-m3-27', "Trong xử lý ngôn ngữ, Token là gì?",
    "Đơn vị nhỏ của văn bản (từ, một phần của từ hoặc ký tự) mà mô hình ngôn ngữ xử lý",
    ["Một câu hoàn chỉnh trong văn bản đầu vào", "Một tham số của mô hình ngôn ngữ", "Một vector biểu diễn toàn bộ đoạn văn bản"],
    "Văn bản được tách thành các token (Tokenization), sau đó mỗi token được chuyển thành một vector (Embedding). Context Window của LLM được tính bằng số token.", 1, 'G'))
c(N('e3-m3-06', "Multi-layer Perceptron (MLP) gồm những loại lớp nào?",
    "Input Layer, một hoặc nhiều Hidden Layer và Output Layer",
    ["Chỉ gồm Input Layer và Output Layer, không có lớp trung gian", "Encoder, bottleneck và Decoder", "Convolution Layer, Pooling Layer và Flatten Layer"],
    "MLP là mạng Feedforward gồm Input Layer nhận dữ liệu, các Hidden Layer biến đổi dữ liệu và Output Layer đưa ra dự đoán. Các lớp thường là Fully Connected (Dense).", 1, 'N'))
c(N('e3-m3-07', "Hidden Layer trong mạng neuron có vai trò gì?",
    "Học các biểu diễn trung gian từ đầu vào để giúp mạng tạo ra dự đoán",
    ["Nhận dữ liệu thô từ bên ngoài đưa vào mạng", "Trả về kết quả dự đoán cuối cùng của mạng", "Tính sai lệch giữa dự đoán và nhãn thật"],
    "Hidden Layer nằm giữa Input và Output Layer. Mỗi Hidden Layer kết hợp đầu vào bằng weight và Activation Function để tạo ra đặc trưng mới hữu ích cho dự đoán.", 1, 'N'))
c(N('e3-m3-08', "Fine-tuning một mô hình đã pretrain là gì?",
    "Tiếp tục huấn luyện mô hình đã pretrain trên dữ liệu riêng để thích nghi với bài toán cụ thể",
    ["Huấn luyện một mô hình mới hoàn toàn từ trọng số ngẫu nhiên", "Viết câu lệnh khéo léo để mô hình trả lời tốt hơn mà không đổi weight", "Giảm kích thước mô hình bằng cách loại bỏ bớt các layer"],
    "Fine-tuning tận dụng kiến thức tổng quát đã học khi pretraining, rồi điều chỉnh weight bằng một lượng dữ liệu nhỏ hơn của bài toán riêng. Đây là một dạng Transfer Learning.", 1, 'G'))
c(N('e3-m3-09', "Forward Propagation là gì?",
    "Quá trình dữ liệu đi từ input qua các layer để tính ra dự đoán",
    ["Quá trình tính Gradient từ output ngược về input", "Quá trình cập nhật weight dựa trên Gradient", "Quá trình chia dữ liệu thành các mini-batch"],
    "Forward Propagation tính lần lượt đầu ra của từng layer từ input đến output để có dự đoán và Loss. Sau đó Backpropagation tính Gradient theo chiều ngược lại.", 1, 'L'))
c(N('e3-m3-37', "Optimizer (bộ tối ưu) trong huấn luyện mạng neuron có chức năng gì?",
    "Dùng Gradient để quyết định cách cập nhật weight nhằm giảm Loss",
    ["Tính Gradient của Loss theo từng weight bằng quy tắc chuỗi", "Đo sai lệch giữa dự đoán và nhãn thật", "Chia dữ liệu thành tập train, validation và test"],
    "Backpropagation tính Gradient, còn Optimizer (như SGD, Momentum, Adam) dùng Gradient đó để cập nhật weight. Hai bước này khác nhau nhưng luôn đi cùng nhau.", 1, 'L'))
c(N('e3-m3-22', "Epoch là gì trong huấn luyện mô hình?",
    "Một lần mô hình duyệt qua toàn bộ tập huấn luyện",
    [("Một lần cập nhật weight trên một mini-batch", "Đó là một iteration, không phải một epoch."), "Số mẫu được dùng trong mỗi lần cập nhật weight", "Một lần dự đoán trên một mẫu của tập kiểm tra"],
    "Một epoch hoàn thành khi mọi mẫu huấn luyện đã được dùng một lần. Trong mỗi epoch có nhiều iteration, mỗi iteration xử lý một mini-batch.", 1, 'L'))
c(N('e3-m3-28', "Precision đo lường điều gì?",
    "Trong các mẫu mô hình dự đoán là dương tính, tỉ lệ thật sự dương tính",
    ["Trong các mẫu thật sự dương tính, tỉ lệ mô hình tìm ra được", "Tỉ lệ dự đoán đúng trên toàn bộ mẫu", "Tỉ lệ mẫu âm tính được dự đoán đúng"],
    "Precision $=\\dfrac{TP}{TP+FP}$ cho biết khi mô hình báo dương tính thì đáng tin đến đâu. Precision cao nghĩa là ít báo động nhầm.", 1, 'E'))
c(N('e3-m3-23', "Underfitting là gì?",
    "Mô hình quá đơn giản nên kém cả trên dữ liệu huấn luyện lẫn dữ liệu mới",
    ["Mô hình rất tốt trên dữ liệu huấn luyện nhưng kém trên dữ liệu mới", "Mô hình đạt Loss bằng 0 trên tập validation", "Mô hình được huấn luyện bằng quá nhiều dữ liệu"],
    "Underfitting xảy ra khi mô hình chưa đủ khả năng hoặc chưa học đủ nên sai số cao ở cả tập huấn luyện và tập kiểm tra. Khắc phục bằng mô hình mạnh hơn hoặc huấn luyện lâu hơn.", 1, 'E'))
c(N('e3-m3-42', "Root Mean Squared Error (RMSE) là gì?",
    "Căn bậc hai của MSE, có cùng đơn vị với giá trị cần dự đoán",
    ["Trung bình giá trị tuyệt đối của sai số dự đoán", "Tỉ lệ số dự đoán đúng trên tổng số mẫu", "Bình phương của MAE, dùng cho bài toán phân loại"],
    "$\\text{RMSE}=\\sqrt{\\text{MSE}}$. Vì lấy căn bậc hai nên RMSE cùng đơn vị với dữ liệu gốc (ví dụ tỷ đồng) và dễ diễn giải hơn MSE. RMSE là Metric cho bài toán Regression.", 1, 'E'))
c(N('e3-m3-29', "Vì sao chất lượng dữ liệu quan trọng với một sản phẩm AI?",
    "Mô hình học từ dữ liệu nên dữ liệu sai hoặc thiên lệch sẽ dẫn đến mô hình kém hoặc thiên lệch",
    ["Dữ liệu càng ít thì mô hình càng nhanh nên chất lượng không quan trọng", "Chỉ cần thuật toán đủ mạnh là mô hình tự sửa được dữ liệu sai", "Chất lượng dữ liệu chỉ ảnh hưởng đến tốc độ, không ảnh hưởng đến độ chính xác"],
    "Câu nói quen thuộc: \"garbage in, garbage out\". Dữ liệu thiếu, nhiễu, gán nhãn sai hoặc không đại diện sẽ làm mô hình học sai, dù thuật toán có tốt đến đâu.", 1, 'P'))

# ============================ EXAM 4 ============================
E4 = {}
def d(q): E4[q['id']] = q

d(N('e4-m3-02', "Generative AI là gì?",
    "Nhóm mô hình AI tạo ra nội dung mới như văn bản, hình ảnh hoặc âm thanh",
    ["Nhóm mô hình chỉ phân loại dữ liệu vào các nhãn có sẵn", "Kỹ thuật giảm số chiều của dữ liệu để dễ trực quan hóa", "Quy trình thu thập và gán nhãn dữ liệu huấn luyện"],
    "Generative AI học phân phối của dữ liệu để sinh ra mẫu mới, ví dụ LLM viết văn bản hoặc Diffusion Model tạo ảnh. Mô hình phân loại (Discriminative) thì chỉ dự đoán nhãn cho dữ liệu có sẵn.", 1, 'F'))
d(N('e4-m3-27', "Trong Machine Learning, \"mô hình\" (model) là gì?",
    "Hàm đã học từ dữ liệu, nhận đầu vào và đưa ra dự đoán",
    ["Tập dữ liệu dùng để huấn luyện", "Chỉ số dùng để đánh giá chất lượng dự đoán", "Giá trị thật của dữ liệu dùng làm đáp án chuẩn"],
    "Mô hình là kết quả của quá trình huấn luyện: một hàm với các tham số đã học. Khi có đầu vào mới (Inference), mô hình tính ra dự đoán (Prediction).", 1, 'F'))
d(N('e4-m3-07', "Trong một Dataset, Sample (mẫu) là gì?",
    "Một dòng dữ liệu đơn lẻ, ví dụ thông tin của một ngôi nhà hoặc một bức ảnh",
    ["Toàn bộ tập hợp dữ liệu dùng để huấn luyện mô hình", "Một cột chứa cùng một loại thông tin của tất cả các dòng", "Giá trị dự đoán mà mô hình đưa ra cho dữ liệu mới"],
    "Dataset là tập hợp nhiều sample. Mỗi sample có các Feature mô tả nó và (với Supervised Learning) một Label. Cột thường tương ứng với một Feature.", 1, 'F'))
d(N('e4-m3-08', "Trong một neuron, Bias được dùng để làm gì?",
    "Dịch chuyển đầu ra của neuron, giúp mô hình khớp dữ liệu linh hoạt hơn",
    ["Nhân với từng đầu vào để quyết định mức độ quan trọng của đầu vào đó", "Chọn hàm kích hoạt phù hợp cho từng lớp", "Giới hạn giá trị đầu ra luôn nằm trong khoảng từ 0 đến 1"],
    "Neuron tính $z=\\mathbf{w}\\cdot\\mathbf{x}+b$. Weight quyết định mức độ quan trọng của từng đầu vào, còn Bias $b$ cho phép dịch ngưỡng kích hoạt lên hoặc xuống.", 1, 'N'))
d(N('e4-m3-20', "Hàm Sigmoid ở Output Layer thường được dùng cho bài toán nào?",
    "Phân loại nhị phân, vì đầu ra trong khoảng (0, 1) có thể hiểu là xác suất",
    ["Phân loại nhiều lớp loại trừ nhau, vì tổng các đầu ra bằng 1", "Hồi quy dự đoán giá trị thực không bị giới hạn", "Giảm số chiều của dữ liệu đầu vào"],
    "Sigmoid đưa mọi giá trị về khoảng $(0,1)$ nên phù hợp để dự đoán xác suất của một lớp. Với nhiều lớp loại trừ nhau, ta dùng Softmax; với Regression, thường dùng Linear.", 1, 'N'))
d(N('e4-m3-22', "Stochastic Gradient Descent (SGD) là gì?",
    "Gradient Descent cập nhật weight dựa trên một mẫu hoặc một mini-batch nhỏ thay vì toàn bộ dữ liệu",
    ["Gradient Descent luôn dùng toàn bộ tập dữ liệu cho mỗi lần cập nhật", "Thuật toán tính đạo hàm bằng cách lấy trung bình các weight", "Kỹ thuật tắt ngẫu nhiên một số neuron khi huấn luyện"],
    "Mỗi bước SGD chỉ dùng một phần nhỏ dữ liệu nên nhanh và cập nhật nhiều lần hơn, nhưng Gradient nhiễu hơn. Dùng toàn bộ dữ liệu là Batch Gradient Descent.", 1, 'L'))
d(N('e4-m3-32', "Batch Size là gì?",
    "Số mẫu được dùng cho mỗi lần cập nhật weight",
    [("Số lần mô hình duyệt qua toàn bộ tập huấn luyện", "Đó là số epoch."), "Số layer của mạng neuron", "Số lần cập nhật weight trong một epoch"],
    "Nếu có 1000 mẫu và Batch Size $=100$ thì mỗi epoch có $10$ iteration. Batch Size nhỏ cho Gradient nhiễu hơn, Batch Size lớn tốn nhiều bộ nhớ hơn.", 1, 'L'))
d(N('e4-m3-39', "Momentum trong tối ưu hóa nhằm mục đích gì?",
    "Tích lũy hướng cập nhật của các bước trước để giảm dao động và đi nhanh hơn",
    ["Tắt ngẫu nhiên một phần neuron để giảm overfitting", "Chuẩn hóa đầu ra mỗi layer về mean 0 và variance 1", "Chia learning rate cho số epoch để dừng huấn luyện sớm"],
    "Momentum giống quả bóng lăn xuống dốc: vận tốc tích lũy từ các bước trước giúp đi nhanh theo hướng ổn định và giảm dao động qua lại so với SGD thuần.", 1, 'L'))
d(N('e4-m3-43', "F1-score kết hợp những chỉ số nào?",
    "Precision và Recall, bằng trung bình điều hòa của hai chỉ số",
    ["Accuracy và Specificity", "MAE và MSE", "Training Loss và Validation Loss"],
    "$F1=\\dfrac{2\\cdot\\text{Precision}\\cdot\\text{Recall}}{\\text{Precision}+\\text{Recall}}$. F1 chỉ cao khi cả Precision và Recall đều cao, nên hữu ích khi dữ liệu mất cân bằng.", 1, 'E'))
d(N('e4-m3-12', "Validation Set có vai trò gì?",
    "Chọn hyperparameter và theo dõi mô hình trong lúc huấn luyện",
    ["Dạy mô hình học các weight", "Đánh giá cuối cùng hiệu năng sau khi đã chọn xong mô hình", "Tạo thêm dữ liệu bằng cách biến đổi các mẫu có sẵn"],
    "Validation Set không dùng để cập nhật weight mà để so sánh các cấu hình và phát hiện Overfitting (Loss validation tăng). Test Set mới là phép đo cuối cùng.", 1, 'E'))
d(N('e4-m3-28', "Pooling trong CNN được dùng để làm gì?",
    "Thu nhỏ kích thước Feature Map và giữ lại thông tin nổi bật",
    ["Tăng số kênh của ảnh để học thêm đặc trưng", "Nối các neuron thành lớp Fully Connected", "Chuẩn hóa giá trị pixel về khoảng từ 0 đến 1"],
    "Max Pooling lấy giá trị lớn nhất trong mỗi vùng, Average Pooling lấy giá trị trung bình. Pooling giảm số phép tính và làm mạng ít nhạy với vị trí chính xác của đặc trưng.", 1, 'A'))
d(N('e4-m3-33', "Self-Attention là gì?",
    "Cơ chế mà mỗi token trong một chuỗi xem xét và kết hợp thông tin từ các token khác của cùng chuỗi",
    ["Cơ chế decoder lấy thông tin từ đầu ra của encoder", "Cơ chế nhớ thông tin bằng Hidden State qua từng bước", "Cơ chế bỏ qua ngẫu nhiên một phần token khi huấn luyện"],
    "Trong Self-Attention, các token trong cùng một chuỗi tính mức độ liên quan với nhau để cập nhật biểu diễn. Cơ chế lấy thông tin từ chuỗi khác (encoder sang decoder) là Cross-Attention.", 1, 'A'))
d(N('e4-m3-42', "Diffusion Model sinh dữ liệu dựa trên nguyên lý cơ bản nào?",
    "Học cách loại bỏ dần nhiễu khỏi dữ liệu bị làm nhiễu để tạo ra dữ liệu mới",
    ["Cho hai mạng đối đầu nhau để tạo dữ liệu giả giống thật", "Nén dữ liệu bằng Encoder rồi tái tạo bằng Decoder", "Chia dữ liệu thành các cụm theo khoảng cách"],
    "Diffusion Model thêm nhiễu dần vào dữ liệu rồi học quá trình ngược lại: khử nhiễu từng bước. Khi sinh, mô hình bắt đầu từ nhiễu ngẫu nhiên và khử dần thành ảnh hoặc dữ liệu mới.", 1, 'A'))
d(N('e4-m3-14', "LoRA là gì?",
    "Kỹ thuật fine-tuning chỉ huấn luyện thêm một số ít tham số nhỏ, giữ nguyên phần lớn weight gốc",
    ["Kỹ thuật huấn luyện lại toàn bộ weight từ đầu với dữ liệu mới", "Kỹ thuật chia văn bản thành các token", "Kỹ thuật viết prompt để mô hình trả lời đúng định dạng"],
    "LoRA là một dạng Parameter-Efficient Fine-tuning (PEFT): thêm các ma trận nhỏ có thể huấn luyện và đóng băng weight gốc. Nhờ vậy cần ít bộ nhớ và ít tham số cần cập nhật hơn Full Fine-tuning.", 1, 'G'))
d(N('e4-m3-37', "Data Drift là gì?",
    "Dữ liệu thực tế thay đổi so với dữ liệu lúc huấn luyện, làm chất lượng mô hình có thể giảm",
    ["Mô hình bị mất weight sau khi lưu và tải lại", "Dữ liệu của tập kiểm tra bị lẫn vào tập huấn luyện", "Learning rate giảm dần theo thời gian huấn luyện"],
    "Ví dụ hành vi khách hàng thay đổi theo mùa hoặc xu hướng mới. Khi đó mô hình học từ dữ liệu cũ dự đoán kém dần, nên cần giám sát và huấn luyện lại định kỳ.", 1, 'P'))

# ---- coverage fixes found in review (same slot, same group/level) ----
E3['e3-m3-09'] = N('e3-m3-09', "Cross-entropy Loss thường được dùng cho loại bài toán nào?",
    "Bài toán phân loại (Classification), nơi mô hình dự đoán xác suất của các lớp",
    ["Bài toán hồi quy dự đoán giá trị số thực như giá nhà", "Bài toán gom nhóm dữ liệu khi chưa có nhãn", "Bài toán giảm số chiều của dữ liệu đầu vào"],
    "Cross-entropy đo mức chênh lệch giữa phân phối xác suất dự đoán và nhãn thật, và phạt nặng khi mô hình tự tin vào đáp án sai. Binary Cross-entropy dùng cho 2 lớp, Categorical Cross-entropy cho nhiều lớp. Bài toán Regression thường dùng MSE hoặc MAE.", 1, 'L')
E3['e3-m3-22'] = N('e3-m3-22', "Regularization (ví dụ L1, L2, Dropout) có mục đích chính là gì?",
    "Hạn chế Overfitting để mô hình hoạt động tốt hơn trên dữ liệu mới",
    ["Tăng tốc độ tính toán của Forward Propagation", "Làm Loss trên tập huấn luyện giảm về đúng 0", "Tự động chọn learning rate phù hợp cho từng weight"],
    "Regularization ngăn mô hình học quá khớp dữ liệu huấn luyện, ví dụ bằng cách phạt weight lớn (L1, L2) hoặc tắt ngẫu nhiên neuron khi huấn luyện (Dropout). Mô hình đơn giản hơn thường tổng quát hóa tốt hơn.", 1, 'L')
E3['e3-m3-28'] = N('e3-m3-28', "Dữ liệu thường được chia thành Training Set, Validation Set và Test Set. Mô tả nào sau đây đúng?",
    "Training Set để học weight, Validation Set để chọn hyperparameter, Test Set để đánh giá cuối cùng",
    ["Training Set để đánh giá cuối cùng, Validation Set để học weight, Test Set để chọn hyperparameter", "Cả ba tập đều dùng để cập nhật weight, chỉ khác nhau về kích thước", "Test Set được dùng để chọn hyperparameter, Validation Set dùng để đánh giá cuối cùng"],
    "Mỗi tập có một vai trò riêng để đánh giá trung thực. Dùng Test Set để chọn mô hình sẽ làm kết quả cuối cùng bị lạc quan hơn thực tế.", 1, 'E')
E4['e4-m3-32'] = N('e4-m3-32', "L2 Regularization giúp giảm Overfitting bằng cách nào?",
    "Thêm vào Loss một khoản phạt theo bình phương weight để giữ weight nhỏ",
    ["Tắt ngẫu nhiên một phần neuron trong mỗi lần huấn luyện", "Dừng huấn luyện khi Validation Loss ngừng giảm", "Tạo thêm dữ liệu huấn luyện bằng cách xoay và lật ảnh"],
    "Loss mới là $L+\\lambda\\sum w^2$ nên mô hình bị phạt khi weight lớn và có xu hướng đơn giản hơn. Ba phương án còn lại lần lượt là Dropout, Early Stopping và Data Augmentation.", 1, 'L')
E4['e4-m3-07'] = N('e4-m3-07', "Machine Learning khác lập trình truyền thống ở điểm cơ bản nào?",
    "Mô hình học quy luật từ dữ liệu thay vì lập trình viên viết sẵn từng quy tắc",
    ["Machine Learning không cần dữ liệu, chỉ cần viết thêm nhiều quy tắc if-else", "Lập trình truyền thống tự học từ dữ liệu, còn Machine Learning thì không", "Machine Learning chỉ chạy được trên máy tính không có hệ điều hành"],
    "Trong lập trình truyền thống, con người viết quy tắc để biến đầu vào thành đầu ra. Trong Machine Learning, ta đưa dữ liệu (và đáp án) cho thuật toán để nó tự tìm ra quy luật.", 1, 'F')

# E4 had no Loss Function question after the swap: replace the Momentum definition (Momentum is covered in E1/E4 elsewhere)
E4['e4-m3-39'] = N('e4-m3-39', "Mean Absolute Error (MAE) được tính như thế nào?",
    "Trung bình độ lớn sai số (không bình phương) giữa dự đoán và giá trị thật",
    ["Trung bình bình phương sai số giữa dự đoán và giá trị thật, phạt nặng sai số lớn", "Tỉ lệ số dự đoán đúng trên tổng số mẫu của tập kiểm tra cuối cùng", "Căn bậc hai của trung bình bình phương sai số giữa dự đoán và giá trị thật"],
    "$\\text{MAE}=\\dfrac{1}{n}\\sum|y-\\hat{y}|$. MAE dễ hiểu vì cùng đơn vị với dữ liệu và ít nhạy với Outlier hơn MSE (vốn bình phương sai số). Phương án thứ nhất là MSE, phương án cuối là RMSE.", 1, 'L')
