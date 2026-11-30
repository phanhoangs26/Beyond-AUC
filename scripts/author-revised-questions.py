from pathlib import Path
import json,sys
P=Path(__file__).resolve().parents[1]
D=json.loads((P/'content/research-snapshot.json').read_text(encoding='utf-8'))
claims={c['id']:c for c in D['claims']}
Q=[]
def add(question,short,nums,formulas=(),terms=(),lesson=1,category='Thiết kế và dữ liệu',extra=None):
 cs=[claims[f'KL-{n:02}'] for n in nums]
 # Nội dung claim đã được biên tập riêng theo vị trí PDF, không dùng nguồn lịch sử.
 answer=extra or [cs[0]['scope']+'.',cs[0]['limitation']]
 Q.append(dict(id=f'HD-{len(Q)+1:03}',kind='general',category=category,question=question,short_answer=short,answer=answer,claim_ids=[c['id'] for c in cs],formula_ids=[f'CT-{x:02}' for x in formulas],term_ids=[f'TN-{x:03}' for x in terms],gap_ids=sorted({x for c in cs for x in c['gap_ids']}),lesson_ids=[f'P2-L{lesson:02}'],source_refs=[dict(source_id='REV',claim_id=c['id'],locator=c['paper_locator'],paper_pages=c['paper_pages']) for c in cs]))

