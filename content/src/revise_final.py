"""Final targeted corrections (applied last, override earlier items by id). Same slot id, same level, same group."""
from lib import coding
from revise_core import N

F = {1: {}, 2: {}, 3: {}, 4: {}}
def put(n, q): F[n][q['id']] = q

# ======================= Module 1 =======================
put(2, N('e2-m1-07', "Số đơn hàng mỗi ngày của một gian hàng trong 8 ngày là $[3,5,5,5,6,6,8,10]$. Trung bình (Mean) số đơn mỗi ngày bằng bao nhiêu?",
    "$6$", ["$5{,}5$", "$5$", "$48$"],
    "Mean bằng tổng chia số ngày: $(3+5+5+5+6+6+8+10)/8=48/8=6$. Giá trị $5{,}5$ là Median (trung bình của hai số ở giữa) và $5$ là Mode (số xuất hiện nhiều nhất).", 1, 'MATH'))
put(4, N('e4-m1-07', "Lượng mưa 5 ngày liên tiếp tại một trạm (mm) ghi theo thứ tự: $10, 12, 11, 13, 94$. Trung vị (Median) của dữ liệu là bao nhiêu?",
    "$12$", ["$11$", "$28$", "$13$"],
    "Sắp xếp tăng dần: $10, 11, 12, 13, 94$; giá trị ở giữa là $12$. Giá trị $11$ là phần tử giữa của dãy chưa sắp xếp, còn $28$ là Mean (bị kéo lệch bởi $94$).", 1, 'MATH'))
put(4, N('e4-m1-11', "Định lý Bayes được dùng để làm gì?",
    "Tính xác suất $P(A\\mid B)$ khi biết $P(B\\mid A)$, tức cập nhật xác suất sau khi có thêm bằng chứng",
    ["Tính xác suất hai biến cố độc lập cùng xảy ra bằng cách nhân hai xác suất", "Đo mức độ phân tán của dữ liệu quanh giá trị trung bình", "Tính xác suất của biến cố đối bằng cách lấy $1$ trừ xác suất ban đầu"],
    "Bayes cho phép đảo chiều xác suất có điều kiện: $P(A\\mid B)=\\dfrac{P(B\\mid A)\\,P(A)}{P(B)}$. Ví dụ: biết tỉ lệ email spam chứa từ \"trúng thưởng\", ta tính được xác suất một email chứa từ đó là spam.", 1, 'MATH'))

# ======================= Module 3 : simplified Level-1 items =======================
put(1, N('e1-m3-19', "Vanishing Gradient là gì?",
    "Gradient truyền ngược về các layer đầu trở nên rất nhỏ, khiến các layer này học rất chậm",
    ["Gradient trở nên quá lớn khiến weight cập nhật mạnh và Loss tăng vọt", "Mô hình đạt Loss rất thấp trên tập huấn luyện nhưng cao trên tập kiểm tra", "Learning rate quá nhỏ nên mỗi bước cập nhật làm Loss giảm rất ít"],
    "Khi Backpropagation nhân nhiều đạo hàm nhỏ qua nhiều layer, gradient ở các layer đầu gần bằng $0$ nên chúng gần như không được cập nhật. Sigmoid và Tanh dễ gây hiện tượng này; ReLU giúp giảm bớt.", 1, 'N'))
put(1, N('e1-m3-37', "Encoder trong Autoencoder có chức năng gì?",
    "Nén dữ liệu đầu vào thành biểu diễn nhỏ gọn hơn",
    ["Tái tạo lại dữ liệu ban đầu từ biểu diễn đã được nén lại", "Gán nhãn lớp cho từng mẫu dữ liệu đầu vào của mạng", "Tạo dữ liệu giả để đánh lừa một mạng phân biệt thật giả"],
    "Autoencoder gồm Encoder và Decoder. Encoder nén đầu vào thành biểu diễn nhỏ (bottleneck), còn Decoder tái tạo lại đầu vào từ biểu diễn đó. Mạng học mà không cần nhãn.", 1, 'A'))
put(1, N('e1-m3-05', "K-Nearest Neighbors (KNN) hoạt động dựa trên ý tưởng nào?",
    "Gán nhãn cho điểm mới theo các điểm huấn luyện gần nó nhất",
    ["Tìm một đường thẳng tách các lớp dữ liệu có nhãn", "Gom dữ liệu thành các cụm quanh những tâm cụm", "Học bộ trọng số bằng Gradient Descent qua nhiều epoch"],
    "KNN tính khoảng cách từ điểm mới tới các điểm huấn luyện, lấy $K$ điểm gần nhất rồi bỏ phiếu theo nhãn của chúng. KNN không học trọng số bằng Gradient Descent như mạng neuron.", 1, 'M'))
put(1, N('e1-m3-22', "Batch Normalization chuẩn hóa dữ liệu ở đâu trong mạng neuron?",
    "Ở đầu ra của các layer bên trong mạng, theo từng mini-batch",
    ["Chỉ ở dữ liệu đầu vào, thực hiện một lần trước khi huấn luyện", "Chỉ ở nhãn đầu ra của tập huấn luyện trước khi tính Loss", "Ở bước chia dữ liệu thành các batch có kích thước bằng nhau"],
    "Batch Normalization chuẩn hóa đầu ra của một layer dựa trên thống kê của mini-batch hiện tại để huấn luyện ổn định hơn. Chuẩn hóa dữ liệu đầu vào một lần là bước tiền xử lý khác.", 1, 'L'))
