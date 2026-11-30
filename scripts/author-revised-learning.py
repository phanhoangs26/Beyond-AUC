from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).parent))
from importlib.machinery import SourceFileLoader
a=SourceFileLoader('revised_author',str(Path(__file__).with_name('author-revised.py'))).load_module()
D,P,O,SHA,ref,ex=a.D,a.P,a.O,a.SHA,a.ref,a.ex

# Định nghĩa và ví dụ là lời giải thích tiếng Việt, không bổ sung kết quả thực nghiệm.
def term(vn,en,definition,example,confusion,page=2,loc='§3.1',forms=(),group='A. Bài toán và dữ liệu'):
 n=len(D['terms'])+1
 D['terms'].append(dict(id=f'TN-{n:03}',vietnamese=vn,english=en,definition=definition,example=example,avoid_confusion=confusion,symbol='',group=group,formula_ids=[f'CT-{x:02}' for x in forms],source_refs=[ref(page,loc)],status='Định nghĩa theo Revised; ví dụ số tự tạo nếu không ghi nguồn'))
rows=[
('Theo dõi tri thức','Knowledge tracing (KT)','Dùng lịch sử tương tác để dự đoán xác suất đáp án tiếp theo.','p̂=0,8 nghĩa là dự đoán 80% khả năng đúng.','Xác suất đúng không phải mastery thật.'),
('Chọn chuỗi bài tập','Exercise sequencing','Policy lần lượt chọn câu từ menu nhằm cải thiện endpoint học trong mô phỏng.','Chọn câu B sau khi đọc lịch sử.','Dự đoán đúng và quyết định luyện câu nào là hai nhiệm vụ.'),
('Bộ chấm xác suất','Scorer / predictor','Mô hình trả p̂ cho từng câu ứng viên; các tham số được đóng băng khi rollout.','Cùng menu, DKT và AKT có thể cho p̂ khác nhau.','Scorer không tự sinh đáp án của world.'),
('Chính sách chọn bài','Policy','Quy tắc dùng thông tin hiện có để chọn một câu trong menu.','TC chọn p̂ gần 0,70.','Mô hình neural và policy không đồng nghĩa.'),
('Môi trường mô phỏng','Simulator / world','BKT world sinh đáp án và chuyển mastery sau câu luyện.','Cùng câu, world lấy mẫu đúng/sai theo z và guess/slip.','Kết quả world chưa là kết quả học trên người thật.'),
('Thành phần kiến thức','Knowledge component (KC)','Đơn vị kỹ năng được gán cho câu hỏi; một câu có thể đòi nhiều KC.','Một câu cần KC 3 và KC 8.','KC không đồng nhất QID.'),
('Mã câu hỏi','Question ID (QID)','Định danh câu; AKT và simpleKT dùng thêm QID ngoài KC/response.','Hai câu khác QID có thể cùng KC.','Có QID trong input chưa chứng minh tác động QID.'),
('Sự kiện giữ lại','Retained event','Tương tác sau các bước adapter/lọc; đơn vị khác giữa dataset.','ASSIST2017 giữ từng action gồm hints/retries.','Không gọi mọi event là một bài hoàn chỉnh.'),
('Tập phát triển','Development set','Learner dùng phát triển mô hình, từ vựng và fit BKT; tách learner test.','ASSIST2017 có 1.366 development learner (Bảng 1).','Không dùng test để fit world.'),
('Tập kiểm tra','Test set','Learner giữ lại để chấm mô hình; cùng test dùng cho năm checkpoint.','ASSIST2017 có 342 test learner (Bảng 1).','Không nhầm 342 test với 337 primary rollout.'),
('Tách theo học viên','Learner-disjoint split','Một learner thuộc development hoặc test theo tách xấp xỉ 80/20.','Lịch sử learner test không vào development.','Tách learner không loại mọi phụ thuộc giữa checkpoint.'),
('Fold phát triển','Development fold','Một trong năm fold tạo checkpoint chọn theo validation AUC.','Năm fold cho năm checkpoint/kiến trúc.','Năm fold không phải năm training seed.'),
('Bản trọng số đã chọn','Checkpoint','Trạng thái mô hình sau huấn luyện được chọn theo validation AUC.','Đánh giá đủ năm checkpoint AKT.','Không chọn fold tốt nhất để rollout.'),
('Ngân hàng chọn bài','Exercise bank','Các câu development và KC được biết ở mọi fold, thỏa lọc của dataset.','Bank ASSIST2017 có 488 câu/83 KC (Bảng 1).','Bank không phải toàn bộ câu trên test.'),
('Menu ứng viên','Candidate menu','Tập câu policy được chọn tại một bước; size chính là 8.','TC chỉ so tám ứng viên hiện tại.','Không tối ưu đồng thời trên toàn bộ bank.'),
('Nhóm rollout chính','Primary cohort','Learner thỏa điều kiện chạy rollout primary.','ASSIST2009: 531 learner (Bảng 1).','Không thay bằng 354 learner sensitivity.'),
('Nhóm sensitivity chung','Common sensitivity cohort','Nhóm learner chung dùng cho so sánh các scenario sensitivity.','ASSIST2017: 330 learner (Bảng 1).','Thay cohort và seed cùng lúc gây khó tách tác động.'),
('Khởi động bằng lịch sử','Warm-up','Đoạn đáp án thật đầu chuỗi để cập nhật belief trước rollout tổng hợp.','Primary dùng 10 event.','Không bỏ unknown event để ghép đủ 10 một cách khác protocol.'),
('Độ dài chuỗi luyện','Horizon','Số bước chọn bài sau warm-up; primary là 30.','Mastery learning vẫn chạy đủ horizon khi mọi score bằng 0.','Không phải thí nghiệm dừng sớm.'),
('Lịch sử tổng hợp','Synthetic history','Lịch sử sau warm-up chứa đáp án do world sinh.','Sau câu 1, scorer nhận đáp án mô phỏng.','Không phải đáp án thật trong test log.'),
('Cửa sổ ngữ cảnh','Context window','Giới hạn lịch sử tối đa 200 token theo adapter giữ ngữ cảnh.','Multi-KC event có thể thành nhiều token.','200 token không luôn bằng 200 câu.'),
('Proxy KC đầu tiên','First-KC proxy','Chấm event ở token KC đầu tiên trước khi tiêu thụ đáp án.','Đổi thứ tự KC có thể đổi proxy.','Không phải multi-KC fusion.'),
('BKT','Bayesian knowledge tracing','Mô hình mastery ẩn với initial mastery, guess, slip và learning; bản dùng không quên.','Một KC có b=0,8 và T=0,2.','BKT world khác scorer neural; bản Revised không có IRT world.'),
('Mastery thật trong world','Latent mastery state','z là trạng thái nhị phân mô phỏng đã/ chưa biết KC.','z=1 là mastery trong world.','Không quan sát trực tiếp mastery thật của người học ngoài đời.'),
('Niềm tin mastery','Marginal belief','b là xác suất observer gán cho mastery của một KC.','b=0,8 vẫn có thể lấy mẫu z=0.','Belief 0,8 không đồng nghĩa trạng thái nhị phân 0,8.'),
('Mastery ban đầu','Initial mastery','Tham số l của BKT trước các cập nhật đáp án.','l=0,3 là ví dụ khởi tạo cho một KC.','Không phải learning rate T.'),
('Đoán đúng','Guess','Xác suất đúng khi điều kiện mastery cần thiết chưa đạt.','g=0,1 trong ví dụ một KC.','Không là xác suất học được sau luyện.'),
('Sai dù đã biết','Slip','Xác suất sai khi đã mastery mọi KC yêu cầu trong world.','s=0,1 cho xác suất đúng 0,9 khi biết đủ.','Slip khác quên.'),
('Xác suất học','Learning transition','T là xác suất KC chưa mastery chuyển sang mastery sau luyện.','T=0,2, z=0 có 20% cơ hội chuyển trạng thái.','T của world khác learning rate optimizer Adam.'),
('Không quên','No forgetting','World không có chuyển mastery 1→0.','KC đã biết tiếp tục biết trong rollout.','Đây là giả định world, không là sự thật phổ quát.'),
('Đáp án conjunctive','Conjunctive response','Xác suất đúng là 1−slip trung bình nếu biết tất cả KC, ngược lại guess trung bình.','Biết KC A nhưng chưa biết B vẫn dùng nhánh guess.','Không lấy trung bình mastery để gọi là biết tất cả.'),
('Niềm tin factorized','Factorized beliefs','Observer xấp xỉ bằng các belief biên thay vì giữ phân phối joint mọi KC.','Dùng tích b_A b_B trong dự đoán.','Xấp xỉ không phải suy luận joint chính xác.'),
('EM gộp','Pooled EM','PDF nói fit BKT bằng sáu vòng EM gộp trên development.','Sáu vòng là số trong §3.2.','Chưa có đủ phương trình fit để tự nhận tái lập.'),
('Co tham số','Shrinkage','Fit BKT có prior count 150 để co tham số KC theo mô tả paper.','150 là cấu hình được in trong §3.2.','Không suy ra công thức shrinkage cụ thể khi PDF chưa in.'),
('Giá trị p_BKT','BKT belief prediction','ḡ+(1−s̄−ḡ) nhân tích belief của KC cần cho câu.','b=0,8, g=s=0,1 cho p_BKT=0,74.','Khác nhánh world dựa trên z thực sự.'),
('Dự đoán p̂','Predicted correctness','Xác suất đúng do scorer cho một câu trong lịch sử hiện tại.','Hai câu có p̂ lần lượt 0,8 và 0,4.','p̂ thấp chưa chắc đồng nghĩa lợi ích học lớn.'),
('Target correctness','TC','Chọn câu có |p̂−0,70| nhỏ nhất.','0,68 gần mục tiêu hơn 0,85.','TC không tối đa mastery gain trực tiếp.'),
('Greedy expected gain','GEG','Heuristic tối đa (1−p̂) nhân T trung bình của KC câu.','p̂=0,4, T̄=0,2 cho score 0,12.','Tên gọi không bảo đảm expected gain chính xác hay tối ưu horizon.'),
('Random','Uniform random policy','Chọn ngẫu nhiên đều trong menu; baseline cho ΔU.','Mỗi ứng viên trong menu tám câu có cơ hội 1/8.','Random vẫn tương tác và có thể tạo gain.'),
('Mastery learning','Mastery-based heuristic','Tối đa tổng (1−b) trên KC có b<0,95.','KC b=0,8 đóng góp 0,2.','Ngưỡng 0,95 dùng score; không dừng khi hết điểm dương.'),
('Oracle thiển cận','Myopic oracle','Nhìn z và tối đa tổng T trên KC chưa biết trong menu.','Hai KC chưa biết có T 0,1 và 0,2 cho score 0,3.','Không là trần utility sau toàn bộ horizon.'),
('Phá hòa','Tie-breaking','Dùng fixed bank index trên ASSIST, QID số nhỏ nhất trên CSEDM.','Hai câu score bằng nhau vẫn chọn có quy tắc.','Không tự thêm random tie-breaking.'),
('Ngẫu nhiên dùng chung','Shared/keyed randomness','Các policy dùng chung lấy mẫu khởi đầu và ngẫu nhiên đáp án/chuyển trạng thái theo khóa.','So hai policy trên cùng learner có ghép cặp.','Không buộc menu/lịch sử các policy luôn giống nhau.'),
('Utility','Mastery-gain utility','Phần tăng số KC đã mastery chia số KC trong bank.','Tăng hai KC trên bank 10 KC cho U=0,2.','Không chia số câu hoặc dùng correctness probe.'),
('Gain so với Random','ΔU','Mean U của policy trừ mean U Random.','0,009−0,007=0,002.','Không là phần trăm tăng tương đối khi chưa chia baseline.'),
('Utility chuẩn hóa','Normalized improvement N','ΔU chia mean oracle−Random khi mẫu số dương; không clipping.','0,002/0,010=0,2.','Oracle gap không dương thì N không xác định.'),
('Khoảng oracle','Oracle–random gap','Mean utility oracle trừ Random, làm mẫu số của N.','CSEDM: 0,14191−0,14356=−0,00165.','Không lấy trị tuyệt đối để ép chuẩn hóa.'),
('Điểm phần trăm','Percentage point','Chênh lệch tuyệt đối trên thang phần trăm: fraction ×100.','0,00202 bằng 0,202 điểm phần trăm.','Không gọi là tăng 20,2% hoặc 0,202% tương đối.'),
('AUC','ROC area under curve','Khả năng xếp score của nhãn đúng trên nhãn sai ở log đánh giá.','Ba cặp thắng trên bốn cặp cho AUC=0,75.','Không đo hiệu quả học sau chọn bài.'),
('Brier','Brier score','Trung bình bình phương sai số giữa xác suất và nhãn 0/1.','p=0,8, y=1 cho lỗi bình phương 0,04.','Thấp tốt hơn; không diễn giải dấu tương quan như AUC.'),
('RMSE','Root mean squared error','Căn bậc hai của mean lỗi bình phương; với cùng log bằng √Brier.','Brier=0,04 cho RMSE=0,2.','Hai metric không là bằng chứng thứ hạng độc lập.'),
('ECE10','Expected calibration error','Sai lệch giữa mean xác suất và tỉ lệ đúng trong 10 bin độ rộng bằng nhau, gộp theo số event.','Bin có p̄=0,8 và accuracy=0,6 lệch 0,2.','PDF chưa nêu đủ quy tắc biên bin để xác nhận mọi implementation.'),
('Hiệu chuẩn','Calibration','Mức xác suất dự đoán phù hợp tần suất đúng trong các nhóm dự đoán.','Nhóm p≈0,8 lý tưởng đúng khoảng 80%.','AUC cao không bảo đảm xác suất hiệu chuẩn.'),
('Rank trong học viên','Pair-weighted within-learner AUC','Gộp AUC trong learner với trọng số số cặp đúng–sai.','Learner có bốn cặp nặng hơn learner có một cặp.','Không là trung bình đều AUC learner hoặc thứ hạng menu.'),
('Panel dự đoán','Prediction panel','Phạm vi learner/event dùng tính metric.','Bảng 2: ASSIST full-test; CSEDM matched learners.','Không hoán đổi panel hoặc mang phạm vi chấm của bản cũ vào Revised.'),
('Trung bình checkpoint','Checkpoint mean','Trung bình metric qua năm checkpoint của kiến trúc.','AUC AKT ASSIST2009 mean 0,7736.','Không gộp xác suất rồi tính lại khi paper chưa nói vậy.'),
('Độ lệch chuẩn mẫu','Sample SD','Độ phân tán giữa checkpoint với mẫu số n−1.','Năm giá trị khác nhau tạo sample SD khác 0.','Không phải CI mean hoặc seed SD.'),
('Khoảng tin cậy ghép cặp','Learner-paired CI','Resample learner giữ cặp kết quả policy/đối chứng; gộp fold/seed trong learner trước đó.','Mỗi learner có d_u=U_policy−U_Random.','Không resample hai policy độc lập.'),
('Bootstrap','Bootstrap resampling','Lấy mẫu lại có hoàn lại theo đơn vị được chỉ định để đánh giá bất định.','Primary A2009 dùng 1.000 draws.','PDF không xác định mọi chi tiết quantile/seed bootstrap.'),
('CI chưa điều chỉnh','Unadjusted confidence interval','Khoảng tin cậy chưa xử lý multiplicity của nhiều so sánh.','Bảng 4 ghi rõ unadjusted.','Không đổi nhãn thành family-wise 95%.'),
('So sánh cặp mô hình','Architecture contrast','Hiệu GEG model A trừ model B trên cùng learner.','AKT−SAKT âm ủng hộ SAKT theo hướng effect.','CI từng model so Random không thay cho CI contrast.'),
('Tương đương','Equivalence','Mệnh đề hai phương pháp đủ gần theo biên xác định, cần thiết kế kiểm định riêng.','CI chứa 0 chưa cho biên tương đương.','Không kết luận bằng nhau khi chưa phát hiện khác biệt.'),
('Spearman ρ','Spearman rank correlation','Tương quan giữa hạng metric dự đoán và hạng GEG utility của checkpoint.','ρ=0,464 ở ASSIST2017 primary.','Không là quan hệ nhân quả hoặc tỉ lệ gain.'),
('Fold-block bootstrap','Fold-block resampling','Resample năm block fold, mỗi block giữ đủ bốn kiến trúc.','20 checkpoint được tổ chức thành năm nhóm.','Test chung và train overlap vẫn tạo phụ thuộc còn lại.'),
('Architecture-block bootstrap','Architecture-block resampling','Resample bốn block kiến trúc, mỗi block giữ năm fold.','CI A2017 AUC–GEG mở rộng qua 0.','Chỉ bốn block, chưa suy chắc cho quần thể mọi kiến trúc.'),
('Simulation seed','Simulation random seed','Điều khiển ngẫu nhiên rollout, khác seed huấn luyện.','Primary 42; sensitivity 42,43,44.','Ba simulation seed không là ba lần train độc lập.'),
('Training seed','Training random seed','Điều khiển ngẫu nhiên huấn luyện; paper dùng 42.','Năm fold vẫn cùng training seed 42.','Không đổi số fold thành số initialization seed.'),
('Phân tích độ nhạy','Sensitivity analysis','Thay tham số hoặc rollout setting để xem kết quả có ổn định trong họ world đang dùng.','Guess ±50% có bounds.','Không là thử môi trường độc lập.'),
('Kịch bản','Scenario','Một cấu hình sensitivity trong 11 cấu hình đã nêu.','Horizon 10 là một scenario, horizon 20 là scenario khác.','44 cell là 4 model ×11 scenario, không phải 44 seed.'),
('Bridge cùng cohort','Matched-cohort bridge','So seed42 và trung bình ba seed trên cùng 330 learner ASSIST2017.','Dấu ρ dương thành âm khi giữ cùng cohort.','Không chứng minh seed là cơ chế duy nhất.'),
('Thực nghiệm chẩn đoán','Diagnostic experiment','CSEDM dùng kiểm tra hạn chế trong bank/state nhỏ và utility chưa rõ.','Không báo N khi oracle gap âm.','Không suy khác biệt nhân quả toán–lập trình.'),
('Thử loại bỏ thành phần','Ablation','Thiết kế so cấu hình để kiểm vai trò một thành phần; QID/KC ablation chưa có ở đây.','Giữ protocol rồi bỏ QID là hướng nghiên cứu, chưa là kết quả.','Không kể đề xuất thành thí nghiệm đã hoàn thành.'),
('Tái lập đầu cuối','End-to-end reproduction','Chạy lại dữ liệu→adapter→train→fit world→rollout→report bằng artifact đúng phiên bản.','Hash PDF chỉ giúp nhận diện đúng file.','Build web hoặc dựng báo cáo từ aggregate không là tái lập đầu cuối.'),
('Nguồn chính','Canonical research source','Beyond_AUC_Revised.pdf là bản duy nhất chuẩn hóa nội dung nghiên cứu hiện hành trên web.','Mọi claim dẫn trang/section của bản 8 trang.','Tài liệu cũ không tự thành bằng chứng của protocol mới.')]
assert len(rows)==74,len(rows)
for i,row in enumerate(rows):
 page,loc,group=(2,'§3.1','A. Bài toán và dữ liệu') if i<22 else (3,'§3.2–§3.4','B. Môi trường và quyết định') if i<48 else (2,'§3.1','C. Chỉ số dự đoán') if i<56 else (3,'§3.4','D. Bất định và diễn giải')
 if i>=70:page,loc=6,'§5; §6'
 if i==73:page,loc=1,'Abstract; toàn văn Revised'
 term(*row,page=page,loc=loc,group=group)

