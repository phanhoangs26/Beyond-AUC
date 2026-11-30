from pathlib import Path
import json,sys,hashlib
sys.path.insert(0,str(Path(__file__).parent))
from importlib.machinery import SourceFileLoader
a=SourceFileLoader('revised_author',str(Path(__file__).with_name('author-revised.py'))).load_module()
P,O,SHA,ref,ex=a.P,a.O,a.SHA,a.ref,a.ex
D=json.loads((O/'learning-base.json').read_text(encoding='utf-8'))
def sec(title,paragraphs,page,loc,terms=(),forms=(),claims=(),examples=(),table=None,takeaway=None):
 return dict(heading=title,paragraphs=paragraphs,source_refs=[ref(page,loc)],term_ids=[f'TN-{x:03}' for x in terms],formula_ids=[f'CT-{x:02}' for x in forms],claim_ids=[f'KL-{x:02}' for x in claims],examples=list(examples),table=table,takeaway=takeaway)
def example_ct(n,i=0):return D['formulas'][n-1]['examples'][i]
def lesson(n,title,subtitle,goals,sections,criteria):
 D['lessons'].append(dict(id=f'P2-L{n:02}',schema_version=4,revision=4,canonical_sha256=SHA,title=f'Bài {n}. {title}',subtitle=subtitle,version='Revised · bản tiếng Việt 4',goals=goals,prerequisites=['Biết phép tính trung bình và xác suất cơ bản; không cần biết lập trình.'],sections=sections,exit_criteria=criteria))
