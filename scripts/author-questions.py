"""Author the requested Vietnamese Q&A from the locked claim/formula corpus."""
from pathlib import Path
import json
P=Path(__file__).resolve().parents[1]
D=json.loads((P/'dist/content.json').read_text(encoding='utf-8'))
CLAIMS={c['id']:c for c in D['claims']}
Q=[]
def add(n,group,question,short,detail,claims,forms=(),terms=(),lessons=(),gaps=()):
 Q.append(dict(id=f'HD-{n:03}',kind='general',category=group,question=question,short_answer=short,answer=detail if isinstance(detail,list) else [detail],claim_ids=list(claims),formula_ids=list(forms),term_ids=list(terms),lesson_ids=list(lessons),gap_ids=list(gaps)))

G='Bài toán và phạm vi'
add(1,G,'Beyond AUC đang trả lời câu hỏi chính nào?',
 'Chất lượng dự đoán tốt hơn có chuyển thành việc chọn bài mang lại utility cao hơn trong mô phỏng hay không?',
 'Nghiên cứu đặt kết quả prediction cạnh kết quả sequencing của cùng các scorer. AUC, độ hiệu chỉnh và thứ hạng trên log đánh giá dự đoán; thay đổi mastery hoặc probe correctness đánh giá kết quả của chuỗi bài trong từng world. Muốn kết luận về chọn bài phải mở cả bằng chứng utility và bất định của nó.',
 ['KL-01','KL-40'],['CT-01','CT-08'],['TN-001','TN-002'],['P2-L01'])
add(2,G,'Đóng góp của nghiên cứu có phải là một kiến trúc KT mới?',
 'Đóng góp nằm ở thiết kế đánh giá quan hệ prediction–utility với bốn scorer sẵn có.',
 'DKT, SAKT, AKT và simpleKT là những kiến trúc được đưa vào so sánh. Nhóm giữ các quy tắc chọn bài được chỉ rõ, thay scorer và kiểm tra kết quả trong các giả định môi trường khác nhau. Bài viết không trình bày một mạng neural mới hay chứng minh GEG tối ưu dài hạn.',
 ['KL-01','KL-47'],['CT-06'],['TN-016'],['P2-L01'],['TH-09'])
add(3,G,'Ba câu hỏi nghiên cứu RQ1, RQ2 và RQ3 là gì?',
 'RQ1 hỏi về dự đoán; RQ2 hỏi về utility; RQ3 hỏi kết luận đổi thế nào theo thiết lập.',
 'RQ1 so sánh discrimination, calibration và logged-item ranking. RQ2 xem các khác biệt đó có phân biệt được utility chọn bài so với Random và các đối chứng hay không. RQ3 khảo sát simulator, loại bỏ question ID và dừng theo mastery. Ba câu hỏi cần ba lớp bằng chứng tương ứng, không dùng riêng bảng AUC để trả lời tất cả.',
 ['KL-01','KL-40'],['CT-01','CT-08','CT-10'],[],['P2-L01'])
add(4,G,'Vì sao đoán đúng câu tiếp theo chưa đủ để biết nên chọn câu nào?',
 'Dự đoán xác suất trả lời và ước lượng lợi ích của việc luyện là hai mục tiêu khác nhau.',
 'Một câu dễ có thể được dự đoán rất chính xác nhưng ít làm thay đổi kiến thức. Đây là tình huống minh họa để phân biệt mục tiêu, không phải quan sát can thiệp mới. Trong study, utility còn phụ thuộc policy, tốc độ học, ứng viên, world và lịch sử tổng hợp. Các kết quả phản ví dụ hỗ trợ việc đo trực tiếp utility trong phạm vi thiết lập khảo sát.',
 ['KL-19','KL-40'],['CT-06','CT-08'],['TN-018','TN-026'],['P2-L01','P2-L03'])
add(5,G,'Scorer, policy, world và utility khác nhau ở đâu?',
 'Scorer cho xác suất; policy chọn bài; world sinh phản hồi và chuyển trạng thái; utility đo thay đổi cuối chuỗi.',
 'Trong rollout, policy nhận điểm từ scorer để chọn một câu trong menu. World dùng trạng thái và kernel của nó để sinh đáp án, cập nhật trạng thái học. Scorer tiếp tục nhận lịch sử mới nhưng weights giữ cố định. Utility được tính từ endpoint của world, nên không thể đồng nhất xác suất neural với trạng thái thật mà môi trường đang giữ.',
 ['KL-06','KL-08','KL-13'],['CT-03','CT-05','CT-08'],['TN-015','TN-018','TN-019'],['P2-L01','P2-L02'])
add(6,G,'Bốn kiến trúc DKT, SAKT, AKT và simpleKT được dùng thế nào?',
 'Cả bốn làm scorer; AKT và simpleKT trong cấu hình gốc còn sử dụng question ID.',
 'Bản chuẩn quy định lịch sử KC/response cho các scorer và nhánh QID bổ sung của AKT/simpleKT. Giới thiệu recurrence hoặc attention giúp hiểu cơ chế tổng quát; cấu hình, target và protocol thực chạy phải lấy từ §3.1. Thành tích của bài gốc kiến trúc không được xem là kết quả tái lập leaderboard của nghiên cứu này.',
 ['KL-04','KL-05'],[],['TN-015','TN-016'],['P2-L01','P2-L02'],['TH-01'])
add(7,G,'ASSIST2009, ASSIST2017 và CSEDM có vai trò giống nhau không?',
 'Hai bộ ASSIST là thực nghiệm toán chính; CSEDM là chẩn đoán lập trình bổ sung.',
 'CSEDM có bank, đơn vị sự kiện và endpoint rời rạc khác hai bộ toán. Sự khác nhau giữa các kết quả không cô lập được tác động của miền toán hay lập trình. Trên web, các bảng và câu trả lời giữ nhãn “bổ sung” cho CSEDM và chỉ so sánh trong phạm vi protocol đã nêu.',
 ['KL-01','KL-03','KL-37','KL-42'],[],[],['P2-L01','P2-L03'],['TH-11'])
add(8,G,'Website này có phải hệ thống đã chứng minh giúp học viên học tốt hơn?',
 'Website là thư viện giải thích nghiên cứu; study chưa chứng minh lợi ích can thiệp trên học viên thật.',
 'Các chức năng đọc bài, tra cứu, tự đánh dấu tiến độ và thử ví dụ BKT hỗ trợ tìm hiểu tài liệu. Chúng không phải một thử nghiệm giáo dục được study đánh giá. Phần mô phỏng báo cáo những endpoint có điều kiện theo world; muốn tuyên bố hiệu quả học thực tế cần một thiết kế đánh giá trên người học phù hợp.',
 ['KL-42'],[],['TN-074'],['P2-L01'],['TH-06'])

G='Dữ liệu và protocol'
add(9,G,'Matched cohort có bao nhiêu học viên và bao nhiêu sự kiện được chấm?',
 'Theo thứ tự A2009/A2017/CSEDM: 368/332/100 học viên và 45.657/177.555/4.674 targets.',
 'Đó là nhóm đối sánh và panel common_all_scored dùng cho so sánh chính, không phải toàn bộ học viên và sự kiện của tập test. Khi đổi sang panel sau warm-up hoặc full test, số lượng và metric có thể đổi. Trang bảng dự đoán ghi tên panel và số học viên/sự kiện ngay dưới bảng để tránh ghép nhầm.',
 ['KL-02'],[],['TN-008','TN-009'],['P2-L01'])
