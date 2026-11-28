from lib import mcq, verify_mcq
import math

# --- phép tính kiểm tra ---
conv = 100_000
cost_a, cost_b = 0.020, 0.002
assert round(conv * cost_a) == 2000 and round(conv * cost_b) == 200 and round(conv * (cost_a - cost_b)) == 1800
sig = lambda z: 1 / (1 + math.exp(-z))
assert sig(0) == 0.5 and sig(1.2) > 0.5
assert round(sig(1.2), 2) == 0.77
# m4-09: tiết kiệm chatbot
Q, deflect, c_staff, c_bot = 50_000, 0.6, 25_000, 3_000
before = Q * c_staff
after = Q * c_bot + round(Q * (1 - deflect)) * c_staff
assert before == 1_250_000_000 and after == 650_000_000 and before - after == 600_000_000
assert Q * deflect * (c_staff - c_bot) == 660_000_000       # quên chi phí chatbot cho ca chuyển nhân viên
assert Q * deflect * c_staff == 750_000_000                  # quên chi phí chatbot
assert Q * c_staff - Q * (1 - deflect) * c_staff == 750_000_000
# m3-33: một bước Gradient Descent
w, g, lr = 3.0, 4.0, 0.25
assert w - lr * g == 2.0
# m3-31: XOR không tách tuyến tính bằng một perceptron (kiểm tra vét cạn lưới nhỏ)
import itertools
pts = [((0,0),0),((0,1),1),((1,0),1),((1,1),0)]
grid = [i/2 for i in range(-8, 9)]
assert not any(all((w1*x+w2*y+b > 0) == bool(t) for (x,y),t in pts) for w1,w2,b in itertools.product(grid, grid, grid))

