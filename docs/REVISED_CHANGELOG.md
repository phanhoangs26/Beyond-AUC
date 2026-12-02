# Chuyển nguồn nghiên cứu sang Revised · 30/11/2026

Ghi chú ngày 02/12/2026: phần hỏi đáp trong lịch sử dưới đây đã được thay bằng bộ 119 câu do người dùng cung cấp. Xem `DEFENSE_BANK_IMPORT.md` cho trạng thái hiện hành; phần nghiên cứu vẫn theo PDF Revised.

## Nguồn chính

Chỉ dùng `Beyond_AUC_Revised.pdf`, 8 trang, SHA-256 `1a6c55ba7b8946cdf8ddce58631476167b1af296972d26d461275fd162657784`.

Đã đọc text và đối chiếu ảnh trang chứa phương pháp, công thức và Bảng 1–5. Năm bảng có 53 hàng dữ liệu trong CSV (3 + 12 + 12 + 18 + 8). Đây là kiểm số đã in, chưa tính lại từ dữ liệu train/rollout của Revised.

## Nội dung hiện hành

- Thêm `#research`: tác giả, câu hỏi nghiên cứu, protocol, kết quả và giới hạn, liên kết PDF chính.
- Biên tập lại ba bài học: 24 phần, 21 ví dụ. Ví dụ tự tạo và phép tính từ số PDF có nhãn riêng.
- 74 thuật ngữ; 11 hồ sơ với 24 biểu thức, 18 ví dụ. Biểu thức trong PDF được phân biệt với diễn giải toán chuẩn.
- 47 kết luận, 12 giới hạn; nguồn hiện hành chỉ gồm PDF và năm CSV chép bảng.
- Viết lại 60 câu nền tảng và 10 câu phản biện; mỗi câu liên kết đúng claim và trang/section Revised.
- 15 phiếu theo References mới, ghi rõ chưa thẩm định toàn văn nguồn gốc trong đợt này.
- Rút PDF bài học/bảng và CSV cũ khỏi tài liệu đang xuất bản; không kế thừa IRT, QID ablation, stopping hoặc Holm của phiên bản trước.
- Build độc lập từ snapshot trong repo, không tự đọc kho `phase2` cũ. Tiến độ học tách theo hash PDF.

## Các điểm kiểm đọc quan trọng

Biên tập lại mục hỏi đáp theo yêu cầu luyện bảo vệ: 60 câu đơn giản về mục tiêu, mô hình, dữ liệu, cách chọn bài, đánh giá và kết luận; 10 câu phản biện đều hỏi “Vì sao…”. Mỗi câu chỉ hiện một trả lời ngắn, bỏ các khối giải thích/bằng chứng/đề xuất lặp lại. Giữ citation Revised trong mục nguồn thu gọn và giữ nguyên các bảng kết quả.

- Bank câu/KC: ASSIST2009 13.814/118, ASSIST2017 488/83, CSEDM 50/18.
- Primary cohort 531/337/101; sensitivity cohort 354/330/100; không tráo hai nhóm.
- World duy nhất được nghiên cứu: BKT development-fitted, không quên; primary warm-up 10/horizon 30/menu 8/seed42.
- U có mẫu số KC bank; N chỉ khi oracle gap dương. CSEDM gap −0,00165 → N không xác định.
- 8/12 GEG CI dương, đều ASSIST; ΔU=0,00089–0,00202 tỷ phần KC, tương đương 0,089–0,202 điểm phần trăm.
- CI learner-paired chưa điều chỉnh. TC không luôn kém Random; CI chứa 0 không chứng minh equivalence.
- 18 contrast kiến trúc, bốn CI loại trừ 0 đều ở ASSIST2009; không có model thắng phổ quát.
- AUC–GEG ASSIST2017 primary ρ=0,464, nhưng architecture-block CI chứa 0; trung bình ba seed cho ρ âm và chưa phân định khỏi 0.
- 43/44 và 44/44 sensitivity cell không là các lần tái lập độc lập.

## Kiểm tra đã thực hiện

Build, năm core tests và checker đóng gói/truy nguồn đều qua. Browser QA kiểm 161 route nội dung cùng 70 route hỏi đáp, tìm kiếm/lọc, tiến độ, máy tính BKT, ảnh công thức và hiển thị 1440×1000/390×844. Không lỗi JavaScript hay tài nguyên, không tràn viewport điện thoại; bảng rộng có thanh cuộn riêng. Kết quả cục bộ nằm trong `qa/`, không đưa credentials hoặc hồ sơ trình duyệt lên repo.

## Chưa hoàn thành

Chưa sửa/compile Overleaf gốc vì project báo Restricted trong phiên truy cập. Các việc cần đối chiếu source được ghi tại `OVERLEAF_REVISED_ALIGNMENT.md`. Chưa có mapping supplement đúng Revised, độc lập tái chạy thí nghiệm, BKT-scored ASSIST, representation ablation, simulator độc lập hoặc lợi ích học thật. Các khoảng trống này được giữ trên web.