add(10,G,'Số câu hỏi trong bank có phải số KC dùng làm mẫu số utility BKT?',
 'Hai số này khác nhau: bank có 13.769/472/50 câu, còn target KC là 118/81/18.',
 'Eq.(1) dùng ký hiệu K và câu dẫn gọi là bank size; implementation BKT lấy thay đổi mastery trung bình trên target KC. Vì thế ví dụ có ba KC không chia theo số câu hỏi. Web giữ bản công thức gốc cùng chú giải implementation, đồng thời ghi riêng số item, KC target và các khái niệm vocabulary liên quan.',
 ['KL-02','KL-13'],['CT-08'],['TN-003','TN-011'],['P2-L03'],['TH-02'])
add(11,G,'Vì sao tách development/test theo học viên?',
 'Protocol dùng learner-disjoint splits để giữ học viên test tách khỏi development.',
 'Development phục vụ fit, train và chọn checkpoint; test dùng để chấm dự đoán theo các panel quy định. Phân tách theo học viên giới hạn việc dùng lịch sử cùng người ở cả train và test. Nó vẫn không giải quyết mọi dạng leakage, vì target nhiều KC, thứ tự sự kiện và cách dùng đáp án cần được kiểm riêng.',
 ['KL-02','KL-04','KL-05'],[],['TN-007'],['P2-L01'])
add(12,G,'Năm checkpoint của mỗi kiến trúc được chọn như thế nào?',
 'Mỗi checkpoint train trên bốn development folds và chọn theo fold development còn lại.',
 'Bản chuẩn nêu seed huấn luyện 42, chọn bằng validation AUC và cấu hình dừng đã quy định. Test không phải nơi chọn checkpoint. Năm tập train chồng lấn, do đó năm checkpoints không tạo thành năm lần initialization độc lập và không thể dùng để khẳng định đã bao phủ bất định huấn luyện.',
 ['KL-05','KL-43'],[],['TN-007','TN-015','TN-017'],['P2-L01'],['TH-07'])
add(13,G,'Seed huấn luyện và seed mô phỏng khác nhau thế nào?',
 'Seed huấn luyện tác động quá trình fit scorer; seed mô phỏng điều khiển ngẫu nhiên của rollout.',
 'Study dùng một training initialization và mười simulation seeds 42–51 trong thiết lập base. Tăng số lần sinh phản hồi với scorer đã cố định không thay thế việc huấn luyện lại scorer từ initialization khác. Khi đọc bất định trên web cần xem cả đơn vị resampling và những thành phần đang được giữ cố định.',
 ['KL-05','KL-06','KL-43'],['CT-09'],['TN-017','TN-067'],['P2-L01','P2-L03'],['TH-07'])
add(14,G,'Thiết lập rollout base gồm những gì?',
 'Warm-up 10 sự kiện, horizon 30 cơ hội, menu 8 ứng viên và seeds 42–51.',
 'Các câu đã dùng và câu warm-up bị loại khỏi lựa chọn về sau theo protocol. Những giá trị này là thiết lập base, không đại diện cho mọi kịch bản sensitivity. Horizon 30 là giới hạn cơ hội luyện; nó không đồng nghĩa mọi học viên đã đạt mastery sau 30 câu.',
 ['KL-06','KL-36'],['CT-10'],['TN-011','TN-012','TN-013','TN-014'],['P2-L01','P2-L03'])
add(15,G,'Sự kiện của ASSIST2009 được hiểu như thế nào?',
 'A2009 dùng corrected collapsed skill-builder data và giữ repeated events theo protocol.',
 'Dữ liệu được sắp theo order_id, lọc các dòng thiếu skill và chuỗi quá ngắn theo mô tả chuẩn. Panel dự đoán có scaffolding, còn bank sử dụng main questions được development hỗ trợ. Vì vậy không được gọi mọi sự kiện chấm là lần thử đầu của một câu trong bank.',
 ['KL-03','KL-04'],[],['TN-005','TN-009','TN-011'],['P2-L01'])
add(16,G,'Sự kiện ASSIST2017 có phải mọi dòng đều là first attempt?',
 'Không. Protocol A2017 giữ hints/retries và sắp theo action_num.',
 'Bản chuẩn nêu xử lý mapping problem mơ hồ và thiếu skill; đơn vị phân tích vẫn mang tính action-level. Đổi tên các actions thành lần thử đầu sẽ thay cách hiểu xác suất, số sự kiện và khả năng chuyển kết quả sang một môi trường khác. Khi đối chiếu phải giữ nguyên đơn vị sự kiện của dataset.',
 ['KL-03'],[],['TN-005'],['P2-L01'])
add(17,G,'CSEDM chọn lần chạy chương trình và nhãn đúng ra sao?',
 'Giữ Run.Program đầu tiên trên mỗi learner–problem; nhãn đúng là Score=1.',
 'Thứ tự dùng trường Order dạng số theo protocol. Việc chọn first run giúp xác định một đơn vị phân tích cụ thể, đồng thời loại bỏ thông tin của các lần sửa và chạy sau. Vì vậy kết quả không mô tả toàn bộ quá trình debugging hay tiến triển của mọi lần thử lập trình.',
 ['KL-03','KL-42'],[],['TN-005'],['P2-L01','P2-L03'],['TH-11'])
add(18,G,'First-KC target và cửa sổ 200 tokens có nghĩa gì?',
 'Chấm target theo KC đầu tiên trước khi quan sát đáp án; mỗi window tối đa 200 tokens.',
 'Lịch sử nhiều KC được mở rộng thành token nhưng target của study không dùng multi-KC fusion. Một sự kiện có thể gắn nhiều KC nên token không đồng nghĩa một câu hỏi. Những chi tiết này ảnh hưởng việc so metric với nghiên cứu khác, kể cả cùng tên dataset và cùng thư viện pyKT.',
 ['KL-04'],[],['TN-006','TN-010'],['P2-L01'],['TH-01'])

G='Chỉ số và cách tính'
add(19,G,'AUC diễn giải như thế nào trong nghiên cứu?',
 'AUC đo khả năng xếp dự đoán của nhãn đúng cao hơn nhãn sai trên panel log được chấm.',
 'CT-01 giải thích bằng các cặp positive–negative: được 1 điểm khi xác suất positive cao hơn, 0,5 khi hòa và 0 khi thấp hơn. Chia tổng điểm cho số cặp. Nếu panel chỉ có một loại nhãn thì AUC không xác định. Cách đo này không trực tiếp đo tác động của việc chọn câu hỏi.',
 ['KL-07'],['CT-01'],['TN-040'],['P2-L01'])
add(20,G,'Rank có phải trung bình đều AUC của từng học viên?',
 'Rank là AUC trong học viên gộp theo số cặp positive–negative, không lấy trung bình đều.',
 'Ví dụ minh họa: học viên A có 1 cặp và AUC=1; học viên B có 4 cặp và AUC=0. Rank=(1×1+4×0)/5=0,2, còn trung bình đều là 0,5. Học viên chỉ có một loại nhãn không đóng góp cặp cho Rank. Ví dụ đầy đủ được trình bày trong CT-01.',
 ['KL-07'],['CT-01'],['TN-041'],['P2-L01'])