put(3, N('e3-m3-38', "Mục đích chính của LSTM là gì?",
    "Giúp mạng hồi quy ghi nhớ thông tin trong chuỗi dài hơn RNN thông thường",
    ["Trích xuất đặc trưng không gian từ ảnh bằng các bộ lọc trượt", "Nén dữ liệu đầu vào thành biểu diễn nhỏ rồi tái tạo lại", "Sinh dữ liệu mới bằng cách khử nhiễu dần từng bước"],
    "LSTM là một loại RNN có các cổng điều khiển việc giữ, bỏ và thêm thông tin, nhờ đó nhớ được thông tin ở những bước xa hơn. Vì vậy LSTM phù hợp với dữ liệu chuỗi như văn bản.", 1, 'A'))
put(4, N('e4-m3-34', "Support Vector Machine (SVM) thường được dùng cho loại bài toán nào?",
    "Phân loại, bằng cách tìm ranh giới tách các lớp với khoảng cách (margin) lớn nhất",
    ["Gom dữ liệu chưa có nhãn thành các cụm giống nhau", "Giảm số chiều của dữ liệu để dễ trực quan hóa", "Sinh ra dữ liệu mới giống với dữ liệu huấn luyện"],
    "SVM là thuật toán Supervised Learning cho bài toán phân loại. Nó chọn ranh giới nằm xa các điểm gần nhất của mỗi lớp nhất có thể; khoảng cách đó gọi là margin.", 1, 'M'))
put(4, N('e4-m3-40', "Adam là gì trong huấn luyện mạng neuron?",
    "Một optimizer (bộ tối ưu) dùng Gradient để cập nhật weight nhằm giảm Loss",
    ["Một hàm kích hoạt đưa đầu ra của neuron về khoảng $(0, 1)$", "Một hàm mất mát đo sai lệch giữa dự đoán và nhãn thật", "Một kỹ thuật tắt ngẫu nhiên neuron để giảm Overfitting"],
    "Adam là một optimizer phổ biến: dùng Gradient để cập nhật weight và tự điều chỉnh bước cập nhật cho từng tham số, nên thường hội tụ nhanh và ổn định.", 1, 'L'))
put(4, N('e4-m3-41', "Hàm kích hoạt ReLU xử lý đầu vào như thế nào?",
    "Giữ nguyên giá trị dương và đưa giá trị âm về $0$",
    ["Đưa mọi giá trị về khoảng $(0, 1)$", "Giữ nguyên giá trị âm và đưa giá trị dương về $0$", "Đưa mọi giá trị về khoảng $(-1, 1)$"],
    "ReLU được tính bằng $\\max(0,x)$. Hàm này đơn giản, tính nhanh và thường dùng ở Hidden Layer.", 1, 'N'))

# ======================= Module 3 : restored fundamentals =======================
put(1, N('e1-m3-03', "K-means thuộc nhóm thuật toán nào và hoạt động theo nguyên lý cơ bản nào?",
    "Unsupervised Learning: gom dữ liệu thành $K$ cụm quanh các tâm cụm (centroid)",
    ["Supervised Learning: học từ nhãn để dự đoán lớp của điểm mới", "Unsupervised Learning: chia dữ liệu bằng chuỗi câu hỏi Có/Không trên feature", "Reinforcement Learning: học từ phần thưởng sau mỗi lần gom cụm"],
    "K-means chọn $K$ tâm cụm, gán mỗi điểm vào tâm gần nhất rồi cập nhật tâm bằng trung bình các điểm của cụm, lặp lại đến khi ổn định. Thuật toán không cần nhãn nên thuộc Unsupervised Learning (Clustering).", 1, 'M'))
put(1, N('e1-m3-35', "Decision Tree (cây quyết định) đưa ra dự đoán theo cách nào?",
    "Đi qua chuỗi câu hỏi Có/Không trên các feature từ nút gốc xuống nút lá",
    ["Tính khoảng cách tới $K$ điểm gần nhất rồi bỏ phiếu theo nhãn", "Nhân feature với weight rồi đưa qua hàm Sigmoid", "Gom dữ liệu thành các cụm quanh những tâm cụm"],
    "Decision Tree gồm nút gốc, các nút quyết định và nút lá. Mỗi nút kiểm tra một điều kiện trên một feature rồi rẽ nhánh; nút lá chứa nhãn (hoặc giá trị) dự đoán. Cây rất dễ hiểu nhưng cây quá sâu dễ Overfitting.", 1, 'M'))