M4_NEW = [
    mcq(
        'e1-m4-01',
        "Một ngân hàng muốn làm chatbot chăm sóc khách hàng. Nhóm dự án đã chọn xong mô hình và định bắt tay vào huấn luyện, nhưng chưa có tài liệu nào ghi chatbot cần giải quyết nhóm yêu cầu nào và thế nào là thành công. Bước nào đang bị bỏ sót và nên làm trước?",
        "Xác định bài toán và mục tiêu đo được trước khi chọn mô hình",
        [("Chạy thử pilot với khách hàng thật để xem họ phản ứng ra sao, rồi mới đặt mục tiêu dựa trên phản hồi đó",
          "Pilot cần có mục tiêu và chỉ số từ trước thì kết quả chạy thử mới đánh giá được."),
         ("Tăng kích thước mô hình để chatbot tự suy ra khách hàng thường cần gì và tự đặt tiêu chí",
          "Mô hình lớn hơn không thay thế việc định nghĩa bài toán và tiêu chí thành công."),
         ("Triển khai bản đầu lên toàn hệ thống rồi bổ sung mục tiêu khi đã có dữ liệu vận hành thực tế",
          "Triển khai trước khi có mục tiêu đo được khiến không biết hệ thống tốt hay xấu.")],
        "Quy trình hợp lý bắt đầu từ xác định bài toán và mục tiêu đo được, rồi mới đến dữ liệu, chọn mô hình, đánh giá, pilot và triển khai kèm giám sát. Thiếu bước đầu thì mọi bước sau không có thước đo.",
        'hiểu', 'Logic: Quy trình xây dựng chatbot'),
    mcq(
        'e1-m4-02',
        "Chatbot của một công ty tài chính trả lời đúng khoảng 95% câu hỏi chung, nhưng chỉ đúng khoảng 60% với nhóm câu hỏi về hoàn phí bảo hiểm. Khi xem lại, nhóm này chỉ có rất ít mẫu trong dữ liệu huấn luyện và nhiều mẫu gán nhãn sai. Hướng xử lý hợp lý nhất là gì?",
        "Bổ sung và gán nhãn lại dữ liệu cho nhóm này, rồi đánh giá riêng trên nhóm đó",
        [("Thay bằng mô hình lớn hơn vì lỗi này gần như chắc chắn do mô hình hiện tại quá nhỏ",
          "Dữ liệu thiếu và nhãn sai vẫn làm mô hình lớn hơn học sai theo."),
         ("Giữ nguyên vì độ chính xác tổng thể 95% đã đạt yêu cầu và nhóm này chiếm tỉ lệ nhỏ",
          "Chỉ số tổng thể che mất một nhóm khách hàng đang bị phục vụ kém."),
         ("Giảm ngưỡng tự tin để chatbot luôn trả lời, không bao giờ từ chối hay chuyển nhân viên",
          "Ép trả lời khi chưa chắc làm tăng câu trả lời sai chứ không sửa nguyên nhân gốc.")],
        "Nguyên nhân gần nhất là dữ liệu thiếu và nhãn sai ở nhóm đó, nên cần sửa dữ liệu và đo riêng theo nhóm. Đổi mô hình hay dựa vào độ chính xác trung bình không giải quyết được gốc rễ.",
        'hiểu', 'Logic: Chẩn đoán nguyên nhân lỗi'),
    mcq(
        'e1-m4-03',
        "Chatbot phải phản hồi trong tối đa 1,5 giây. Mô hình A đúng 94%, mất 2,5 giây, tốn 0,020 USD mỗi hội thoại. Mô hình B đúng 91%, mất 0,6 giây, tốn 0,002 USD mỗi hội thoại. Với 100.000 hội thoại mỗi tháng, hướng nào hợp lý nhất cho bản đầu tiên?",
        "Chọn mô hình B vì đạt độ trễ và rẻ hơn 1.800 USD mỗi tháng, rồi cải thiện độ chính xác sau",
        [("Chọn mô hình A vì độ chính xác cao hơn 3 điểm phần trăm, đây là tiêu chí quan trọng nhất của một chatbot ngân hàng",
          "Mô hình A vượt giới hạn độ trễ 1,5 giây nên không đạt yêu cầu."),
         ("Chọn mô hình A và nới yêu cầu độ trễ lên 3 giây, coi như khách hàng sẽ chấp nhận chờ lâu hơn",
          "Tự nới yêu cầu sản phẩm mà không kiểm chứng trải nghiệm khách hàng là đánh đổi thiếu cơ sở."),
         ("Chọn mô hình B và bỏ việc đo chất lượng sau ra mắt vì chi phí vận hành đã đủ thấp rồi",
          "Chi phí thấp không có nghĩa chất lượng đủ tốt, vẫn phải đo và giám sát.")],
        "Độ trễ là ràng buộc cứng nên A không đạt. Chi phí chênh lệch là $100000 \\times (0{,}020 - 0{,}002) = 1800$ USD mỗi tháng, và độ chính xác của B có thể được cải thiện dần bằng dữ liệu tốt hơn.",
        'vận dụng', 'Logic: Đánh đổi chính xác, độ trễ, chi phí'),
    mcq(
        'e1-m4-04',
        "Đội dữ liệu muốn dùng các cuộc hội thoại cũ giữa nhân viên và khách hàng để huấn luyện chatbot. Các bản ghi chứa họ tên, số CCCD, số tài khoản. Bước nào là cách làm có trách nhiệm nhất?",
        "Ẩn danh thông tin định danh, kiểm tra căn cứ pháp lý và chỉ cấp quyền truy cập cho nhóm cần thiết",
        [("Dùng nguyên bản ghi vì toàn bộ dữ liệu này nằm trong hệ thống nội bộ của ngân hàng",
          "Dữ liệu nằm nội bộ vẫn là dữ liệu cá nhân, mục đích sử dụng mới cần được kiểm soát."),
         ("Chia sẻ toàn bộ dữ liệu thô cho mọi thành viên dự án để việc huấn luyện diễn ra nhanh hơn",
          "Mở quyền rộng làm tăng nguy cơ lộ thông tin, nguyên tắc là chỉ cấp quyền tối thiểu cần thiết."),
         ("Mã hóa tên khách hàng nhưng giữ nguyên số CCCD và số tài khoản vì mô hình cần các số đó",
          "Số CCCD và số tài khoản là định danh trực tiếp, mô hình không cần chúng để học cách trả lời.")],
        "Dữ liệu cá nhân (PII) cần được ẩn danh, có căn cứ sử dụng hợp pháp và giới hạn truy cập theo nguyên tắc tối thiểu. Mô hình chỉ cần nội dung hội thoại, không cần định danh thật.",
        'nhận biết', 'Đạo đức: Dữ liệu cá nhân (PII)'),
    mcq(
        'e1-m4-05',
        "Chatbot của ngân hàng dùng tên và ảnh đại diện giống nhân viên thật, và có khách hàng tưởng đang nói chuyện với người. Một khách đang khiếu nại về giao dịch bị trừ tiền nhầm. Điều chỉnh nào phù hợp nhất?",
        "Nói rõ đây là trợ lý AI và cho khách chuyển sang nhân viên khi gặp vấn đề nhạy cảm",
        [("Giữ cách trình bày hiện tại vì khách hàng thấy thân thiện và tin tưởng hơn khi nghĩ đó là người thật",
          "Che giấu bản chất AI là thiếu minh bạch và làm mất niềm tin khi khách phát hiện."),
         ("Chỉ ghi một dòng nhỏ về việc dùng AI trong điều khoản sử dụng, không nhắc trong cuộc trò chuyện",
          "Thông báo ẩn trong điều khoản không đảm bảo khách biết họ đang nói với AI."),
         ("Để chatbot tự giải quyết khiếu nại và hoàn tiền mà không cần nhân viên duyệt để phản hồi nhanh nhất",
          "Quyết định tài chính nhạy cảm cần con người xem xét, không nên giao hoàn toàn cho chatbot.")],
        "Minh bạch nghĩa là người dùng biết mình đang tương tác với AI. Với các vấn đề nhạy cảm như khiếu nại tiền, cần có đường chuyển sang nhân viên (human-in-the-loop).",
        'nhận biết', 'Đạo đức: Minh bạch và human-in-the-loop'),
    mcq(
        'e1-m4-06',
        "Báo cáo giám sát cho thấy chatbot hiểu sai yêu cầu của khách lớn tuổi và khách nói giọng vùng miền nhiều hơn hẳn các nhóm khác, khiến họ phải chuyển sang tổng đài nhiều hơn. Cách xử lý có trách nhiệm nhất là gì?",
        "Đo chất lượng theo từng nhóm, bổ sung dữ liệu đại diện cho nhóm bị thiệt rồi đánh giá lại",
        [("Chấp nhận kết quả vì các nhóm này chỉ chiếm tỉ lệ nhỏ trong tổng số khách hàng của ngân hàng",
          "Nhóm nhỏ vẫn có quyền được phục vụ công bằng, bỏ qua họ là bất công."),
         ("Hướng các nhóm này sang kênh khác ngay từ đầu để chỉ số trung bình của chatbot trông tốt hơn",
          "Loại trừ khách hàng chỉ để đẹp chỉ số làm tình trạng bất công nặng thêm."),
         ("Làm câu trả lời của chatbot dài và chi tiết hơn cho tất cả khách để ai cũng dễ hiểu",
          "Đổi độ dài câu trả lời không giải quyết việc mô hình hiểu sai đầu vào của một nhóm.")],
        "Bias thường đến từ dữ liệu thiếu đại diện. Cần đo hiệu năng theo từng nhóm, bổ sung dữ liệu cho nhóm bị phục vụ kém, đánh giá lại và vẫn giữ đường chuyển sang nhân viên.",
        'hiểu', 'Đạo đức: Bias và fairness'),
    mcq(
        'e1-m4-07',
        "Giám đốc kinh doanh yêu cầu chatbot phải đúng 100% mới được ra mắt. Nhóm biết mọi mô hình đều có tỉ lệ sai nhất định. Cách giao tiếp nào vừa trung thực vừa giúp dự án tiến lên?",
        "Nói rõ không hệ thống nào đạt 100%, đề xuất chỉ số cụ thể và chạy pilot nhỏ",
        [("Cam kết đạt 100% trong báo cáo, sau ra mắt sẽ tìm cách xử lý các lỗi còn sót lại",
          "Hứa điều không thể thực hiện là thiếu trung thực và sẽ mất uy tín khi lỗi xảy ra."),
         ("Từ chối làm dự án vì yêu cầu đúng 100% là phi thực tế và không bàn thêm với lãnh đạo",
          "Từ chối hoàn toàn bỏ lỡ cơ hội thương lượng mục tiêu và chỉ số phù hợp."),
         ("Chỉ báo cáo những ví dụ chatbot trả lời đúng để lãnh đạo yên tâm và phê duyệt nhanh",
          "Chọn lọc ví dụ đẹp che giấu giới hạn thật và đưa ra kỳ vọng sai.")],
        "Làm việc với stakeholder cần nói thẳng về giới hạn, thống nhất chỉ số đo được (như tỉ lệ đúng, tỉ lệ chuyển nhân viên) và kiểm chứng bằng pilot. Cách này vừa trung thực vừa tạo tiến độ.",
        'hiểu', 'Hành vi: Quản lý kỳ vọng stakeholder'),
    mcq(
        'e1-m4-08',
        "Một tuần sau khi báo cáo mô hình đạt kết quả tốt, bạn phát hiện tập kiểm thử có nhiều câu trùng với tập huấn luyện, nên kết quả đã bị thổi phồng. Hành động đúng đắn nhất là gì?",
        "Báo ngay cho nhóm và người nhận báo cáo, sửa lỗi dữ liệu, đánh giá lại rồi gửi báo cáo chính xác",
        [("Chờ đến buổi họp tổng kết tuần sau mới nói, khi đã sửa xong và có sẵn con số mới",
          "Trì hoãn thông báo khiến người khác tiếp tục ra quyết định dựa trên số liệu sai."),
         ("Im lặng vì kết quả thực tế có thể vẫn đủ tốt và chưa ai nhận ra vấn đề trong dữ liệu",
          "Che giấu lỗi là thiếu trung thực và rủi ro lớn nếu mô hình được triển khai dựa trên số liệu sai."),
         ("Âm thầm chạy lại đánh giá rồi thay số mới vào báo cáo cũ mà không cần giải thích gì thêm",
          "Sửa lặng lẽ không cho người dùng báo cáo biết quyết định trước đó từng dựa trên số liệu sai.")],
        "Khi phát hiện lỗi nghiêm trọng, cần thừa nhận và báo ngay để ngăn quyết định sai. Sau đó sửa nguyên nhân (tách riêng tập kiểm thử) và đánh giá lại công khai.",
        'vận dụng', 'Hành vi: Trách nhiệm khi phát hiện lỗi'),
    mcq(
        'e1-m4-09',
        "Mỗi tháng trung tâm chăm sóc khách hàng nhận 50.000 yêu cầu, nhân viên xử lý mỗi yêu cầu tốn 25.000 đồng. Chatbot tốn 3.000 đồng cho mỗi yêu cầu nó tiếp nhận và tự giải quyết trọn vẹn 60%; 40% còn lại vẫn chuyển cho nhân viên. Mức tiết kiệm ước tính mỗi tháng là bao nhiêu?",
        "600 triệu đồng",
        [("660 triệu đồng",
          "Con số này chỉ tính các ca chatbot tự xử lý, quên rằng chatbot cũng tiếp nhận và tốn phí cho cả 40% ca chuyển nhân viên."),
         ("750 triệu đồng",
          "Con số này bỏ qua hoàn toàn chi phí vận hành của chatbot."),
         ("1,25 tỷ đồng",
          "Đây là toàn bộ chi phí hiện tại, không phải mức tiết kiệm.")],
        "Chi phí trước: $50000 \\times 25000 = 1{,}25$ tỷ. Chi phí sau: chatbot $50000 \\times 3000 = 150$ triệu cộng nhân viên cho $20000$ ca $= 500$ triệu, tổng 650 triệu. Tiết kiệm $= 600$ triệu đồng.",
        'vận dụng', 'Logic: Ước tính chi phí và lợi ích'),
    mcq(
        'e1-m4-10',
        "Hai tuần trước ngày ra mắt, bài kiểm tra bảo mật cho thấy một số cách đặt câu hỏi đặc biệt khiến chatbot tiết lộ thông tin tài khoản của khách khác. Giao diện vẫn còn vài chỗ chưa đẹp. Quyết định nào hợp lý nhất?",
        "Vá lỗi lộ dữ liệu và kiểm tra lại trước, dời hoặc thu hẹp phạm vi ra mắt nếu chưa kịp",
        [("Ra mắt đúng hạn và sửa lỗi song song, vì cam kết với lãnh đạo là điều quan trọng nhất",
          "Lộ dữ liệu khách hàng là rủi ro nghiêm trọng hơn nhiều so với việc trễ hạn."),
         ("Dành toàn bộ hai tuần để hoàn thiện giao diện, lỗi lộ dữ liệu ít người biết nên để sau",
          "Ưu tiên theo mức độ rủi ro: lộ dữ liệu phải đứng trước chuyện thẩm mỹ."),
         ("Chặn riêng các câu hỏi đã bị phát hiện bằng danh sách từ khóa rồi coi như đã xử lý xong",
          "Danh sách chặn chỉ vá từng trường hợp đã biết, không khắc phục nguyên nhân gốc.")],
        "Cần xếp ưu tiên theo rủi ro: lỗ hổng lộ dữ liệu khách hàng phải được vá tận gốc và kiểm thử lại trước khi ra mắt, dù phải dời lịch hoặc giảm phạm vi.",
        'hiểu', 'Hành vi: Ưu tiên rủi ro bảo mật'),
]

