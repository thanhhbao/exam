from lib import mcq, verify_mcq

M4_NEW = []

# 1 kiến trúc dữ liệu (NB)
M4_NEW.append(mcq(
    'e3-m4-01',
    r"Một phòng khám muốn xây dựng chatbot đặt lịch. Nhóm vẽ luồng dữ liệu: nguồn dữ liệu → làm sạch và gán nhãn → lưu trữ và phân quyền → huấn luyện và đánh giá → triển khai. Thành phần nào còn thiếu để vòng đời dữ liệu hoàn chỉnh?",
    r"Giám sát sau triển khai (monitoring) để theo dõi chất lượng liên tục",
    [(r"Một bước xóa toàn bộ dữ liệu huấn luyện ngay sau khi triển khai xong để tiết kiệm chi phí lưu trữ", r"Xóa hết dữ liệu không giúp theo dõi chất lượng; hệ thống cần dữ liệu và chỉ số để cải tiến liên tục."),
     (r"Bước thu thập thêm dữ liệu từ các phòng khám khác trước khi làm sạch", r"Đây chỉ là mở rộng nguồn dữ liệu đầu vào, không phải khâu còn thiếu ở cuối vòng đời."),
     (r"Bước thiết kế lại giao diện chatbot sau mỗi lần đánh giá", r"Giao diện là một phần sản phẩm, không phải thành phần của kiến trúc dữ liệu.")],
    r"Sau khi triển khai, mô hình gặp dữ liệu thực tế luôn thay đổi nên cần giám sát chỉ số và chất lượng liên tục, đồng thời phản hồi lại cho khâu dữ liệu và huấn luyện.",
    'nhận biết', 'Logic: Kiến trúc dữ liệu cho dự án AI'))

# 2 chọn bài toán (HI)
M4_NEW.append(mcq(
    'e3-m4-02',
    r"Công ty bảo hiểm muốn dùng AI để trả lời câu hỏi 'Hợp đồng của tôi hết hạn ngày nào?'. Thông tin này nằm sẵn trong hệ thống, có định dạng cố định. Hướng tiếp cận hợp lý nhất là gì?",
    r"Tra cứu trực tiếp từ cơ sở dữ liệu bằng quy tắc đơn giản",
    [(r"Huấn luyện mô hình Deep Learning dự đoán ngày hết hạn từ lịch sử hội thoại của khách hàng", r"Dự đoán thứ đã có đáp án chính xác trong hệ thống vừa tốn kém vừa có nguy cơ sai."),
     (r"Thu thập thêm hàng chục nghìn hội thoại để fine-tune mô hình ngôn ngữ trước", r"Chưa cần dữ liệu lớn khi bài toán chỉ là truy xuất một trường dữ liệu có sẵn."),
     (r"Dùng mô hình phân cụm (clustering) để nhóm các hợp đồng theo ngày hết hạn", r"Phân cụm là học không giám sát để khám phá nhóm, không dùng để truy xuất giá trị chính xác.")],
    r"Khi quy tắc rõ ràng và dữ liệu có sẵn, giải pháp đơn giản vừa chính xác, rẻ, vừa dễ kiểm soát hơn ML. ML chỉ đáng dùng khi quy luật khó mô tả bằng quy tắc.",
    'hiểu', 'Logic: Xác định bài toán phù hợp với AI'))

# 3 chỉ số (VD)
M4_NEW.append(mcq(
    'e3-m4-03',
    r"Mục tiêu kinh doanh của chatbot khách hàng bảo hiểm là giảm tải cho tổng đài mà vẫn đảm bảo thông tin đúng. Báo cáo tuần này: số tin nhắn xử lý tăng 40%, thời gian phản hồi giảm còn 2 giây, nhưng 30% khách hàng phải gọi lại tổng đài sau khi chat. Kết luận hợp lý nhất là gì?",
    r"Số tin nhắn và tốc độ phản hồi chưa phản ánh mục tiêu; cần theo dõi tỉ lệ giải quyết xong không cần nhân viên và độ chính xác thông tin",
    [(r"Chatbot đạt mục tiêu vì lượng tin nhắn xử lý tăng mạnh và phản hồi rất nhanh", r"Số lượng và tốc độ là chỉ số bề mặt; việc 30% khách phải gọi lại cho thấy vấn đề chưa được giải quyết."),
     (r"Chỉ cần theo dõi thêm thời gian phản hồi, giảm xuống dưới 1 giây là đủ", r"Nhanh hơn không làm tăng tỉ lệ giải quyết xong hay độ chính xác của câu trả lời."),
     (r"Chọn chỉ số trung bình số tin nhắn mỗi cuộc hội thoại, càng nhiều càng tốt", r"Hội thoại dài có thể là dấu hiệu khách không được giải quyết, nên không thể coi là càng nhiều càng tốt.")],
    r"Chỉ số phải gắn với mục tiêu: giảm tải tổng đài thì đo tỉ lệ giải quyết không cần nhân viên, cộng với độ chính xác thông tin. Các chỉ số về khối lượng và tốc độ dễ gây hiểu nhầm.",
    'vận dụng', 'Logic: Chỉ số đánh giá chatbot'))

