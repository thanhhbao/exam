from revise_core import N

# ============================ EXAM 1 ============================
E1 = {}
def a(q): E1[q['id']] = q

# --- Module 1 (Level 1 definitions) ---
a(N('e1-m1-05', "Trong toán học cho AI, Scalar và Vector khác nhau như thế nào?",
    "Scalar là một số đơn lẻ; Vector là một dãy có thứ tự gồm nhiều số",
    ["Scalar là một dãy nhiều số; Vector là một số đơn lẻ", "Scalar là bảng số hai chiều; Vector là một số đơn lẻ", "Scalar và Vector đều là bảng số hai chiều, chỉ khác tên gọi"],
    "Scalar là một giá trị số duy nhất, ví dụ $5$. Vector là một dãy số có thứ tự, ví dụ $[2, 7, 1]$, thường dùng để biểu diễn các feature của một mẫu dữ liệu.", 1, 'MATH'))
a(N('e1-m1-08', "Phương sai (Variance) của một tập dữ liệu đo lường điều gì?",
    "Mức độ các giá trị phân tán xung quanh giá trị trung bình",
    ["Giá trị xuất hiện nhiều nhất trong tập dữ liệu", "Giá trị đứng ở giữa khi sắp xếp tập dữ liệu", "Khoảng cách giữa giá trị nhỏ nhất và giá trị lớn nhất"],
    "Phương sai là trung bình của bình phương độ lệch so với Mean. Phương sai càng lớn thì dữ liệu càng phân tán. Độ lệch chuẩn (Standard Deviation) là căn bậc hai của phương sai.", 1, 'MATH'))
a(N('e1-m1-12', "Đạo hàm của một hàm số tại một điểm biểu thị điều gì?",
    "Tốc độ thay đổi của hàm số tại điểm đó",
    ["Giá trị lớn nhất mà hàm số có thể đạt được", "Diện tích nằm dưới đồ thị của hàm số", "Giá trị trung bình của hàm số trên một đoạn"],
    "Đạo hàm cho biết khi đầu vào tăng một chút thì đầu ra thay đổi nhanh hay chậm và theo chiều nào. Trong AI, đạo hàm của Loss giúp ta biết nên điều chỉnh tham số theo hướng nào.", 1, 'MATH'))

# --- Module 3 ---
a(N('e1-m3-04', "Large Language Model (LLM) là gì?",
    "Mô hình ngôn ngữ cỡ lớn, huấn luyện trên lượng văn bản rất lớn để hiểu và sinh ngôn ngữ tự nhiên",
    ["Mô hình thị giác máy tính chuyên nhận diện vật thể trong ảnh và video", "Thuật toán gom các văn bản thành nhóm khi chưa có nhãn", "Cơ sở dữ liệu lớn dùng để lưu trữ và tìm văn bản theo từ khóa"],
    "LLM là mô hình Deep Learning (thường dựa trên Transformer) được huấn luyện trên lượng văn bản rất lớn. Nó học dự đoán token tiếp theo nên có thể trả lời câu hỏi, tóm tắt và viết văn bản.", 1, 'G'))
a(N('e1-m3-17', "Fine-tuning khác Prompt Engineering như thế nào?",
    "Fine-tuning cập nhật trọng số của mô hình bằng dữ liệu riêng; Prompt Engineering chỉ thay đổi cách viết yêu cầu đầu vào",
    [("Fine-tuning chỉ thay đổi cách viết yêu cầu đầu vào; Prompt Engineering cập nhật trọng số của mô hình", "Hai khái niệm này bị đảo ngược."),
     "Cả hai đều huấn luyện lại mô hình từ đầu, chỉ khác nhau ở lượng dữ liệu sử dụng",
     "Fine-tuning chỉ dùng cho dữ liệu ảnh, còn Prompt Engineering chỉ dùng cho dữ liệu văn bản"],
    "Fine-tuning tiếp tục huấn luyện một mô hình đã được pretrain trên dữ liệu riêng nên trọng số thay đổi. Prompt Engineering giữ nguyên mô hình và chỉ cải thiện cách đặt yêu cầu (prompt), nên thường nhanh và rẻ hơn.", 2, 'G'))