put(2, N('e2-m3-01', "Một hệ thống chặn email rác bằng các quy tắc do lập trình viên viết sẵn (ví dụ: chứa từ \"trúng thưởng\" thì chặn). Hệ thống này khác một mô hình Machine Learning ở điểm nào?",
    "Hệ thống dùng quy tắc con người viết sẵn, còn Machine Learning tự học quy luật từ các ví dụ trong dữ liệu",
    ["Hệ thống tự học quy luật từ dữ liệu, còn Machine Learning dùng quy tắc con người viết sẵn", "Cả hai đều tự học quy luật từ dữ liệu, chỉ khác nhau ở loại dữ liệu đầu vào", "Hệ thống dùng quy tắc cần nhiều dữ liệu huấn luyện hơn Machine Learning để hoạt động"],
    "Hệ thống rule-based chỉ làm theo các quy tắc đã được viết; muốn đổi hành vi phải sửa quy tắc. Machine Learning học quy luật từ dữ liệu có ví dụ nên có thể thích nghi khi dữ liệu thay đổi và xử lý được các trường hợp khó viết thành quy tắc.", 2, 'F'))
put(2, N('e2-m3-31', "Trong K-means, tâm cụm (centroid) là gì?",
    "Điểm trung bình của tất cả các điểm đang thuộc cụm đó",
    ["Điểm xa nhất trong cụm so với các cụm còn lại", "Nhãn do con người gán cho mỗi cụm trước khi huấn luyện", "Điểm dữ liệu đầu tiên được đưa vào cụm đó"],
    "K-means lặp lại hai bước: gán mỗi điểm vào centroid gần nhất, rồi cập nhật centroid bằng trung bình các điểm của cụm. Số cụm $K$ do người dùng chọn trước.", 1, 'M'))
put(2, N('e2-m3-34', "Trong Decision Tree, nút lá (leaf) chứa thông tin gì?",
    "Kết quả dự đoán cuối cùng (nhãn hoặc giá trị) cho các mẫu đi tới nút đó",
    ["Câu hỏi điều kiện đầu tiên được áp dụng cho toàn bộ dữ liệu", "Toàn bộ tập dữ liệu huấn luyện trước khi được chia nhánh", "Trọng số được học bằng Gradient Descent cho từng feature"],
    "Một mẫu đi từ nút gốc qua các nút quyết định (mỗi nút kiểm tra một feature) cho tới nút lá. Nút lá cho ra dự đoán: nhãn phổ biến nhất (phân loại) hoặc giá trị trung bình (hồi quy).", 1, 'M'))
put(2, N('e2-m3-41', "Trong Machine Learning, Bias cao và Variance cao lần lượt cho biết điều gì?",
    "Bias cao: mô hình quá đơn giản, sai lệch hệ thống; Variance cao: mô hình quá nhạy với dữ liệu huấn luyện",
    ["Bias cao: mô hình quá nhạy với nhiễu; Variance cao: mô hình quá đơn giản", "Cả hai đều cho biết mô hình hoạt động tốt trên dữ liệu mới", "Bias là sai số trên tập kiểm tra; Variance là sai số trên tập huấn luyện"],
    "Bias là sai số do mô hình quá đơn giản không nắm được quy luật (Underfitting). Variance là mức độ mô hình thay đổi khi dữ liệu huấn luyện thay đổi; Variance cao thường đi cùng Overfitting.", 1, 'E'))

put(3, N('e3-m3-31', "Tại mỗi nút, Decision Tree chọn câu hỏi để chia dữ liệu nhằm mục đích gì?",
    "Làm cho các nhóm mẫu sau khi chia thuần nhất hơn về nhãn",
    ["Làm cho hai nhánh có số mẫu bằng nhau", "Làm cho khoảng cách giữa các điểm trong cùng nhánh lớn nhất", "Giảm số feature bằng cách gộp các feature lại với nhau"],
    "Decision Tree thử các feature và ngưỡng chia rồi chọn cách cho các nhóm con có nhãn thuần nhất hơn (ví dụ dùng Gini hoặc Entropy để đo độ lẫn lộn). Lặp lại quá trình này để xây thành cây.", 1, 'M'))
put(3, N('e3-m3-35', "Semi-supervised Learning là gì?",
    "Học từ một lượng nhỏ dữ liệu có nhãn kết hợp với lượng lớn dữ liệu chưa có nhãn",
    ["Học chỉ từ dữ liệu chưa có nhãn để tìm cấu trúc ẩn", "Học từ phần thưởng và hình phạt khi tương tác với môi trường", "Học chỉ từ dữ liệu có nhãn đầy đủ cho từng mẫu"],
    "Gán nhãn dữ liệu thường tốn kém, nên Semi-supervised Learning tận dụng cả ít dữ liệu có nhãn lẫn nhiều dữ liệu chưa nhãn. Ví dụ: chỉ có vài trăm ảnh X-quang đã gán nhãn nhưng có hàng chục nghìn ảnh chưa gán nhãn.", 1, 'M'))
put(3, N('e3-m3-24', "Attention Mechanism (cơ chế chú ý) có mục đích gì?",
    "Cho mô hình tập trung vào các phần quan trọng của đầu vào khi xử lý từng phần tử",
    ["Giảm số chiều của dữ liệu bằng cách giữ lại các thành phần chính", "Nhớ thông tin bằng Hidden State truyền qua từng bước thời gian", "Chuẩn hóa đầu ra của mỗi layer theo từng mini-batch"],
    "Attention gán trọng số cao hơn cho những phần đầu vào liên quan nhất. Ví dụ khi dịch một từ, mô hình chú ý tới các từ liên quan trong câu. Transformer dựa chủ yếu trên cơ chế này.", 1, 'A'))