def formula(n,title,page,loc,explanation,expressions,symbols,derivation,examples,limits,gaps,claims):
 f=dict(id=f'CT-{n:02}',title=title,status='Theo Revised; phép tính minh họa không phải chạy lại nghiên cứu',source_refs=[ref(page,loc)],explanation=explanation,formulas=[],symbols=symbols,derivation=derivation,examples=examples,assumptions_limits=limits,evidence_gaps=gaps,claim_ids=[f'KL-{x:02}' for x in claims])
 for j,(latex,plain,origin) in enumerate(expressions):f['formulas'].append(dict(latex=latex.replace(r'\mathcal M',r'\mathcal{M}').replace(r'\overline U',r'\overline{U}').replace(r'\overline x',r'\overline{x}'),plain=plain,origin=origin,source=f'Revised tr.{page} · {loc}',image=f'assets/formulas/CT-{n:02}_{j+1}.png',displayWidth=650))
 D['formulas'].append(f)
standard='Công thức chuẩn viết ra để giải thích tên metric trong PDF; chưa đối chiếu implementation của bản Revised'
printed='Viết lại biểu thức được nêu trong PDF Revised'
illustration='Biểu thức minh họa phương pháp; PDF không in công thức này'
formula(1,'AUC và Rank trong học viên',2,'§3.1',[
 'AUC đo phân biệt nhãn đúng/sai trên log. Rank giới hạn các cặp so sánh trong cùng learner rồi gộp theo số cặp. Cả hai không đo gain học sau khi chọn bài.',
 'Công thức đếm cặp giúp hiểu tên metric; không tuyên bố đã kiểm implementation ranking của supplement Revised.'],[
 (r'\mathrm{AUC}=\frac{\sum_{i:y_i=1}\sum_{j:y_j=0}h(p_i,p_j)}{n_+n_-}','h=1 nếu p_i>p_j; 1/2 nếu hòa; 0 nếu nhỏ hơn.',standard),
 (r'\mathrm{Rank}=\frac{\sum_u n_{u+}n_{u-}\mathrm{AUC}_u}{\sum_u n_{u+}n_{u-}}','Gộp theo số cặp đúng–sai trong mỗi learner.',standard)],
 [['p_i, y_i','Xác suất dự đoán và nhãn 0/1 trên log'],['n_+, n_-','Số nhãn đúng và sai; chỉ số u giới hạn theo learner']],
 ['Tạo mọi cặp một nhãn đúng và một nhãn sai.','Cộng điểm thắng/hòa rồi chia số cặp.','Với Rank, cộng tử và mẫu của từng learner.'],[
 ex('AUC có một cặp hòa','Dữ liệu giả: nhãn đúng có p=0,9 và 0,6; nhãn sai có p=0,6 và 0,2. Tổng 2×2=4 cặp.','p=0,9 thắng hai cặp: 2 điểm. p=0,6 hòa một, thắng một: 1,5 điểm.','AUC=(2+1,5)/4=0,875.'),
 ex('Trọng số của Rank','Learner A có một cặp, AUC=1. Learner B có bốn cặp, AUC=0.','Rank=(1×1+4×0)/(1+4)=0,2.','Trung bình đều learner là 0,5; khác vì trọng số khác.')],
 ['Không xác định nếu không có cặp đúng–sai.','Giữ thứ tự score không bảo đảm calibration tốt.'],['Chưa kiểm code xử lý ties/missing của supplement Revised.'],[17,20])
