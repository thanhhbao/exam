# AI Exam Prep

Ứng dụng web luyện đề thi đầu vào VinUni Practical AI: làm bài trắc nghiệm + lập trình Python, nộp bài, xem điểm và giải thích. Không tài khoản, không backend — mọi dữ liệu nằm trong `localStorage` của trình duyệt.

```bash
npm install
npm run dev      # http://localhost:5173
npm run build    # tsc + vite build
```

**Cần internet ở lần đầu dùng phần lập trình**: Pyodide (và NumPy/Pandas khi cần) và Monaco Editor được tải từ jsDelivr CDN rồi được trình duyệt cache. Nếu Monaco không tải được, editor tự chuyển sang `<textarea>`; nếu Pyodide không tải được, câu lập trình được đánh dấu "cần chấm thủ công" thay vì bị cho điểm sai.

## Định dạng đề thi (JSON)
Xem `src/data/sample-exam.json` (hoặc nút **Tải file mẫu** trong hộp thoại *Thêm đề thi*).

- `multiple_choice`: `question`, `options` (A–F), `correct_answer`, `explanation`, `points`.
- `coding`: `title`, `description`, `starter_code`, `entry_point`, `test_cases`, `reference_solution`, `explanation`, `points`; tuỳ chọn `requirements`, `constraints`, `examples`.
- Test case: `{"args": [...], "kwargs": {...}, "expected": ..., "hidden": true}`. Test `hidden` chỉ chạy lúc chấm điểm.
- Kiểu đặc biệt trong `args`/`expected`: `{"$ndarray": [...]}`, `{"$dataframe": [{...}]}`, `{"$series": [...]}`, `{"$tuple": [...]}`, `{"$set": [...]}`. Kết quả ndarray/DataFrame/Series được so sánh dưới dạng list / list các dòng; số thực so với sai số 1e-6.
- Văn bản hỗ trợ `` `code` ``, khối ```` ```code``` ````, `$công thức$` và `$$công thức$$` (KaTeX).

## Chấm điểm
- Trắc nghiệm: đúng/sai theo `points`. Lập trình: chạy từng test case trong Web Worker (Pyodide), điểm = `points × số test đạt / tổng test` (không so khớp văn bản với đáp án tham khảo).
- Câu lập trình không có test case → "cần chấm thủ công", không tính vào điểm. Điểm /100 = điểm đạt / tổng điểm các câu chấm được.
- Mỗi lần chạy có giới hạn thời gian (8 giây khi chạy code, 5 giây mỗi test); quá giờ thì worker bị terminate và khởi tạo lại.