qs=[
 ('Beyond AUC nghiên cứu gì?','Nghiên cứu xem mô hình dự đoán đúng tốt hơn có giúp chọn chuỗi bài luyện tốt hơn trong BKT simulator hay không.',1,(),(1,2),1),
 ('Vì sao dùng cả năm checkpoint của mỗi mô hình?','Để khảo sát đủ năm checkpoint theo protocol, thay vì chọn một fold thuận lợi cho sequencing.',2,(),(12,13),1),
 ('Test cohort, primary cohort và sensitivity cohort có giống nhau?','Không. Bảng 1 tách rõ ba nhóm; phải dùng đúng mẫu khi đọc mean và CI.',3,(),(10,16,17),1),
 ('ASSIST2009 có dùng scaffolding trong bank chọn bài không?','Không. Main/scaffolding vào prediction, nhưng bank chọn bài chỉ main problems.',4,(),(8,14),1),
 ('Một event ASSIST2017 là một bài hoàn chỉnh?','Không nhất thiết. Paper giữ từng action, gồm hints và retries.',5,(),(8,),1),
 ('CSEDM có dùng source code của bài nộp làm input?','Không. Paper dùng tương tác Run.Program đầu tiên và nhãn Score=1; source code không là input.',6,(),(8,71),1),
 ('Một câu nhiều KC được chấm thế nào?','Event được mở rộng thành token và chấm ở KC đầu tiên trước đáp án; đây là proxy có phụ thuộc thứ tự.',7,(4,),(6,22),1),
 ('Khác biệt model có thể quy hoàn toàn cho kiến trúc không?','Chưa thể. Ngân sách huấn luyện và cấu hình của các model không bằng nhau.',8,(),(67,),1),
 ('BKT world được fit trên tập nào?','Development, với sáu vòng pooled EM, prior count shrinkage 150 và không quên.',9,(3,4),(23,33,34),2),
 ('Belief b, mastery z và p̂ neural khác nhau thế nào?','b là niềm tin mastery, z là trạng thái nhị phân của world, p̂ là xác suất đáp án do neural scorer dự đoán.',10,(3,4),(24,25,36),2),
 ('World multi-KC có giống observer không?','Không. World kiểm mọi z cần thiết; observer dùng tích belief và cập nhật factorized xấp xỉ.',11,(4,),(31,32,35),2),
 ('Rollout chính dùng cấu hình nào?','Warm-up 10 event, horizon 30, menu 8 và simulation seed 42.',12,(),(18,19,66),2),
 ('TC và GEG khác nhau ở đâu?','TC tìm p̂ gần 0,70; GEG tối đa (1−p̂) nhân mean learning probability T của KC câu.',13,(5,6),(37,38),2),
 ('Mastery learning có dừng khi đạt ngưỡng 0,95 không?','Không. Ngưỡng dùng để chấm câu; khi mọi score bằng 0 vẫn chọn tiếp đến horizon cố định.',14,(8,),(40,),2),
 ('Vì sao oracle không bảo đảm thắng Random?','Oracle là myopic: tối đa score tức thời trong menu, không tối ưu realized gain của cả horizon.',15,(8,),(41,),2),
 ('Utility và N được định nghĩa thế nào?','U là phần tăng KC mastery trong bank. N là gain so Random chia oracle gap, chỉ khi gap dương.',16,(7,),(44,45,46),2),
 ('Vì sao cần cả AUC, Brier, ECE và Rank?','Chúng mô tả phân biệt, sai số xác suất, calibration và ranking trong learner; không cái nào tự là utility.',17,(1,2),(49,50,52,54),1),
 ('Model nào có mean AUC cao nhất?','AKT trên cả ba dataset của Bảng 2; đó là thứ hạng mean, chưa là kiểm định ưu thế cặp.',18,(1,),(49,56),1),
 ('Model AUC tốt nhất có ECE tốt nhất luôn không?','Không. Mean ECE tốt nhất là DKT trên ASSIST2009/CSEDM và simpleKT trên ASSIST2017.',19,(2,),(52,53),1),
 ('Rank tốt nhất thuộc model nào?','simpleKT trên ASSIST2009; AKT trên ASSIST2017 và CSEDM, theo mean Bảng 2.',20,(1,),(54,),1),
 ('Kết quả 8/12 GEG có nghĩa gì?','Tám tổ hợp model–dataset có CI learner-paired ΔU hoàn toàn dương; cả tám đều thuộc ASSIST.',21,(7,10),(45,58),3),
 ('GEG trên ASSIST2009 tăng bao nhiêu so Random?','Mean ΔU: AKT 0,00176; DKT 0,00089; SAKT 0,00182; simpleKT 0,00093.',22,(7,),(45,),3),
 ('GEG trên ASSIST2017 tăng bao nhiêu so Random?','Mean ΔU: AKT 0,00202; DKT 0,00201; SAKT 0,00171; simpleKT 0,00178.',23,(7,),(45,),3),
 ('CSEDM đã chứng minh GEG hoặc TC tốt hơn Random chưa?','Chưa. Không CI của bốn neural scorer loại trừ 0 trong Bảng 3.',24,(10,),(58,62,71),3),
 ('Có thể nói TC luôn tệ hơn Random không?','Không. TC ASSIST2009 chưa phân định; SAKT–TC ASSIST2017 còn có CI dương.',25,(5,),(37,60),3),
 ('Tại sao N của CSEDM là NA?','Oracle gap=0,14191−0,14356=−0,00165, không dương nên N không xác định theo Eq. (1).',26,(7,),(46,47),2),
 ('Các baseline trên ASSIST2009 có mean utility thế nào?','Random 0,00723; myopic oracle 0,02238; mastery learning 0,01251.',27,(7,8),(39,40,41),3),
 ('Mastery learning thấp hơn Random ở ASSIST2017 đã là bằng chứng kém hơn?','Chưa. Mean 0,00225 thấp hơn 0,00265, nhưng paper chưa cho CI riêng của contrast đó.',28,(8,10),(40,58),3),
 ('Đã có BKT-scored TC/GEG cho cả ba dataset chưa?','Chưa. Chỉ CSEDM được báo; cả hai CI CSEDM so Random chứa 0.',29,(5,6),(35,),3),
 ('Muốn so AKT và SAKT phải mở bảng nào?','Bảng 4: contrast GEG A−B ghép cặp theo learner; không dùng hai CI so Random thay contrast.',30,(10,),(61,),3),
 ('ASSIST2009 có thể xếp hạng nghiêm ngặt cả bốn model không?','Chưa. AKT/SAKT cao hơn DKT/simpleKT theo bốn CI, nhưng hai cặp còn lại chứa 0.',31,(10,),(61,62),3),
 ('ASSIST2017 có model thắng mọi model khác về GEG chưa?','Chưa. Không contrast model nào có CI loại trừ 0, dù mean có khác nhau.',32,(10,),(62,),3),
 ('AUC–utility primary tương quan thế nào?','Spearman ρ=0,021 trên ASSIST2009 và 0,464 trên ASSIST2017; cần đọc cả bất định.',33,(11,),(63,),3),
 ('Vì sao kết luận tương quan dương trên ASSIST2017 chưa vững?','Fold-block CI dương, nhưng architecture-block CI [−0,500;0,764] chứa 0; ba seed còn làm đổi dấu.',34,(11,),(64,65),3),
 ('ECE–GEG dương có nghĩa calibration tốt tạo gain cao?','Không. ECE càng thấp càng tốt; tương quan dương với ECE là cùng chiều với lỗi calibration.',35,(2,11),(52,63),3),
 ('Vì sao không có tương quan CSEDM trong Bảng 5?','Paper loại CSEDM vì utility resolution thấp và oracle gap không ổn định.',36,(11,),(71,),3),
 ('11 scenario sensitivity gồm những gì?','Base; guess/slip/T riêng ±50%; hai warm-up; hai horizon, với ba simulation seed 42–44.',37,(),(66,68,69),3),
 ('Trung bình ba seed có giữ tương quan AUC–GEG dương không?','Không. ρ trở thành −0,099 và −0,295 ở hai ASSIST, nhưng cả CI vẫn chứa 0.',38,(11,),(63,66),3),
 ('Bridge 330 learner ASSIST2017 giúp kiểm gì?','Giữ cùng cohort vẫn thấy dấu dương seed42 thành âm khi gộp ba seed; đổi cohort không giải thích toàn bộ.',39,(),(70,),3),
 ('43/44 và 44/44 cell dương có là nhiều lần tái lập độc lập?','Không. Đó là các cell model×scenario có dữ liệu và cấu hình chồng lấn trong một họ world.',40,(),(68,69),3),
 ('Sample SD và CI95% có cùng nghĩa không?','Không. SD tóm tắt phân tán checkpoint; learner CI đánh giá bất định theo resample learner.',41,(9,10),(57,58),3),
 ('Các CI đã được điều chỉnh nhiều so sánh chưa?','Chưa. Paper nêu unadjusted; CI chứa 0 cũng không thiết lập equivalence.',42,(10,),(60,62),3),
 ('Đã chứng minh QID hoặc synthetic history gây mismatch chưa?','Chưa. Đây là giả thuyết cơ chế; QID/KC ablation và simulator độc lập còn thiếu.',43,(),(7,20,72),3),
 ('Kết quả khác nhau có chứng minh toán dễ cải thiện hơn lập trình?','Không. Event, bank, eligibility, cấu hình và timing khác nhau; không có thiết kế nhân quả giữa miền.',44,(7,),(71,),3),
 ('Repo website có phải repo tái lập nghiên cứu đầy đủ không?','Không. Website đóng gói nội dung; paper chưa thiết lập public experiment repo hay clean-machine end-to-end rerun.',45,(),(73,),3),
 ('15 phiếu tham khảo đã là đọc toàn văn 15 paper chưa?','Chưa. Đợt Revised mới đối chiếu danh mục và vai trò trích dẫn trong PDF; phần chưa đọc được ghi rõ.',46,(),(74,),1),
 ('Kết luận nghiên cứu nên nói ngắn gọn thế nào?','Đánh giá prediction và sequencing riêng: AUC chưa xếp utility ổn định trong các BKT setting đã khảo sát.',47,(),(1,2,44),3)]
