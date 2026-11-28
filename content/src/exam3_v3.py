from lib import mcq, verify_mcq
import math

M3_EXTRA3 = []

# 1 Linear Regression + MSE (nhận biết)
M3_EXTRA3.append(mcq(
    'e3-m3-34',
    r"Linear Regression dùng để dự đoán loại đầu ra nào, và hàm loss thường dùng là gì?",
    r"Giá trị liên tục; loss thường dùng là MSE",
    [
        (r"Nhãn rời rạc theo lớp; loss thường dùng là Cross-entropy",
         r"Gán lớp rời rạc là việc của bài toán phân loại, còn Linear Regression dự đoán số liên tục."),
        (r"Cụm dữ liệu chưa có nhãn; loss thường dùng là MSE",
         r"Linear Regression là Supervised Learning, cần nhãn là giá trị thật để so sánh với dự đoán."),
        (r"Giá trị liên tục; loss thường dùng là Accuracy",
         r"Accuracy là thước đo của phân loại, không phải hàm loss dùng cho giá trị liên tục."),
    ],
    r"Linear Regression học một đường (hoặc mặt phẳng) để dự đoán một số liên tục như chi phí điều trị. MSE là trung bình bình phương sai số giữa giá trị dự đoán và giá trị thật, càng nhỏ thì mô hình càng khớp dữ liệu.",
    'nhận biết', 'Linear Regression, MSE'))

# 2 Logistic Regression + Sigmoid (hiểu)
M3_EXTRA3.append(mcq(
    'e3-m3-35',
    r"Dù tên có chữ 'regression', Logistic Regression thực chất hoạt động thế nào?",
    r"Là mô hình phân loại: Sigmoid cho xác suất trong $(0,1)$, rồi so với ngưỡng để ra nhãn",
    [
        (r"Là mô hình hồi quy: dự đoán trực tiếp một giá trị liên tục bất kỳ, không cần ngưỡng",
         r"Đầu ra của Logistic Regression là xác suất trong $(0,1)$ dùng để phân loại, không phải số liên tục bất kỳ."),
        (r"Là mô hình phân cụm: tự chia dữ liệu chưa có nhãn thành các nhóm giống nhau",
         r"Logistic Regression là Supervised Learning và cần nhãn; phân cụm mới là Unsupervised Learning."),
        (r"Là mô hình phân loại: Sigmoid làm tổng các đầu ra của mọi lớp luôn bằng $1$",
         r"Đó là đặc điểm của Softmax; Sigmoid chỉ nén một giá trị vào khoảng $(0,1)$."),
    ],
    r"Logistic Regression tính một tổng có trọng số rồi đưa qua hàm Sigmoid để ra xác suất trong $(0,1)$. Muốn có nhãn, ta so xác suất với một ngưỡng; vì vậy nó là mô hình phân loại dù tên có 'regression'.",
    'hiểu', 'Logistic Regression, Sigmoid'))

# 3 Decision Tree vs Random Forest (hiểu)
M3_EXTRA3.append(mcq(
    'e3-m3-36',
    r"Random Forest tạo ra sự đa dạng giữa các cây quyết định bằng cách nào?",
    r"Mỗi cây học trên một mẫu bootstrap và mỗi lần chia nhánh chỉ xét một tập feature ngẫu nhiên",
    [
        (r"Mỗi cây dùng một thuật toán tối ưu khác nhau để cực tiểu hóa cùng một hàm Loss",
         r"Các cây được dựng bằng cách chia nhánh theo tiêu chí như Gini, không phải bằng nhiều thuật toán tối ưu khác nhau."),
        (r"Mỗi cây được gán nhãn lớp khác nhau trước khi huấn luyện để chuyên môn hóa",
         r"Nhãn là dữ liệu của bài toán và dùng chung cho mọi cây; sự khác biệt đến từ lấy mẫu ngẫu nhiên."),
        (r"Mỗi cây được huấn luyện lần lượt để sửa lỗi của cây đứng ngay trước nó",
         r"Đó là Boosting; Random Forest huấn luyện các cây độc lập rồi lấy đa số hoặc trung bình."),
    ],
    r"Random Forest lấy mẫu bootstrap (có hoàn lại) cho từng cây và chỉ cho mỗi lần chia nhánh xét một tập feature ngẫu nhiên. Nhờ vậy các cây khác nhau, lỗi của chúng ít tương quan và khi tổng hợp thì giảm phương sai so với một Decision Tree đơn lẻ.",
    'hiểu', 'Decision Tree, Random Forest'))