put(4, N('e4-m3-31', "Naive Bayes tính điểm cho mỗi lớp của một email như thế nào?",
    "Nhân xác suất của lớp với xác suất từng từ trong lớp đó, giả định các từ độc lập với nhau",
    ["Tìm $K$ email gần nhất rồi bỏ phiếu theo nhãn của chúng", "Tìm đường thẳng tách email spam khỏi email thường", "Chia email thành các nhóm quanh những tâm cụm"],
    "Gọi là \"naive\" (ngây thơ) vì giả định các feature độc lập có điều kiện với nhau khi đã biết lớp, nên chỉ cần nhân các xác suất riêng lẻ. Giả định này không hoàn toàn đúng nhưng giúp thuật toán nhanh và hoạt động tốt với phân loại văn bản.", 2, 'M'))
put(4, N('e4-m3-17', "Một Decision Tree gồm những thành phần chính nào?",
    "Nút gốc, các nút quyết định (rẽ nhánh) và nút lá chứa kết quả",
    ["Input Layer, các Hidden Layer và Output Layer", "Encoder, bottleneck và Decoder", "Các tâm cụm và những điểm dữ liệu thuộc từng cụm"],
    "Nút gốc là câu hỏi đầu tiên trên một feature, các nút quyết định tiếp tục chia nhánh, còn nút lá cho ra dự đoán. Đừng nhầm với các layer của mạng neuron hay các cụm của K-means.", 1, 'M'))
put(4, N('e4-m3-05', "Khi dùng K-means, người dùng phải chọn trước điều gì?",
    "Số cụm $K$ muốn chia dữ liệu thành",
    ["Nhãn đúng của từng điểm dữ liệu huấn luyện", "Số Hidden Layer của một mạng neuron", "Độ sâu tối đa của cây quyết định"],
    "K-means là Unsupervised Learning nên không cần nhãn, nhưng cần chọn trước số cụm $K$ (thường thử nhiều giá trị $K$). Số Hidden Layer và độ sâu cây là tham số của thuật toán khác.", 1, 'M'))
put(4, N('e4-m3-11', "Khi tăng độ phức tạp của mô hình, Bias, Variance và Overfitting/Underfitting thường liên hệ với nhau thế nào?",
    "Bias giảm nhưng Variance tăng; mô hình quá đơn giản dễ Underfitting, quá phức tạp dễ Overfitting",
    ["Cả Bias và Variance đều giảm nên mô hình càng phức tạp càng tốt", "Bias tăng và Variance giảm nên mô hình phức tạp dễ Underfitting", "Bias và Variance không liên quan tới Overfitting hay Underfitting"],
    "Đây là Bias–Variance Trade-off. Mô hình đơn giản có Bias cao, Variance thấp (Underfitting). Mô hình rất phức tạp có Bias thấp, Variance cao (Overfitting). Cần chọn mức phức tạp cân bằng giữa hai điều này.", 2, 'E'))
put(4, N('e4-m3-20', "Fully Connected (Dense) Layer là gì?",
    "Lớp mà mỗi neuron được nối với tất cả neuron của lớp liền trước",
    ["Lớp dùng Kernel trượt trên ảnh để trích xuất đặc trưng cục bộ", "Lớp chuẩn hóa đầu ra theo từng mini-batch", "Lớp tắt ngẫu nhiên một phần neuron khi huấn luyện"],
    "Trong Fully Connected (Dense) Layer, mỗi neuron nhận đầu vào từ mọi neuron của lớp trước qua các weight riêng. MLP gồm các lớp kiểu này. Ba phương án còn lại lần lượt là lớp Convolution, Batch Normalization và Dropout.", 1, 'N'))
put(4, N('e4-m3-21', "Backpropagation khác Optimizer (như SGD, Adam) ở điểm nào?",
    "Backpropagation tính Gradient của Loss theo từng weight; Optimizer dùng Gradient đó để cập nhật weight",
    ["Backpropagation cập nhật weight; Optimizer tính Gradient của Loss", "Backpropagation tính dự đoán của mạng; Optimizer tính giá trị Loss", "Hai khái niệm này giống nhau, chỉ khác tên gọi"],
    "Một vòng huấn luyện gồm: Forward Propagation, tính Loss, Backpropagation (tính Gradient) và Optimizer (cập nhật weight). Backpropagation chỉ cung cấp Gradient, còn việc dùng Gradient để đổi weight là nhiệm vụ của Optimizer.", 2, 'L'))

# ======================= clearly weak distractors =======================
put(1, N('e1-m3-16', "Một nhóm muốn làm ứng dụng nhận diện hóa đơn bằng ảnh. Cách tiếp cận nào phù hợp với tư duy MVP (Minimum Viable Product)?",
    "Làm bản đơn giản cho một loại hóa đơn phổ biến, cho người dùng thật thử và thu phản hồi để cải tiến",
    ["Chờ mô hình đạt Accuracy 100% trên tập huấn luyện rồi mới cho người dùng thử", "Xây dựng đầy đủ tính năng cho nhiều loại hóa đơn trước khi cho người dùng thử", "Chọn mô hình phức tạp nhất hiện có rồi mới tìm bài toán phù hợp với nó"],
    "MVP là phiên bản tối thiểu nhưng đủ dùng để kiểm chứng giá trị với người dùng thật. Bắt đầu nhỏ, đo chất lượng trên dữ liệu thật rồi mở rộng dần theo phản hồi.", 1, 'P'))