lesson(1,'Nghiên cứu hỏi gì và dự đoán được đánh giá thế nào?','Từ câu hỏi Beyond AUC đến dữ liệu, bốn scorer và các chỉ số trên log',[
 'Phân biệt predictor, policy, world và utility.','Đọc đúng các cohort và panel của Revised.','Tính được AUC, Brier/RMSE, ECE và Rank trong ví dụ nhỏ.'],[
 sec('1. Câu hỏi chính của Beyond AUC',[
 'Một mô hình dự đoán học viên trả lời đúng tốt hơn có giúp chọn bài luyện tốt hơn không? Beyond AUC kiểm tra câu hỏi đó trong môi trường BKT mô phỏng. Dự đoán trên log và kết quả của chuỗi lựa chọn được đo riêng.',
 'Ba câu hỏi nghiên cứu: RQ1 so chất lượng dự đoán giữa kiến trúc; RQ2 so policy với Random, mastery learning và myopic oracle; RQ3 xem mối liên hệ prediction–utility ổn định thế nào khi đổi metric, seed và tham số simulator.',
 'Bản chuẩn đang dùng là Beyond_AUC_Revised.pdf, 8 trang. Mọi số nghiên cứu dưới đây lấy từ bản này. Các số trong ví dụ tự tạo luôn có nhãn.'],1,'Abstract; §1',terms=[1,2,3,4,5,74],claims=[1,47],examples=[ex('Scorer chưa phải người chọn bài','Ví dụ giả: scorer cho câu A p̂=0,8, câu B p̂=0,4.','Hai số chỉ nói khả năng làm đúng. Policy còn phải quyết định chọn câu nào.','Sau lựa chọn, world sinh đáp án và chuyển mastery; utility mới đo tiến triển của chuỗi luyện.')],takeaway='Predictor tạo xác suất; policy chọn câu; world sinh đáp án; utility đo kết quả trong world.'),
 sec('2. Bốn mô hình làm gì?',[
 'DKT dùng mạng hồi quy để cập nhật biểu diễn lịch sử. SAKT dùng attention để tập trung tương tác quá khứ liên quan. AKT và simpleKT dùng attention cùng biến thiên theo câu hỏi. Đây là mô tả mức khái quát theo §2, không phải bài phân tích từng layer của mã nguồn.',
 'Bốn mô hình đều nhận lịch sử KC và đáp án; AKT/simpleKT còn nhận QID. Chúng được huấn luyện rồi đóng băng trong rollout. BKT development-fitted riêng sinh đáp án, vì vậy không dùng scorer neural để tự xác nhận đáp án của chính nó.',
 'Nghiên cứu dùng triển khai pyKT revision eec087e với adapter riêng. Không khẳng định xếp hạng này là leaderboard phổ quát: cấu hình và preprocessing khác nhau.'],2,'§2; §3.1–§3.2',terms=[3,6,7,23,36],claims=[7,8,10],table=dict(headers=['Scorer','Cách hiểu khái quát'],rows=[['DKT','Mạng hồi quy xử lý chuỗi tương tác'],['SAKT','Attention trên tương tác quá khứ'],['AKT','Attention và biến thiên theo câu hỏi'],['simpleKT','Attention thông thường và biến thiên theo câu hỏi']])),
 sec('3. Đọc đúng dữ liệu và cohort',[
 'Development/test tách theo learner khoảng 80/20. Năm development fold tạo năm checkpoint mỗi kiến trúc, được chọn theo validation AUC. Cả năm chấm cùng test learner và cùng được dùng đánh giá sequencing; không chọn fold tốt nhất.',
 'Số test learner không phải số primary rollout learner. Eligibility, bank và warm-up làm cohort rollout khác test; sensitivity còn dùng cohort chung khác primary. Bảng dưới chép Bảng 1.',
 'ASSIST2009 có main/scaffolding trong prediction nhưng bank chỉ main. ASSIST2017 giữ action hints/retries. CSEDM lấy Run.Program đầu tiên mỗi learner–question, không đọc source code làm input. Vì đơn vị khác nhau, không so số event như cùng một loại hành động.'],2,'Bảng 1; §3.1',terms=[8,9,10,11,12,13,14,16,17],claims=[2,3,4,5,6],table=dict(headers=['Dataset','Test learner','Bank câu/KC','Primary','Sensitivity'],rows=[[r['dataset'],str(r['test']),f"{r['questions']}/{r['kcs']}",str(r['primary']),str(r['sensitivity'])] for r in D['tables']['REV-T1']]),examples=[ex('Hai mẫu khác nhau của ASSIST2017','Theo Bảng 1: test 342, primary rollout 337, sensitivity chung 330 learner.','337/342≈98,54% là phép tính minh họa tỉ lệ primary trên test, không giải thích lý do loại từng learner.','Không lấy mean/CI trên 330 learner rồi gắn nhãn primary 337.',kind='Đọc Bảng 1 và tính tỉ lệ từ số đã in; không audit attrition từng learner')]),
 sec('4. Multi-KC và giới hạn đầu vào',[
 'ASSIST2009/CSEDM mở rộng event nhiều KC thành token. Event được chấm ở vị trí KC đầu tiên trước khi dùng đáp án, với context tối đa 200 token. Đây là proxy cố định có phụ thuộc thứ tự, không phải multi-KC fusion.',
 'CSEDM còn 20 timestamp inversions và chưa rõ thời điểm công bố score. Những giới hạn này ảnh hưởng cách hiểu chronology và feedback; không được xóa bằng cách trình bày đẹp trên web.'],2,'§3.1',terms=[7,21,22,71,72],claims=[6,7,43],takeaway='QID có trong input không đồng nghĩa đã có QID ablation; code bài nộp không là input.'),
 sec('5. AUC và Rank đang đo gì?',[
 'AUC so nhãn đúng với nhãn sai trên log. Rank cũng là AUC nhưng chỉ tạo cặp trong cùng learner và gộp theo số cặp. Rank không chấm thứ tự các ứng viên chưa được đưa ra trong menu.',
 'Ví dụ sau dùng công thức chuẩn để giải thích tên metric trong PDF. Chưa đối chiếu implementation metric của supplement Revised. Xem CT-01 để biết giả định và trường hợp không xác định.'],2,'§3.1',terms=[49,54],forms=[1],claims=[17,20],examples=[example_ct(1),example_ct(1,1)]),
 sec('6. Sai số xác suất và calibration',[
 'Brier là mean lỗi bình phương, RMSE là căn của Brier trên cùng mẫu. ECE10 gom xác suất thành 10 bin độ rộng bằng nhau rồi gộp độ lệch giữa xác suất trung bình và tỉ lệ đúng theo số event. Cả ba càng thấp càng tốt.',
 'Không cộng Brier và RMSE như hai bằng chứng thứ hạng độc lập. Bảng 2 in mean qua checkpoint, nên căn của mean Brier chỉ gần, không nhất thiết bằng mean RMSE do tính phi tuyến. ECE phụ thuộc binning; PDF chưa in đủ quy tắc biên bin.'],2,'§3.1',terms=[50,51,52,53],forms=[2],claims=[17,19,35],examples=[example_ct(2),example_ct(2,1)]),
 sec('7. Kết quả dự đoán của bản Revised',[
 'Bảng 2: AKT có mean AUC cao nhất ở cả ba dataset. Trên ASSIST2009/2017, prediction dùng full-test; CSEDM dùng matched learners. Không hoán đổi phạm vi chấm của các panel.',
 'Mean ECE tốt nhất khác mean AUC tốt nhất: DKT ở ASSIST2009/CSEDM, simpleKT ở ASSIST2017. Rank cao nhất là simpleKT ở ASSIST2009, AKT ở hai dataset còn lại. Những thứ hạng số học này chưa là kiểm định cặp ưu thế.'],4,'Bảng 2; §4.1',terms=[55,56,57],claims=[18,19,20],table=dict(headers=['Dataset','AKT mean AUC','± sample SD'],rows=[[r['dataset'],f"{r['auc']:.4f}",f"{r['auc_sd']:.4f}"] for r in D['tables']['REV-T2'] if r['model']=='AKT'])),
 sec('8. Điều có thể kết luận sau bài 1',[
 'Scorer tốt về AUC chưa tự chứng minh chọn bài tốt. Muốn trả lời phải ghép scorer với policy, world và endpoint rõ ràng; bài 2 sẽ đi qua từng mắt xích.',
 'Bằng chứng thiếu: chưa thẩm định toàn văn 15 tài liệu gốc trong đợt Revised, chưa có đủ supplement/cấu hình để tái chạy, chưa có can thiệp trên học viên thật. Không kế thừa trạng thái audit của protocol cũ cho số liệu mới.'],6,'§5; §6; tr.7 Availability',claims=[45,46,47],takeaway='Bảng dự đoán mô tả khả năng trả lời trên log; không phải bảng lợi ích học.')],
 ['Giải thích đúng bốn vai trò predictor/policy/world/utility.','Phân biệt test, primary và sensitivity cohort.','Tự tính ví dụ AUC, Rank, Brier/RMSE và ECE10.','Nói rõ thứ hạng mean chưa phải kiểm định ưu thế.'])