formula(2,'Brier, RMSE và ECE10',2,'§3.1',[
 'Brier và RMSE đo sai số xác suất. Với cùng các event và cách gộp, RMSE bằng căn Brier nên thứ hạng trùng nhau. ECE10 đo lệch calibration theo 10 bin độ rộng bằng nhau.',
 'Bảng 2 in mean metric qua checkpoint: không lấy căn mean Brier rồi coi là mean RMSE chính xác.'],[
 (r'\mathrm{Brier}=\frac{1}{n}\sum_i(p_i-y_i)^2','Lỗi bình phương trung bình, thấp tốt hơn.',standard),
 (r'\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_i(p_i-y_i)^2}','Căn lỗi bình phương trên cùng mẫu.',standard),
 (r'\mathrm{ECE}_{10}=\sum_{b=1}^{10}\frac{|B_b|}{n}|\overline{p}_b-\overline{y}_b|','Bin có trọng số theo số event; bin rỗng không đóng góp.',standard)],
 [['B_b','Nhóm xác suất thuộc bin b'],['p̄_b, ȳ_b','Mean xác suất và tỉ lệ đúng trong bin']],
 ['Tính p−y rồi bình phương.','Lấy mean để có Brier, lấy căn để có RMSE.','Với ECE, gom bin, lấy độ lệch giữa hai mean và gộp trọng số.'],[
 ex('Bốn dự đoán giả','p=[0,8;0,6;0,3;0,1], y=[1;0;1;0].','Lỗi bình phương: 0,04; 0,36; 0,49; 0,01. Tổng=0,90.','Brier=0,90/4=0,225. RMSE=√0,225≈0,474342.'),
 ex('ECE10 với hai bin có dữ liệu','Hai event p=0,82 và 0,86 có y=1 và 0: mean p=0,84, mean y=0,5, lệch 0,34.','Hai event p=0,12 và 0,18 có y=0 và 0: mean p=0,15, mean y=0, lệch 0,15.','Hai bin có trọng số 2/4. ECE10=0,5×0,34+0,5×0,15=0,245.')],
 ['Định nghĩa phụ thuộc panel và cách gộp.','ECE có thể thay theo binning; AUC cao chưa bảo đảm ECE thấp.'],['PDF chưa nêu quy tắc biên bin; ví dụ tránh các điểm biên.'],[17,19,35])