M3_EXTRA3.append(mcq(
    'e3-m3-37',
    r"Một Perceptron chấm điểm tín dụng nhận $x=(2,\,1,\,3)$, trọng số $w=(0{,}5,\,-0{,}4,\,0{,}3)$, bias $b=-2$ và dùng hàm bậc thang (đầu ra $1$ nếu $z\ge 0$, ngược lại $0$). Đầu ra của Perceptron là gì?",
    r"$z=-0{,}5$ nên hàm bậc thang cho đầu ra $0$",
    [
        (r"$z=1{,}5$ nên hàm bậc thang cho đầu ra $1$",
         r"Cách tính này quên cộng bias $b=-2$; có bias thì $z=1{,}5-2=-0{,}5$."),
        (r"$z=3{,}5$ nên hàm bậc thang cho đầu ra $1$",
         r"Bias $-2$ phải được cộng vào tổng có trọng số, không phải trừ đi."),
        (r"$z=-0{,}5$ nên hàm bậc thang cho đầu ra $-0{,}5$",
         r"Hàm bậc thang chỉ trả về $0$ hoặc $1$, nó không giữ nguyên giá trị của $z$."),
    ],
    r"Perceptron tính $z=\sum w_i x_i + b = 1-0{,}4+0{,}9-2=-0{,}5$. Vì $z<0$, hàm bậc thang cho đầu ra $0$; nếu quên bias, ta sẽ ra $z=1{,}5$ và kết luận sai.",
    'vận dụng', 'Perceptron'))

# 5 LSTM (nhận biết)
M3_EXTRA3.append(mcq(
    'e3-m3-38',
    r"Trong LSTM, cell state cùng các cổng (gate) có vai trò gì?",
    r"Giữ và điều khiển thông tin dài hạn, giúp nhớ phụ thuộc xa",
    [
        (r"Quét chuỗi bằng kernel để trích đặc trưng cục bộ",
         r"Đó là việc của lớp Convolution; LSTM không dùng kernel mà đọc chuỗi từng bước."),
        (r"Tính trọng số chú ý giữa mọi cặp vị trí trong cả chuỗi",
         r"Đó là cơ chế Attention của Transformer, không phải của LSTM."),
        (r"Chuẩn hóa đầu ra mỗi lớp theo mini-batch cho ổn định",
         r"Đó là vai trò của Batch Normalization, không liên quan đến các cổng của LSTM."),
    ],
    r"LSTM có một cell state chạy qua các bước thời gian như một 'băng chuyền' thông tin. Ba cổng forget, input và output quyết định bỏ gì, thêm gì và xuất gì, nên thông tin quan trọng từ xa vẫn được giữ lại.",
    'nhận biết', 'LSTM'))

# 6 GRU vs LSTM (hiểu)
M3_EXTRA3.append(mcq(
    'e3-m3-39',
    r"So với LSTM, GRU khác biệt chính ở điểm nào?",
    r"Ít cổng và ít tham số hơn, nhưng hiệu năng thường tương đương",
    [
        (r"Nhiều cổng và tham số hơn nên luôn chính xác hơn trên mọi bài toán",
         r"GRU có ít cổng hơn (hai cổng so với ba cổng), và không kiến trúc nào luôn thắng."),
        (r"Không có cổng nào nên thực chất giống hệt RNN thuần",
         r"GRU vẫn có cổng update và reset để điều khiển luồng thông tin."),
        (r"Bỏ hoàn toàn trạng thái ẩn nên không nhớ được bước trước",
         r"GRU vẫn có hidden state; nó chỉ gộp bớt thành phần so với LSTM."),
    ],
    r"GRU là phiên bản gọn hơn của LSTM: dùng hai cổng (update, reset) thay vì ba và không có cell state riêng. Nhờ ít tham số, GRU huấn luyện nhanh hơn mà thường đạt chất lượng gần với LSTM.",
    'hiểu', 'GRU, LSTM'))

# 7 Autoencoder (nhận biết)
M3_EXTRA3.append(mcq(
    'e3-m3-40',
    r"Autoencoder có cấu trúc và mục tiêu huấn luyện như thế nào?",
    r"Encoder nén đầu vào thành biểu diễn nhỏ, Decoder giải nén để tái tạo đầu vào",
    [
        (r"Encoder gán nhãn cho đầu vào, Decoder kiểm tra nhãn đó đúng hay sai",
         r"Autoencoder không gán nhãn; mục tiêu của nó là tái tạo lại đầu vào."),
        (r"Một mạng tạo dữ liệu giả, một mạng khác phân biệt dữ liệu thật với giả",
         r"Đó là mô tả của GAN, không phải Autoencoder."),
        (r"Encoder dịch đầu vào sang văn bản, Decoder dịch văn bản thành nhãn",
         r"Autoencoder không chuyển giữa các dạng dữ liệu khác nhau; đầu ra cùng dạng với đầu vào."),
    ],
    r"Autoencoder gồm Encoder nén dữ liệu thành vector nhỏ (latent) và Decoder giải nén để dựng lại đầu vào. Loss là sai khác giữa đầu vào và bản tái tạo nên không cần nhãn, thường dùng để giảm chiều hoặc phát hiện bất thường.",
    'nhận biết', 'Autoencoder'))

# 8 Tanh vs Sigmoid (nhận biết)
assert round(math.tanh(2), 4) == 0.964 and -1 < math.tanh(-5) < 0
sig = lambda t: 1 / (1 + math.exp(-t))
assert 0 < sig(-5) < sig(5) < 1