lesson(2,'Từ xác suất đến policy và utility trong BKT','Hiểu world, TC/GEG, các đối chứng và cách tính gain',[
 'Phân biệt latent mastery z, belief b và p̂ của neural scorer.','Tự tính TC, GEG, mastery score, oracle score và utility.','Nhận diện giả định/đối chứng còn thiếu trong bản Revised.'],[
 sec('1. Luồng một rollout',[
 'Bắt đầu từ learner có warm-up hợp lệ, cập nhật belief và lấy mẫu mastery ban đầu. Mỗi bước tạo menu, scorer đóng băng chấm câu, policy chọn một câu, world sinh đáp án và cập nhật mastery/belief. Đáp án tổng hợp được đưa lại vào lịch sử scorer.',
 'Thiết lập chính: warm-up 10 event, horizon 30, menu 8, simulation seed 42. Warm-up/câu đã dùng bị loại khỏi menu, nên các policy có thể đi tới menu khác nhau dù có randomness dùng chung theo khóa.'],3,'§3.2–§3.3',terms=[14,15,18,19,20,43,66],claims=[10,12],takeaway='Neural model hướng dẫn lựa chọn; BKT world sinh đáp án.'),
 sec('2. Một KC: belief không phải trạng thái',[
 'z chỉ nhận 0/1. b là niềm tin của observer về z. Sau warm-up world lấy mẫu trạng thái ban đầu theo belief. Cùng b=0,8 vẫn có thể có z=0.',
 'CT-03 giải thích một bước Bayes chuẩn cho một KC. Đây là bài tính minh họa, không thay mô hình fit sáu vòng pooled EM/shrinkage của nghiên cứu. T là xác suất học trong world, khác learning rate huấn luyện neural.'],3,'§3.2',terms=[23,24,25,26,27,28,29,30,33,34],forms=[3],claims=[9,10],examples=[example_ct(3)]),
 sec('3. Câu cần nhiều KC',[
 'World dùng conjunctive response: biết đủ KC thì xác suất đúng là 1−slip trung bình; thiếu ít nhất một KC thì dùng guess trung bình. Mỗi KC chưa mastery chuyển học độc lập với T_k.',
 'Observer tính p_BKT bằng ḡ+(1−s̄−ḡ) nhân tích belief và cập nhật factorized xấp xỉ. Tích belief và kiểm mọi z không là cùng một phép tính.'],3,'§3.2',terms=[31,32,35],forms=[4],claims=[11,43],examples=[example_ct(4)],takeaway='Phân biệt world tạo dữ liệu với observer ước lượng dữ liệu.'),
 sec('4. TC: gần 70% khả năng đúng',[
 'TC tối thiểu |p̂−0,70| trong menu. Nó không trực tiếp dùng T hoặc mastery gain. Hòa score dùng fixed bank index ở ASSIST, QID số nhỏ nhất ở CSEDM.',
 'BKT-scored TC chỉ được báo trên CSEDM. Không tự bổ sung kết quả BKT-scored cho ASSIST; đó là phần thiếu đối chứng đã được §5 thừa nhận.'],3,'§3.3',terms=[37,42],forms=[5],claims=[13,29],examples=[example_ct(5)]),
 sec('5. GEG: xác suất kết hợp learning rate',[
 'Eq. (2) nhân (1−p̂) với mean T của các KC câu. Nếu T trung bình đồng nhất, GEG ưu tiên câu có p̂ nhỏ nhất. Nếu T khác, câu p̂ cao hơn vẫn có thể có score cao hơn.',
 'GEG là heuristic; nó dùng T phù hợp với world không quên. Chưa có chứng minh đây là expected mastery gain chính xác hoặc policy tối ưu toàn horizon. Chưa có simulator độc lập để loại trừ lợi thế phù hợp world.'],3,'§3.3; Eq. (2)',terms=[38],forms=[6],claims=[13,43],examples=[example_ct(6),example_ct(6,1)]),
 sec('6. Ba đối chứng cần đọc đúng',[
 'Random chọn ngẫu nhiên đều trong menu. Mastery learning cộng (1−b) cho KC có b<0,95. Myopic oracle nhìn z và cộng T trên KC chưa mastery. Hai heuristic này dùng sum, còn GEG dùng mean T.',
 'Mastery learning không dừng khi hết score dương. Oracle chỉ nhìn xa một bước theo score trong menu, không bảo đảm realized utility cao nhất sau 30 bước. Oracle có thể thấp hơn Random về mean trong CSEDM.'],3,'§3.3',terms=[39,40,41],forms=[8],claims=[14,15,26],examples=[example_ct(8),example_ct(8,1)]),
 sec('7. Tính utility, ΔU và N',[
 'Eq. (1) lấy số tăng KC mastery trong bank chia tổng KC bank. Không chia số câu, số bước, KC đã tiếp xúc hoặc KC chỉ có trong warm-up. ΔU trừ mean Random; N chia oracle gap chỉ khi gap dương.',
 'Đơn vị của gain là tỷ phần KC bank. Nhân 100 chuyển sang điểm phần trăm. Ví dụ ΔU=0,00202 nghĩa là 0,202 điểm phần trăm, không phải tăng tương đối 20,2%.'],3,'§3.3; Eq. (1)',terms=[44,45,46,47,48],forms=[7],claims=[16,26,44],examples=[example_ct(7),example_ct(7,1)]),
 sec('8. Phần nào vẫn là giả định?',[
 'World không quên, conjunctive multi-KC, cập nhật belief factorized và learning rate fit development đều là lựa chọn mô hình. Đổi guess/slip/T vẫn ở trong cùng họ world.',
 'Chưa có kết quả BKT-scored ASSIST, QID/KC representation ablation, simulator độc lập có quên/tương tác KC, hoặc lợi ích học thật. Đọc score có vẻ hợp lý không thay những phép kiểm này.'],6,'§5; tr.7 §6',claims=[29,43,44,47],takeaway='Giải thích được policy hoạt động khác với chứng minh policy hiệu quả ngoài world này.')],
 ['Tính đúng hai nhánh BKT từ cùng prior.','So được TC và GEG trên menu giả.','Không gọi mastery threshold là stopping hoặc oracle là trần.','Tính U, ΔU, N và từ chối N khi oracle gap không dương.'])