add(21,G,'Rank cao trên log có chứng minh xếp hạng tốt các câu chưa chọn không?',
 'Không. Logged-item ranking và xếp hạng các ứng viên phản thực là hai đối tượng khác nhau.',
 'Log chỉ chứa những câu đã được chọn và đáp án đã quan sát theo một cơ chế thu thập. Từ đó chưa biết đáp án và tác động học của tất cả câu có thể đã chọn ở cùng thời điểm. Study đo sequencing bằng rollout có world và policy cụ thể; không chuyển Rank thành bằng chứng counterfactual ranking.',
 ['KL-02','KL-07','KL-40'],['CT-01'],['TN-009','TN-041'],['P2-L01','P2-L03'])
add(22,G,'Brier có luôn bằng bình phương RMSE được hiển thị trong bảng?',
 'Brier=RMSE² trong từng checkpoint trên cùng tập chấm; bình quân qua fold không bảo toàn phép bình phương.',
 'Ví dụ minh họa: hai RMSE là 0,2 và 0,4 thì mean RMSE=0,3, bình phương bằng 0,09. Mean Brier=(0,04+0,16)/2=0,10. Hai giá trị khác nhau do phép biến đổi phi tuyến. Bảng web giữ mean từng metric, không sửa Brier để ép bằng bình phương mean RMSE.',
 ['KL-07'],['CT-02'],['TN-042','TN-043','TN-045'],['P2-L01'])
add(23,G,'ECE10 đo điều gì và cần thận trọng ở đâu?',
 'ECE10 tóm tắt độ lệch giữa xác suất dự đoán và tỷ lệ đúng trong 10 bin có độ rộng bằng nhau.',
 'ECE thấp cho biết sự phù hợp tổng hợp theo cách chia bin và panel đang dùng. Nó không thay thế AUC hoặc utility, và có thể che khác biệt trong các nhóm nhỏ. Khi so ECE cần cùng panel, binning và cách gộp. Study cũng cho thấy QID tăng AUC không kéo theo ECE cải thiện trong mọi nhánh.',
 ['KL-07','KL-31'],['CT-02'],['TN-039','TN-044'],['P2-L01','P2-L03'])
add(24,G,'Hai scorer có cùng thứ hạng dự đoán thì có thể chọn bài khác nhau không?',
 'Có. Policy có thể sử dụng giá trị xác suất cụ thể, không chỉ thứ hạng.',
 'Phép biến đổi tăng nghiêm ngặt giữ thứ hạng và AUC nhưng có thể đổi khoảng cách tới mục tiêu 0,70 của TC. Với GEG, mức xác suất còn tương tác với hệ số học của từng câu. Đây là lập luận phương pháp; để kết luận hai scorer thực tế chọn khác và hiệu quả khác cần bằng chứng trên chính các rollout liên quan.',
 ['KL-07','KL-09','KL-10'],['CT-01','CT-06'],['TN-026','TN-054'],['P2-L01','P2-L02'])
add(25,G,'Vì sao không gộp xác suất của năm checkpoint rồi mới tính metric?',
 'Protocol báo cáo trung bình metric qua checkpoint, không đánh giá một ensemble xác suất.',
 'Tính metric của xác suất trung bình tạo một đối tượng dự đoán khác với trung bình metric của năm scorer. Với AUC và các metric phi tuyến, kết quả nói chung không giống nhau. Web đọc trực tiếp các cột mean tương ứng trong nguồn và giữ ghi chú về phép gộp này.',
 ['KL-07'],['CT-02'],['TN-045'],['P2-L01'])
add(26,G,'p_hat của neural scorer có phải xác suất đã thành thạo KC?',
 'p_hat là xác suất trả lời đúng; nó không tự đồng nhất với true mastery hoặc belief BKT.',
 'Trong BKT, trạng thái ẩn z là nhị phân còn belief b là ước lượng của observer. Guess và slip làm correctness khác mastery. Neural scorer lại ánh xạ lịch sử thành xác suất dự đoán theo mục tiêu train. Phải giữ ba đối tượng riêng khi thế p_hat vào policy hay diễn giải utility.',
 ['KL-04','KL-08','KL-13'],['CT-03','CT-06'],['TN-023','TN-024','TN-026'],['P2-L02'])
add(27,G,'Đổi chênh lệch utility sang điểm phần trăm như thế nào?',
 'DeltaU trên thang tỷ lệ nhân 100 để ra điểm phần trăm (pp).',
 'Ví dụ minh họa DeltaU=0,001 thì bằng 0,1 pp. Đây không phải mặc nhiên là tăng 0,1% tương đối so với baseline. Phần trăm tương đối cần thêm một mẫu số rõ ràng và có thể không phù hợp khi baseline gần 0 hoặc âm. Trên web, các số effect_pp giữ đúng đơn vị được nguồn nêu.',
 ['KL-14'],['CT-08'],['TN-049','TN-050'],['P2-L03'])
add(28,G,'Tỷ phần oracle gap N được tính và giới hạn ra sao?',
 'N=DeltaU/(U_oracle−U_Random), chỉ báo khi point oracle gap dương.',
 'Ví dụ minh họa gain của policy là 0,1 pp và oracle gap là 1 pp thì N=10%. Study không clip tỷ số vào [0,1] và không báo ratio CI; đây là đại lượng mô tả của point estimates. Oracle một bước cũng không là cận tối ưu dài hạn, nên N không phải phần trăm của mọi lợi ích học tối đa có thể đạt.',
 ['KL-14','KL-24','KL-47'],['CT-08'],['TN-051','TN-052'],['P2-L03'],['TH-09'])

G='Mô hình và chính sách'
add(29,G,'Trạng thái z và niềm tin b trong BKT khác nhau như thế nào?',
 'z là trạng thái nhị phân world giữ; b là xác suất observer gán cho trạng thái đã biết.',
 'World có thể biết z để sinh phản hồi, còn policy khả thi chỉ dùng thông tin quan sát và belief hoặc scorer. Hai giá trị không nhất thiết trùng nhau. Giữ phân biệt này giải thích được vì sao oracle được lợi từ thông tin đặc quyền và vì sao đổi belief sau một đáp án chưa phải quan sát trực tiếp kiến thức thật của học viên.',
 ['KL-08'],['CT-03'],['TN-023','TN-024'],['P2-L02'])
add(30,G,'BKT dự đoán đúng câu có nhiều KC bằng cách nào?',
 'Observer dùng tích các belief KC trong công thức emission của study.',
 'Dạng đã ghi là p_obs=ḡ+(1−s̄−ḡ)×tích b_k của các KC thuộc câu. Tham số guess/slip của câu lấy trung bình theo KC. World dùng điều kiện tất cả KC đã mastered rồi mới dùng xác suất 1−s̄, nếu chưa đủ thì dùng ḡ. Việc factorize belief là một giả định triển khai cần được giữ rõ.',
 ['KL-08'],['CT-03'],['TN-031','TN-033'],['P2-L02'],['TH-04'])
add(31,G,'Một bước Bayes BKT với b=0,8; g=s=0,1; T=0,2 cho kết quả gì?',
 'p(đúng)=0,74; sau nhánh đúng và bước học, b≈0,978378; sau nhánh sai, b≈0,446154.',
 'Ví dụ tự tạo này bắt đầu hai nhánh từ cùng prior b=0,8. Nhánh đúng có posterior=0,72/0,74≈0,972973; sau học cộng (1−posterior)×0,2. Nhánh sai có posterior=0,08/0,26≈0,307692 rồi áp dụng cùng chuyển học. Hai nhánh là hai khả năng riêng, không cập nhật nối tiếp. Mở CT-03 để thay tham số và xem từng kết quả.',
 ['KL-08'],['CT-03'],['TN-032'],['P2-L02'])