a(N('e1-m3-34', "Linear Regression khác Logistic Regression ở điểm cơ bản nào?",
    "Linear Regression dự đoán giá trị liên tục; Logistic Regression dự đoán xác suất để phân loại",
    ["Linear Regression dùng để phân loại ảnh; Logistic Regression dùng để dự đoán giá trị liên tục", "Linear Regression cần dữ liệu không có nhãn; Logistic Regression cần dữ liệu có nhãn", "Linear Regression dự đoán xác suất trong khoảng (0, 1); Logistic Regression dự đoán số thực bất kỳ"],
    "Linear Regression là bài toán Regression: đầu ra là số thực như giá nhà. Logistic Regression là bài toán Classification: dùng hàm Sigmoid để cho xác suất trong khoảng (0, 1) rồi so với ngưỡng để chọn lớp. Cả hai đều là Supervised Learning.", 2, 'M'))
a(N('e1-m3-07', "Activation Function có vai trò chính là gì trong Neural Network?",
    "Tạo tính phi tuyến để mạng học được các quan hệ phức tạp",
    ["Đo sai lệch giữa dự đoán của mạng và nhãn thật", "Cập nhật trọng số của mô hình sau mỗi lần huấn luyện", "Tính Gradient của hàm mất mát theo từng weight"],
    "Activation Function biến đổi đầu ra của mỗi neuron bằng một hàm phi tuyến như ReLU hay Sigmoid. Nếu thiếu nó, nhiều lớp chồng lên nhau vẫn chỉ tương đương một phép biến đổi tuyến tính.", 1, 'N'))
a(N('e1-m3-18', "Machine Learning là gì?",
    "Nhánh của AI cho phép máy học quy luật từ dữ liệu thay vì được lập trình từng quy tắc cụ thể",
    ["Nhánh của AI chỉ dùng mạng neuron có rất nhiều lớp ẩn để xử lý dữ liệu", "Việc lập trình viên viết tay mọi quy tắc if-else để máy ra quyết định", "Kỹ thuật lưu trữ dữ liệu lớn để máy tính truy xuất nhanh hơn"],
    "Machine Learning học mối liên hệ giữa đầu vào và đầu ra từ các ví dụ. Deep Learning chỉ là một nhánh của Machine Learning dùng mạng neuron nhiều lớp.", 1, 'F'))
a(N('e1-m3-21', "Loss Function là gì và được dùng để làm gì?",
    "Hàm đo sai lệch giữa dự đoán của mô hình và nhãn thật; huấn luyện nhằm làm giá trị này nhỏ đi",
    ["Hàm biến đổi đầu ra của neuron để tạo tính phi tuyến cho mạng", "Hàm quyết định độ lớn của mỗi bước cập nhật weight", "Chỉ số báo cáo tỉ lệ dự đoán đúng của mô hình trên tập kiểm tra"],
    "Loss càng nhỏ thì dự đoán càng gần nhãn thật. Quá trình huấn luyện điều chỉnh weight để giảm Loss. Loss khác Metric: Loss dùng để tối ưu, Metric dùng để báo cáo chất lượng.", 1, 'L'))
a(N('e1-m3-43', "Trong sản phẩm AI, trường hợp nào cần có con người kiểm tra kết quả trước khi áp dụng?",
    "Khi quyết định ảnh hưởng lớn đến quyền lợi hoặc an toàn của người dùng, như từ chối khoản vay hay chẩn đoán bệnh",
    ["Chỉ khi mô hình đạt Accuracy dưới 50% trên tập huấn luyện", "Chỉ khi người dùng yêu cầu xem thông tin về mô hình", "Không cần nữa khi mô hình đã đạt Accuracy cao trên tập kiểm tra"],
    "AI có thể sai hoặc thiên lệch ngay cả khi Accuracy tổng thể cao. Với quyết định quan trọng, cần Human-in-the-loop (con người kiểm tra) để giảm rủi ro và có người chịu trách nhiệm.", 2, 'P'))