M3_EXTRA2 = [
    mcq(
        'e1-m3-26',
        "Logistic Regression dùng hàm sigmoid $\\sigma(z) = \\dfrac{1}{1+e^{-z}}$. Với một mẫu có $z = 1{,}2$ và ngưỡng 0,5, mô hình dự đoán thế nào?",
        "Xác suất khoảng 0,77 nên dự đoán lớp dương",
        [("Xác suất khoảng 1,2 nên dự đoán lớp dương vì điểm số càng cao thì xác suất càng lớn",
          "Sigmoid luôn cho giá trị trong khoảng từ 0 đến 1, không thể bằng 1,2."),
         ("Xác suất khoảng 0,23 nên dự đoán lớp âm",
          "Với $z > 0$ thì $\\sigma(z) > 0{,}5$, nên xác suất không thể nhỏ hơn 0,5."),
         ("Xác suất đúng 0,5 nên mô hình không thể đưa ra dự đoán nào",
          "Chỉ khi $z = 0$ mới có xác suất đúng 0,5, còn ở đây $z = 1{,}2$.")],
        "$\\sigma(1{,}2) \\approx 0{,}77 > 0{,}5$ nên mẫu được xếp vào lớp dương. Logistic Regression dùng sigmoid để đưa tổng tuyến tính thành xác suất rồi so với ngưỡng cho bài toán phân loại.",
        'nhận biết', 'ML: Logistic Regression'),
    mcq(
        'e1-m3-27',
        "Một Decision Tree rất sâu đạt Accuracy 100% trên tập train nhưng thấp hơn nhiều trên tập validation. Chuyển sang Random Forest thường cải thiện vấn đề này theo cách nào?",
        "Kết hợp nhiều cây học trên các mẫu và feature ngẫu nhiên khác nhau, nên giảm variance và giảm Overfitting",
        [("Tăng độ sâu của từng cây tối đa để mỗi cây ghi nhớ được nhiều chi tiết dữ liệu train hơn",
          "Cây càng sâu càng dễ ghi nhớ dữ liệu train, làm Overfitting nặng hơn."),
         ("Thay hàm mất mát bằng Cross-entropy để thuật toán hội tụ ổn định hơn qua các epoch",
          "Cây quyết định không được huấn luyện bằng Gradient Descent trên một hàm mất mát như mạng neuron."),
         ("Loại bỏ tập validation để Accuracy hai tập không còn chênh lệch với nhau",
          "Bỏ tập đánh giá chỉ che giấu vấn đề chứ không làm mô hình khái quát hóa tốt hơn.")],
        "Random Forest huấn luyện nhiều cây trên các mẫu bootstrap và feature ngẫu nhiên rồi lấy đa số phiếu hoặc trung bình. Lỗi riêng của từng cây bị triệt tiêu một phần nên variance giảm và khoảng cách giữa train và validation thu hẹp.",
        'nhận biết', 'ML: Random Forest và bagging'),
    mcq(
        'e1-m3-28',
        "Phát biểu nào phân biệt đúng Supervised, Unsupervised và Reinforcement Learning?",
        "Supervised học từ dữ liệu có nhãn, Unsupervised tìm cấu trúc trong dữ liệu không nhãn, Reinforcement học từ phần thưởng",
        [("Supervised không cần nhãn, Unsupervised cần nhãn, còn Reinforcement chỉ dùng được cho dữ liệu ảnh",
          "Đảo ngược định nghĩa: Supervised mới cần nhãn, và Reinforcement không giới hạn ở ảnh."),
         ("Cả ba đều học từ các cặp (feature, label) và chỉ khác nhau ở thuật toán cụ thể được dùng",
          "Chỉ Supervised dùng cặp feature và label, hai loại còn lại học theo cách khác."),
         ("Reinforcement dùng nhãn đúng cho từng mẫu, còn Supervised học từ phần thưởng của môi trường",
          "Hai khái niệm bị hoán đổi: phần thưởng thuộc về Reinforcement Learning.")],
        "Supervised học ánh xạ từ feature sang label, Unsupervised (như Clustering) tìm cấu trúc ẩn khi không có nhãn, còn Reinforcement Learning học chính sách để tối đa hóa phần thưởng tích lũy.",
        'nhận biết', 'ML: Các loại học máy'),
    mcq(
        'e1-m3-29',
        "Một mô hình có lỗi 25% trên tập huấn luyện và 26% trên tập validation, trong khi mục tiêu của dự án là dưới 10%. Nhận định nào đúng?",
        "Underfitting: mô hình quá đơn giản nên lỗi cao ở cả hai tập",
        [("Đây là Overfitting vì lỗi validation lớn hơn lỗi training, nên cần thêm Dropout hoặc Regularization",
          "Overfitting có lỗi training rất thấp nhưng lỗi validation cao, còn ở đây cả hai đều cao và gần nhau."),
         ("Mô hình đã tốt vì lỗi hai tập gần nhau, cho thấy khả năng tổng quát hóa rất ổn định",
          "Hai lỗi gần nhau nhưng đều vượt xa mục tiêu 10%, nên mô hình chưa đạt."),
         ("Dữ liệu validation bị rò rỉ từ tập huấn luyện nên cả hai con số đều không đáng tin",
          "Rò rỉ dữ liệu làm lỗi validation thấp bất thường chứ không làm cả hai tập cùng cao.")],
        "Lỗi cao ở cả training và validation cho thấy mô hình chưa đủ khả năng biểu diễn (high bias), tức Underfitting. Cách xử lý là dùng mô hình phức tạp hơn, thêm feature hoặc huấn luyện lâu hơn.",
        'hiểu', 'ML: Underfitting và Overfitting'),
    mcq(
        'e1-m3-30',
        "Trong huấn luyện mạng neuron, đại lượng nào sau đây là hyperparameter chứ không phải parameter?",
        "Learning rate, được người xây dựng chọn trước khi huấn luyện",
        [("Weight của một layer, được cập nhật sau mỗi bước huấn luyện",
          "Weight là parameter vì mô hình tự học nó từ dữ liệu."),
         ("Bias của một neuron, được tối ưu cùng với weight bằng Gradient Descent",
          "Bias cũng là parameter được học trong quá trình huấn luyện."),
         ("Giá trị Loss tính trên một batch, thay đổi theo từng bước",
          "Loss là kết quả đo được, không phải thứ được cấu hình hay học như tham số.")],
        "Parameter (weight, bias) được học từ dữ liệu. Hyperparameter như learning rate, batch size, số epoch hay số layer do người xây dựng đặt trước và thường được điều chỉnh bằng validation.",
        'nhận biết', 'ML: Parameter và Hyperparameter'),
    mcq(
        'e1-m3-31',
        "Vì sao một Perceptron đơn (một neuron, không có hidden layer) không học được hàm XOR, còn Multi-Layer Perceptron (MLP) thì làm được?",
        "XOR không tách được bằng một đường thẳng; MLP có hidden layer với activation phi tuyến nên tạo được ranh giới phi tuyến",
        [("Perceptron đơn không có bias nên không thể dịch chuyển ranh giới quyết định",
          "Perceptron có bias; vấn đề là ranh giới của nó luôn là đường thẳng."),
         ("XOR cần rất nhiều dữ liệu hơn mức bốn mẫu mà Perceptron đơn có thể xử lý",
          "XOR chỉ có bốn mẫu; nhiều dữ liệu hơn cũng không giúp một đường thẳng tách được chúng."),
         ("MLP học được XOR vì dùng nhiều epoch hơn Perceptron đơn",
          "Số epoch không đổi tính chất tuyến tính của mô hình, cấu trúc nhiều tầng phi tuyến mới quyết định.")],
        "Perceptron đơn chỉ tạo ranh giới tuyến tính, mà bốn điểm của XOR không thể tách bằng một đường thẳng. MLP xếp nhiều layer với activation phi tuyến nên biểu diễn được ranh giới phức tạp hơn.",
        'hiểu', 'Neural Network: Perceptron và MLP'),
    mcq(
        'e1-m3-32',
        "Nhóm thử 20 cấu hình khác nhau, chọn cấu hình có điểm cao nhất trên tập test rồi báo cáo điểm đó là hiệu năng cuối của mô hình. Vấn đề của cách làm này là gì?",
        "Tập test đã được dùng để chọn mô hình nên điểm báo cáo bị lạc quan và không còn là ước lượng khách quan",
        [("Không có vấn đề nào vì điểm test cao nhất chứng tỏ cấu hình đó tốt nhất",
          "Điểm cao nhất sau nhiều lần thử một phần là do may mắn trên chính tập test đó."),
         ("Vấn đề duy nhất là tập test quá nhỏ nên cần huấn luyện thêm nhiều epoch",
          "Số epoch không giải quyết việc tập test đã bị dùng để lựa chọn."),
         ("Nên chọn theo điểm trên tập train vì điểm train luôn đáng tin hơn điểm test",
          "Điểm train phản ánh khả năng ghi nhớ nên không thể dùng để chọn mô hình khái quát tốt.")],
        "Việc chọn cấu hình phải dựa trên tập validation. Nếu dùng test để chọn, thông tin của test đã ảnh hưởng đến quyết định nên điểm báo cáo thiên cao; test chỉ nên dùng một lần ở bước cuối.",
        'nhận biết', 'ML: Train, Validation, Test'),
    mcq(
        'e1-m3-33',
        "Trong một bước huấn luyện mạng neuron, Backpropagation cung cấp thông tin gì cho optimizer để cập nhật weight?",
        "Gradient của Loss theo từng weight, tính bằng quy tắc chuỗi đi ngược từ output về input",
        [("Giá trị dự đoán của mạng cho một mẫu đầu vào, tính từ input đi tới output",
          "Đó là kết quả của Forward Propagation, không phải của Backpropagation."),
         ("Số epoch tối ưu để dừng huấn luyện sớm trước khi mô hình bị Overfitting",
          "Quyết định dừng sớm dựa trên validation (Early Stopping), không do Backpropagation tính ra."),
         ("Giá trị khởi tạo ban đầu của các weight và bias trước khi bắt đầu huấn luyện",
          "Weight được khởi tạo trước khi huấn luyện; Backpropagation chỉ tính gradient sau khi đã có Loss.")],
        "Sau Forward Propagation ta tính Loss. Backpropagation dùng quy tắc chuỗi để tính đạo hàm của Loss theo từng weight, từ layer cuối ngược về layer đầu. Optimizer như SGD hay Adam dùng các gradient này để cập nhật weight.",
        'hiểu', 'Training: Backpropagation'),
]

if __name__ == "__main__":
    verify_mcq(M4_NEW + M3_EXTRA2, 18, {'nhận biết': 7, 'hiểu': 8, 'vận dụng': 3})