# 4 data privacy (HI)
M4_NEW.append(mcq(
    'e3-m4-04',
    r"Nhóm muốn dùng hội thoại thật giữa bệnh nhân và lễ tân để cải thiện chatbot. Hội thoại chứa họ tên, số điện thoại, tình trạng bệnh. Cách làm phù hợp nhất về bảo vệ dữ liệu là gì?",
    r"Tối thiểu hóa, ẩn danh thông tin định danh và xin sự đồng ý của bệnh nhân",
    [(r"Dùng nguyên văn toàn bộ hội thoại vì dữ liệu càng đầy đủ thì mô hình càng tốt", r"Thu thập dư thừa thông tin cá nhân vi phạm nguyên tắc tối thiểu hóa dữ liệu."),
     (r"Chỉ đổi tên tệp dữ liệu và chia sẻ rộng rãi trong nhóm để làm việc nhanh hơn", r"Đổi tên tệp không ẩn danh nội dung và việc chia sẻ rộng làm tăng rủi ro lộ dữ liệu."),
     (r"Dữ liệu đã nằm trong hệ thống bệnh viện nên có thể dùng cho mọi mục đích mà không cần hỏi lại bệnh nhân", r"Dữ liệu y tế chỉ nên dùng đúng mục đích đã được thông báo và đồng ý.")],
    r"Tối thiểu hóa dữ liệu, ẩn danh và sự đồng ý là các nguyên tắc cốt lõi khi xử lý dữ liệu sức khỏe nhạy cảm.",
    'hiểu', 'Đạo đức: Data Privacy dữ liệu y tế'))

# 5 explainability (NB)
M4_NEW.append(mcq(
    'e3-m4-05',
    r"Một nhân viên tư vấn bảo hiểm thắc mắc vì sao chatbot lại từ chối trả lời một câu hỏi về quyền lợi. Để hệ thống minh bạch và dễ giải thích, điều nào nên được thiết kế?",
    r"Hiển thị nguồn thông tin và báo rõ khi mức độ chắc chắn thấp",
    [(r"Ẩn mọi chi tiết xử lý để người dùng không bị rối", r"Giấu cách hệ thống hoạt động làm giảm niềm tin và khó kiểm tra."),
     (r"Luôn trả lời bằng giọng điệu tự tin để khách hàng yên tâm", r"Giọng điệu tự tin khi chưa chắc chắn dễ khiến người dùng tin vào thông tin sai."),
     (r"Chỉ công bố độ chính xác trung bình toàn hệ thống trong báo cáo định kỳ hằng năm", r"Một con số trung bình không giải thích được từng câu trả lời cụ thể.")],
    r"Explainability và transparency yêu cầu người dùng biết câu trả lời dựa vào đâu và khi nào hệ thống không chắc chắn để họ kiểm tra lại.",
    'nhận biết', 'Đạo đức: Explainability, Transparency'))

# 6 human-in-the-loop (HI)
M4_NEW.append(mcq(
    'e3-m4-06',
    r"Một bệnh nhân nhắn cho chatbot phòng khám: 'Tôi đau thắt ngực lan ra tay trái và khó thở từ 20 phút nay'. Cách xử lý đúng đắn nhất là gì?",
    r"Khuyên gọi cấp cứu và chuyển ngay cho nhân viên y tế trực",
    [(r"Gửi bài viết tổng quan về các nguyên nhân đau ngực và đề nghị đặt lịch khám vào tuần sau", r"Triệu chứng này có thể là cấp cứu; trì hoãn để chatbot trả lời chung chung là nguy hiểm."),
     (r"Để chatbot đưa ra chẩn đoán và hướng dẫn thuốc phù hợp dựa trên các câu hỏi bổ sung", r"Chẩn đoán và kê đơn thuộc về người có chuyên môn, chatbot không nên tự quyết định."),
     (r"Đưa bệnh nhân vào hàng đợi chung và trả lời theo thứ tự tin nhắn đến", r"Hàng đợi thông thường làm chậm xử lý trường hợp cần can thiệp ngay.")],
    r"Với tình huống rủi ro cao như triệu chứng khẩn cấp, cần human-in-the-loop: chatbot chỉ phát hiện và chuyển ngay cho người có chuyên môn.",
    'hiểu', 'Đạo đức: Human-in-the-loop'))