a(N('e1-m3-08', "CNN (Convolutional Neural Network) là gì và thường dùng cho loại dữ liệu nào?",
    "Mạng neuron dùng phép Convolution, thường dùng cho dữ liệu dạng ảnh",
    ["Mạng neuron có Hidden State truyền qua các bước, thường dùng cho văn bản", "Mạng neuron nén dữ liệu rồi tái tạo lại, thường dùng để giảm chiều", "Thuật toán gom dữ liệu thành cụm theo khoảng cách, thường dùng cho dữ liệu bảng"],
    "CNN dùng các Kernel (filter) trượt trên ảnh để trích xuất đặc trưng cục bộ như cạnh, góc rồi kết hợp thành đặc trưng phức tạp hơn. Vì vậy CNN rất phù hợp với bài toán xử lý ảnh.", 1, 'A'))
a(N('e1-m3-12', "Confusion Matrix là gì?",
    "Bảng tổng hợp số mẫu dự đoán đúng và sai của từng lớp, gồm TP, TN, FP và FN",
    ["Ma trận trọng số nối giữa hai layer liên tiếp của mạng neuron", "Bảng đo mức độ tương quan giữa các feature đầu vào", "Biểu đồ biểu diễn Loss của mô hình theo từng epoch"],
    "Confusion Matrix đếm bốn trường hợp: TP (dương đúng), TN (âm đúng), FP (dương sai) và FN (âm sai). Từ bảng này ta tính được Accuracy, Precision, Recall và F1-score.", 1, 'E'))
a(N('e1-m3-23', "Recall đo lường điều gì?",
    "Trong tất cả mẫu thật sự dương tính, tỉ lệ mô hình tìm ra được",
    ["Trong tất cả mẫu mô hình dự đoán dương tính, tỉ lệ thật sự dương tính", "Tỉ lệ dự đoán đúng trên toàn bộ mẫu của tập dữ liệu", "Tỉ lệ mẫu âm tính được mô hình dự đoán đúng là âm tính"],
    "Recall $=\\dfrac{TP}{TP+FN}$ cho biết mô hình bỏ sót bao nhiêu mẫu dương tính. Recall cao nghĩa là ít bỏ sót, quan trọng khi bỏ sót gây hậu quả lớn như sàng lọc bệnh.", 1, 'E'))
a(N('e1-m3-29', "Overfitting là gì?",
    "Mô hình học quá khớp dữ liệu huấn luyện nên hoạt động kém trên dữ liệu mới",
    [("Mô hình quá đơn giản nên kém cả trên dữ liệu huấn luyện lẫn dữ liệu mới", "Đó là Underfitting, trái với Overfitting."),
     "Mô hình đạt sai số bằng 0 trên cả tập huấn luyện lẫn tập kiểm tra", "Mô hình huấn luyện quá nhanh vì dùng learning rate lớn"],
    "Mô hình bị Overfitting thường có sai số huấn luyện rất thấp nhưng sai số trên tập validation hoặc test cao, vì nó ghi nhớ cả nhiễu của dữ liệu huấn luyện.", 1, 'E'))
a(N('e1-m3-41', "RNN (Recurrent Neural Network) là gì?",
    "Mạng neuron có Hidden State truyền qua các bước, phù hợp với dữ liệu tuần tự như văn bản",
    ["Mạng neuron dùng Kernel trượt trên ảnh để trích xuất đặc trưng cục bộ", "Mạng neuron chỉ gồm một neuron duy nhất và hàm bậc thang", "Mạng neuron sinh dữ liệu mới bằng cách cho hai mạng đối đầu nhau"],
    "RNN xử lý chuỗi theo từng bước và giữ Hidden State như một bộ nhớ ngắn hạn của những gì đã đọc. Vì vậy RNN phù hợp với văn bản, âm thanh và chuỗi thời gian.", 1, 'A'))
a(N('e1-m3-36', "LSTM (Long Short-Term Memory) là gì?",
    "Một loại RNN có các cổng (gate) điều khiển giúp ghi nhớ thông tin trong chuỗi dài",
    ["Một loại CNN có nhiều Kernel để xử lý chuỗi ảnh dài", "Một thuật toán tối ưu giúp Gradient Descent hội tụ nhanh hơn", "Một kỹ thuật chuẩn hóa dữ liệu đầu vào theo từng mini-batch"],
    "LSTM là phiên bản cải tiến của RNN, thêm cell state và các cổng để quyết định giữ, bỏ hoặc thêm thông tin. Nhờ đó LSTM nhớ được thông tin xa hơn RNN thông thường.", 1, 'A'))