formula(3,'Một bước BKT: belief, đáp án và học',3,'§3.2',[
 'BKT phân biệt belief b và trạng thái z. Các biểu thức Bayes dưới đây là ví dụ chuẩn một KC để hiểu cập nhật, không thay cho implementation multi-KC factorized của paper.',
 'Cập nhật belief sau đáp án rồi chuyển học không quên. BKT của nghiên cứu fit development, không lấy tham số ví dụ này làm fitted parameter.'],[
 (r'p(1)=b(1-s)+(1-b)g','Xác suất đúng của observer một KC.','Suy ra trường hợp một KC từ p_BKT ở §3.2; minh họa toán học'),
 (r'b^{+}=\frac{b(1-s)}{b(1-s)+(1-b)g}','Posterior nếu đáp án đúng.',illustration),
 (r'b^{-}=\frac{bs}{bs+(1-b)(1-g)}','Posterior nếu đáp án sai.',illustration),
 (r'b_{\mathrm{next}}=b^{\mathrm{post}}+(1-b^{\mathrm{post}})T','Sau quan sát, KC chưa biết có thể học với xác suất T.',illustration)],
 [['b','Belief mastery trước đáp án'],['g,s,T','Guess, slip, xác suất học; là số giả trong ví dụ']],
 ['Dùng luật xác suất toàn phần cho đáp án.','Dùng Bayes cho đúng hoặc sai từ cùng prior.','Thêm chuyển 0→1 với T, không thêm quên.'],[
 ex('Cùng prior, hai nhánh đáp án','Cho b=0,8; g=s=0,1; T=0,2. p(đúng)=0,8×0,9+0,2×0,1=0,74.','Nếu đúng: posterior=0,72/0,74≈0,972973; sau học=0,972973+(1−0,972973)×0,2≈0,978378.','Nếu sai từ cùng prior: posterior=0,08/(0,08+0,18)≈0,307692.','Sau học ở nhánh sai=0,307692+0,692308×0,2≈0,446154.')],
 ['Một KC; mẫu số Bayes phải dương.','Không suy z từ b một cách tất định.'],['Không có đủ phương trình EM/shrinkage và fitted parameters trong PDF.'],[9,10,11])
