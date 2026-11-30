# Beyond AUC

Thư viện nghiên cứu tiếng Việt. **Beyond_AUC_Revised.pdf (8 trang)** là nguồn nghiên cứu chính duy nhất của phiên bản hiện hành.

- 3 bài học, 24 phần, 21 ví dụ tính/đọc kết quả.
- 74 thuật ngữ, 11 hồ sơ công thức, 24 biểu thức và 18 ví dụ trong hồ sơ.
- 47 kết luận gắn nguồn, 12 mục giới hạn và 5 bảng được chép từ PDF.
- 60 câu hỏi đơn giản để hiểu đề tài và 10 câu “Vì sao…” luyện trả lời hội đồng. Mỗi câu có một trả lời trực tiếp; nguồn được thu gọn.
- 15 phiếu theo danh mục tham khảo; chưa nhận đã thẩm định toàn văn 15 nguồn trong đợt Revised.

Website: [beyond-auc.vercel.app](https://beyond-auc.vercel.app). Mở `#research` để xem nguồn chính, `#evidence/tables` để đọc năm bảng, `#qa/critical` để luyện phản biện.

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

Checker xác minh hash PDF/CSV/ảnh, toàn bộ số trong CSV khớp snapshot, mã nguồn/liên kết/citation, phạm vi 60+10 câu và các ràng buộc kết quả như 8/12 GEG CI dương. Browser QA dùng Playwright (`scripts/browser-revised-qa.mjs` và `scripts/browser-faq-qa.mjs`, truyền đường dẫn thư mục Node modules có Playwright).

**Mức bằng chứng:** số được chép và đối chiếu ảnh trang của Revised. Chưa tính lại metric, train, rollout hoặc bootstrap tương ứng bản này. Repo website không là repo tái lập thí nghiệm đầy đủ; không chứa learner logs, submissions, weights hay credentials.

Phạm vi nghiên cứu là BKT world không quên; không có kết quả IRT, QID ablation hoặc stopping trong bản hiện hành. Không kế thừa audit/bảng/p-value của bản cũ. Tài liệu cũ có trong lịch sử Git, đã rút khỏi `dist/documents` để tránh đọc nhầm.

## Biên tập lại từ PDF

Các script `author-revised*.py` giữ nội dung tiếng Việt có cấu trúc. Thứ tự: `extract-revised-tables.py` → `author-revised-learning.py` → `author-revised-lessons.py` → `author-revised-questions.py` → `prepare-revised-assets.py` → build → `seal-assets.mjs` → check/browser QA. Python cần pypdf, pypdfium2, matplotlib và Pillow. Đây là quy trình biên tập, không phải pipeline thí nghiệm.

Hướng dẫn đối chiếu project gốc: [OVERLEAF_REVISED_ALIGNMENT.md](docs/OVERLEAF_REVISED_ALIGNMENT.md).