# ============================ EXAM 2 ============================
E2 = {}
def b(q): E2[q['id']] = q

b(N('e2-m1-12', "Xác suất có điều kiện $P(A\\mid B)$ có ý nghĩa gì?",
    "Xác suất xảy ra biến cố $A$ khi đã biết biến cố $B$ chắc chắn xảy ra",
    ["Xác suất hai biến cố $A$ và $B$ không thể xảy ra cùng lúc", "Xác suất xảy ra biến cố $B$ khi đã biết biến cố $A$ chắc chắn xảy ra", "Tổng xác suất của $A$ và xác suất của $B$"],
    "$P(A\\mid B)$ thu hẹp không gian mẫu vào các trường hợp $B$ đã xảy ra rồi tính tỉ lệ xảy ra $A$: $P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}$. Nó khác $P(B\\mid A)$.", 1, 'MATH'))
b(N('e2-m3-02', "Artificial Intelligence (AI) là gì?",
    "Lĩnh vực rộng gồm các kỹ thuật giúp máy tính thực hiện những việc cần trí thông minh của con người",
    ["Nhánh chỉ gồm các mạng neuron nhiều lớp học từ dữ liệu", "Một thuật toán duy nhất dùng để dự đoán giá trị liên tục", "Kỹ thuật chỉ dùng để sinh ra văn bản và hình ảnh mới"],
    "AI là khái niệm bao trùm. Machine Learning là một nhánh của AI học từ dữ liệu, và Deep Learning là một nhánh của Machine Learning dùng mạng neuron nhiều lớp.", 1, 'F'))
b(N('e2-m3-03', "Trong một bộ dữ liệu, Feature và Label là gì?",
    "Feature là thông tin đầu vào mô tả mẫu; Label là đáp án cần dự đoán",
    [("Feature là đáp án cần dự đoán; Label là thông tin đầu vào mô tả mẫu", "Hai khái niệm bị đảo ngược."), "Feature là tham số mô hình tự học; Label là tham số do người dùng đặt", "Feature là mô hình đã huấn luyện; Label là tập dữ liệu dùng để kiểm tra"],
    "Ví dụ khi dự đoán giá nhà, diện tích và số phòng là Feature còn giá bán là Label. Mô hình học cách ánh xạ từ Feature sang Label.", 1, 'F'))
b(N('e2-m3-04', "Training khác Inference như thế nào?",
    "Training là giai đoạn mô hình học từ dữ liệu; Inference là dùng mô hình đã học để dự đoán trên dữ liệu mới",
    [("Training là dùng mô hình để dự đoán; Inference là giai đoạn mô hình học từ dữ liệu", "Hai giai đoạn bị đảo ngược."), "Training chỉ chạy trên dữ liệu kiểm tra; Inference chỉ chạy trên dữ liệu huấn luyện", "Training chọn hyperparameter; Inference cập nhật lại các weight"],
    "Trong Training, weight được cập nhật để giảm Loss. Trong Inference, weight được giữ cố định và mô hình chỉ tính dự đoán cho dữ liệu mới.", 1, 'F'))
b(N('e2-m3-27', "Perceptron là gì?",
    "Mạng neuron đơn giản nhất gồm một neuron: tổng có trọng số cộng bias rồi qua hàm kích hoạt",
    ["Mạng gồm nhiều Hidden Layer nối đầy đủ với nhau", "Mạng gồm Encoder và Decoder dùng để tái tạo dữ liệu đầu vào", "Mạng dùng Kernel trượt trên ảnh để trích xuất đặc trưng"],
    "Perceptron tính $y=f(\\mathbf{w}\\cdot\\mathbf{x}+b)$ với một hàm kích hoạt như hàm bậc thang. Nhiều neuron xếp thành các lớp sẽ tạo thành Multi-layer Perceptron (MLP).", 1, 'N'))