add(32,G,'Sáu vòng EM và shrinkage prior-count 150 có vai trò gì?',
 'Đó là các lựa chọn fit BKT của implementation, cần phân biệt với mô tả BKT cơ bản.',
 'EM ước lượng các tham số từ histories development. Shrinkage đưa ước lượng KC về pooled theo trọng số đã quy định; prior-count 150 không phải số học viên thật. Study còn chặn guess/slip và learning trong miền cho trước. CT-04 mô tả công thức, ví dụ và nguồn code; các lựa chọn này chưa được xác nhận là duy nhất hoặc tối ưu.',
 ['KL-08'],['CT-04'],['TN-034','TN-035','TN-036'],['P2-L02'],['TH-04'])
add(33,G,'World IRT của A2017 có giống A2009/CSEDM không?',
 'Không hoàn toàn; hàm đáp ứng và tốc độ học/quên của các kernel được chỉ rõ riêng.',
 'A2009/CSEDM dùng sigmoid(logit(mean proficiency KC)−difficulty), alpha=0,002 và forgetting=0,0001. A2017 dùng sigmoid(6(x−0,5)−d_k−r_q), alpha=0,005 và forgetting=0,001. Difficulty được fit còn learning/forgetting là giả định. Vì thế không gộp các world như thể cùng một cơ chế người học đã được đo.',
 ['KL-11'],['CT-05'],['TN-025','TN-030','TN-037'],['P2-L02'],['TH-04'])
add(34,G,'Probe IRT có tạo thêm việc luyện tập cho học viên mô phỏng không?',
 'Không. Probe là bộ câu cố định để chấm endpoint, không sinh practice.',
 'Số probe theo A2009/A2017/CSEDM là 443/472/39. Các trọng số nhằm cân bằng KC; ở A2017 tổng weight bằng 1 và mỗi target KC nhận tổng 1/81. Utility IRT đo thay đổi correctness dự đoán trên probe giữa hai thời điểm. Không được gọi đây là một bài posttest thật đã tổ chức trên học viên.',
 ['KL-12','KL-13'],['CT-05','CT-11'],['TN-046'],['P2-L02','P2-L03'])
add(35,G,'GEG chọn câu hỏi theo công thức nào?',
 'GEG chuẩn tối đa hóa S(q)=(1−p_hat(q))×mean(T_k của các KC thuộc câu).',
 'Ví dụ minh họa: câu A có p=0,8 và T̄=0,2 nên score=0,04; câu B có p=0,6 và T̄=0,15 nên score=0,06. GEG chọn B trong menu này. Các con số chỉ minh họa phép chấm; score heuristic không phải tác động học thật đã được ước lượng cho hai câu ngoài thực tế.',
 ['KL-09'],['CT-06'],['TN-053'],['P2-L02'],['TH-09'])
add(36,G,'Nếu mọi câu có cùng hệ số học T̄ thì GEG trở thành gì?',
 'Với cùng T̄ dương, tối đa score tương đương chọn xác suất đúng thấp nhất.',
 'Do nhân cùng một hằng số dương không đổi thứ tự, S(q) lớn nhất khi 1−p_hat lớn nhất. Nếu hệ số khác nhau thì không thể chỉ nhìn p_hat. Khi score hòa, study dùng bank order để xử lý tie. Đây là một thuộc tính của score đã định nghĩa, không chứng minh quy tắc “câu khó nhất luôn tốt nhất” cho mọi người học.',
 ['KL-09'],['CT-06'],['TN-053'],['P2-L02'],['TH-09'])
add(37,G,'Target correctness TC nhắm giá trị nào?',
 'TC chọn câu làm |p_hat−0,70| nhỏ nhất.',
 'TC nhắm một mức xác suất đúng, không trực tiếp tối đa thay đổi mastery hay probe. Nó cũng không tự đặt điều kiện dừng khi học viên đã biết. Việc TC tốt hơn hoặc kém Random phải đọc trong world, menu, endpoint và họ kiểm định cụ thể, không suy ra chỉ từ con số mục tiêu 0,70.',
 ['KL-10','KL-18'],['CT-06'],['TN-054'],['P2-L02'])
add(38,G,'Threshold priority 0,95 có phải mastery stopping?',
 'Threshold priority ưu tiên deficit dưới belief 0,95 trong horizon cố định; mastery stopping là thí nghiệm dừng riêng.',
 'Một quy tắc xếp ưu tiên câu chưa đồng nghĩa chấm dứt episode khi đạt một criterion. Với stopping cần đọc first-hit time, trạng thái khi kết thúc và budget censoring. Gộp hai khái niệm sẽ làm sai cách hiểu số câu tiết kiệm và utility cuối chuỗi. CT-06 và CT-10 trình bày riêng hai thiết kế.',
 ['KL-10','KL-34','KL-36'],['CT-06','CT-10'],['TN-056','TN-069'],['P2-L02','P2-L03'])
add(39,G,'Belief gain khác neural GEG và oracle BKT ở đâu?',
 'Belief gain chấm từ belief KC; neural GEG dùng p_hat; oracle thay belief bằng trạng thái chưa mastered thật.',
 'Belief gain có dạng tổng (1−b_k)T_k trên các KC liên quan. Myopic oracle dùng true unmastered states mà policy khả thi không quan sát được. Neural GEG có score Eq.(2), không phải cùng công thức đổi tên. Khi so cần giữ nhãn arm và nguồn xác suất đúng; ưu thế oracle phản ánh cả quyền truy cập thông tin đặc biệt.',
 ['KL-09','KL-23','KL-47'],['CT-06'],['TN-051','TN-055'],['P2-L02'])
add(40,G,'Oracle của study có cho biết chuỗi bài tốt nhất trong 30 bước không?',
 'Không. Đây là các oracle một bước, không phải cận tối ưu horizon dài.',
 'Thông tin trạng thái thật hoặc native probe gain giúp oracle quyết định tại bước hiện tại trong thiết kế đã nêu. Chưa có chứng minh rằng chuỗi lựa chọn như vậy tối ưu tổng utility sau nhiều bước. Vì thế khoảng cách tới oracle chỉ là mốc tham chiếu mô tả cho đối chứng này; không gọi GEG gần oracle là gần tối ưu giáo dục toàn cục.',
 ['KL-14','KL-47'],['CT-06','CT-08'],['TN-051'],['P2-L02','P2-L03'],['TH-09'])

G='Suy luận và bất định'
add(41,G,'Vì sao so các policy bằng hiệu ghép cặp?',
 'Ghép cặp giữ các điều kiện ngẫu nhiên chung để so hiệu giữa arms trên cùng learner–seed.',
 'Study dùng keyed initialization, response và transition randomness; pairing được giữ khi resampling. Dù dùng khóa chung, arms có thể chọn câu khác nên history và availability phân kỳ. Ghép cặp không có nghĩa mọi arm luôn nhận cùng câu và cùng chuỗi đáp án, và không biến mô phỏng thành thí nghiệm nhân quả trên người.',
 ['KL-06','KL-15'],['CT-09'],['TN-020'],['P2-L03'])
add(42,G,'Tại sao average fold trong learner–seed và không nhân bản controls?',
 'Năm checkpoint tạo nhiều kết quả scorer, còn control không có năm lần fit tương ứng để xem như năm bản độc lập.',
 'Utility neural được gộp fold trước khi suy luận theo learner–seed. Nếu lặp control năm lần và tính như các quan sát độc lập, cỡ mẫu biểu kiến sẽ không phản ánh thiết kế. Cách gộp này vẫn giữ điều kiện trên các checkpoint đã huấn luyện; nó không bổ sung bất định của những lần retraining chưa chạy.',
 ['KL-05','KL-15','KL-43'],['CT-09'],['TN-045','TN-067'],['P2-L03'],['TH-07'])
