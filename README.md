# Beyond AUC

Thư viện nghiên cứu và ôn bảo vệ tiếng Việt. **Beyond_AUC_Revised.pdf (8 trang)** là nguồn của phần nghiên cứu. Ngân hàng hỏi đáp dùng bộ chuẩn **AlgoVenture_On_Bao_Ve.html** do người dùng cung cấp, dẫn riêng tới slide và Report tương ứng.

- 3 bài học, 24 phần, 21 ví dụ tính/đọc kết quả.
- 74 thuật ngữ, 11 hồ sơ công thức, 24 biểu thức và 18 ví dụ trong hồ sơ.
- 47 kết luận gắn nguồn, 12 mục giới hạn và 5 bảng được chép từ PDF.
- 119 câu hỏi Việt–Anh: 89 theo slide, 12 tổng quát, 18 phản biện; giữ 99 bối cảnh và nguồn dẫn. Có lọc chủ đề/slide và chọn Tiếng Việt, English hoặc Việt–Anh.
- 15 phiếu theo danh mục tham khảo; chưa nhận đã thẩm định toàn văn 15 nguồn trong đợt Revised.

Website: [beyond-auc.vercel.app](https://beyond-auc.vercel.app). Mở `#research` để xem nguồn nghiên cứu, `#evidence/tables` để đọc năm bảng, `#qa` để ôn đủ 119 câu. Các nhóm: `#qa/slides`, `#qa/general`, `#qa/critical`; liên kết riêng ví dụ `#question/AV-001`.

## Chạy và build

```sh
npm ci --ignore-scripts
npm run build
npm run dev
```

Hoặc mở `dist/index.html` trực tiếp; nội dung chạy ngoại tuyến, nguồn bên ngoài cần Internet. Tiến độ lưu ở trình duyệt và tách theo hash bản PDF. Mã trong `src`, nội dung trong `content/research-snapshot.json` và `content/questions_vi.json`; `dist` là bản xuất bản.

Build dùng snapshot Revised trong repo, không đọc kho `phase2` cũ hoặc cần file PDF ở ngoài repo. Vercel dùng `node scripts/build-static.mjs` và output `dist`. GitHub Actions kiểm build, tests và nội dung.

## Kiểm chứng

```sh
npm test
npm run check
```

Checker xác minh hash PDF/CSV/ảnh và các ràng buộc của phần Revised; riêng hỏi đáp, đối chiếu toàn bộ 119 câu/đáp án Việt–Anh/bối cảnh với snapshot nguồn HTML. Browser QA dùng Playwright (`scripts/browser-revised-qa.mjs` và `scripts/browser-faq-qa.mjs`, truyền đường dẫn thư mục Node modules có Playwright).

**Mức bằng chứng:** số được chép và đối chiếu ảnh trang của Revised. Chưa tính lại metric, train, rollout hoặc bootstrap tương ứng bản này. Repo website không là repo tái lập thí nghiệm đầy đủ; không chứa learner logs, submissions, weights hay credentials.

Phần nghiên cứu Revised dùng BKT không quên. Các câu hỏi mới có nội dung IRT, QID ablation hoặc stopping được giữ theo slide/Report của bộ chuẩn, không gán thành kết quả của PDF Revised. Nguồn và cách đánh số slide được ghi tại từng câu. Việc nhập câu hỏi không phải xác minh lại mọi kết luận trong báo cáo.

## Biên tập lại từ PDF

Các script `author-revised*.py` giữ phần nghiên cứu tiếng Việt có cấu trúc. Thứ tự: `extract-revised-tables.py` → `author-revised-learning.py` → `author-revised-lessons.py` → `prepare-revised-assets.py` → build → `seal-assets.mjs` → check/browser QA. Python cần pypdf, pypdfium2, matplotlib và Pillow. Đây là quy trình biên tập, không phải pipeline thí nghiệm.

## Nhập lại bộ hỏi đáp

```sh
python scripts/import-defense-html.py PATH_TO_HTML
npm run build
npm run check
```

Importer chỉ đọc JSON literal, không chạy JavaScript của HTML. `content/defense/source.json` giữ dữ liệu câu hỏi/slide/nguồn đã trích; `import-receipt.json` ghi hash và độ phủ. Chỉ gộp mục trùng cả hai ngôn ngữ, đáp án và bối cảnh. Lần nhập hiện tại không có câu trùng hoàn toàn nên giữ đủ 119. Build/clone/Vercel không cần file HTML trong Downloads, không dùng font hoặc ảnh nhúng của file đó.

Chi tiết lần thay bộ câu hỏi: [DEFENSE_BANK_IMPORT.md](docs/DEFENSE_BANK_IMPORT.md).

Hướng dẫn đối chiếu project gốc: [OVERLEAF_REVISED_ALIGNMENT.md](docs/OVERLEAF_REVISED_ALIGNMENT.md).