b(N('e2-m3-08', "Hàm kích hoạt ReLU có công thức nào sau đây?",
    "$f(x)=\\max(0,\\,x)$",
    ["$f(x)=\\dfrac{1}{1+e^{-x}}$", "$f(x)=\\dfrac{e^{x}-e^{-x}}{e^{x}+e^{-x}}$", "$f(x)=\\min(0,\\,x)$"],
    "ReLU giữ nguyên giá trị dương và đưa giá trị âm về $0$. Hai công thức còn lại là Sigmoid và Tanh. ReLU tính toán đơn giản nên thường dùng ở Hidden Layer.", 1, 'N'))
b(N('e2-m3-10', "Mean Squared Error (MSE) được tính như thế nào?",
    "Trung bình của bình phương sai số giữa giá trị dự đoán và giá trị thật",
    ["Trung bình của giá trị tuyệt đối sai số giữa giá trị dự đoán và giá trị thật", "Tỉ lệ số dự đoán đúng trên tổng số mẫu", "Tổng sai số giữa dự đoán và giá trị thật, giữ nguyên dấu"],
    "$\\text{MSE}=\\dfrac{1}{n}\\sum (y-\\hat{y})^2$. MSE thường dùng làm Loss cho bài toán Regression. Phương án dùng giá trị tuyệt đối là MAE.", 1, 'L'))
b(N('e2-m3-20', "Gradient Descent là gì?",
    "Thuật toán tối ưu cập nhật tham số theo hướng ngược Gradient để giảm giá trị Loss",
    ["Thuật toán gom dữ liệu thành các cụm theo khoảng cách tới tâm cụm", "Thuật toán tính đầu ra của mạng neuron từ input đến output", "Thuật toán chọn ra các feature quan trọng nhất trước khi huấn luyện"],
    "Gradient chỉ hướng làm Loss tăng nhanh nhất, nên ta cập nhật tham số theo hướng ngược lại: $w \\leftarrow w - \\eta\\,\\nabla L$. Lặp lại nhiều lần để Loss giảm dần.", 1, 'L'))
b(N('e2-m3-21', "Learning Rate trong huấn luyện mạng neuron là gì?",
    "Hệ số quyết định độ lớn của mỗi bước cập nhật weight trong Gradient Descent",
    ["Số lần mô hình duyệt qua toàn bộ tập huấn luyện", "Số mẫu được dùng cho mỗi lần cập nhật weight", "Tỉ lệ dữ liệu được dành riêng cho tập kiểm tra"],
    "Learning Rate $\\eta$ nhân với Gradient để ra bước cập nhật. Giá trị quá lớn làm Loss dao động hoặc tăng, giá trị quá nhỏ làm huấn luyện rất chậm.", 1, 'L'))
b(N('e2-m3-32', "Accuracy đo lường điều gì?",
    "Tỉ lệ số mẫu dự đoán đúng trên tổng số mẫu",
    ["Tỉ lệ mẫu thật sự dương tính trong số mẫu mô hình dự đoán dương tính", "Tỉ lệ mẫu dương tính thật mà mô hình tìm ra được", "Trung bình sai số tuyệt đối giữa dự đoán và giá trị thật"],
    "$\\text{Accuracy}=\\dfrac{TP+TN}{TP+TN+FP+FN}$. Accuracy dễ hiểu nhưng có thể gây hiểu nhầm khi dữ liệu mất cân bằng giữa các lớp.", 1, 'E'))
b(N('e2-m3-41', "Test Set được dùng để làm gì?",
    "Đánh giá cuối cùng hiệu năng của mô hình trên dữ liệu chưa từng dùng khi huấn luyện hay chọn mô hình",
    ["Huấn luyện để mô hình học các weight ban đầu", "Chọn hyperparameter và theo dõi overfitting trong lúc huấn luyện", "Tạo thêm dữ liệu huấn luyện bằng cách xoay hoặc lật mẫu gốc"],
    "Training Set dùng để học, Validation Set để chọn hyperparameter, còn Test Set chỉ dùng một lần ở bước cuối để ước lượng khả năng tổng quát hóa của mô hình.", 1, 'E'))