add(43,G,'5.000 bootstrap draws có phải 5.000 lần huấn luyện hay rollout mới?',
 'Không. Bootstrap resample các kết quả theo đơn vị cụm của phân tích.',
 'Primary BKT lấy mẫu chéo học viên và simulation seed, giữ pairing giữa arms/settings. Những draws mô tả bất định có điều kiện từ kết quả đã có; không là 5.000 training seeds hay 5.000 world fit độc lập. Đợt xây web cũng không tạo lại các draws; web dẫn kết quả lưu trữ và biên nhận kiểm tra tương ứng.',
 ['KL-15','KL-43'],['CT-09'],['TN-059','TN-060'],['P2-L03'],['TH-05','TH-07'])
add(44,G,'Vì sao primary BKT có 1.001 contrasts mỗi dataset?',
 '14 arms tạo 91 cặp; 11 settings tạo 91×11=1.001 contrasts trong family.',
 '14 arms gồm tám neural model–policy arms và sáu controls. Primary simultaneous adjustment được định nghĩa cho family này. Khi đọc một band cần giữ cùng scheme và family; không chọn dải base-only hoặc student-only hẹp hơn rồi trình bày như primary. Tên family là phần của kết quả, không phải một ghi chú có thể bỏ.',
 ['KL-15'],['CT-09'],['TN-061','TN-062'],['P2-L03'])
add(45,G,'Dải fixed-SE trong nghiên cứu khác fully studentized bootstrap-t thế nào?',
 'Study chuẩn hóa centered errors bằng bootstrap SE cố định cho mỗi contrast, không tính SE mới cho từng draw như fully studentized bootstrap-t.',
 'Từ maximum absolute centered standardized errors, study lấy ngưỡng chung để tạo approximate simultaneous bands. Tên phương pháp phải giữ đúng mức “approximate” và cách chuẩn hóa thực dùng. Việc đã kiểm các bảng lưu không tự xác nhận coverage bằng một thí nghiệm thống kê độc lập; CT-09 chỉ rõ giới hạn này.',
 ['KL-15','KL-16'],['CT-09'],['TN-062'],['P2-L03'],['TH-05'])
add(46,G,'Vì sao không dùng chung một family và scheme cho mọi kết quả IRT?',
 'IRT A2009/CSEDM dùng student clusters và family91; A2017 dùng crossed learner×seed với family153 ở base.',
 'Sensitivity năm world của A2017 tạo family765. QID có các family8 riêng và focused stopping của hai bộ toán dùng family6. Đây là những phân tích khác estimand/phạm vi, không có một paper-wide adjustment duy nhất. So các band bằng nhau về mức danh nghĩa cần vẫn ghi rõ chúng thuộc family nào.',
 ['KL-16'],['CT-09','CT-10'],['TN-059','TN-060','TN-061'],['P2-L03'])
add(47,G,'Một dải chứa 0 có chứng minh hai kiến trúc tương đương?',
 'Không. Nó cho biết contrast chưa được phân giải ở mức và family đang dùng.',
 'Để kết luận equivalence hoặc non-inferiority cần thiết kế phù hợp và ngưỡng chênh lệch chấp nhận được được xác định có căn cứ. Study không trình bày equivalence margin/test. Cách trả lời đúng là mô tả estimate, band và phạm vi; tránh biến thiếu bằng chứng về khác biệt thành bằng chứng bằng nhau.',
 ['KL-20','KL-41'],['CT-09'],['TN-068'],['P2-L03'],['TH-08'])
add(48,G,'Holm-12 có thay kết quả primary architecture-pair không?',
 'Holm-12 là phân tích phụ sau khi có dữ liệu; các dải primary trong Bảng 5 vẫn giữ nguyên.',
 'Phân tích này điều chỉnh 12 centered crossed-bootstrap p-values của các cặp base neural GEG trên hai bộ toán. Hai cặp A2009 được phân giải ở phân tích phụ, trong khi primary chỉ phân giải một cặp. Vì cả family scope và cách adjustment thay đổi, không trình bày kết quả Holm-12 như một xác nhận độc lập hay một thay thế âm thầm cho primary.',
 ['KL-20','KL-21'],['CT-09'],['TN-065','TN-073'],['P2-L03'])
add(49,G,'p đã hiệu chỉnh nhỏ có đồng nghĩa effect quan trọng về giáo dục?',
 'Không. Khả năng phát hiện thống kê và ý nghĩa thực tiễn cần được đánh giá riêng.',
 'Một số gain IRT có thể được phân giải nhưng rất nhỏ trên thang pp probe correctness. Cần báo effect, đơn vị, band, baseline và ngưỡng thực tiễn có lý do. Study chưa có dữ liệu can thiệp hoặc phân tích chi phí–lợi ích trên học viên để chuyển các pp nhỏ này thành lợi ích giáo dục thực.',
 ['KL-25','KL-41','KL-42'],['CT-08','CT-09'],['TN-050','TN-064'],['P2-L03'],['TH-06'])
add(50,G,'Common probe A2017 giải quyết được điều gì?',
 'Nó đưa hai world về cùng endpoint correctness probe để đối chiếu effect; không đồng nhất trạng thái và cơ chế world.',
 'Native BKT đo mastery KC còn native IRT đo probe correctness, nên không trực tiếp lấy hiệu hai native endpoints. Common probe 472 item cùng trọng số cho phép một so sánh bổ sung trên thang chung. Đây là phân tích sau khi đã xem outcomes cũ; kết quả common-probe không thay primary native BKT hoặc xác nhận world đúng với người học thật.',
 ['KL-28','KL-29','KL-42'],['CT-11'],['TN-046','TN-047','TN-073'],['P2-L03'],['TH-04'])

G='Kết quả và cách dùng web'
add(51,G,'Mô hình nào có mean neural AUC cao nhất và thấp nhất trên hai bộ toán?',
 'AKT cao nhất và SAKT thấp nhất trong bốn neural models trên các panel chính được báo cáo.',
 'A2009 có mean AUC AKT/SAKT là 0,7916/0,7410; A2017 là 0,7688/0,6538. Đây là thứ hạng prediction của các point estimates theo protocol. Để đánh giá chọn bài phải xem thêm GEG/TC utility cùng bands; kết luận này không cho phép tự chọn AKT như policy tốt nhất.',
 ['KL-17','KL-19'],['CT-01','CT-08'],[],['P2-L01','P2-L03'])
add(52,G,'Kết quả “7/8 BKT GEG–Random dương” phải phát biểu đầy đủ ra sao?',
 'Primary bands dương cho 4/4 trường hợp A2009 và 3/4 A2017 trong tám neural GEG base comparisons.',
 'Nhánh simpleKT A2017 có point gain khoảng +0,098 pp với band [−0,002; +0,198] nên chưa phân giải. Không được đổi 7/8 thành “mọi mô hình đều cải thiện có ý nghĩa”. Kết quả cũng chỉ so với Random trong world và family đã nêu, chưa chứng minh hiệu quả học thật.',
 ['KL-18'],['CT-08','CT-09'],[],['P2-L03'],['TH-06'])