# 7 trung thực (NB)
M4_NEW.append(mcq(
    'e3-m4-07',
    r"Mô hình phân loại yêu cầu bảo hiểm đạt độ chính xác 95% trên tập demo do nhóm tự chuẩn bị, nhưng chưa được kiểm tra trên dữ liệu thật. Khi báo cáo cho ban lãnh đạo, cách trình bày trung thực nhất là gì?",
    r"Nêu rõ 95% chỉ trên tập demo, chưa kiểm chứng trên dữ liệu thật",
    [(r"Báo cáo 95% là kết quả của hệ thống để lãnh đạo có thể ra quyết định nhanh hơn", r"Trình bày như kết quả thực tế là gây hiểu nhầm về mức độ sẵn sàng."),
     (r"Chờ đến khi kết quả trên dữ liệu thật đạt 95% rồi mới báo cáo bất kỳ điều gì", r"Che giấu tiến độ khiến lãnh đạo không nắm được tình hình và không hỗ trợ kịp thời."),
     (r"Chỉ trình bày các ví dụ chạy tốt nhất để làm nổi bật tiềm năng của mô hình", r"Chọn lọc ví dụ đẹp là thiên lệch thông tin, không phản ánh trung thực hiệu năng.")],
    r"Trung thực nghĩa là nói đúng phạm vi và giới hạn của kết quả, đồng thời nêu việc cần làm tiếp để lãnh đạo quyết định dựa trên thông tin đúng.",
    'nhận biết', 'Hành vi: Trung thực trong báo cáo kết quả'))

# 8 học từ sai sót (VD)
M4_NEW.append(mcq(
    'e3-m4-08',
    r"Chatbot vừa cung cấp sai mức đồng chi trả bảo hiểm cho một khách hàng, gây khiếu nại. Trong buổi họp rút kinh nghiệm, trưởng nhóm nên làm gì?",
    r"Truy vết nguyên nhân gốc và cải tiến quy trình",
    [(r"Xác định người phụ trách dữ liệu và xử lý kỷ luật để làm gương cho cả nhóm", r"Đổ lỗi cho cá nhân khiến mọi người giấu sai sót và không giải quyết nguyên nhân hệ thống."),
     (r"Sửa riêng câu trả lời sai đó và coi như vấn đề đã xong", r"Chỉ vá lỗi bề mặt thì nguyên nhân gốc vẫn còn và lỗi tương tự sẽ tái diễn."),
     (r"Giữ nội bộ nhóm và không ghi lại để tránh ảnh hưởng uy tín dự án", r"Che giấu làm mất cơ hội học hỏi và có thể làm trầm trọng thêm rủi ro với khách hàng.")],
    r"Văn hóa học hỏi từ sai sót là phân tích nguyên nhân gốc không đổ lỗi, sau đó cải tiến quy trình và chia sẻ bài học cho cả nhóm.",
    'vận dụng', 'Hành vi: Học hỏi từ sai sót, làm việc nhóm'))

M3_EXTRA2 = []

# 26 RL (NB)
M3_EXTRA2.append(mcq(
    'e3-m3-26',
    r"Trong Reinforcement Learning (học tăng cường), phát biểu nào mô tả đúng cách hệ thống học?",
    r"Agent hành động trong environment, nhận reward và học để tối đa hóa tổng reward",
    [(r"Mô hình học từ tập dữ liệu có nhãn đầy đủ và cố gắng giảm sai số dự đoán nhãn của từng mẫu", r"Đó là Supervised Learning, không có tương tác và reward."),
     (r"Mô hình tìm các cụm trong dữ liệu không có nhãn dựa trên độ tương đồng", r"Đó là Unsupervised Learning (clustering)."),
     (r"Mô hình ghi nhớ toàn bộ dữ liệu huấn luyện và tra cứu khi gặp mẫu mới", r"Ghi nhớ và tra cứu không phải cơ chế thử và sai nhận reward của học tăng cường.")],
    r"Học tăng cường dựa trên vòng lặp agent quan sát trạng thái, chọn hành động, nhận reward từ environment, rồi cải thiện chính sách để tối đa hóa reward tích lũy.",
    'nhận biết', 'Reinforcement Learning: Agent, Environment, Reward'))