put(2, N('e2-m3-18', "Phát biểu nào mô tả đúng một neuron trong mạng Perceptron nhiều lớp (MLP)?",
    "Neuron tính tổng có trọng số cộng bias rồi qua activation; weights và bias được học",
    ["Bias là siêu tham số do người dùng đặt trước khi huấn luyện, còn weights được học", "Output layer không có weights, chỉ chuyển kết quả của Hidden layer ra ngoài", "Input layer chứa các weights được học, còn Hidden layer chỉ lưu lại dữ liệu đầu vào"],
    "Mỗi neuron tính $z=\\sum_i w_i x_i + b$ rồi áp dụng hàm kích hoạt $a=f(z)$. Weights điều chỉnh độ mạnh của từng đầu vào, bias dịch ngưỡng kích hoạt; cả hai được cập nhật bằng Gradient Descent.", 1, 'N'))
put(3, N('e3-m3-29', "Vì sao chất lượng dữ liệu quan trọng với một sản phẩm AI?",
    "Mô hình học từ dữ liệu nên dữ liệu sai hoặc thiên lệch làm mô hình kém",
    ["Thuật toán đủ mạnh thường tự sửa được phần lớn lỗi trong dữ liệu", "Số lượng dữ liệu quan trọng hơn chất lượng miễn là có nhiều mẫu", "Chất lượng dữ liệu chủ yếu ảnh hưởng tới tốc độ huấn luyện hơn độ chính xác"],
    "Câu nói quen thuộc: \"garbage in, garbage out\". Dữ liệu thiếu, nhiễu, gán nhãn sai hoặc không đại diện sẽ làm mô hình học sai, dù thuật toán có tốt đến đâu.", 1, 'P'))
put(4, N('e4-m3-07', "Machine Learning khác lập trình truyền thống ở điểm cơ bản nào?",
    "Mô hình học quy luật từ dữ liệu, không cần viết sẵn từng quy tắc",
    ["Lập trình truyền thống học quy luật từ dữ liệu, còn Machine Learning dùng quy tắc có sẵn", "Machine Learning cho kết quả chính xác hơn lập trình truyền thống ở các bài toán đơn giản", "Hai cách chỉ khác nhau ở ngôn ngữ lập trình được sử dụng"],
    "Trong lập trình truyền thống, con người viết quy tắc để biến đầu vào thành đầu ra. Trong Machine Learning, ta đưa dữ liệu (và đáp án) cho thuật toán để nó tự tìm ra quy luật.", 1, 'F'))
put(1, N('e1-m4-05', "Explainability (khả năng giải thích) của một hệ thống AI có nghĩa là gì?",
    "Có thể giải thích vì sao mô hình đưa ra một dự đoán cụ thể để con người hiểu và kiểm tra",
    ["Mô hình bảo vệ thông tin cá nhân của người dùng trong suốt quá trình sử dụng", "Mô hình đạt độ chính xác cao trên tập test", "Mô hình cho kết quả công bằng giữa các nhóm người dùng"],
    "Explainability giúp người dùng và người kiểm tra hiểu lý do của quyết định (ví dụ yếu tố nào ảnh hưởng nhất đến một dự đoán), từ đó phát hiện sai sót, bias và xây dựng niềm tin.", 1, 'ETH', 'Đạo đức: Explainability'))

# ======================= Module 2 : coding =======================
def T(args, expected, hidden=False):
    d = {'args': args, 'expected': expected}
    if hidden: d['hidden'] = True
    return d