add(53,G,'SAKT có mean BKT GEG gain cao nhất có nghĩa là thắng mọi kiến trúc?',
 'Chưa. SAKT đứng đầu point mean trong hai bộ toán, còn phần lớn cặp kiến trúc chưa được phân giải.',
 'Gain so Random của SAKT khoảng +0,204 pp A2009 và +0,126 pp A2017 dù neural AUC thấp nhất. Đây là quan sát hỗ trợ việc đọc cả prediction và utility. Muốn nói SAKT hơn một kiến trúc cụ thể cần contrast trực tiếp cùng family, không suy từ hai kiểm định riêng so với Random.',
 ['KL-19','KL-20','KL-40'],['CT-08','CT-09'],[],['P2-L03'],['TH-08'])
add(54,G,'Ngoại lệ nào được phân giải trong 12 primary base GEG architecture pairs?',
 'A2009 DKT−SAKT: −0,0634 pp, band [−0,1221; −0,0047], adjusted p=0,0206.',
 'Chiều contrast là DKT trừ SAKT; effect âm nghiêng về SAKT trong thiết lập này. 11/12 bands còn lại chứa 0. Phải giữ cả ngoại lệ và các kết quả chưa phân giải trong thông điệp chính; không tóm tắt thành “AUC hoàn toàn không liên quan” hay “mọi scorer cho utility như nhau”.',
 ['KL-20','KL-41'],['CT-09'],['TN-058','TN-068'],['P2-L03'])
add(55,G,'GEG tốt hơn Random trong IRT có đồng nghĩa utility tuyệt đối dương?',
 'Không. Trên hai bộ toán IRT base, mọi arm đều giảm tuyệt đối; tốt hơn Random có thể là giảm ít hơn.',
 'Random giảm khoảng 0,098765 pp ở A2009 và 1,172613 pp ở A2017. Các DeltaU dương của GEG là hiệu so Random, không phải dấu của U_policy. Mở CT-08 để phân biệt U, DeltaU và pp trước khi đọc bảng; đây là điểm đặc biệt quan trọng khi world có forgetting.',
 ['KL-25','KL-26'],['CT-05','CT-08'],['TN-048','TN-049'],['P2-L03'])
add(56,G,'Thêm QID làm AUC thay đổi bao nhiêu trong paired ablation?',
 'AUC tăng cho AKT/simpleKT trên cả hai bộ toán trong các contrasts được báo cáo.',
 'Theo thứ tự AKT/simpleKT, chênh AUC A2009 là +0,0241/+0,0254 và A2017 là +0,0482/+0,0640. Đây là with-QID so với without-QID qua paired retraining, không phải lấy một checkpoint rồi xóa một cột khi dự đoán. Nhánh ablation còn thay đổi capacity và regularization liên quan.',
 ['KL-30','KL-44'],['CT-10'],['TN-021'],['P2-L03'],['TH-10'])
add(57,G,'QID tăng AUC thì utility có tăng nhất quán không?',
 'Không nhất quán trong study; các hiệu ứng utility khác dấu hoặc chưa phân giải tùy world và policy.',
 'Năm trong tám bands utility A2009 và cả bốn BKT bands A2017 chứa 0. Trong IRT A2017, QID làm GEG giảm còn TC tăng ở cả hai mô hình; độ lớn tối đa khoảng 0,00513 pp. Kết quả này không cô lập cơ chế độ khó câu hỏi và không chứng minh QID luôn gây hại.',
 ['KL-32','KL-33','KL-44'],['CT-10'],[],['P2-L03'],['TH-10'])
add(58,G,'Tiết kiệm số câu luyện có luôn là kết quả tốt hơn?',
 'Cần đọc cùng utility ở global endpoint và focused skills; ít câu hơn có thể đi kèm bất lợi ở kỹ năng mục tiêu.',
 'Focused stopping A2009 tiết kiệm khoảng 16,999 câu trong BKT và 13,395 câu trong IRT, nhưng các focused effects báo cáo lần lượt −2,1739 pp và −0,6536 pp. Những con số này thuộc thiết kế dừng riêng. Không chuyển một mức tiết kiệm practice thành thành công giáo dục nếu chưa xem chất lượng cuối cùng và censoring.',
 ['KL-34','KL-35','KL-36'],['CT-10'],['TN-069','TN-070','TN-071'],['P2-L03'])
add(59,G,'Vì sao CSEDM IRT kém Random vẫn có thể tăng tuyệt đối?',
 'Effect so Random và thay đổi so trạng thái ban đầu có các mốc so sánh khác nhau.',
 'Ở CSEDM IRT base, các arm đều tăng tuyệt đối; GEG thấp hơn Random cho cả bốn neural models. Một policy có thể cải thiện ít hơn Random trong khi U_policy vẫn dương. CSEDM cũng có bank 18 KC và 100 matched learners, nên giữ vai trò chẩn đoán bổ sung, không quy khác biệt đó cho miền lập trình một cách nhân quả.',
 ['KL-37','KL-38','KL-42'],['CT-08'],[],['P2-L03'],['TH-11'])
add(60,G,'Khi dùng web để trả lời hội đồng, nên mở gì trước một kết luận số?',
 'Mở mã KL của kết luận, kiểm scope/đơn vị/family, rồi xem nguồn và công thức liên quan.',
 'Trang bằng chứng cung cấp vị trí trong PDF, bộ lọc hàng, cột được đối chiếu và các giới hạn. Bảng chỉ số dự đoán giữ panel common_all_scored; các mã CT/TN giải thích cách tính. Các bản kiểm đóng gói và kiểm metric lưu trữ không đồng nghĩa tái lập end-to-end training, rollout hoặc bootstrap.',
 ['KL-07','KL-15','KL-46'],['CT-08','CT-09'],['TN-022'],['P2-L03'],['TH-03','TH-05'])

W=[]
def weak(n,question,short,answer,impact,current,missing,proposal,claims,forms,gaps):
 W.append(dict(id=f'PB-{n:02}',kind='critical',category='Phản biện trọng yếu',priority=n,question=question,short_answer=short,answer=answer,why_it_matters=impact,current_evidence=current,missing_evidence=missing,proposed_next_step=proposal,claim_ids=claims,formula_ids=forms,term_ids=[],lesson_ids=['P2-L03'],gap_ids=gaps))
weak(1,'Nếu chưa có thử nghiệm trên học viên thật, cơ sở nào để nói cách chọn bài giúp học tốt hơn?',
 'Study chưa đủ cơ sở để tuyên bố lợi ích học thật; kết luận hợp lệ hiện giới hạn trong mô phỏng.',
 ['Các utility phản ánh world và endpoint đã định nghĩa. Kết quả hỗ trợ việc đánh giá sequencing trực tiếp bên cạnh prediction, trong các thiết lập được khảo sát. Chúng không ước lượng một treatment effect trên học viên thật.', 'Cách trả lời thẳng là thừa nhận giới hạn external validity và giữ nguyên phạm vi kết luận. Việc web giải thích được nghiên cứu cũng chưa chứng minh người dùng web cải thiện kết quả học.'],
 'Đây là ranh giới lớn nhất giữa kết quả kỹ thuật và khẳng định ứng dụng giáo dục.',
 'Có so sánh Random, controls, nhiều giả định world và các endpoint mô phỏng được báo cáo.',
 'Chưa có can thiệp thực tế, randomization trên người học, outcome học độc lập hoặc delayed retention.',
 'Đề xuất một thử nghiệm người học có đối chứng, outcome học và thời điểm đo xác định trước; kiểm cả chi phí luyện và retention. Đây là kế hoạch bổ sung, chưa được thực hiện.',
 ['KL-40','KL-42'],['CT-08'],['TH-06'])