formula(4,'Multi-KC: world và observer',3,'§3.2',[
 'World dùng trạng thái nhị phân và quy tắc conjunctive. Observer dùng tích belief; đó là xấp xỉ factorized. Hai xác suất này có vai trò khác nhau.'],[
 (r'p_{\mathrm{BKT}}(q)=\bar g_q+(1-\bar s_q-\bar g_q)\prod_{k\in K(q)}b_{uk}','Tích belief đại diện xác suất biết mọi KC dưới xấp xỉ độc lập.',printed),
 (r'p_{\mathrm{world}}(1)=1-\bar s_q\ \mathrm{if\ all}\ z_{uk}=1;\quad\bar g_q\ \mathrm{otherwise}','World chọn một trong hai nhánh dựa trên mastery nhị phân.',printed)],
 [['K(q)','Tập KC của câu q'],['ḡ_q,s̄_q','Guess và slip trung bình qua KC cần cho câu']],
 ['Lấy trung bình guess/slip của KC cần cho câu.','Observer nhân các b; world kiểm mọi z.','Các KC chưa biết chuyển học độc lập với T_k.'],[
 ex('Hai KC trong cùng câu','Cho b_A=0,8; b_B=0,5; ḡ=0,1; s̄=0,1. Tích belief=0,4.','Observer: p_BKT=0,1+(1−0,1−0,1)×0,4=0,42.','Nếu world có z_A=z_B=1 thì p_world=0,9. Nếu z_A=1,z_B=0 thì p_world=0,1.','0,42 là dự đoán belief; 0,9 hoặc 0,1 là xác suất world theo trạng thái đã lấy mẫu.')],
 ['Conjunctive response và độc lập chuyển học là giả định world.','Factorized observer không biểu diễn đủ phụ thuộc hậu nghiệm giữa KC.'],['Chưa thử world có quên/tương tác KC hoặc observer joint độc lập.'],[10,11,43])