CODING_FINAL = {
 'e1-m2-02': coding('e1-m2-02', 'Đếm số lần xuất hiện của từng từ',
   "Viết hàm `word_freq(text)` nhận một chuỗi và trả về `dict` cho biết mỗi từ xuất hiện bao nhiêu lần. Các từ được tách bằng khoảng trắng; chữ hoa và chữ thường được xem là khác nhau.",
   'word_freq', "def word_freq(text):\n    pass",
   [{'input': "word_freq('di hoc di choi')", 'output': "{'di': 2, 'hoc': 1, 'choi': 1}"}],
   [T(['di hoc di choi'], {'di': 2, 'hoc': 1, 'choi': 1}), T([''], {}), T(['a a a'], {'a': 3}), T(['xin chao'], {'xin': 1, 'chao': 1}),
    T(['Ai ai AI'], {'Ai': 1, 'ai': 1, 'AI': 1}, True), T(['  a   b a '], {'a': 2, 'b': 1}, True)],
   "def word_freq(text):\n    freq = {}\n    for w in text.split():\n        freq[w] = freq.get(w, 0) + 1\n    return freq",
   "`text.split()` tách chuỗi thành các từ và tự bỏ khoảng trắng thừa. Với mỗi từ, `freq.get(w, 0)` lấy số lần đã đếm (mặc định 0) rồi cộng thêm 1.",
   requirements=["Chuỗi rỗng trả về `{}`.", "Không cần xử lý dấu câu."], level='nhận biết', topic='Python: dict đếm'),
 'e2-m2-01': coding('e2-m2-01', 'Kiểm tra chuỗi đối xứng',
   "Viết hàm `is_palindrome(s)` trả về `True` nếu chuỗi `s` đọc xuôi và đọc ngược giống hệt nhau, ngược lại trả về `False`. Chữ hoa và chữ thường được xem là khác nhau.",
   'is_palindrome', "def is_palindrome(s):\n    pass",
   [{'input': "is_palindrome('level')", 'output': 'True'}],
   [T(['abcba'], True), T(['abca'], False), T([''], True), T(['a'], True), T(['noon'], True, True), T(['Aba'], False, True), T(['ab'], False, True)],
   "def is_palindrome(s):\n    reversed_s = \"\"\n    for ch in s:\n        reversed_s = ch + reversed_s\n    return s == reversed_s",
   "Duyệt từng ký tự và đặt nó vào đầu chuỗi mới `reversed_s` để thu được chuỗi đảo ngược. Chuỗi đối xứng khi chuỗi đảo ngược bằng chuỗi ban đầu.",
   requirements=["Chuỗi rỗng và chuỗi một ký tự là chuỗi đối xứng."], level='nhận biết', topic='Python: chuỗi + vòng lặp'),
 'e4-m2-01': coding('e4-m2-01', 'Che email học sinh',
   "Để bảo vệ dữ liệu cá nhân, hãy viết hàm `mask_email(email)` che địa chỉ email: giữ nguyên ký tự đầu tiên của phần trước `@`, thay các ký tự còn lại của phần trước `@` bằng `*`, và giữ nguyên `@` cùng tên miền.",
   'mask_email', "def mask_email(email):\n    pass",
   [{'input': "mask_email('minh@school.edu')", 'output': "'m***@school.edu'"}],
   [T(['minh@school.edu'], 'm***@school.edu'), T(['an@gmail.com'], 'a*@gmail.com'), T(['ab@x.vn'], 'a*@x.vn'), T(['hocsinh@mail.com'], 'h******@mail.com'),
    T(['abc@d.com'], 'a**@d.com', True), T(['lan@abc.io'], 'l**@abc.io', True)],
   "def mask_email(email):\n    local, domain = email.split(\"@\")\n    return local[0] + \"*\" * (len(local) - 1) + \"@\" + domain",
   "`email.split(\"@\")` tách email thành phần trước và sau `@`. Giữ ký tự đầu `local[0]`, nhân chuỗi `\"*\"` với số ký tự còn lại `len(local) - 1`, rồi ghép lại với `@` và tên miền.",
   requirements=["Phần trước `@` luôn có ít nhất 2 ký tự.", "Phần tên miền giữ nguyên."], level='nhận biết', topic='Python: chuỗi'),
 'e4-m2-02': coding('e4-m2-02', 'Trung bình các số đo hợp lệ',
   "Một cảm biến gửi các số đo nhiệt độ; số đo bị lỗi được ghi là số âm. Viết hàm `average_valid(readings)` nhận danh sách số đo và trả về trung bình của các số đo không âm (từ 0 trở lên). Nếu không có số đo hợp lệ nào thì trả về `0`.",
   'average_valid', "def average_valid(readings):\n    pass",
   [{'input': 'average_valid([20, 22, 24])', 'output': '22.0'}],
   [T([[20, 22, 24]], 22.0), T([[-1, 30, 10]], 20.0), T([[-5, -1]], 0), T([[]], 0), T([[0, 4]], 2.0),
    T([[10]], 10.0, True), T([[-3, 6, 8, -1, 10]], 8.0, True)],
   "def average_valid(readings):\n    total = 0\n    count = 0\n    for r in readings:\n        if r >= 0:\n            total += r\n            count += 1\n    if count == 0:\n        return 0\n    return total / count",
   "Dùng `total` để cộng các số đo hợp lệ và `count` để đếm chúng. Chỉ cộng khi `r >= 0`. Nếu `count` bằng 0 thì trả về 0 để tránh chia cho 0; ngược lại trung bình là `total / count`.",
   requirements=["Số 0 được tính là hợp lệ.", "Không có số đo hợp lệ trả về `0`."], level='nhận biết', topic='Python: for + if'),
 'e3-m2-04': coding('e3-m2-04', 'Trung bình các giao dịch vượt hạn mức',
   "Cho `amounts` là mảng NumPy 1 chiều chứa số tiền các giao dịch và một hạn mức `limit`. Viết hàm `mean_above(amounts, limit)` trả về trung bình của các giao dịch **lớn hơn** `limit`. Nếu không có giao dịch nào vượt hạn mức thì trả về `0.0`.",
   'mean_above', "import numpy as np\n\ndef mean_above(amounts, limit):\n    pass",
   [{'input': 'mean_above(np.array([100, 250, 400, 50]), 200)', 'output': '325.0'}],
   [T([{'$ndarray': [100, 250, 400, 50]}, 200], 325.0), T([{'$ndarray': [10, 20]}, 100], 0.0), T([{'$ndarray': [5, 6, 7]}, 5], 6.5), T([{'$ndarray': [300]}, 100], 300.0),
    T([{'$ndarray': [-50, 120, 80]}, 100], 120.0, True), T([{'$ndarray': [100, 100]}, 100], 0.0, True)],
   "import numpy as np\n\ndef mean_above(amounts, limit):\n    big = amounts[amounts > limit]\n    if big.size == 0:\n        return 0.0\n    return float(big.mean())",
   "`amounts > limit` tạo mặt nạ boolean; `amounts[mask]` chỉ giữ các giao dịch vượt hạn mức. Nếu mảng kết quả rỗng thì trả về `0.0`, ngược lại dùng `.mean()` để tính trung bình.",
   requirements=["So sánh **lớn hơn** (không bao gồm bằng `limit`).", "Dùng boolean mask của NumPy."], level='hiểu', topic='NumPy: boolean mask'),
 'e4-m2-05': coding('e4-m2-05', 'Vùng có sản lượng trung bình cao nhất (Pandas)',
   "Bảng dữ liệu `df` (DataFrame) gồm hai cột: `vung` (tên vùng) và `san_luong` (sản lượng lúa của từng thửa ruộng, có thể thiếu giá trị `NaN`). Viết hàm `top_region(df)` trả về tên vùng có sản lượng trung bình cao nhất. Giá trị thiếu không được tính khi tính trung bình, và dữ liệu không có hai vùng cùng đạt trung bình cao nhất.",
   'top_region', "import pandas as pd\n\ndef top_region(df):\n    pass",
   [{'input': "df = pd.DataFrame({'vung': ['A', 'A', 'B'], 'san_luong': [4, 6, 9]})\ntop_region(df)", 'output': "'B'"}],
   [T([{'$dataframe': [{'vung': 'A', 'san_luong': 4}, {'vung': 'A', 'san_luong': 6}, {'vung': 'B', 'san_luong': 8}, {'vung': 'B', 'san_luong': 10}]}], 'B'),
    T([{'$dataframe': [{'vung': 'A', 'san_luong': 3}, {'vung': 'A', 'san_luong': None}, {'vung': 'A', 'san_luong': 7}, {'vung': 'B', 'san_luong': 4}, {'vung': 'B', 'san_luong': 4}]}], 'A'),
    T([{'$dataframe': [{'vung': 'X', 'san_luong': 1}]}], 'X'),
    T([{'$dataframe': [{'vung': 'C', 'san_luong': 10}, {'vung': 'C', 'san_luong': None}, {'vung': 'D', 'san_luong': 9}, {'vung': 'D', 'san_luong': 9}, {'vung': 'D', 'san_luong': 9}]}], 'C'),
    T([{'$dataframe': [{'vung': 'Bắc', 'san_luong': 50}, {'vung': 'Nam', 'san_luong': None}, {'vung': 'Nam', 'san_luong': 70}, {'vung': 'Bắc', 'san_luong': 60}]}], 'Nam', True),
    T([{'$dataframe': [{'vung': 'T', 'san_luong': 5}, {'vung': 'U', 'san_luong': 6}, {'vung': 'V', 'san_luong': 2}, {'vung': 'V', 'san_luong': 3}]}], 'U', True)],
   "import pandas as pd\n\ndef top_region(df):\n    means = df.groupby('vung')['san_luong'].mean()\n    return means.idxmax()",
   "`groupby('vung')['san_luong'].mean()` tính trung bình theo từng vùng và tự bỏ qua giá trị `NaN`. `idxmax()` trả về nhãn (tên vùng) có giá trị trung bình lớn nhất.",
   requirements=["Dùng `groupby` và `mean`.", "Giá trị thiếu không được tính vào trung bình."], level='hiểu', topic='Pandas: groupby'),
}