weak(2,'Kết quả có thể chỉ phản ánh các tốc độ học/quên do nhóm tự đặt trong simulator không?',
 'Có khả năng kết luận phụ thuộc giả định world; sensitivity chưa xác nhận những giả định đó đúng ngoài thực tế.',
 ['BKT không forgetting; các kernel IRT có learning/forgetting hand-specified và khác nhau giữa datasets, dù difficulty được fit từ development. Do đó dynamics chưa được ước lượng như tác động nhân quả của practice.', 'Common probe giúp cùng thang endpoint, không làm cho latent states và cơ chế học giống nhau. GEG trong IRT vẫn mang multiplier BKT, nên cũng phải được mô tả là transported heuristic.'],
 'Simulator misspecification có thể thay dấu, độ lớn hoặc thứ hạng utility và tạo lợi thế cho policy phù hợp world.',
 'Có các world IRT, sensitivity BKT/IRT và common-probe comparison với phạm vi riêng.',
 'Chưa có causal validation cho transitions, kiểm định độ phù hợp phản thực hoặc xác nhận coverage trên world thật.',
 'Ước lượng và kiểm tra dynamics trên dữ liệu phù hợp, đánh giá ngoài mẫu theo nhiều họ simulator và đối chiếu các dự đoán can thiệp với outcomes quan sát. Chưa thể đánh dấu đã giải quyết.',
 ['KL-08','KL-09','KL-11','KL-27','KL-42'],['CT-03','CT-05','CT-11'],['TH-04','TH-09'])
weak(3,'Một training seed và năm folds chồng lấn có đủ để nói kết quả ổn định không?',
 'Chưa đủ để bao phủ biến thiên retraining; bands hiện có điều kiện trên checkpoints và world fits đã dùng.',
 ['Năm folds thay đổi tập development train/validation nhưng không phải năm initialization độc lập. Mười simulation seeds chỉ làm biến thiên ngẫu nhiên của rollout với mô hình đã cố định.', 'Crossed learner×seed bootstrap có mục đích cụ thể, không tự đưa uncertainty của training hay world fitting vào. Vì vậy cần phát biểu độ ổn định theo đúng trục đã được thay đổi.'],
 'Thứ hạng hoặc chênh utility có thể đổi khi huấn luyện lại hay fit lại môi trường.',
 'Có nhiều fold checkpoints, simulation seeds và phân tích resampling theo thiết kế.',
 'Chưa có nhiều training initializations độc lập hoặc đánh giá lặp đầy đủ qua world fits.',
 'Chạy nhiều training seeds và world fits theo kế hoạch trước, rồi thiết kế tổng hợp bất định bao phủ các tầng tương ứng. Không nhân bản controls hoặc xem folds như IID để tăng cỡ mẫu biểu kiến.',
 ['KL-05','KL-15','KL-43'],['CT-09'],['TH-07'])
weak(4,'Các effect IRT rất nhỏ: có ý nghĩa giáo dục gì ngoài p-value?',
 'Ý nghĩa thực tiễn chưa được thiết lập; effect được phát hiện thống kê có thể không đáng kể khi sử dụng thật.',
 ['Base GEG gains so Random của hai bộ toán đạt tối đa khoảng 0,00520 pp probe correctness. Đó là đơn vị pp trên endpoint của simulator, chưa phải điểm thi hay tỷ lệ học viên tiến bộ.', 'Cần báo cả hiệu tuyệt đối và tương đối: trên IRT base của hai bộ toán, GEG có thể chỉ giảm ít hơn Random. Tỷ phần oracle gap cũng chỉ là mô tả point estimates với oracle một bước.'],
 'Một hệ thống triển khai có chi phí và rủi ro; statistical detectability đơn lẻ chưa tạo ra một lý do sư phạm đủ mạnh.',
 'Có effect, bands, endpoints, phân biệt U với DeltaU và một số phân tích practice cost.',
 'Chưa có minimal educationally meaningful effect được xác lập từ ứng dụng, cost–benefit trên người học hoặc evidence retention.',
 'Xác định ngưỡng thực tiễn có căn cứ trước thử nghiệm, báo outcome có ý nghĩa với người học và so lợi ích với số câu/chi phí. Chưa thể quy đổi tùy ý các pp này thành tiến bộ giáo dục thật.',
 ['KL-14','KL-25','KL-26','KL-41'],['CT-08','CT-10'],['TH-06'])
weak(5,'11/12 cặp kiến trúc chưa phân giải: nghiên cứu có đang thiếu lực để chứng minh điều mình muốn?',
 'Kết quả cho thấy độ phân giải hiện tại hạn chế; chưa có cơ sở kết luận tương đương giữa các kiến trúc.',
 ['Primary base GEG pairs có 11 bands chứa 0 và một ngoại lệ DKT−SAKT ở A2009. Điểm ước lượng vẫn có chênh lệch, nhưng bất định không cho phép xếp hạng chắc chắn phần lớn cặp.', 'Study không trình bày power hoặc equivalence design đủ để biến nonsignificance thành “không có khác biệt”. Thông điệp nên là AUC đơn lẻ chưa đủ để chọn scorer nhất quán trong phạm vi khảo sát, cùng việc báo rõ các cặp còn chưa phân giải.'],
 'Nếu diễn đạt quá mạnh, kết quả không rõ khác biệt có thể bị dùng như chứng minh các scorer hữu ích như nhau.',
 'Có simultaneous bands, direct pairwise contrasts và phân tích Holm-12 phụ được tách riêng.',
 'Chưa có equivalence/non-inferiority margin, kiểm định tương ứng hoặc power design cho một effect có ý nghĩa thực tiễn.',
 'Xác định estimand và margin có căn cứ, lập kế hoạch sample size/precision phù hợp và mở rộng lặp độc lập. Giữ thông báo chưa phân giải cho tới khi có bằng chứng mới.',
 ['KL-20','KL-21','KL-41'],['CT-09'],['TH-08'])
weak(6,'So neural với BKT control có công bằng khi BKT fit trên toàn development và hợp với world?',
 'Không phải một so sánh đã cô lập riêng năng lực kiến trúc; fitting access và native-family alignment khác nhau.',
 ['Mỗi neural checkpoint train trên bốn development folds; BKT control fit toàn bộ development và có các lợi thế family/history được Discussion nêu. Vì thế chênh utility trước BKT có thể phản ánh nhiều thành phần.', 'Có thể dùng BKT control làm mốc tham chiếu trong thiết kế này, với disclosure đầy đủ. Chưa nên biến ưu thế của nó thành tuyên bố BKT luôn tốt hơn neural hoặc là lựa chọn tốt nhất ngoài thực tế.'],
 'Một đối chứng được lợi từ dữ liệu fit và cấu trúc world có thể khiến người đọc quy nhầm hiệu ứng cho model class.',
 'Bản chuẩn nêu fitting access khác nhau và các đối chứng BKT/native/myopic.',
 'Chưa có thí nghiệm cân bằng mọi fitting access, history và alignment để định lượng riêng từng lợi thế.',
 'Thêm các đối chứng matched-data/matched-history và đánh giá qua world families có mức alignment khác nhau; báo thành ablations riêng thay vì gộp mọi nguyên nhân vào nhãn “BKT”.',
 ['KL-05','KL-23','KL-44'],['CT-04','CT-06'],['TH-04','TH-07'])