b(N('e2-m3-13', "Trong CNN, Kernel (còn gọi là filter) có vai trò gì?",
    "Ma trận trọng số nhỏ trượt trên ảnh để trích xuất đặc trưng cục bộ như cạnh và góc",
    ["Hàm kích hoạt quyết định neuron có được kích hoạt hay không", "Lớp nối đầy đủ chuyển Feature Map thành xác suất của từng lớp", "Phép lấy giá trị lớn nhất trong từng vùng để thu nhỏ kích thước ảnh"],
    "Kernel là các weight có thể học được. Mỗi Kernel trượt qua ảnh và cho ra một Feature Map. Phép lấy giá trị lớn nhất trong từng vùng là Max Pooling, không phải Kernel.", 1, 'A'))
b(N('e2-m3-38', "Transformer là kiến trúc mạng neuron dựa chủ yếu trên cơ chế nào?",
    "Attention, cho phép mỗi token xem xét mối liên hệ với các token khác trong chuỗi",
    ["Convolution, trượt Kernel trên chuỗi để trích xuất đặc trưng cục bộ", "Hidden State truyền tuần tự qua từng bước thời gian", "Bottleneck, nén dữ liệu thành biểu diễn nhỏ rồi tái tạo lại"],
    "Transformer dùng Attention để xử lý toàn bộ chuỗi cùng lúc và học quan hệ giữa các token. Đây là nền tảng của hầu hết Large Language Model hiện nay.", 1, 'A'))
b(N('e2-m3-42', "Autoencoder gồm hai thành phần chính nào?",
    "Encoder nén dữ liệu thành biểu diễn nhỏ và Decoder tái tạo lại dữ liệu từ biểu diễn đó",
    ["Generator tạo dữ liệu giả và Discriminator phân biệt dữ liệu thật với dữ liệu giả", "Convolution trích xuất đặc trưng và Pooling thu nhỏ kích thước dữ liệu", "Query và Key dùng để tính mức độ chú ý giữa các token"],
    "Autoencoder được huấn luyện để đầu ra giống đầu vào, nên lớp nén ở giữa (bottleneck) buộc mạng học biểu diễn gọn của dữ liệu. Phương án đầu tiên mô tả GAN.", 1, 'A'))
b(N('e2-m3-43', "GAN (Generative Adversarial Network) gồm hai mạng chính nào?",
    "Generator tạo dữ liệu giả và Discriminator phân biệt dữ liệu thật với dữ liệu giả",
    ["Encoder nén dữ liệu và Decoder tái tạo dữ liệu từ biểu diễn nén", "Mạng huấn luyện và mạng kiểm tra dùng chung một tập dữ liệu", "Mạng Query và mạng Key dùng để tính Attention"],
    "Hai mạng đối đầu nhau: Generator cố tạo dữ liệu giống thật để đánh lừa Discriminator, còn Discriminator học phân biệt thật và giả. Nhờ đó Generator tạo ra dữ liệu ngày càng chân thực.", 1, 'A'))
b(N('e2-m3-39', "Pretraining một mô hình ngôn ngữ lớn là gì?",
    "Huấn luyện ban đầu trên lượng dữ liệu rất lớn để mô hình học kiến thức tổng quát",
    ["Điều chỉnh mô hình đã học sẵn bằng một lượng nhỏ dữ liệu của bài toán riêng", "Viết hướng dẫn cho mô hình mà không thay đổi weight", "Kiểm tra mô hình trên tập test trước khi đưa vào sử dụng"],
    "Pretraining cho ra một Foundation Model có kiến thức tổng quát. Sau đó có thể Fine-tuning với dữ liệu riêng. Phương án thứ hai mô tả Fine-tuning, phương án thứ ba mô tả Prompt Engineering.", 1, 'G'))
b(N('e2-m3-23', "Data Labeling (gán nhãn dữ liệu) có mục đích gì?",
    "Gán đáp án đúng cho từng mẫu để mô hình học có giám sát biết cần dự đoán gì",
    ["Xóa các mẫu trùng lặp khỏi dữ liệu trước khi huấn luyện", "Chuyển dữ liệu văn bản thành các vector số", "Chia dữ liệu thành tập train, validation và test"],
    "Với Supervised Learning, mỗi mẫu cần có Label đúng. Chất lượng nhãn ảnh hưởng trực tiếp đến chất lượng mô hình: nhãn sai hoặc mâu thuẫn sẽ làm mô hình học sai.", 1, 'P'))