# 27 Semi-supervised (NB)
M3_EXTRA2.append(mcq(
    'e3-m3-27',
    r"Một bệnh viện có 500 ảnh X-quang đã gán nhãn và 50.000 ảnh chưa gán nhãn, rồi dùng cả hai loại để huấn luyện. Cách học này gọi là gì?",
    r"Semi-supervised Learning, kết hợp ít dữ liệu có nhãn và nhiều dữ liệu chưa gán nhãn",
    [(r"Unsupervised Learning, vì phần lớn dữ liệu không có nhãn", r"Unsupervised hoàn toàn không dùng nhãn nào, còn ở đây có 500 ảnh có nhãn."),
     (r"Supervised Learning, vì mô hình bắt buộc phải có ít nhất một phần ảnh đã được gán nhãn", r"Supervised dùng dữ liệu có nhãn; ở đây dữ liệu chưa gán nhãn cũng đóng góp vào quá trình học."),
     (r"Reinforcement Learning, vì mô hình tự cải thiện qua nhiều vòng huấn luyện", r"Reinforcement Learning học qua reward từ môi trường, không phải từ việc trộn dữ liệu có và không có nhãn.")],
    r"Semi-supervised Learning tận dụng ít dữ liệu có nhãn cùng nhiều dữ liệu chưa gán nhãn, hữu ích khi gán nhãn tốn kém như ảnh y khoa.",
    'nhận biết', 'Machine Learning: Semi-supervised Learning'))

# 28 L1/L2 (HI) - tính
w = [3, -4, 0]; lam = 0.1
l1 = lam * sum(abs(x) for x in w)
l2 = lam * sum(x * x for x in w)
assert abs(l1 - 0.7) < 1e-9 and abs(l2 - 2.5) < 1e-9
M3_EXTRA2.append(mcq(
    'e3-m3-28',
    r"Mô hình có trọng số $w=[3,-4,0]$, hệ số regularization $\lambda=0.1$. Điều nào đúng về L1 và L2 regularization?",
    r"Penalty L1 là $\lambda\sum|w_i|=0.7$ và có xu hướng đưa một số trọng số về đúng 0; penalty L2 là $\lambda\sum w_i^2=2.5$ và chỉ làm trọng số nhỏ đi",
    [(r"Penalty L1 là $\lambda\sum w_i^2=2.5$ và L2 là $\lambda\sum|w_i|=0.7$", r"Đã đảo công thức: L1 dùng tổng giá trị tuyệt đối, L2 dùng tổng bình phương."),
     (r"Penalty L1 là $0.7$ và L2 là $2.5$, nhưng cả hai đều làm trọng số về đúng 0 như nhau", r"Chỉ L1 mới có xu hướng tạo trọng số bằng 0 (thưa); L2 chỉ co nhỏ trọng số."),
     (r"Cả hai penalty đều bằng $0$ vì trọng số $0$ nằm trong vector", r"Penalty cộng dồn từ tất cả trọng số; trọng số 3 và -4 vẫn đóng góp.")],
    r"L1 cộng tổng $|w_i|$ ($0.1\times7=0.7$) và tạo mô hình thưa, L2 cộng tổng $w_i^2$ ($0.1\times25=2.5$) và co đều các trọng số. Cả hai giúp giảm Overfitting.",
    'hiểu', 'Regularization: L1, L2'))

# 29 Attention (HI)
M3_EXTRA2.append(mcq(
    'e3-m3-29',
    r"Trong câu 'Bệnh nhân không uống thuốc vì nó quá đắng', cơ chế Attention trong Transformer giúp xử lý từ 'nó' như thế nào?",
    r"Gán trọng số cao hơn cho từ liên quan như 'thuốc'",
    [(r"Chỉ nhìn vào từ đứng ngay trước 'nó' vì các từ ở xa hơn không ảnh hưởng đến nghĩa", r"Attention cho phép nhìn mọi vị trí trong câu, kể cả từ ở xa, chứ không bị giới hạn ở từ liền kề."),
     (r"Gán trọng số bằng nhau cho mọi từ trong câu để không thiên vị từ nào", r"Trọng số đều sẽ không phân biệt từ liên quan, trái với ý tưởng của Attention."),
     (r"Xóa các từ có tần suất thấp khỏi câu trước khi mã hóa", r"Attention không xóa từ; nó tính trọng số để pha trộn thông tin từ các từ.")],
    r"Attention tính mức độ liên quan giữa các từ rồi lấy tổng có trọng số, nên biểu diễn của 'nó' tập trung vào những từ có ý nghĩa nhất như 'thuốc'.",
    'hiểu', 'Transformer: Attention'))