for question,short,n,forms,terms,lesson in qs:
 category='Thiết kế và dữ liệu' if n<=8 else 'Môi trường và policy' if n<=16 else 'Chỉ số và cách tính' if n<=20 else 'Kết quả và diễn giải' if n<=32 else 'Bất định và giới hạn'
 add(question,short,[n],forms,terms,lesson,category)

add('DKT, SAKT, AKT và simpleKT dùng để làm gì?','Cả bốn là scorer KT: đọc lịch sử để dự đoán p̂ cho câu. Policy dùng p̂ để chọn bài; BKT world sinh đáp án.',[1,7,8],terms=[1,3,7],extra=['DKT dùng recurrence; SAKT dùng attention; AKT/simpleKT dùng attention cùng biến thiên theo câu hỏi, theo mô tả khái quát ở §2.','Đây là bốn mô hình sẵn có làm đối tượng so sánh. Muốn giảng chi tiết từng layer cần kiểm nguồn gốc và code đúng revision.'])
add('Tính một AUC nhỏ từng bước thế nào?','So mọi cặp đúng–sai, cho 1 điểm khi score đúng cao hơn và 0,5 khi hòa, rồi chia số cặp.',[17],formulas=[1],terms=[49],category='Chỉ số và cách tính',extra=['Ví dụ giả: nhãn đúng có score 0,9/0,6; nhãn sai 0,6/0,2. Có bốn cặp.','Tổng điểm=2+1,5=3,5; AUC=3,5/4=0,875. CT-01 có từng bước và giới hạn.'])
add('Tại sao Rank không là trung bình đều AUC learner?','Paper gộp theo số cặp đúng–sai, nên learner có nhiều cặp có trọng số lớn hơn.',[17],formulas=[1],terms=[54],category='Chỉ số và cách tính',extra=['Ví dụ giả: A có một cặp AUC=1, B có bốn cặp AUC=0.','Rank=(1×1+4×0)/5=0,2; trung bình đều là 0,5. Không suy ranking menu từ metric trên log.'])
add('Brier 0,225 tương ứng RMSE bao nhiêu?','Trên cùng mẫu, RMSE=√0,225≈0,474342. Đây là số minh họa, không là kết quả nghiên cứu.',[17],formulas=[2],terms=[50,51],category='Chỉ số và cách tính',extra=['Ví dụ p=[0,8;0,6;0,3;0,1], y=[1;0;1;0] có tổng lỗi bình phương 0,90.','Brier=0,90/4=0,225. Không lấy căn mean Brier qua fold rồi coi là mean RMSE chính xác.'])
add('Tính một bước BKT khi b=0,8 thì làm sao?','Với g=s=0,1, T=0,2: p(đúng)=0,74; sau đáp án đúng và học, belief≈0,978378.',[10,11],formulas=[3],terms=[25,27,28,29],lesson=2,category='Chỉ số và cách tính',extra=['Đây là ví dụ một KC tự tạo. Posterior đúng=0,8×0,9/0,74≈0,972973.','Sau học: 0,972973+(1−0,972973)×0,2≈0,978378. Nhánh sai phải bắt đầu lại từ cùng prior.'])
add('TC chọn câu nào giữa p̂=0,68 và 0,85?','Chọn 0,68 vì cách 0,70 là 0,02, nhỏ hơn 0,15. Đây là menu giả để học cách tính.',[13],formulas=[5],terms=[37],lesson=2,category='Chỉ số và cách tính',extra=['TC tối thiểu độ lệch tuyệt đối tới 0,70.','Lựa chọn này chỉ tối ưu score TC trong menu; chưa chứng minh gain cao hơn câu còn lại.'])
add('GEG luôn chọn câu khó nhất theo p̂ phải không?','Chỉ khi mean T của các câu bằng nhau. Khi T khác nhau, câu p̂ cao hơn vẫn có thể thắng score.',[13,43],formulas=[6],terms=[38],lesson=2,category='Chỉ số và cách tính',extra=['Ví dụ giả: A có p̂=0,4,T̄=0,2 → score 0,12. B có p̂=0,7,T̄=0,5 → score 0,15.','GEG chọn B. Score heuristic chưa là realized utility.'])
add('ΔU=0,00202 là tăng bao nhiêu phần trăm?','Đó là 0,202 điểm phần trăm trên thang tỷ phần KC bank; chưa phải phần trăm tăng tương đối.',[16,21],formulas=[7],terms=[45,48],lesson=2,category='Chỉ số và cách tính',extra=['Đổi fraction sang điểm phần trăm: 0,00202×100=0,202.','Muốn phần trăm tăng tương đối còn cần baseline và câu hỏi so sánh tương ứng. Không diễn giải thành tăng điểm số học viên.'])
add('N có bị giới hạn vào khoảng 0 đến 1 không?','Không clipping. N có thể nằm ngoài [0,1] khi oracle gap dương; khi gap không dương thì không xác định.',[16,26],formulas=[7],terms=[46,47],lesson=2,category='Chỉ số và cách tính',extra=['N dùng myopic oracle làm mốc, không phải trần tối ưu horizon.','Ví dụ giả ΔU=0,02 và gap=0,01 cho N=2. Đây không là số đo được báo trong paper.'])
add('Training seed 42 và simulation seed 42 có cùng vai trò?','Không. Một điều khiển huấn luyện neural, một điều khiển rollout; cùng giá trị số vẫn là hai nguồn ngẫu nhiên khác nhau.',[8,12,37],terms=[66,67],lesson=3,category='Bất định và giới hạn',extra=['Paper dùng training seed 42; primary simulation seed 42; sensitivity simulation seeds 42–44.','Không gọi năm fold là năm seed hoặc ba simulation seeds là ba lần train độc lập.'])
add('Thanh CI trong Figure 1 có là CI của Spearman không?','Không. Nó là learner-paired CI cho utility từng checkpoint, với 1.000 draws; CI tương quan nằm ở Bảng 5.',[33,34],formulas=[11],terms=[58,63],lesson=3,category='Bất định và giới hạn',extra=['Figure 1 chỉ hai bộ ASSIST, 20 điểm phụ thuộc mỗi dataset.','Không suy CI tương quan bằng độ dài thanh sai số trên các điểm và không so raw gain như effect size giữa dataset.'])
add('Dùng hash PDF chứng minh được điều gì?','Nhận diện đúng bản file đang làm chuẩn. Nó chưa chứng minh số liệu đúng hoặc nghiên cứu tái lập đầu cuối.',[45],terms=[73,74],lesson=3,category='Bất định và giới hạn',extra=['Build/check website xác minh liên kết, tài liệu và số đã chép.','Tái lập nghiên cứu còn cần dữ liệu, adapter, train, fit world, rollout và uncertainty pipeline đúng phiên bản.'])
add('Phần nào trên web là ví dụ và phần nào là kết quả thật?','Bảng 1–5 và claim có trang PDF là số đã in. Hộp “Ví dụ tự tạo” chỉ dạy cách tính; mục đề xuất chưa là thí nghiệm.',[16,45,47],formulas=[7],terms=[73,74],lesson=3,category='Bất định và giới hạn',extra=['Các bảng CSV được chép từ Revised, chưa tính lại từ train outputs của phiên bản này.','Đọc nhãn nguồn, scope và giới hạn trước khi dùng số. Tài liệu cũ không tự là bằng chứng cho protocol Revised.'])
assert len(Q)==60,len(Q)