formula(5,'TC: chọn độ khó gần mục tiêu',3,'§3.3',[
 'TC chọn ứng viên có xác suất gần 0,70 nhất. Đây là tiêu chí độ khó theo scorer, không có learning rate trong score.'],[
 (r'q^*=\arg\min_{q\in\mathcal M}|\hat p(q)-0.70|','Tối thiểu khoảng cách tới mục tiêu trong menu hiện tại.',printed)],
 [['M','Menu ứng viên tại bước hiện tại'],['p̂(q)','Xác suất do checkpoint neural cung cấp']],
 ['Tính khoảng cách từng p̂ tới 0,70.','Chọn khoảng cách nhỏ nhất.','Phá hòa theo bank index ASSIST hoặc QID số nhỏ nhất CSEDM.'],[
 ex('Ba ứng viên giả','A: p̂=0,68; B:0,85; C:0,40.','Khoảng cách lần lượt 0,02; 0,15; 0,30.','TC chọn A. Không suy lựa chọn này mang gain lớn nhất.')],
 ['Chỉ xét menu, không chọn toàn bank.','Không kết luận TC luôn thua Random: xem Bảng 3.'],['BKT-scored TC chưa có trên ASSIST.'],[13,25,29])
formula(6,'GEG: heuristic kết hợp p̂ và learning rate',3,'§3.3; Eq. (2)',[
 'GEG chấm câu bằng (1−p̂) nhân T trung bình của các KC. Khi T trung bình bằng nhau, score lớn nhất ứng với p̂ thấp nhất. Paper nêu không clipping xác suất ở quy tắc này.',
 'Score không đồng nhất với realized utility, vì world lấy mẫu đáp án/chuyển học và policy tiếp tục đổi lịch sử.'],[
 (r'S(q)=(1-\hat p(q))\frac{1}{|K(q)|}\sum_{k\in K(q)}T_k','GEG tối đa S(q) trong menu.',printed)],
 [['T_k','Learning probability của KC k trong BKT world'],['|K(q)|','Số KC của câu; dùng mean T, không sum T thuần']],
 ['Lấy mean learning rate của các KC câu.','Nhân với 1−p̂.','So score, dùng quy tắc phá hòa đã nêu.'],[
 ex('T thay đổi làm đổi câu được chọn','A: p̂=0,4 và hai KC có T=0,1;0,3. Mean T_A=0,2.','S_A=(1−0,4)×0,2=0,12. B: p̂=0,7, mean T_B=0,5 nên S_B=0,15.','GEG chọn B dù B có p̂ cao hơn.'),
 ex('T cố định','A: p̂=0,2; B: p̂=0,7; cả hai mean T=0,1.','S_A=0,8×0,1=0,08; S_B=0,3×0,1=0,03.','GEG chọn A: khi mean T bằng nhau, quy tắc ưu tiên p̂ nhỏ hơn.')],
 ['Heuristic phù hợp world không quên dùng T.','Không là chứng minh expected mastery gain hoặc tối ưu dài hạn.'],['Chưa kiểm cơ chế bằng simulator độc lập hay ablation phù hợp world.'],[13,21,43])