# 9 KPI / chi phí-lợi ích (HI)
assert 3000 * 6 / 60 == 300
M4_NEW.append(mcq(
    'e3-m4-09',
    r"Bệnh viện cân nhắc triển khai chatbot đặt lịch. Hiện mỗi cuộc gọi đặt lịch tốn nhân viên 6 phút, dự kiến chatbot xử lý 3.000 lượt mỗi tháng. Để đánh giá lợi ích thực tế, nhóm nên làm gì trước?",
    r"So sánh chi phí vận hành với thời gian tiết kiệm và tỉ lệ đặt lịch thành công",
    [(r"Quyết định ngay vì các bệnh viện đối thủ cũng đang triển khai chatbot", r"Quyết định theo xu hướng, không dựa trên chi phí và lợi ích thực tế của bệnh viện."),
     (r"Chỉ tính chi phí phát triển ban đầu và bỏ qua chi phí bảo trì, giám sát sau này", r"Bỏ sót chi phí vận hành lâu dài nên đánh giá lợi ích bị sai lệch."),
     (r"Chọn số lượt truy cập trang đặt lịch làm KPI chính để chứng minh hiệu quả", r"Lượt truy cập không cho biết bao nhiêu lịch được đặt thành công hay công việc được giảm.")],
    r"Cần so sánh tổng chi phí (phát triển và vận hành) với lợi ích đo được. Ví dụ 3.000 lượt $\times$ 6 phút = 300 giờ nhân viên mỗi tháng có thể tiết kiệm.",
    'hiểu', 'Logic: KPI, chi phí và lợi ích'))

# 10 quyền truy cập (NB)
M4_NEW.append(mcq(
    'e3-m4-10',
    r"Trước ngày ra mắt chatbot cho khách hàng bảo hiểm, nhóm còn 4 việc chưa xong. Việc nào cần ưu tiên cao nhất vì rủi ro lớn nhất?",
    r"Kiểm tra phân quyền để chatbot không truy cập được hồ sơ của khách hàng khác",
    [(r"Đổi màu giao diện và biểu tượng của chatbot cho hợp với nhận diện thương hiệu", r"Đây là việc thẩm mỹ, rủi ro thấp so với lộ dữ liệu cá nhân."),
     (r"Thêm các câu chào mừng cho các dịp lễ trong năm", r"Tính năng bổ sung, không ảnh hưởng đến an toàn dữ liệu."),
     (r"Tăng số câu hỏi gợi ý mẫu để khách hàng tương tác nhiều hơn", r"Cải thiện trải nghiệm nhưng không nghiêm trọng như lộ dữ liệu.")],
    r"Rủi ro bảo mật và quyền truy cập với dữ liệu nhạy cảm phải xử lý trước khi ra mắt, vì hậu quả lộ dữ liệu nghiêm trọng hơn các vấn đề giao diện.",
    'nhận biết', 'Đạo đức: Ưu tiên rủi ro bảo mật, quyền truy cập'))

# 30 Softmax (NB)
import math
z = [2.0, 1.0, 1.0]
e = [math.exp(x) for x in z]; p = [x / sum(e) for x in e]
assert abs(sum(p) - 1) < 1e-12 and p[0] > p[1] == p[2]
M3_EXTRA2.append(mcq(
    'e3-m3-30',
    r"Hàm Softmax ở lớp đầu ra của mạng phân loại nhiều lớp có tác dụng gì?",
    r"Chuyển đầu ra thành xác suất không âm có tổng bằng 1",
    [(r"Đưa mọi giá trị đầu ra về khoảng từ -1 đến 1 một cách độc lập với nhau", r"Đó là tính chất của tanh; Softmax cho giá trị không âm và các giá trị liên hệ với nhau."),
     (r"Loại bỏ các giá trị đầu ra âm bằng cách đặt chúng bằng 0", r"Đó là hành vi của ReLU, không phải Softmax."),
     (r"Chọn lớp có giá trị lớn nhất, đặt bằng 1 và các lớp còn lại bằng 0", r"Đó là argmax dạng one-hot; Softmax vẫn giữ xác suất cho mọi lớp.")],
    r"Softmax lấy hàm mũ của từng logit rồi chia cho tổng, nên mọi đầu ra dương và có tổng bằng 1, hiểu như phân phối xác suất giữa các lớp.",
    'nhận biết', 'Neural Network: Softmax'))