critical=[
 ('Điểm yếu lớn nhất có phải chưa đo học thật?','Có. Utility chỉ được đo trong BKT world, nên chưa biết lựa chọn này giúp learner thật đến mức nào.',[1,21,47],'TH-01','Một can thiệp học thật có thể khác world về quên, động lực, phản hồi và hành vi.','Chỉ có gain mastery mô phỏng; không có điểm thi hay outcome học thật.','Thử nghiệm learner thật với endpoint, đối chứng và thời gian theo dõi xác định trước.'),
 ('GEG có được lợi vì phù hợp công thức world không?','Có nguy cơ đó: GEG dùng T, phù hợp world BKT không quên; chưa tách được lợi thế này.',[9,13,43],'TH-02','Kết quả có thể phụ thuộc cách world gán learning probability và no forgetting.','Chỉ perturb tham số một world; chưa có simulator độc lập có quên/tương tác.','Thử simulator khác và ablation policy dùng/không dùng T trên cùng protocol.'),
 ('Thiếu BKT-scored ASSIST làm kết luận yếu ở đâu?','Chưa biết neural scorer có thêm giá trị so với chính belief scorer của world trên ASSIST.',[29,43],'TH-03','Hai bộ ASSIST là nơi GEG có CI dương; thiếu scorer baseline làm khó quy công cho neural.','BKT-scored TC/GEG mới có CSEDM và CI đều chứa 0.','Chạy p_BKT-scored TC/GEG cùng bank/menu/cohort/seed và learner-paired contrast.'),
 ('CI unadjusted có khiến “8/12” dễ bị nói quá?','Có. Đó là các CI riêng chưa điều chỉnh; chưa là bảo đảm toàn family ở mức 95%.',[21,30,42],'TH-04','Nhiều contrast tăng cơ hội có kết quả dương ngẫu nhiên nếu không quản lý family.','Paper công khai unadjusted; chưa có family-wise analysis của Revised.','Xác định family và phương pháp điều chỉnh từ kế hoạch phân tích, rồi báo effect cùng uncertainty.'),
 ('20 checkpoint và ba seed đã đủ chứng minh ổn định chưa?','Chưa. Checkpoint phụ thuộc, chỉ bốn kiến trúc và ba simulation seed; CI/dấu ρ còn thay đổi.',[2,34,38,41],'TH-05','Test dùng chung, train overlap và nguồn ngẫu nhiên hạn chế ảnh hưởng độ khái quát.','Chưa có nhiều training initialization, learner samples hay simulator độc lập.','Mở rộng seed/kiến trúc và đánh giá bất định phân cấp; giữ cả fold-block và architecture-block.'),
 ('Vì sao chưa thể giải thích mismatch bằng QID hay calibration?','Vì tương quan và khác biệt kiến trúc chưa cô lập được cơ chế; representation ablation còn thiếu.',[7,35,39,43],'TH-06','Một giải thích nghe hợp lý có thể đồng biến với cohort, seed hoặc world.','Chưa có QID/KC ablation; cơ chế độ khó/synthetic history mới là giả thuyết.','Thiết kế ablation có kiểm soát, bridge cùng cohort/seed và giữ nguyên các yếu tố còn lại.'),
 ('Lọc dữ liệu và đổi cohort ảnh hưởng khả năng khái quát thế nào?','Chỉ đánh giá learner/event được giữ lại; primary và sensitivity còn dùng mẫu khác nhau.',[3,4,5,37,44],'TH-07','Learner có KC/warm-up hợp lệ có thể khác learner bị loại; event giữa dataset không cùng đơn vị.','Chưa có attrition audit và đối sánh đầy đủ giữa các miền trong PDF.','Báo luồng lọc, đặc điểm bị loại/giữ và bridge cùng cohort cho từng phép so quan trọng.'),
 ('CSEDM là bằng chứng chắc về thất bại trên lập trình không?','Không. Timing chưa rõ, bank nhỏ, CI rộng và oracle gap âm khiến kết quả chỉ có vai trò diagnostic.',[6,24,26,36],'TH-08','Chronology và feedback có thể ảnh hưởng lịch sử input; độ phân giải utility làm khó phân định.','Còn 20 timestamp inversions, score-publication timing chưa rõ; không có N hợp lệ.','Làm rõ chronology/feedback, kiểm state/bank, mở rộng đánh giá phù hợp trước khi so miền.'),
 ('Chưa tái lập đầu cuối có phải điểm yếu về kiểm chứng?','Có. Đợt web này chỉ đối chiếu số trong PDF; paper cũng chưa thiết lập public experiment repo/clean-machine rerun.',[8,9,40,45],'TH-10','Không thể kiểm độc lập mọi bước từ raw data tới CI chỉ từ bảng aggregate và hash.','Thiếu mapping supplement đúng Revised, artifact/parameter/config và quy trình end-to-end được kiểm.','Lập manifest phiên bản, lấy đủ artifact được phép và thực hiện clean-machine reproduction có log.'),
 ('Có model thắng phổ quát hoặc AUC vô ích không?','Chưa có cả hai kết luận. Kết quả chỉ ủng hộ đo prediction và sequencing riêng trong các setting đã khảo sát.',[18,31,32,34,47],'TH-05','Chọn một model chung cho mọi policy/world/dataset vượt dữ liệu và contrast đang có.','Chỉ bốn kiến trúc, các contrast/CI phụ thuộc setting; chưa có outcome thật.','Báo theo policy/world/endpoint, mở rộng evaluation và tránh gộp thứ hạng mean thành tuyên bố phổ quát.')]