lesson(3,'Đọc kết quả, bất định và giới hạn','Từ 8/12 gain dương đến sự thay đổi tương quan theo block và seed',[
 'Đọc tách sample SD, learner CI và block CI.','So kết quả với Random và contrast kiến trúc đúng bảng.','Diễn đạt kết luận có điều kiện, nêu phần bằng chứng còn thiếu.'],[
 sec('1. Kết quả GEG so với Random',[
 'Bảng 3 cho tám CI GEG hoàn toàn dương trên 12 tổ hợp model–dataset; cả tám ở ASSIST. ΔU của tám cell là 0,00089–0,00202 tỷ phần KC bank, tương đương 0,089–0,202 điểm phần trăm. Đây là gain nhỏ theo endpoint này, không phải mức tăng điểm thi.',
 'Bốn neural scorer trên CSEDM không có CI GEG/TC loại trừ 0. CSEDM còn oracle gap âm nên N không xác định. Không gọi việc chưa phân định là policy bằng nhau hoặc KT thất bại trong lập trình.'],5,'Bảng 3; tr.4 §4.1',terms=[45,46,48,58,60,71],claims=[21,22,23,24,26],table=dict(headers=['Dataset','GEG CI dương','ΔU mean nhỏ nhất–lớn nhất'],rows=[['ASSIST2009','4/4','0,00089–0,00182'],['ASSIST2017','4/4','0,00171–0,00202'],['CSEDM','0/4','−0,01199–0,00110']]),takeaway='CI trong bảng là learner-paired 95%, unadjusted, điều kiện trên checkpoint/world/seed.'),
 sec('2. TC và các baseline',[
 'Cả bốn TC CI ASSIST2009 chứa 0. Trên ASSIST2017, chỉ SAKT–TC có CI dương: 0,00084 [0,00011;0,00157]. Vì vậy không nói TC luôn kém Random.',
 'Mean U Random/oracle/mastery learning lần lượt là 0,00723/0,02238/0,01251 trên ASSIST2009 và 0,00265/0,00593/0,00225 trên ASSIST2017. Chúng là mean được in; chưa cung cấp CI cho mọi contrast baseline.',
 'BKT-scored GEG/TC trên CSEDM đều có CI chứa 0. Thiếu cùng đối chứng này trên ASSIST nên chưa so được giá trị thêm của neural so với scorer BKT trong những thiết lập đó.'],4,'§4.1; tr.5 Bảng 3',claims=[25,27,28,29]),
 sec('3. Muốn so hai kiến trúc, dùng contrast',[
 'Bảng 4 cho 18 contrast A−B: sáu cặp mỗi dataset. Effect âm ủng hộ B. Trên ASSIST2009, AKT và SAKT cao hơn DKT/simpleKT theo bốn CI loại trừ 0; hai cặp còn lại chưa phân định.',
 'Không contrast ASSIST2017/CSEDM nào loại trừ 0. Mean AKT nhỉnh nhất A2017 không thiết lập ưu thế cặp. Những CI chưa điều chỉnh multiplicity và không thiết lập equivalence.'],5,'Bảng 4; §4.1',terms=[61,62],forms=[10],claims=[30,31,32,42],examples=[ex('Đọc hướng của effect','Bảng 4 ASSIST2009: DKT−SAKT=−0,00092 [−0,00140;−0,00047].','Cả khoảng âm → hướng ủng hộ SAKT trong contrast này.','Đảo thành SAKT−DKT: effect=0,00092 và CI=[0,00047;0,00140]. Đây là đổi dấu, không phải chạy test mới.',kind='Đổi chiều số học từ contrast được in trong Revised tr.5')]),
 sec('4. SD và CI không là một',[
 'Mean ± sample SD tóm tắt năm checkpoint. Learner-paired CI resample learner sau khi gộp fold/seed trong learner. Nó điều kiện trên những checkpoint, simulator và seed đã dùng.',
 'Primary utility dùng 1.000 draws ASSIST2009 và 2.000 draws ở hai dataset khác. Contrast model dùng 2.000 draws. Không lấy SD để kết luận CI chứa 0 hay không, và không đếm 20 checkpoint thành 20 learner độc lập.'],3,'§3.4',terms=[56,57,58,59,60],forms=[9,10],claims=[41,42],examples=[example_ct(9),example_ct(10)]),
 sec('5. Tương quan AUC–utility phụ thuộc cách lấy block',[
 'Primary Spearman AUC–GEG là 0,021 ở ASSIST2009 và 0,464 ở ASSIST2017. Mỗi dataset có 20 checkpoint phụ thuộc. Bảng 5 cho hai CI cùng 1.200 draws: fold-block (5 block) và architecture-block (4 block).',
 'ASSIST2017 có fold-block CI dương nhưng architecture-block CI chứa 0 rất rộng. Cả hai cách chưa xóa phụ thuộc test chung và train overlap; bốn architecture block không đủ cho khẳng định mọi kiến trúc.',
 'ECE thấp tốt hơn: ECE–GEG dương ở ASSIST2017 không có nghĩa calibration tốt hơn đi cùng gain tốt hơn. Brier/RMSE có thứ hạng dư thừa. CSEDM không tham gia tương quan. Figure 1 dùng CI learner ở từng điểm, không phải CI của tương quan.'],6,'Bảng 5; Figure 1; §5',terms=[63,64,65],forms=[11],claims=[33,34,35,36],examples=[example_ct(11),example_ct(11,1)]),
 sec('6. Ba seed và 11 scenario cho biết gì?',[
 'Sensitivity dùng seed 42–44 và cohort chung 354/330/100 learner, khác primary. Mười một scenario gồm base; guess, slip, learning riêng ±50% có bounds; hai warm-up (5/20 ASSIST, 5/12 CSEDM); hai horizon 10/20.',
 'Sau trung bình ba seed, ρ AUC–GEG là −0,099 [−0,351;0,140] ở ASSIST2009 và −0,295 [−0,519;0,093] ở ASSIST2017 theo fold-block. Cả hai chưa phân định khỏi 0. Bridge cùng 330 learner A2017 vẫn đổi dấu từ seed42 sang trung bình ba seed, nên đổi cohort không giải thích toàn bộ.',
 'GEG CI dương ở 43/44 cell A2009 và 44/44 A2017. Các cell dùng learner/cấu hình chồng lấn, không là tái lập độc lập. PDF chưa in đủ cell/seed SD để web dựng lại bảng sensitivity chi tiết; cần supplement đúng phiên bản.'],3,'§3.4; tr.5 §4.2',terms=[17,66,67,68,69,70],claims=[37,38,39,40],examples=[ex('Đếm scenario, không đếm seed','Base 1 + guess/slip/T mỗi loại hai mức: 6 + warm-up hai mức:2 + horizon hai mức:2 =11 scenario.','Bốn kiến trúc ×11=44 cell trên mỗi dataset ASSIST.','Ba seed được dùng để đánh giá sensitivity; không nhân thành 132 lần tái lập độc lập. Cấu trúc dữ liệu và world còn dùng chung.')]),
 sec('7. Bảng thiếu bằng chứng là một phần của kết luận',[
 'Cần hoàn thiện: lợi ích trên learner thật; simulator độc lập có quên/tương tác; BKT-scored policy trên ASSIST; QID/KC ablation; đánh giá nhiều nguồn bất định; kiểm chronology/feedback CSEDM; và mapping supplement chính xác cho bản Revised.',
 'Availability nói có aggregate, fitted parameters, code snapshots, checkpoint metadata và script dựng report. Raw logs, submissions và weights không được phân phối lại. Hash giúp nhận diện artifact hoặc dựng report từ aggregate, chưa là clean-machine end-to-end rerun.',
 'Repo Beyond-AUC đang chứa website và nội dung học. Nó không tự thay cho repo thí nghiệm đầy đủ. Các ví dụ tính ở đây không sinh ra số đo nghiên cứu còn thiếu.'],7,'Availability; §6; tr.6 §5',terms=[72,73],claims=[43,44,45,46],takeaway='Đọc “chưa có” như giới hạn hiện tại; đề xuất không là bằng chứng đã làm.'),
 sec('8. Cách trả lời ngắn khi bảo vệ',[
 'Beyond AUC cho thấy nên đánh giá riêng prediction và utility chọn bài trong BKT world đang khảo sát. GEG có gain nhỏ với CI learner dương trên ASSIST; CSEDM chưa rõ. AUC không xếp utility ổn định khi đổi block/seed.',
 'Chưa có mô hình thắng phổ quát, chưa chứng minh AUC vô ích, và chưa suy được lợi ích học thật hoặc khác biệt nhân quả toán–lập trình. Đó là giới hạn cần nói cùng kết quả, không bỏ ở cuối buổi hỏi đáp.'],7,'§6; tr.1 Abstract',claims=[47],takeaway='Kết luận đủ mạnh khi đúng phạm vi, đúng đối chứng và đúng bất định.')],
 ['Đọc đúng 8/12 và không gọi TC luôn thua Random.','Dùng contrast thay vì so CI riêng của hai model.','Giải thích vì sao architecture-block CI và ba seed làm kết luận dè dặt hơn.','Kể được phần thiếu bằng chứng và phân biệt tái lập web với tái lập nghiên cứu.'])