# e1-m2-01: only the reference solution / explanation are rewritten in plain loop style (tests unchanged)
REFPATCH = {
 'e1-m2-01': ("def normalize_name(name):\n    words = name.split()\n    result = []\n    for w in words:\n        result.append(w.capitalize())\n    return \" \".join(result)",
              "`name.split()` bỏ khoảng trắng thừa và tách thành từ. Duyệt từng từ, dùng `capitalize()` để viết hoa chữ cái đầu và viết thường các chữ còn lại, rồi `\" \".join(...)` ghép lại bằng đúng một khoảng trắng."),
}

# ---- length balance for the items written in this pass (meaning unchanged) ----
LEN_FIX = {
 'e1-m3-19': ("Gradient truyền ngược về các layer đầu rất nhỏ nên các layer này học rất chậm", ["Gradient trở nên quá lớn khiến weight cập nhật quá mạnh và Loss tăng vọt hoặc thành NaN", "Mô hình đạt Loss rất thấp trên tập huấn luyện nhưng lại cao trên tập kiểm tra", None]),
 'e1-m3-05': ("Gán nhãn cho điểm mới theo các điểm huấn luyện gần nó nhất", ["Tìm một đường thẳng để tách các lớp dữ liệu có nhãn", "Gom dữ liệu thành các cụm quanh những tâm cụm cho trước", "Học bộ trọng số bằng Gradient Descent qua nhiều epoch huấn luyện"]),
 'e1-m3-03': ("Unsupervised Learning: gom dữ liệu thành $K$ cụm quanh các tâm cụm", None),
 'e1-m3-35': ("Đi qua chuỗi câu hỏi Có/Không trên feature từ nút gốc xuống nút lá", [None, "Nhân feature với weight rồi đưa kết quả qua hàm Sigmoid để lấy xác suất", None]),
 'e1-m3-16': ("Làm bản đơn giản cho một loại hóa đơn phổ biến, cho người dùng thật thử và thu phản hồi", ["Chờ mô hình đạt Accuracy 100% trên tập huấn luyện rồi mới cho bất kỳ người dùng nào thử", "Xây dựng đầy đủ tính năng cho nhiều loại hóa đơn khác nhau trước khi cho người dùng thử", "Chọn mô hình phức tạp nhất hiện có rồi mới đi tìm bài toán phù hợp với mô hình đó"]),
 'e1-m4-05': ("Giải thích được vì sao mô hình đưa ra một dự đoán cụ thể để con người kiểm tra", [None, "Mô hình đạt độ chính xác cao trên tập test và các tập dữ liệu mới", None]),
 'e2-m3-01': ("Hệ thống dùng quy tắc có sẵn; Machine Learning tự học quy luật từ dữ liệu ví dụ", None),
 'e2-m3-34': ("Kết quả dự đoán cuối cùng cho các mẫu đi tới nút đó", None),
 'e2-m3-41': ("Bias cao: mô hình quá đơn giản; Variance cao: mô hình quá nhạy với dữ liệu huấn luyện", ["Bias cao: mô hình quá nhạy với nhiễu; Variance cao: mô hình quá đơn giản, sai lệch hệ thống", None, None]),
 'e3-m3-38': ("Giúp RNN ghi nhớ thông tin trong chuỗi dài hơn", None),
 'e3-m3-35': ("Học từ ít dữ liệu có nhãn cùng nhiều dữ liệu chưa có nhãn", ["Học chỉ từ dữ liệu chưa có nhãn nhằm tìm ra cấu trúc ẩn của dữ liệu", None, None]),
 'e3-m3-24': ("Cho mô hình tập trung vào các phần quan trọng của đầu vào", None),
 'e4-m1-11': ("Tính $P(A\\mid B)$ từ $P(B\\mid A)$, tức cập nhật xác suất khi có bằng chứng mới", ["Tính xác suất hai biến cố độc lập cùng xảy ra bằng cách nhân hai xác suất", "Đo mức độ phân tán của các giá trị quanh giá trị trung bình của dữ liệu", "Tính xác suất của biến cố đối bằng cách lấy $1$ trừ xác suất của biến cố đó"]),
 'e4-m3-34': ("Phân loại: tìm ranh giới tách các lớp với margin lớn nhất", ["Gom dữ liệu chưa có nhãn thành các cụm giống nhau về đặc điểm", "Giảm số chiều của dữ liệu để dễ trực quan hóa trên biểu đồ", "Sinh ra dữ liệu mới giống với dữ liệu đã dùng để huấn luyện"]),
 'e4-m3-40': ("Một optimizer dùng Gradient để cập nhật weight nhằm giảm Loss", ["Một hàm kích hoạt đưa đầu ra của neuron về khoảng $(0, 1)$ trong mạng", None, None]),
 'e4-m3-31': ("Nhân xác suất lớp với xác suất từng từ, giả định các từ độc lập nhau", ["Tìm $K$ email gần nhất với email đó rồi bỏ phiếu theo nhãn của chúng", "Tìm một đường thẳng tách email spam khỏi email thường rồi xét phía nằm", "Chia email thành các nhóm quanh những tâm cụm mà không cần dùng nhãn"]),
 'e4-m3-17': ("Nút gốc, các nút quyết định và nút lá chứa kết quả", ["Input Layer, các Hidden Layer và Output Layer của mạng neuron", None, None]),
 'e4-m3-11': ("Bias giảm nhưng Variance tăng; đơn giản dễ Underfitting, phức tạp dễ Overfitting", ["Cả Bias và Variance đều giảm, nên mô hình càng phức tạp thì càng tốt hơn", "Bias tăng và Variance giảm, nên mô hình phức tạp sẽ dễ bị Underfitting", "Bias và Variance không liên quan gì tới Overfitting hay Underfitting"]),
 'e4-m3-20': ("Lớp mà mỗi neuron nối với mọi neuron của lớp liền trước", None),
 'e4-m3-21': ("Backpropagation tính Gradient của Loss; Optimizer dùng Gradient đó để cập nhật weight", ["Backpropagation cập nhật weight dựa trên Loss; Optimizer tính Gradient của Loss theo từng weight", "Backpropagation tính dự đoán của mạng từ input đến output; Optimizer tính giá trị Loss", "Hai khái niệm này giống nhau, chỉ khác tên gọi trong các thư viện khác nhau"]),
}
for _qid, (_ok, _bad) in LEN_FIX.items():
    _q = F[int(_qid[1])][_qid]
    _q['correct'] = _ok
    if _bad:
        _q['wrong'] = [((b if b else _q['wrong'][i][0]), _q['wrong'][i][1]) for i, b in enumerate(_bad)]