weak(7,'Ablation QID có thật sự chứng minh cơ chế độ khó câu hỏi gây thay đổi utility?',
 'Chưa. Loại nhánh QID còn thay đổi capacity và regularization, nên cơ chế chưa được cô lập.',
 ['Paired retraining chia sẻ initial tensors và random streams giúp kiểm soát một số biến thiên. Các contrasts vẫn là tác động của toàn bộ can thiệp kiến trúc đó trong thiết kế đã dùng.', 'AUC tăng cùng utility mixed là bằng chứng về việc transfer không được bảo đảm trong những nhánh này. Nó không là bằng chứng QID chỉ mang độ khó, luôn có lợi hoặc luôn gây hại. Các ghi chú replay A2017 cũng phải giữ đúng mức xác minh kỹ thuật.'],
 'Quy kết một cơ chế nhân quả quá hẹp sẽ làm sai cả lý giải kết quả và khuyến nghị thiết kế mô hình.',
 'Có paired QID contrasts cho prediction/utility và ghi chú kiểm tra nguồn checkpoint.',
 'Chưa có parameter-matched controls hoặc thí nghiệm tách riêng difficulty information, capacity và regularization.',
 'Thiết kế ablation tách các yếu tố và giữ số tham số/regularization tương ứng khi khả thi; đánh giá lại trên nhiều training seeds. Giữ các ngoại lệ CPU/GPU và semantic correction của receipt khi nói về replay.',
 ['KL-30','KL-32','KL-33','KL-44','KL-45'],['CT-10'],['TH-10'])
weak(8,'Phân tích sau khi xem outcomes và nhiều families có làm tăng nguy cơ chọn kết quả đẹp?',
 'Đó là một rủi ro diễn giải cần công khai; study không được preregister và không có paper-wide adjustment.',
 ['Primary và các phân tích phụ có family scope riêng. Holm-12 thay cả phạm vi family và adjustment; common probe được công khai là phân tích bổ sung sau khi đã xem outcomes cũ.', 'Các phân tích này có thể hỗ trợ khám phá độ nhạy, nhưng chưa thành xác nhận độc lập. Cần báo các nhánh chưa phân giải và giữ nguyên primary thay vì lựa chọn family thuận lợi để kể một kết luận mạnh hơn.'],
 'Người đọc có thể đánh giá quá cao bằng chứng nếu không thấy thứ tự hình thành giả thuyết và phạm vi điều chỉnh.',
 'Bản chuẩn công khai secondary/post-hoc scope và không thay các dải primary bằng kết quả phụ.',
 'Chưa có preregistration hoặc một tập xác nhận độc lập cho những câu hỏi phát sinh sau khi xem kết quả.',
 'Đăng ký trước estimands, families và tiêu chí diễn giải của một đợt xác nhận mới; công bố đủ các nhánh đã định. Không sửa lịch sử của study hiện tại thành một thiết kế đã đăng ký trước.',
 ['KL-15','KL-16','KL-21','KL-29','KL-43'],['CT-09','CT-11'],['TH-07'])
weak(9,'Lọc matched cohort, hints/retries và lịch sử tổng hợp giới hạn khái quát đến đâu?',
 'Kết quả áp dụng trực tiếp cho các panel và giả định được khảo sát; chưa đại diện cho mọi learner, domain hoặc hành vi luyện thật.',
 ['A2009/A2017/CSEDM dùng các quy tắc sự kiện khác nhau; first-KC scoring, missing-KC filtering và bank vocabulary ảnh hưởng nhóm được giữ. Sau warm-up, các scorer còn phải xử lý lịch sử do simulator sinh.', 'CSEDM chỉ có 100 matched learners và 18 target KC, cùng first-run selection. Các khác biệt quan sát không cô lập một causal mathematics–programming effect.'],
 'Selection và distribution shift có thể đổi chất lượng dự đoán cũng như kết quả quyết định khi chuyển sang người học hoặc hệ thống khác.',
 'Có protocol công khai theo dataset, matched panels và CSEDM diagnostic với các giới hạn riêng.',
 'Chưa có đánh giá đầy đủ trên các nhóm bị loại, các domain độc lập và outcomes practice thật ngoài những thiết lập này.',
 'Báo luồng lọc và độ phủ theo nhóm, kiểm sensitivity với event/target definitions, rồi đánh giá ngoài mẫu và trên môi trường practice phù hợp. Không quy domain causality từ ba dataset hiện có.',
 ['KL-02','KL-03','KL-04','KL-37','KL-42'],['CT-01','CT-10'],['TH-11'])
weak(10,'Người khác có tái lập toàn pipeline từ gói hiện có và website này không?',
 'Chưa. Có truy nguồn và đối chiếu artifacts chọn lọc; chưa có end-to-end reproduction độc lập đầy đủ.',
 ['Gói công bố theo bản chuẩn có tài liệu, bảng/hình, aggregate CSV và source hashes, đồng thời loại raw learner data, weights và end-to-end experimental implementation. Kho chọn lọc cũng chưa sao lưu toàn bộ train artifacts.', 'Các kiểm tra web, metric từ predictions và bảng đối chiếu không tương đương tái chạy cleaning, training, neural forward, rollout và bootstrap. Chú giải K/target KC hoặc receipt QID cho thấy cần giữ traceability chi tiết thay vì nhãn “đã tái lập tất cả”.'],
 'Thiếu pipeline hoàn chỉnh làm hạn chế khả năng kiểm độc lập lựa chọn triển khai, nguồn sai khác và uncertainty.',
 'Có registry/hash, aggregate tables, một số code/notes và biên nhận audit theo phạm vi; website liên kết tới các phần này.',
 'Chưa có môi trường tái lập, mọi weights/raw input được cấp quyền và một lượt replay end-to-end độc lập; không thể coi bộ mã website là mã huấn luyện đầy đủ.',
 'Lập replication manifest theo điều kiện truy cập dữ liệu, lưu code/cấu hình/runtime/seeds và artifacts được phép, rồi chạy kiểm độc lập từng tầng. Repo web cần nói rõ phạm vi, không giả lập các thành phần còn thiếu.',
 ['KL-13','KL-45','KL-46'],['CT-08','CT-09'],['TH-02','TH-03','TH-05'])

all_questions=Q+W
assert len(Q)==60 and len(W)==10 and len({q['id'] for q in all_questions})==70
for q in all_questions:
 assert q['question'].endswith('?') and q['answer']
 for cid in q['claim_ids']:assert cid in CLAIMS,cid
 q['source_refs']=[{'source_id':'P2B','locator':CLAIMS[c]['paper_locator'],'claim_id':c,'paper_pages':CLAIMS[c]['paper_pages']} for c in q['claim_ids']]
 q['answer_scope']='Gợi ý giải thích theo bản chuẩn và nguồn đã kiểm; không phải bằng chứng thực nghiệm mới.'
out=dict(version=1,title='Hỏi đáp nghiên cứu Beyond AUC',language='vi',canonical_sha256=D['meta']['canonicalSha256'],general_count=60,critical_count=10,critical_priority_note='Mười điểm phản biện được ưu tiên theo ảnh hưởng đến cách diễn giải nghiên cứu trong phần biên tập; đây không phải một bảng xếp hạng thực nghiệm.',questions=all_questions)
(P/'content').mkdir(exist_ok=True)
(P/'content/questions_vi.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'general':len(Q),'critical':len(W),'total':len(all_questions)},ensure_ascii=False))
