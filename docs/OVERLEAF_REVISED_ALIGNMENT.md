# Đối chiếu project Overleaf với bản Revised

Project do chủ sở hữu cung cấp: https://www.overleaf.com/project/6ad9cc5cf2b89ebd65d60ac4

Nguồn chuẩn: `dist/documents/Beyond_AUC_Revised.pdf`, 8 trang, SHA-256 `1a6c55ba7b8946cdf8ddce58631476167b1af296972d26d461275fd162657784`.

## Trạng thái

Ngày 30/11/2026, phiên Chrome riêng mở project nhận “Restricted — you don’t have permission to load this page”. Chưa tải được `.tex`/`.bib`, chưa sửa hoặc compile project gốc. Không dựng LaTeX từ PDF rồi nhận là mã gốc. Cần đăng nhập tài khoản có quyền sửa hoặc liên kết chia sẻ quyền sửa.

## Nội dung cần kiểm sau khi có source

1. Xác định root/main document và bibliography đang dùng, tải backup source trước thay đổi.
2. Giữ tiêu đề “Beyond AUC: Prediction and Exercise-Sequencing Utility in Knowledge Tracing”, subtitle ba dataset và năm tác giả theo PDF.
3. Đối chiếu Bảng 1–5 bằng `content/revised/REV-T1.csv` đến `REV-T5.csv`. Không lấy số của bản ICIIT cũ thay số Revised.
4. Eq. (1): mẫu số KC bank; ΔU so Random; N chỉ khi oracle gap dương, không clipping. Eq. (2): (1−p̂) × mean T.
5. Protocol: BKT development-fitted, không quên; primary warm-up 10/horizon 30/menu 8/seed42. Không chèn IRT, QID ablation hoặc stopping như kết quả đã làm.
6. CI learner-paired sau gộp fold/seed trong learner, unadjusted; contrast A−B 2.000 draws. Correlation có cả fold-block và architecture-block, 1.200 draws.
7. Sensitivity: ba seed42–44, 11 scenario, cohort 354/330/100; không trộn với primary 531/337/101. Chưa có bảng cell/seed chi tiết trong PDF.
8. Kết luận: 8/12 GEG CI dương, tất cả ASSIST; CSEDM chưa rõ/N không xác định; dấu tương quan phụ thuộc block/seed. Không khẳng định kiến trúc thắng phổ quát hoặc hiệu quả học thật.
9. Giữ giới hạn: BKT-scored ASSIST còn thiếu; representation ablation/simulator độc lập/observed outcomes chưa có. Availability phân biệt report reconstruction và end-to-end reproduction.
10. Giữ đúng 15 references và phiên bản được paper viện dẫn; không tự sửa năm/bibliography hoặc số đo dựa trên đoán nhớ. Nếu phát hiện metadata cần sửa, ghi thành đề xuất có nguồn.
11. Compile, kiểm warnings/errors và đối chiếu PDF: đủ bảng, dấu âm, NA, CI, công thức, chú thích Figure 1. Chỉ báo hoàn tất sau khi xác minh bản build.

Mục này ghi công việc còn chờ quyền truy cập; không phải xác nhận Overleaf đã được cập nhật.