formula(7,'Utility, gain và chuẩn hóa oracle',3,'§3.3; Eq. (1)',[
 'U đo tăng mastery trên KC của bank. Lấy mean qua learner rồi trừ Random để có ΔU. N chỉ xác định khi oracle gap dương và không bị chặn vào [0,1].',
 'Dùng toàn bộ bank KC làm mẫu số; KC chỉ có trong warm-up không vào đó. Đây là điểm đã được bản Revised ghi rõ.'],[
 (r'U_u^\pi=\frac{\sum_{k\in K_{\mathrm{bank}}}(z_{uk,H}^\pi-z_{uk,0})}{|K_{\mathrm{bank}}|}','Gain mastery của learner u trong rollout policy π.',printed),
 (r'\Delta U^\pi=\overline U^\pi-\overline U^{\mathrm{random}}','Hiệu mean utility, đơn vị tỷ phần KC bank.',printed),
 (r'N^\pi=\frac{\overline U^\pi-\overline U^{\mathrm{random}}}{\overline U^{\mathrm{oracle}}-\overline U^{\mathrm{random}}}','Chỉ tính khi mẫu số dương.',printed)],
 [['z_uk,0 / z_uk,H','Mastery đầu/cuối rollout sau warm-up'],['K_bank','Tập KC của bank; không phải số câu'],['Ū','Mean qua learner theo protocol']],
 ['Đếm KC chuyển mastery trong bank.','Chia số KC bank.','Gộp learner, trừ baseline; kiểm dấu oracle gap trước khi chuẩn hóa.'],[
 ex('Từ mastery đến N','Bank có 10 KC. Learner tăng từ 4 lên 6 KC biết: U=(6−4)/10=0,2.','Ví dụ mean U_policy=0,012, U_Random=0,010, U_oracle=0,020.','ΔU=0,002; oracle gap=0,010>0; N=0,002/0,010=0,2.','ΔU=0,002 tương đương 0,2 điểm phần trăm, không phải tăng 20% tương đối.'),
 ex('CSEDM: mẫu số không dương','Theo §4.1: U_Random=0,14356; U_oracle=0,14191.','Oracle gap=0,14191−0,14356=−0,00165.','Theo điều kiện Eq. (1), N không xác định. Không trả 0 và không đổi mẫu số sang trị tuyệt đối.',kind='Tính số học từ các mean đã làm tròn in tại Revised tr.4; không tính lại từ dữ liệu')],
 ['Mean đã làm tròn có thể không tái tạo N đã in chính xác từng chữ số.','Utility giữa các bank khác nhau không là effect size nhân quả liên miền.'],['Chưa tính lại U/CI từ rollout của phiên bản Revised.'],[16,21,26,44])
formula(8,'Mastery learning và myopic oracle',3,'§3.3',[
 'Hai policy đối chứng dùng thông tin khác nhau: mastery learning dùng belief, oracle dùng z. Oracle nhìn trạng thái thật trong world nhưng chỉ tối đa score tức thời trên menu.'],[
 (r'S_{\mathrm{ML}}(q)=\sum_{k\in K(q):b_{uk}<0.95}(1-b_{uk})','Chọn score lớn nhất; mọi score 0 vẫn chọn đến horizon.',printed),
 (r'S_{\mathrm{oracle}}(q)=\sum_{k\in K(q):z_{uk}=0}T_k','Tổng T chỉ trên KC thực sự chưa mastery.',printed)],
 [['0,95','Ngưỡng belief để một KC đóng góp score mastery learning'],['z_uk=0','KC chưa mastery trong trạng thái world']],
 ['Liệt kê KC đủ điều kiện của từng policy.','Cộng đúng hạng tử, so ứng viên trong menu.','Không dùng score 0 làm điều kiện stopping.'],[
 ex('Hai policy có thể chọn khác nhau','A có một KC: b=0,2, z=1, T=0,1. B: b=0,8, z=0, T=0,3.','Mastery learning: score A=0,8; B=0,2 → chọn A.','Oracle: score A=0 (z=1); B=0,3 → chọn B.'),
 ex('Điểm bằng 0 vẫn luyện','Giả sử mọi KC trong menu có b≥0,95.','Mọi tổng mastery learning bằng 0; policy phá hòa rồi chọn một câu.','Rollout vẫn đi tiếp đến H cố định, không báo đã dừng học.')],
 ['Oracle là myopic, không bảo đảm realized gain lớn nhất.','Mastery score không dùng T.'],['Không có kết quả stopping hoặc chi phí số câu trong Revised.'],[14,15,26])
formula(9,'Trung bình và sample SD qua checkpoint',3,'§3.4',[
 'Bảng 2/3 báo mean ± sample SD qua checkpoint. SD mô tả phân tán checkpoint; learner CI được tính theo quy trình khác.'],[
 (r'\overline x=\frac{1}{F}\sum_{f=1}^{F}x_f','F=5 checkpoint mỗi kiến trúc trong primary.',standard),
 (r's_x=\sqrt{\frac{\sum_f(x_f-\overline x)^2}{F-1}}','Sample SD dùng mẫu số F−1.',standard)],
 [['x_f','Metric hoặc effect của checkpoint f'],['F','Số checkpoint, không là số learner hay training seed']],
 ['Tính mean.','Lấy độ lệch, bình phương, cộng.','Chia F−1 và lấy căn.'],[
 ex('Năm số minh họa','Cho x=[0,1;0,2;0,3;0,4;0,5]. Mean=1,5/5=0,3.','Tổng bình phương lệch=0,04+0,01+0+0,01+0,04=0,10.','Sample variance=0,10/4=0,025; SD≈0,158114.')],
 ['Checkpoint phụ thuộc vì train overlap và test chung.','Không diễn giải ±SD là CI95%.'],['PDF báo riêng seed SD trong supplement; chưa có đủ bảng để hiển thị.'],[2,41])