for i,(question,short,nums,gap,why,missing,proposal) in enumerate(critical):
 cs=[claims[f'KL-{n:02}'] for n in nums]
 Q.append(dict(id=f'PB-{i+1:02}',kind='critical',category='Điểm yếu trọng yếu',question=question,short_answer=short,answer=[cs[0]['statement'],cs[-1]['limitation']],why_it_matters=why,current_evidence=' '.join(c['statement'] for c in cs[:2]),missing_evidence=missing,proposed_next_step=proposal,claim_ids=[c['id'] for c in cs],formula_ids=['CT-10','CT-11'] if i in [3,4,9] else [],term_ids=[],gap_ids=[gap],lesson_ids=['P2-L03'],source_refs=[dict(source_id='REV',claim_id=c['id'],locator=c['paper_locator'],paper_pages=c['paper_pages']) for c in cs]))
catalog=dict(version=4,canonical_source='Beyond_AUC_Revised.pdf',canonical_sha256=D['meta']['canonicalSha256'],language='vi',critical_priority_note='Thứ tự do biên tập để luyện bảo vệ; không phải xếp hạng điểm yếu bằng thí nghiệm. Phần khắc phục là đề xuất chưa thực hiện.',questions=Q)
(P/'content/questions_vi.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('60 câu nền tảng + 10 câu phản biện theo Revised.')
