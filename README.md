# Beyond AUC

Thư viện học nghiên cứu bằng tiếng Việt, bám **ICIIT2027_BeyondAUC.pdf** và bộ bằng chứng ASSIST2009/ASSIST2017/CSEDM đã tổng hợp.

## Nội dung

- 3 bài mẫu, 26 phần và 19 ví dụ trong bài.
- 74 thuật ngữ, 11 hồ sơ công thức, 46 biểu thức và 24 ví dụ của hồ sơ.
- 47 kết luận có truy nguồn, 73 bảng trích bằng chứng và 12 mục giới hạn.
- **60 câu hỏi–trả lời nền tảng và 10 câu phản biện riêng**, mỗi câu có liên kết tới bài học, CT/KL/TH và vị trí trong bản chuẩn.
- 14 phiếu lý thuyết, 68 bản ghi nguồn và đề cương 14 bài chuyên sâu (ghi rõ trạng thái đề cương).

Trang hỏi đáp: `#qa`; phản biện: `#qa/critical`; ví dụ liên kết riêng: `#question/PB-01`.

## Chạy trên máy

Mở `dist/index.html` hoặc nhấp đúp `MO_WEB.cmd`. Nội dung tĩnh chạy ngoại tuyến; các bài báo bên ngoài cần Internet. Tiến độ đọc lưu tại trình duyệt, không đồng bộ giữa thiết bị.

```sh
npm ci --ignore-scripts
npm run build
npm run dev
```

## Build độc lập và triển khai

Repo chứa mã giao diện, snapshot nội dung, ảnh công thức và tài liệu cần cho web. Clone mới hoặc Vercel có thể build bằng `node scripts/build-static.mjs`, không cần thư mục nghiên cứu `phase2` ngoài repo. `vercel.json` chọn output `dist`. Hash routing phục vụ các liên kết bài/câu hỏi ngay trên website tĩnh.

Khi chạy cạnh kho nghiên cứu gốc, `npm run build` có thể tái đóng gói từ nguồn sau khi kiểm các hash đã khóa. `content/research-snapshot.json` giữ nội dung nền; `content/questions_vi.json` là bản biên tập 70 câu. Sửa giao diện trong `src`, không sửa trực tiếp file sinh tự động trong `dist`.

## Kiểm tra

```sh
npm test
npm run check
```

GitHub Actions kiểm build độc lập, ví dụ tính, tìm kiếm/lọc và liên kết/hashes nội dung. Kiểm tra trình duyệt được lưu cục bộ ở `qa/`; các tệp QA và credentials không được đưa lên repo. Khi không có kho nguồn gốc, checker chỉ xác minh snapshot và assets trong repo, không nhận vừa audit lại các tệp nghiên cứu ngoài repo.

## Phạm vi bằng chứng

Kết quả là mô phỏng có điều kiện theo world, policy, endpoint và family. Chưa thiết lập learning benefit trên học viên thật, equivalence giữa kiến trúc hoặc GEG tối ưu dài hạn. Câu phản biện phân biệt bằng chứng hiện có, phần còn thiếu và đề xuất chưa thực hiện.

Repo này chứa **mã website**, không phải toàn bộ pipeline huấn luyện/tái lập study. Không chứa archive train, raw learner data, weights hoặc secrets. Các tệp PDF giữ snapshot biên soạn; TH-01 trên web dùng cập nhật nguồn mới nhất.

Tài liệu cấu hình triển khai: [Vercel static configuration](https://vercel.com/docs/project-configuration/vercel-json).