outline=[
 ('Bài toán prediction và sequencing','Bốn vai trò và RQ1–RQ3',[1,47],1),('Dữ liệu và cohort','Adapter, bank, eligibility, full-test/matched',[3,4,5,6],1),('Bốn scorer và cấu hình','DKT/SAKT/AKT/simpleKT; ngân sách không đều',[7,8],1),('Chỉ số trên log','AUC, Rank, Brier, RMSE, ECE',[17,18,19,20],1),('World BKT một KC','z, b, guess/slip/T và no forgetting',[9,10],2),('World và observer multi-KC','Conjunctive response, factorized belief',[11],2),('Menu, warm-up và rollout','Chia sẻ randomness, lịch sử tổng hợp',[12],2),('TC và GEG','Tính score, tie-breaking, heuristic',[13],2),('Baseline mastery/oracle','Score, horizon cố định, oracle không là trần',[14,15],2),('Endpoint utility','KC bank, ΔU, N và oracle gap',[16,26],2),('Đọc gain và contrast','Random baseline, 18 model contrasts',[21,25,30,31,32],3),('Bất định và block','Sample SD, paired CI, 20 checkpoint phụ thuộc',[33,34,41,42],3),('Sensitivity và bridge','Ba seed, 11 scenario, cohort chung',[37,38,39,40],3),('Giới hạn, nguồn và tái lập','CSEDM timing, ablation thiếu, supplement',[43,44,45,46,47],3)]