M3_EXTRA3.append(mcq(
    'e3-m3-41',
    r"Khoảng giá trị đầu ra của Tanh và Sigmoid lần lượt là gì?",
    r"Tanh trong $(-1,1)$, Sigmoid trong $(0,1)$",
    [
        (r"Tanh cho đầu ra trong $(0,1)$, Sigmoid cho đầu ra trong $(-1,1)$",
         r"Hai khoảng bị đảo ngược: Sigmoid nằm trong $(0,1)$, còn Tanh nằm trong $(-1,1)$."),
        (r"Cả Tanh và Sigmoid đều cho đầu ra trong $(0,1)$",
         r"Tanh có thể cho giá trị âm, ví dụ $\tanh(-2)\approx-0{,}96$."),
        (r"Tanh cho đầu ra trong $[0,+\infty)$, Sigmoid cho đầu ra trong $(0,1)$",
         r"Khoảng $[0,+\infty)$ là của ReLU; Tanh bị chặn trong $(-1,1)$."),
    ],
    r"Sigmoid nén mọi số thực vào $(0,1)$, còn Tanh nén vào $(-1,1)$ và có tâm tại $0$. Vì Tanh cho cả giá trị âm lẫn dương nên đầu ra cân bằng quanh $0$ hơn.",
    'nhận biết', 'Tanh, Sigmoid'))

# 9 MAE vs MSE (vận dụng)
errs = [1, 2, 1, 2, 15]
n = len(errs)
mae = sum(abs(e) for e in errs) / n
mse = sum(e * e for e in errs) / n
rmse = math.sqrt(mse)
assert mae == 4.2 and mse == 47.0
assert round(rmse, 2) == 6.86
assert sum(abs(e) for e in errs) == 21 and sum(e * e for e in errs) == 235
clean = errs[:-1]
mae_c = sum(abs(e) for e in clean) / 4
mse_c = sum(e * e for e in clean) / 4
assert mae_c == 1.5 and mse_c == 2.5
assert round(mse / mse_c, 1) == 18.8 and round(mae / mae_c, 1) == 2.8

M3_EXTRA3.append(mcq(
    'e3-m3-42',
    r"Mô hình dự đoán số tiền bồi thường cho $5$ hồ sơ có các sai số tuyệt đối (triệu đồng) là $1,\,2,\,1,\,2,\,15$ (một outlier). Tính MAE và MSE, rồi cho biết nhận xét nào đúng?",
    r"MAE $=4{,}2$ và MSE $=47$; MSE tăng mạnh hơn nhiều do outlier bị bình phương",
    [
        (r"MAE $=47$ và MSE $=4{,}2$; MAE nhạy với outlier hơn do tính trên giá trị lớn",
         r"Hai kết quả bị đảo: MAE $=21/5=4{,}2$ còn MSE $=235/5=47$, và MSE mới là chỉ số nhạy với outlier hơn."),
        (r"MAE $=4{,}2$ và MSE $\approx6{,}86$; hai chỉ số nhạy với outlier như nhau",
         r"$6{,}86$ là căn bậc hai của MSE (RMSE), không phải MSE; MSE bằng $235/5=47$."),
        (r"MAE $=21$ và MSE $=235$; MSE nhạy với outlier hơn vì giá trị lớn hơn",
         r"Đã quên chia cho $n=5$: MAE $=21/5=4{,}2$ và MSE $=235/5=47$."),
    ],
    r"MAE $=(1+2+1+2+15)/5=4{,}2$ và MSE $=(1+4+1+4+225)/5=47$. Bỏ outlier thì MAE chỉ là $1{,}5$ (tăng khoảng $2{,}8$ lần) còn MSE là $2{,}5$ (tăng khoảng $18{,}8$ lần), vì bình phương làm sai số lớn bị khuếch đại.",
    'vận dụng', 'MAE, MSE'))

# 10 LayerNorm vs BatchNorm (hiểu)
M3_EXTRA3.append(mcq(
    'e3-m3-43',
    r"LayerNorm khác BatchNorm ở điểm nào?",
    r"Chuẩn hóa trên các feature của từng mẫu, không phụ thuộc batch size",
    [
        (r"Chuẩn hóa mỗi feature qua cả batch, nên phụ thuộc batch size",
         r"Đó chính là cách làm của BatchNorm, không phải của LayerNorm."),
        (r"Chuẩn hóa nhãn đầu ra thay vì giá trị kích hoạt trong mạng",
         r"LayerNorm chuẩn hóa các giá trị kích hoạt bên trong mạng, không phải nhãn đầu ra."),
        (r"Thay thế hàm loss nên mô hình không cần học trọng số",
         r"LayerNorm chỉ là một lớp chuẩn hóa, không thay loss và mô hình vẫn học trọng số bình thường."),
    ],
    r"BatchNorm lấy trung bình và phương sai của mỗi feature trên cả mini-batch, nên không ổn định khi batch quá nhỏ. LayerNorm tính các thống kê này trên toàn bộ feature của chính một mẫu, vì vậy chạy tốt với batch size bất kỳ và hay dùng trong Transformer.",
    'hiểu', 'LayerNorm, BatchNorm'))


if __name__ == "__main__":
    verify_mcq(M3_EXTRA3, 10, {'nhận biết': 4, 'hiểu': 4, 'vận dụng': 2})