formula(10,'Learner-paired bootstrap và contrast',3,'§3.4; Bảng 4',[
 'Trước resample, gộp fold/seed trong từng learner theo protocol. Sau đó giữ cặp policy–baseline của mỗi learner. Contrast kiến trúc cũng dùng learner-paired CI.',
 'PDF cho đơn vị resample và số draws, chưa cho hết quy tắc lấy quantile. Ví dụ này chỉ minh họa mean bootstrap, không tự gán công thức CI cụ thể cho paper.'],[
 (r'd_u=\frac{1}{F}\sum_f(U_{uf}^\pi-U_{uf}^{\mathrm{random}})','Minh họa primary gộp fold trong learner; sensitivity còn gộp seed.',illustration),
 (r'\widehat{\Delta U}^{*(b)}=\frac{1}{n}\sum_{j=1}^{n}d_{u_j^{*(b)}}','Một draw lấy n learner có hoàn lại và lấy mean hiệu ghép cặp.',illustration)],
 [['d_u','Hiệu trong learner sau gộp fold/seed'],['u_j*','Chỉ số learner lấy lại có hoàn lại']],
 ['Tính hiệu trong cùng learner.','Gộp fold/seed ở learner.','Lấy mẫu lại learner, giữ nguyên cặp, tính lại mean.'],[
 ex('Một draw minh họa','Giả sử ba learner có d=[0,01;−0,02;0,04]. Mean gốc=0,03/3=0,01.','Một draw chọn learner [1,1,3] cho hiệu [0,01;0,01;0,04].','Mean bootstrap draw=0,06/3=0,02. Một draw chưa tạo được CI.'),
 ex('Hai CI so Random không thay contrast','Model A và B đều có CI ΔU dương so với Random.','Muốn so A−B phải tạo d_u=U_A,u−U_B,u rồi resample learner.','Không lấy độ chồng CI riêng để thay kiểm định contrast Bảng 4.')],
 ['Primary A2009 1.000 draws; A2017/CSEDM 2.000; contrast 2.000.','CI unadjusted, điều kiện trên checkpoint/world/seed.','Chứa 0 không chứng minh equivalence.'],['Chưa có learner-level rollout và chi tiết bootstrap Revised để tái tạo CI.'],[30,41,42])
formula(11,'Spearman và bootstrap theo block',3,'§3.4; Bảng 5',[
 'Spearman tính trên hạng của 20 checkpoint phụ thuộc mỗi dataset. Hai CI dùng cùng 1.200 draws nhưng resample block khác nhau: năm fold hoặc bốn kiến trúc.',
 'Khi ties xuất hiện, minh họa dùng hạng trung bình và tương quan Pearson giữa hạng. Không dùng công thức rút gọn không-ties cho dữ liệu có ties.'],[
 (r'\rho=\mathrm{Corr}(\mathrm{rank}(x),\mathrm{rank}(y))','x là prediction metric, y là GEG ΔU từng checkpoint.',standard),
 (r'\rho=1-\frac{6\sum_i d_i^2}{m(m^2-1)}','Dạng rút gọn chỉ khi không có ties; d là chênh hạng.',illustration)],
 [['m','20 checkpoint trong nghiên cứu; 3 điểm trong ví dụ giả'],['Block','Fold gồm mọi kiến trúc; architecture gồm mọi fold']],
 ['Chuyển metric và utility thành hạng.','Tính tương quan hạng.','Đánh giá bất định bằng đúng cấu trúc block và đọc cả hai CI.'],[
 ex('Ba điểm không ties','Metric tăng dần có hạng [1,2,3]. Utility có hạng [1,3,2].','Chênh hạng d=[0,−1,1], tổng bình phương=2.','ρ=1−6×2/[3×(9−1)]=1−12/24=0,5.'),
 ex('Đọc hai CI của ASSIST2017','Bảng 5: AUC–GEG ρ=0,464. Fold-block CI=[0,260;0,690].','Architecture-block CI=[−0,500;0,764] chứa 0 và rộng hơn.','Không khẳng định quan hệ dương bền vững. Sensitivity ba seed còn cho ρ âm và CI chứa 0.',kind='Đọc số từ Revised tr.5–6; không chạy lại bootstrap')],
 ['Chỉ bốn architecture block, inference quần thể hạn chế.','Cả hai block không xóa phụ thuộc do test chung/train overlap.','CSEDM không có trong tương quan.'],['Chưa có 20 dòng checkpoint Revised để tính lại ρ/CI; không suy từ bốn mean.'],[33,34,35,36,38])

# Gắn nhóm CT vào thuật ngữ theo nội dung, không kế thừa mã nghĩa của bản cũ.
mapping={1:[1,7],2:[5,6,7],3:[5,6],4:[5,6,8],5:[3,4],6:[4,7],7:[6],23:[3,4],24:[4,7],25:[3,4],26:[3],27:[3,4],28:[3,4],29:[3,6],30:[3,4],31:[4],32:[4],35:[4],36:[5,6],37:[5],38:[6],40:[8],41:[8],44:[7],45:[7],46:[7],47:[7],48:[7],49:[1],50:[2],51:[2],52:[2],53:[2],54:[1],56:[9],57:[9],58:[10],59:[10],60:[10],61:[10],62:[10],63:[11],64:[11],65:[11]}
for n,fs in mapping.items():D['terms'][n-1]['formula_ids']=[f'CT-{x:02}' for x in fs]
a.write(O/'learning-base.json',D)
print(f"Learning Revised: {len(D['terms'])} thuật ngữ, {len(D['formulas'])} hồ sơ, {sum(len(f['formulas']) for f in D['formulas'])} biểu thức.")