for i,(title,topic,claims,n) in enumerate(outline):D['outline'].append(dict(id=f'P2-B{i+1:02}',module=f'Bài mẫu {n}',title=title,objectives=[f'Giải thích đúng: {topic}.'],topics=[topic,'Phân biệt số PDF, ví dụ tự tạo và đề xuất chưa thực hiện.'],claim_ids=[f'KL-{x:02}' for x in claims],gap_ids=[],sample_coverage=f'Nội dung nhập môn nằm trong P2-L{n:02}; bài chuyên sâu này còn ở mức đề cương.',authoring_status='Đề cương chuyên sâu, chưa là bài độc lập hoàn chỉnh'))

pdf=P.parent/'Beyond_AUC_Revised.pdf'
if not pdf.exists():pdf=P/'dist/documents/Beyond_AUC_Revised.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==SHA
D['documents']=[dict(id='REV',title='Bản nghiên cứu chính · Revised (8 trang)',href='documents/Beyond_AUC_Revised.pdf',sha256=SHA)]
D['sources']=[dict(id='REV',path='Beyond_AUC_Revised.pdf',role='Nguồn chuẩn duy nhất của nội dung nghiên cứu hiện hành; 8 trang',sha256=SHA,download='documents/Beyond_AUC_Revised.pdf')]
for key in D['tables']:
 D['sources'].append(dict(id=key,path=f'content/revised/{key}.csv',role=f'Bảng {key[-1]} chép từ PDF Revised; chưa tính lại từ raw outputs',sha256=hashlib.sha256((O/f'{key}.csv').read_bytes()).hexdigest(),download=f'documents/{key}.csv'))

