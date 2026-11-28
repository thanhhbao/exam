from lib import mcq, verify_mcq

NB, HI, VD = 'nhận biết', 'hiểu', 'vận dụng'

# ---- kiểm tra phép tính bằng Python ----
_xs, _ys = [1, 2, 3], [4, 5, 10]
_pred = [2 * x + 1 for x in _xs]
_err = [p - y for p, y in zip(_pred, _ys)]
_mse = sum(e * e for e in _err) / 3
_mae = sum(abs(e) for e in _err) / 3
assert _pred == [3, 5, 7] and _err == [-1, 0, -3]
assert abs(_mse - 10 / 3) < 1e-9 and abs(_mae - 4 / 3) < 1e-9
assert round(_mse, 2) == 3.33 and round(_mae, 2) == 1.33 and round(_mse ** 0.5, 2) == 1.83 and sum(e * e for e in _err) == 10

import math
_post = 0.3 * 0.6 / (0.3 * 0.6 + 0.7 * 0.1)
assert abs(_post - 0.72) < 1e-9 and abs(0.6 / (0.6 + 0.1) - 0.857) < 1e-3 and abs(0.3 * 0.6 - 0.18) < 1e-12
_ipe = math.ceil(2400 / 64)
assert _ipe == 38 and _ipe * 5 == 190 and (2400 // 64) * 5 == 185 and 2400 * 5 == 12000

M4_NEW = [
    mcq('e4-m4-01',
        r"Một công ty vừa xây xong trợ lý hỏi đáp nội bộ cho IT helpdesk. Kết quả thử nội bộ khá tốt, ban lãnh đạo muốn có mặt trên toàn công ty vào tháng sau. Kế hoạch nào hợp lý nhất?",
        "Chạy pilot với một phòng ban và một nhóm câu hỏi thường gặp, đặt trước chỉ số thành công, đạt ngưỡng rồi mới mở rộng dần",
        [("Mở cho toàn bộ nhân viên ngay vì kết quả thử nội bộ đã tốt, sau đó thu thập phản hồi để sửa dần và cử một nhóm hỗ trợ trực tiếp xử lý khiếu nại", "Thử nội bộ nhỏ chưa đại diện cho đa dạng câu hỏi thực tế; triển khai ngay trên diện rộng làm lỗi ảnh hưởng nhiều người trước khi có số liệu."),
         ("Chờ đến khi mô hình đạt độ chính xác tuyệt đối trên mọi loại câu hỏi rồi mới cho ai dùng", "Độ chính xác tuyệt đối gần như không đạt được; pilot có kiểm soát mới là cách thu dữ liệu thực tế để cải thiện."),
         ("Triển khai song song ở mọi phòng ban với cấu hình khác nhau để so sánh ngay trên diện rộng", "Nhiều biến thay đổi cùng lúc trên diện rộng khiến khó xác định nguyên nhân khi có vấn đề và làm tăng rủi ro.")],
        "Pilot ở phạm vi nhỏ với chỉ số định trước cho phép đo lường, phát hiện lỗi sớm và chỉ mở rộng khi đạt ngưỡng, từ đó giảm rủi ro khi triển khai.",
        HI, 'Logic: lộ trình MVP/pilot đến mở rộng'),

    mcq('e4-m4-02',
        r"Mô hình dự báo thời gian xử lý đơn hàng của một công ty logistics chạy tốt 6 tháng. Gần đây công ty thêm tuyến vận chuyển mới và đổi quy trình kho, sai số dự báo tăng dần dù mô hình không bị sửa. Hiện tượng và hành động phù hợp nhất là gì?",
        "Data Drift/Model Drift: theo dõi chỉ số sai số liên tục, thu thập dữ liệu mới và huấn luyện lại mô hình định kỳ",
        [("Mô hình bị hỏng vật lý theo thời gian nên cần thay máy chủ đang chạy mô hình và lên lịch kiểm tra phần cứng hằng quý", "Mô hình là phần mềm, hiệu năng giảm vì dữ liệu thực tế đổi so với dữ liệu lúc huấn luyện chứ không phải do phần cứng hao mòn."),
         ("Đây là overfitting nên cần giảm số lượng tham số rồi huấn luyện lại trên đúng tập dữ liệu cũ", "Overfitting xảy ra ở giai đoạn huấn luyện; ở đây mô hình từng tốt và giảm sau khi môi trường thay đổi."),
         ("Sai số tăng là bình thường nên chỉ cần tăng ngưỡng cảnh báo để báo cáo không còn nhiều lỗi", "Nâng ngưỡng chỉ che giấu vấn đề; cần giám sát và cập nhật mô hình theo dữ liệu mới.")],
        "Khi phân phối dữ liệu hoặc quan hệ đầu vào–đầu ra thay đổi theo thời gian, hiệu năng giảm (drift). Cần giám sát chỉ số, thu thập dữ liệu mới và huấn luyện lại định kỳ.",
        NB, 'Logic: giám sát sau triển khai, Data Drift/Model Drift'),

    mcq('e4-m4-03',
        r"Tỷ lệ chatbot nhân sự trả lời đúng giảm từ 90% xuống 72% trong tuần đầu mỗi tháng và hồi phục sau đó. Nhóm dự án chưa chắc nguyên nhân. Bước hợp lý nhất để suy luận là gì?",
        "Phân tích các câu trả lời sai đầu tháng để tìm mẫu chung, ví dụ chủ đề hỏi về lương, thuế hay chính sách mới chưa có trong dữ liệu, rồi kiểm chứng giả thuyết",
        [("Kết luận ngay do người dùng hỏi nhiều hơn và bắt đầu nâng cấp máy chủ cùng với việc tăng số lượng nhân viên trực", "Lượng truy cập chỉ là một giả thuyết chưa kiểm chứng; nâng cấp máy chủ không sửa được câu trả lời sai về nội dung."),
         ("Huấn luyện lại toàn bộ mô hình bằng dữ liệu mới nhất mà chưa cần xem lỗi cụ thể", "Huấn luyện lại khi chưa biết nguyên nhân tốn kém và có thể không giải quyết đúng vấn đề."),
         ("Bỏ qua vì chỉ số hồi phục sau vài ngày nên không ảnh hưởng đến người dùng", "Sự lặp lại theo chu kỳ là manh mối quan trọng; bỏ qua sẽ để người dùng nhận thông tin sai mỗi đầu tháng.")],
        "Chỉ số giảm có quy luật theo thời gian gợi ý một nguyên nhân gắn với chu kỳ (chính sách, câu hỏi mới). Cần phân tích dữ liệu lỗi, tìm mẫu và kiểm chứng giả thuyết trước khi hành động.",
        VD, 'Logic: phân tích nguyên nhân–kết quả, tìm mẫu từ dữ liệu'),

    mcq('e4-m4-04',
        r"Phòng nhân sự muốn dùng dữ liệu tuyển dụng 10 năm qua để huấn luyện mô hình sàng lọc hồ sơ. Khi kiểm tra, nhóm thấy phần lớn người từng được nhận thuộc một nhóm giới tính. Cách xử lý có trách nhiệm là gì?",
        "Đánh giá kết quả của mô hình theo từng nhóm, rà soát và cân bằng dữ liệu, rồi giữ con người xem xét quyết định cuối cùng",
        [("Dùng mô hình luôn vì dữ liệu lịch sử phản ánh đúng thực tế tuyển dụng của công ty và ghi nhận kết quả sàng lọc vào báo cáo hằng năm", "Dữ liệu lịch sử có thể mang thiên kiến của quá khứ và mô hình sẽ học lại, thậm chí khuếch đại thiên kiến đó."),
         ("Chỉ xoá cột giới tính khỏi dữ liệu là đủ vì mô hình sẽ không còn thấy thông tin này", "Các đặc trưng khác như tên trường hay sở thích có thể tương quan với giới tính nên thiên kiến vẫn có thể còn."),
         ("Ngừng mọi hoạt động dùng dữ liệu để tuyển dụng và không bao giờ cân nhắc ứng dụng AI cho nhân sự nữa", "Phản ứng cực đoan không giải quyết vấn đề; điều cần là phát hiện, giảm thiên kiến và có giám sát.")],
        "Cần kiểm tra hiệu năng và tỷ lệ chọn theo từng nhóm để phát hiện bias, xử lý ở dữ liệu và mô hình, đồng thời để con người giữ quyết định cuối trong việc tác động tới người lao động.",
        HI, 'Đạo đức: bias từ dữ liệu huấn luyện nội bộ'),

    mcq('e4-m4-05',
        r"Một giáo viên dùng AI soạn bản tóm tắt quy chế đào tạo để gửi cho toàn bộ học viên. Cách làm có trách nhiệm nhất là gì?",
        "Đối chiếu bản tóm tắt với văn bản quy chế gốc, sửa chỗ sai và ghi rõ nội dung được tạo với sự hỗ trợ của AI",
        [("Gửi ngay vì AI viết trôi chảy và có giọng văn tự tin nên ít khả năng sai và đề nghị học viên phản hồi nếu thấy chỗ nào chưa rõ", "Văn phong trôi chảy không bảo đảm đúng; AI có thể tạo thông tin sai nhưng nghe rất hợp lý."),
         ("Gửi và ghi nhãn AI ở cuối, không cần kiểm tra vì nhãn đã giúp người đọc tự cảnh giác", "Gắn nhãn không thay thế việc kiểm chứng; người gửi vẫn chịu trách nhiệm về độ chính xác."),
         ("Chỉnh lại văn phong cho giống giáo viên viết và không nhắc đến việc dùng AI để tránh gây hiểu lầm", "Che giấu nguồn gốc nội dung làm giảm tính minh bạch với người đọc.")],
        "Nội dung do AI tạo ra cần được con người kiểm chứng với nguồn gốc trước khi phát hành, và nên gắn nhãn để người nhận biết nguồn gốc, thể hiện sự minh bạch và trách nhiệm.",
        NB, 'Đạo đức: kiểm chứng và gắn nhãn nội dung AI'),

    mcq('e4-m4-06',
        r"Công ty đã thông báo với nhân viên rằng nhật ký chat với trợ lý nội bộ chỉ dùng để cải thiện chất lượng trả lời. Một quản lý đề nghị dùng chính các nhật ký này để chấm điểm mức độ chủ động của từng nhân viên. Phản hồi hợp lý nhất là gì?",
        "Không dùng cho mục đích đó khi chưa có thông báo và đồng ý minh bạch; nếu cần, đặt ra chính sách rõ ràng và có sự tham gia của pháp chế",
        [("Chấp nhận vì dữ liệu thuộc về công ty nên công ty được dùng vào bất kỳ mục đích quản trị nào miễn là chỉ quản lý cấp cao được xem kết quả", "Dữ liệu cá nhân cần dùng đúng mục đích đã thông báo; mục đích mới cần minh bạch và cơ sở phù hợp."),
         ("Dùng nhưng ẩn tên nhân viên trong báo cáo, vì như vậy sẽ không ảnh hưởng đến ai", "Mục đích là chấm điểm từng người nên không thể ẩn danh; vấn đề nằm ở việc đổi mục đích mà không minh bạch."),
         ("Dùng thử trong 3 tháng và chỉ thông báo cho nhân viên nếu kết quả có ích", "Thông báo phải có trước khi sử dụng; dùng bí mật rồi mới thông báo làm mất lòng tin và có thể vi phạm quy định.")],
        "Nguyên tắc quyền riêng tư yêu cầu dùng dữ liệu đúng mục đích đã thông báo. Mục đích mới như đánh giá nhân viên cần minh bạch, chính sách rõ ràng và rà soát pháp lý trước.",
        HI, 'Đạo đức: quyền riêng tư dữ liệu nhân viên'),

    mcq('e4-m4-07',
        r"Dự án trợ lý hỏi đáp nội bộ có thành viên từ IT, phòng nghiệp vụ và pháp chế. Trước khi triển khai, IT cho rằng mục tiêu là tốc độ, nghiệp vụ muốn độ chính xác, pháp chế lo bảo mật. Việc nên làm đầu tiên là gì?",
        "Họp thống nhất mục tiêu và chỉ số thành công chung, phân vai trách nhiệm và thỏa thuận quy trình phản hồi, xử lý sự cố",
        [("Để mỗi phòng ban tự làm theo ưu tiên riêng và chỉ gặp nhau khi sản phẩm đã xong để tận dụng tối đa chuyên môn của từng bên", "Mục tiêu mâu thuẫn không được giải quyết sớm sẽ gây xung đột và làm lại về sau."),
         ("Giao cho đội IT quyết định mọi thứ vì họ hiểu rõ hệ thống nhất", "Quyết định thiếu góc nhìn nghiệp vụ và pháp lý có thể bỏ sót yêu cầu quan trọng."),
         ("Chỉ ưu tiên ý kiến của người có chức vụ cao nhất trong cuộc họp để tránh mất thời gian tranh luận", "Chức vụ không thay thế sự đồng thuận về mục tiêu; thiếu thảo luận dễ bỏ sót rủi ro.")],
        "Làm việc liên phòng ban hiệu quả cần mục tiêu chung, phân vai rõ ràng và quy trình phản hồi thống nhất ngay từ đầu để tránh hiểu lầm và làm lại.",
        NB, 'Hành vi: làm việc nhóm liên phòng ban'),

    mcq('e4-m4-08',
        r"Đồng nghiệp muốn bỏ qua bước đánh giá an toàn để ra mắt trợ lý nhân sự trước một sự kiện của công ty, nói rằng bước đó làm chậm tiến độ 2 tuần. Bạn thấy mô hình vẫn trả lời sai một số câu về chế độ phép. Cách ứng xử tốt nhất là gì?",
        "Trình bày dữ liệu lỗi và rủi ro cụ thể, rồi đề xuất ra mắt pilot nhỏ có giám sát trong khi hoàn tất đánh giá",
        [("Đồng ý để giữ hòa khí và tự mình kiểm tra lại sau khi sản phẩm đã ra mắt rồi ghi lại các lỗi phát hiện để sửa ở phiên bản sau", "Né tránh xung đột khiến người dùng gặp thông tin sai trước khi lỗi được xử lý."),
         ("Báo cáo thẳng lên cấp trên mà không trao đổi trước với đồng nghiệp để bảo vệ quy trình", "Bỏ qua trao đổi trực tiếp làm giảm tin cậy trong nhóm; nên thử thống nhất bằng dữ liệu trước."),
         ("Phản đối quyết liệt trước cả nhóm và từ chối tham gia cho tới khi mọi yêu cầu của mình được chấp nhận", "Đối đầu cảm tính ít giúp tìm giải pháp; cần đưa ra bằng chứng và phương án thay thế khả thi.")],
        "Giải quyết bất đồng hiệu quả là dùng dữ liệu và rủi ro cụ thể rồi đề xuất phương án dung hòa như pilot có giám sát, vừa đáp ứng tiến độ vừa bảo đảm an toàn.",
        HI, 'Hành vi: xử lý bất đồng, đề xuất phương án pilot'),
    mcq('e4-m4-09',
        r"Công ty logistics thử trợ lý nội bộ cho bộ phận điều phối. Quản lý cần chọn chỉ số để quyết định có tiếp tục đầu tư hay không. Bộ chỉ số nào phản ánh giá trị thực tế tốt nhất?",
        "Tỷ lệ câu hỏi được giải quyết đúng không cần chuyển người, thời gian xử lý trung bình và chi phí so với lợi ích tiết kiệm được",
        [("Tổng số lượt chat mỗi ngày và số người đã thử đăng nhập vào trợ lý cùng số lượng tính năng đã được bổ sung sau mỗi tuần", "Số lượt dùng chỉ cho thấy mức độ quan tâm, không cho biết trợ lý có trả lời đúng hay tiết kiệm được chi phí."),
         ("Số tham số của mô hình và tốc độ phản hồi trên máy chủ thử nghiệm", "Đây là chỉ số kỹ thuật, không cho biết tác động tới công việc và chi phí của doanh nghiệp."),
         ("Ý kiến của nhóm phát triển về độ hài lòng với sản phẩm vừa tạo ra", "Nhóm phát triển có thiên kiến; cần số liệu khách quan từ người dùng và vận hành.")],
        "KPI nên gắn với mục tiêu kinh doanh: chất lượng giải quyết, thời gian và chi phí–lợi ích, để quyết định đầu tư dựa trên bằng chứng chứ không chỉ mức độ sử dụng.",
        HI, 'Logic: chọn KPI và chi phí–lợi ích'),

    mcq('e4-m4-10',
        r"Một trường muốn đưa công cụ AI gợi ý phản hồi bài làm cho học viên. Trước khi triển khai thử, bước nào giúp quản lý rủi ro đúng cách nhất?",
        "Đánh giá rủi ro về độ chính xác, dữ liệu học viên và công bằng, xác định người chịu trách nhiệm và thông báo cho học viên trước",
        [("Triển khai thử trước rồi mới xin ý kiến ban giám hiệu nếu nhận được khiếu nại", "Rủi ro cần được đánh giá và phê duyệt trước, không xử lý sau khi sự cố đã xảy ra."),
         ("Chỉ kiểm tra công cụ chạy ổn định về mặt kỹ thuật vì đó là rủi ro duy nhất", "Rủi ro còn gồm sai nội dung, quyền riêng tư và công bằng, không chỉ lỗi kỹ thuật."),
         ("Giao hoàn toàn cho nhà cung cấp công cụ chịu trách nhiệm về mọi vấn đề phát sinh", "Nhà trường vẫn chịu trách nhiệm với học viên; cần có người phụ trách nội bộ.")],
        "Trước khi triển khai cần đánh giá rủi ro toàn diện, phân công trách nhiệm và minh bạch với người dùng; trách nhiệm không thể chuyển hết cho bên cung cấp.",
        NB, 'Hành vi: đánh giá rủi ro và xin phép trước khi triển khai'),
]

M3_EXTRA2 = [
    mcq('e4-m3-26',
        r"Một bộ dữ liệu về căn hộ có các cột diện tích, số phòng ngủ, tầng và giá bán; mô hình được huấn luyện để dự đoán giá bán. Phát biểu nào về Feature, Label và Ground Truth là đúng?",
        "Diện tích, số phòng ngủ và tầng là Feature; giá bán là Label, và giá bán thực tế trong dữ liệu đóng vai trò Ground Truth để so sánh với dự đoán",
        [("Giá bán là Feature vì nó là cột quan trọng nhất; diện tích và tầng là Label, còn Ground Truth là giá trung bình của các căn hộ khác", "Label là đại lượng cần dự đoán, tức giá bán; các cột còn lại là đầu vào (Feature)."),
         ("Ground Truth là giá do mô hình dự đoán ra sau khi huấn luyện xong", "Ground Truth là giá trị thật đã biết, dùng để chấm kết quả; giá mô hình đưa ra là prediction."),
         ("Mọi cột đều là Label vì chúng đều là thông tin có trong tập dữ liệu", "Chỉ cột mục tiêu cần dự đoán mới là Label; các cột đầu vào là Feature.")],
        "Feature là đầu vào mô tả mẫu, Label là giá trị mục tiêu cần dự đoán, và Ground Truth là giá trị thật dùng làm chuẩn để đánh giá dự đoán của mô hình.",
        NB, 'ML: Feature, Label, Ground Truth'),

    mcq('e4-m3-27',
        r"Mô hình Linear Regression đã học đường $\hat{y}=2x+1$. Trên 3 mẫu $(x,y)$: $(1,4)$, $(2,5)$, $(3,10)$, MSE xấp xỉ bao nhiêu?",
        r"$\approx 3.33$",
        [(r"$10$", "Đây là tổng bình phương sai số $1+0+9$, chưa chia cho số mẫu."),
         (r"$\approx 1.33$", "Đây là MAE (trung bình trị tuyệt đối sai số), không phải MSE."),
         (r"$\approx 1.83$", "Đây là RMSE, tức căn bậc hai của MSE.")],
        r"Dự đoán $[3,5,7]$, sai số $[-1,0,-3]$, bình phương $[1,0,9]$. $\text{MSE}=\frac{1}{3}(1+0+9)=\frac{10}{3}\approx3.33$. Linear Regression chọn đường làm MSE nhỏ nhất.",
        VD, 'ML: Linear Regression và MSE'),

    mcq('e4-m3-28',
        r"Bộ dữ liệu phát hiện giao dịch gian lận có 10.000 mẫu, trong đó chỉ 100 mẫu gian lận. Một mô hình luôn đoán giao dịch bình thường đạt Accuracy $99\%$. Cách tiếp cận hợp lý để xử lý Imbalanced Dataset là gì?",
        "Dùng Precision, Recall, F1 làm thước đo và áp dụng resampling hoặc class weight để mô hình chú ý hơn tới lớp hiếm",
        [("Chỉ cần Accuracy $99\\%$ là đủ tốt, vì phần lớn dự đoán đều đúng và không cần thêm bước xử lý nào khác cho dữ liệu", "Mô hình luôn đoán lớp phổ biến vẫn có Accuracy cao nhưng bỏ sót mọi giao dịch gian lận (Recall bằng 0)."),
         ("Xoá bớt các mẫu gian lận để hai lớp có tỷ lệ giống thực tế hơn", "Xoá lớp hiếm làm mất thêm thông tin quý; nếu cân bằng thì phải tăng lớp hiếm hoặc giảm lớp phổ biến."),
         ("Tăng số epoch huấn luyện cho tới khi Loss bằng 0 để mô hình tự học được lớp hiếm", "Huấn luyện lâu hơn không giải quyết mất cân bằng và dễ gây overfitting.")],
        r"Với dữ liệu mất cân bằng, Accuracy gây hiểu lầm: mô hình luôn đoán lớp đa số đạt $99\%$ nhưng Recall của lớp gian lận bằng 0. Nên dùng Precision/Recall/F1 và xử lý bằng resampling hoặc class weight.",
        HI, 'ML: Imbalanced Dataset'),

    mcq('e4-m3-29',
        r"Một nhóm muốn tinh chỉnh mô hình ngôn ngữ lớn cho miền riêng nhưng GPU hạn chế. Phát biểu nào về PEFT/LoRA so với Full Fine-tuning là đúng?",
        "LoRA giữ nguyên trọng số gốc và chỉ huấn luyện thêm một lượng nhỏ tham số bổ sung nên tiết kiệm bộ nhớ và chi phí",
        [("LoRA cập nhật toàn bộ trọng số của mô hình nên cần nhiều tài nguyên hơn Full Fine-tuning vì phải lưu thêm nhiều bản sao trọng số", "Full Fine-tuning mới cập nhật toàn bộ trọng số; LoRA chỉ huấn luyện số nhỏ tham số thêm vào."),
         ("PEFT huấn luyện lại mô hình từ đầu bằng dữ liệu rất lớn nên không cần mô hình tiền huấn luyện", "PEFT bắt đầu từ mô hình đã tiền huấn luyện; huấn luyện từ đầu là Pretraining."),
         ("LoRA chỉ thay đổi câu lệnh đầu vào mà không đụng đến bất kỳ tham số nào", "Đó là Prompt Engineering; LoRA vẫn huấn luyện một số tham số bổ sung.")],
        "PEFT (như LoRA) đóng băng trọng số gốc và chỉ huấn luyện các ma trận nhỏ bổ sung, giúp giảm bộ nhớ và chi phí so với Full Fine-tuning cập nhật mọi trọng số.",
        NB, 'DL: PEFT/LoRA vs Full Fine-tuning'),
    mcq('e4-m3-30',
        r"Vì sao một Perceptron đơn lẻ không giải được bài toán XOR, còn MLP có lớp ẩn thì giải được?",
        "XOR không tách tuyến tính được; lớp ẩn cùng Activation phi tuyến giúp mạng học được ranh giới phi tuyến",
        [("XOR có quá ít mẫu để Perceptron học nên chỉ cần thêm dữ liệu là giải được", "Vấn đề không nằm ở số mẫu mà ở chỗ Perceptron chỉ tạo ranh giới tuyến tính."),
         ("MLP giải được vì nó dùng nhiều Perceptron tuyến tính xếp chồng mà không cần Activation", "Xếp chồng các lớp tuyến tính vẫn tương đương một phép biến đổi tuyến tính; cần Activation phi tuyến."),
         ("Perceptron chỉ xử lý được đầu vào âm nên không nhận các giá trị 0 và 1", "Perceptron nhận mọi giá trị số; hạn chế là ranh giới quyết định tuyến tính.")],
        "Perceptron đơn là bộ phân loại tuyến tính nên không tách được XOR. MLP với lớp ẩn và Activation phi tuyến biểu diễn được các ranh giới phi tuyến.",
        NB, 'DL: Perceptron vs MLP, XOR'),

    mcq('e4-m3-31',
        r"Bộ lọc thư rác Naive Bayes: $P(\text{spam})=0.3$. Từ “khuyến mãi” xuất hiện trong $60\%$ thư spam và $10\%$ thư thường. Thư có từ này thì xác suất là spam xấp xỉ bao nhiêu?",
        r"$0.72$",
        [(r"$0.6$", r"Đây chỉ là $P(\text{từ}\mid\text{spam})$, chưa dùng định lý Bayes."),
         (r"$0.18$", r"Đây là tử số $P(\text{spam})\cdot P(\text{từ}\mid\text{spam})$, chưa chia cho xác suất xuất hiện của từ."),
         (r"$\approx 0.857$", "Đây là kết quả khi bỏ qua xác suất tiên nghiệm của hai lớp.")],
        r"$P(\text{spam}\mid\text{từ})=\frac{0.3\cdot0.6}{0.3\cdot0.6+0.7\cdot0.1}=\frac{0.18}{0.25}=0.72$. Naive Bayes dựa trên định lý Bayes và giả định các đặc trưng độc lập có điều kiện.",
        VD, 'ML algorithms: Naive Bayes'),

    mcq('e4-m3-32',
        r"Tập train có 2400 mẫu, batch size $=64$, huấn luyện 5 epoch (mỗi epoch duyệt hết dữ liệu, batch cuối có thể nhỏ hơn). Tổng số lần cập nhật trọng số (iteration) là bao nhiêu?",
        r"$190$",
        [(r"$185$", "Đây là kết quả khi làm tròn xuống số batch mỗi epoch; batch cuối nhỏ vẫn tạo một lần cập nhật."),
         (r"$38$", "Đây chỉ là số iteration của một epoch."),
         (r"$12000$", "Đây là tổng số mẫu được duyệt qua trong 5 epoch, không phải số lần cập nhật.")],
        r"Mỗi epoch có $\lceil 2400/64\rceil=\lceil 37.5\rceil=38$ iteration, nên 5 epoch có $38\times5=190$ iteration.",
        VD, 'Training: epoch, batch size, iteration'),

    mcq('e4-m3-33',
        r"Trong k-fold Cross-validation (ví dụ $k=5$), quy trình đúng là gì?",
        "Chia dữ liệu thành 5 phần, lần lượt dùng mỗi phần làm validation và 4 phần còn lại để train, rồi lấy trung bình kết quả",
        [("Chia dữ liệu thành 5 phần và chỉ huấn luyện trên phần đầu tiên để tiết kiệm thời gian", "Chỉ dùng một phần không tận dụng dữ liệu và không đánh giá được độ ổn định của mô hình."),
         ("Huấn luyện 5 lần trên cùng toàn bộ dữ liệu rồi chọn lần có Loss train thấp nhất", "Đánh giá bằng Loss train không đo khả năng tổng quát hoá; mỗi lần phải có phần validation riêng."),
         ("Lặp 5 lần việc chia ngẫu nhiên tập test và dùng test để chọn hyperparameters", "Dùng test để chọn hyperparameters làm rò rỉ thông tin; k-fold dùng các fold validation.")],
        "k-fold chia dữ liệu thành $k$ fold, mỗi fold lần lượt làm validation đúng một lần; kết quả trung bình cho ước lượng ổn định hơn một lần chia duy nhất.",
        NB, 'ML: k-fold Cross-validation'),
]

if __name__ == "__main__":
    verify_mcq(M4_NEW + M3_EXTRA2, 18, {'nhận biết': 8, 'hiểu': 6, 'vận dụng': 4})