# 31 KNN (NB)
M3_EXTRA2.append(mcq(
    'e3-m3-31',
    r"Thuật toán K-Nearest Neighbors (KNN) phân loại một điểm dữ liệu mới theo cách nào?",
    r"Theo nhãn phổ biến nhất của K điểm gần nó nhất",
    [(r"Tìm một đường thẳng tách các lớp rồi xem điểm mới nằm ở phía nào của đường đó", r"Đó là ý tưởng của mô hình tuyến tính như Logistic Regression hoặc SVM."),
     (r"Chia dữ liệu thành K cụm bằng cách lặp lại việc cập nhật tâm cụm", r"Đó là K-means, thuật toán phân cụm, khác với KNN phân loại có giám sát."),
     (r"Huấn luyện K cây quyết định rồi lấy trung bình dự đoán của chúng", r"Đó là ý tưởng của ensemble như Random Forest, không phải KNN.")],
    r"KNN dựa trên khoảng cách: tìm K láng giềng gần nhất rồi bỏ phiếu theo nhãn đa số. Chữ K ở đây khác với K trong K-means.",
    'nhận biết', 'Machine Learning: KNN'))

# 32 Backpropagation (HI)
M3_EXTRA2.append(mcq(
    'e3-m3-32',
    r"Trong huấn luyện Neural Network, Backpropagation thực hiện việc gì?",
    r"Tính gradient của loss theo từng trọng số bằng quy tắc chuỗi",
    [(r"Đưa dữ liệu đầu vào đi qua các lớp để tạo ra dự đoán cuối cùng cho mẫu", r"Đó là Forward Propagation, bước tính dự đoán."),
     (r"Tự động tìm số lớp và số neuron tối ưu cho mô hình", r"Số lớp và số neuron là siêu tham số do người xây dựng chọn."),
     (r"Chia dữ liệu thành các batch nhỏ để giảm sử dụng bộ nhớ", r"Việc chia batch là kỹ thuật huấn luyện khác, không phải Backpropagation.")],
    r"Sau khi tính loss ở forward pass, Backpropagation lan truyền ngược sai số bằng quy tắc chuỗi để có gradient cho mọi trọng số, rồi optimizer dùng gradient này để cập nhật trọng số.",
    'hiểu', 'Neural Network: Backpropagation'))

# 33 CNN vs RNN (HI)
M3_EXTRA2.append(mcq(
    'e3-m3-33',
    r"So sánh CNN và RNN, nhận định nào đúng về dạng dữ liệu mà mỗi kiến trúc phù hợp ban đầu?",
    r"CNN hợp với dữ liệu không gian như ảnh, RNN hợp với dữ liệu tuần tự như chuỗi văn bản",
    [(r"CNN chỉ dùng cho văn bản, còn RNN chỉ dùng cho ảnh vì RNN có bộ nhớ không gian", r"Đảo ngược: CNN mạnh ở ảnh, còn RNN xử lý chuỗi theo thứ tự thời gian."),
     (r"CNN và RNN giống nhau vì đều xử lý mọi loại dữ liệu theo cùng một cách", r"Hai kiến trúc khác nhau: bộ lọc tích chập so với trạng thái ẩn truyền qua các bước."),
     (r"RNN không có trọng số nên không cần huấn luyện, còn CNN thì cần", r"Cả hai đều có trọng số và được huấn luyện bằng gradient.")],
    r"CNN dùng bộ lọc trượt trên vùng cục bộ để nắm bắt đặc trưng không gian, còn RNN duy trì trạng thái ẩn qua các bước nên hợp với chuỗi văn bản hay chuỗi thời gian.",
    'hiểu', 'Architectures: CNN vs RNN'))

if __name__ == "__main__":
    verify_mcq(M4_NEW + M3_EXTRA2, 18, {'nhận biết': 8, 'hiểu': 8, 'vận dụng': 2})