# Metadata và vai trò được chép theo References của Revised; không nhận đã đọc toàn văn.
bib=[
 (1,'n.d.','The 2017 ASSISTments Data Mining Competition Dataset','ASSISTments','https://sites.google.com/view/assistmentsdatamining/dataset','Dữ liệu ASSIST2017 và adapter mô tả tại §3.1.'),
 (2,'n.d.','ASSISTments 2009–2010 Data','ASSISTments','https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data','Dữ liệu corrected collapsed skill-builder; main/scaffolding.'),
 (3,2013,'Limits to Accuracy: How Well Can We Do at Student Modeling?','Joseph E. Beck; Xiaolu Xiong','https://eric.ed.gov/?id=ED558215','Bối cảnh giới hạn của độ chính xác dự đoán; không là kết quả can thiệp của paper hiện tại.'),
 (4,1995,'Knowledge Tracing: Modeling the Acquisition of Procedural Knowledge','Albert T. Corbett; John R. Anderson','https://doi.org/10.1007/BF01099821','Nguồn nền BKT; world multi-KC/shrinkage hiện tại là lựa chọn riêng của nghiên cứu.'),
 (5,2021,'CSEDM Data Challenge: CodeWorkout data','CSEDM Data Challenge','https://sites.google.com/ncsu.edu/csedm-dc-2021/','Dữ liệu lập trình, không dùng source code làm input ở nghiên cứu này.'),
 (6,2017,'Robust Evaluation Matrix: Towards a More Principled Offline Exploration of Instructional Policies','Shayan Doroudi; Vincent Aleven; Emma Brunskill','https://doi.org/10.1145/3051457.3051463','REM đánh giá model mismatch; perturb BKT một world chưa tương đương hướng này.'),
 (7,2025,'AdvKT: An Adversarial Multi-Step Training Framework for Knowledge Tracing','Lingyue Fu và cộng sự','https://arxiv.org/abs/2504.04706','So sánh phạm vi multi-step response simulation; nghiên cứu hiện tại không tái tạo framework này.'),
 (8,2025,'Integrating Reinforcement Learning with Dynamic Knowledge Tracing for Personalized Learning Path Optimization','Zhiming Fu','https://doi.org/10.1038/s41598-025-23900-4','RL-DKT kết hợp tracing và chọn instruction; paper hiện tại cố định heuristic để so scorer.'),
 (9,2020,'Context-Aware Attentive Knowledge Tracing','Aritra Ghosh; Neil Heffernan; Andrew S. Lan','https://doi.org/10.1145/3394486.3403282','Nguồn AKT; không suy kiến trúc này thắng mọi endpoint.'),
 (10,2014,'The ASSISTments Ecosystem: Building a Platform that Brings Scientists and Teachers Together for Minimally Invasive Research on Human Learning and Teaching','Neil T. Heffernan; Cristina Lindquist Heffernan','https://doi.org/10.1007/s40593-014-0024-x','Bối cảnh hệ thống ASSISTments.'),
 (11,2023,'simpleKT: A Simple But Tough-to-Beat Baseline for Knowledge Tracing','Zitao Liu; Qiongqiong Liu; Jiahao Chen; Shuyan Huang; Weiqi Luo','https://openreview.net/forum?id=9HiGqC9C-KA','Nguồn simpleKT; nghiên cứu hiện tại dùng triển khai/cấu hình đã mô tả.'),
 (12,2022,'pyKT: A Python Library to Benchmark Deep Learning Based Knowledge Tracing Models','Zitao Liu; Qiongqiong Liu; Jiahao Chen; Shuyan Huang; Jiliang Tang; Weiqi Luo','https://doi.org/10.52202/068431-1347','Thư viện triển khai; revision paper ghi eec087e.'),
 (13,2019,'A Self-Attentive Model for Knowledge Tracing','Shalini Pandey; George Karypis','https://arxiv.org/abs/1907.06837','Nguồn SAKT; giải thích attention ở mức khái quát.'),
 (14,2017,'Bayesian Knowledge Tracing, Logistic Models, and Beyond: An Overview of Learner Modeling Techniques','Radek Pelánek','https://doi.org/10.1007/s11257-017-9193-2','Tổng quan learner modeling, bối cảnh tách prediction và quyết định.'),
 (15,2015,'Deep Knowledge Tracing','Chris Piech và cộng sự','https://papers.nips.cc/paper/2015/hash/bac9162b47c56fc8a4d2a519803d51b3-Abstract.html','Nguồn DKT; không phải mô hình mới do Beyond AUC đề xuất.')]
for n,year,title,authors,url,summary in bib:
 D['theory'].append(dict(id=f'LT-{n:02}',canonical_reference=n,canonical_year=year,title=title,authors=authors,primary_url=url,pdf_pages=None,version_read=f'Metadata/vai trò trong References [{n}] của Revised',read_scope='Chỉ đọc mục trích dẫn và cách nghiên cứu hiện tại viện dẫn; chưa thẩm định toàn văn nguồn gốc trong đợt này.',source_summary_vi=summary,application_to_revised='Đọc vai trò tại §2/§3 của Revised; không kế thừa số tham chiếu bản trước.',limits_and_missing_evidence='Chưa kiểm đầy đủ bibliographic metadata, mọi phương trình hoặc phụ lục của nguồn gốc. Năm và tên được chép theo bản chuẩn; cần đối chiếu nguồn gốc nếu biên tập bibliography.',formula_ids=[]))

a.write(P/'content/research-snapshot.json',D)
print(f"Revised: {len(D['lessons'])} bài, {sum(len(l['sections']) for l in D['lessons'])} phần, {sum(len(s['examples']) for l in D['lessons'] for s in l['sections'])} ví dụ; {len(D['theory'])} mục tham khảo.")
