"""60 câu hiểu đề tài + 10 câu Vì sao để luyện bảo vệ; trả lời trực tiếp."""
from pathlib import Path
import json

P=Path(__file__).resolve().parents[1]
D=json.loads((P/'content/research-snapshot.json').read_text(encoding='utf-8'))
claims={c['id']:c for c in D['claims']}
Q=[]

def add(question,answer,nums,category,lesson=1,critical=False,source_note=None):
    cs=[claims[f'KL-{n:02}'] for n in nums]
    n=sum(q['kind']==('critical' if critical else 'general') for q in Q)+1
    q=dict(
        id=f'PB-{n:02}' if critical else f'HD-{n:03}',
        kind='critical' if critical else 'general',category=category,
        question=question,short_answer=answer,answer=[answer],
        claim_ids=[c['id'] for c in cs],formula_ids=[],term_ids=[],
        gap_ids=sorted({g for c in cs for g in c['gap_ids']}),
        lesson_ids=[f'P2-L{lesson:02}'],
        source_refs=[dict(source_id='REV',claim_id=c['id'],locator=c['paper_locator'],paper_pages=c['paper_pages']) for c in cs])
    if source_note:q['source_note']=source_note
    Q.append(q)

general=[
    # 1–10: hiểu đề tài trước khi đi vào mô hình và kết quả.
    ('Nghiên cứu Beyond AUC để làm gì?',
     'Để kiểm tra mô hình dự đoán học viên trả lời đúng tốt hơn có giúp chọn bài luyện tốt hơn hay không. Nhóm đánh giá điều này trong môi trường mô phỏng.',[1,47]),
    ('Các mô hình chính trong nghiên cứu là gì?',
     'Có bốn mô hình: DKT, SAKT, AKT và simpleKT. Chúng đọc lịch sử làm bài để dự đoán khả năng học viên trả lời đúng câu tiếp theo.',[1,7]),
    ('Tên Beyond AUC có nghĩa là gì?',
     'Có thể hiểu là “nhìn xa hơn chỉ số AUC”. Nhóm không chỉ đo mô hình dự đoán tốt đến đâu, mà còn đo kết quả khi dùng dự đoán ấy để chọn bài luyện.',[1,17,47]),
    ('Vấn đề chính mà đề tài muốn làm rõ là gì?',
     'Mô hình giỏi đoán đúng hoặc sai chưa chắc chọn được bài giúp người học tiến bộ hơn. Đề tài kiểm tra khoảng cách giữa hai việc đó.',[1,47]),
    ('Nghiên cứu này hướng tới ứng dụng nào?',
     'Đề tài hướng tới cách đánh giá việc chọn bài trong hệ thống học thích ứng. Kết quả hiện tại mới ở mô phỏng, chưa xác nhận hiệu quả khi áp dụng cho học viên thật.',[1,47]),
    ('Theo dõi tri thức là gì?',
     'Đó là dùng lịch sử học viên làm câu nào, đúng hay sai, để dự đoán khả năng trả lời đúng ở bước tiếp theo. Trong đề tài, nhiệm vụ này do các mô hình KT thực hiện.',[1,7]),
    ('Dự đoán đúng và chọn bài phù hợp khác nhau thế nào?',
     'Dự đoán trả lời câu hỏi “học viên có thể làm đúng không?”. Chọn bài trả lời câu hỏi “nên cho học viên luyện câu nào tiếp theo?”. Một dự đoán tốt chưa tự quyết định được lựa chọn tốt.',[1,13]),
    ('Đóng góp chính của nhóm là gì?',
     'Nhóm đánh giá cả chất lượng dự đoán và kết quả chọn bài của các mô hình, rồi kiểm tra mối liên hệ giữa chúng. Đóng góp nằm ở việc đánh giá này trong các thiết lập được khảo sát.',[1,47]),
    ('Nhóm có tạo ra một mô hình AI mới không?',
     'Không. Nhóm dùng DKT, SAKT, AKT và simpleKT có sẵn để so sánh, tập trung vào việc dự đoán tốt có chuyển thành chọn bài tốt hay không.',[1,8]),
    ('Kết quả chọn bài được đánh giá ở đâu?',
     'Trong môi trường BKT mô phỏng. Môi trường này tạo đáp án và mô phỏng sự thay đổi mức thành thạo của học viên sau khi luyện.',[9,10]),

    # 11–20: mỗi câu giải thích một vai trò, không hỏi thuộc cấu hình.
    ('DKT hoạt động như thế nào?',
     'DKT dùng mạng hồi quy để cập nhật thông tin từ chuỗi làm bài trước đó. Từ lịch sử ấy, mô hình dự đoán khả năng trả lời đúng ở bước tiếp theo.',[7,8]),
    ('SAKT hoạt động như thế nào?',
     'SAKT dùng attention để chú ý tới những lần làm bài trước có liên quan đến câu đang xét. Những thông tin đó được dùng để dự đoán xác suất trả lời đúng.',[7,8]),
    ('AKT có điểm gì đáng chú ý?',
     'AKT dùng attention có xét ngữ cảnh của lịch sử học và khác biệt giữa câu hỏi. Trong nghiên cứu này, nó nhận thêm mã câu hỏi bên cạnh kỹ năng và đáp án.',[7,8]),
    ('simpleKT là gì?',
     'simpleKT là một mô hình nền tương đối đơn giản, dùng attention và biểu diễn khác biệt giữa câu hỏi để dự đoán đáp án. Nó được đưa vào để so sánh với ba mô hình còn lại.',[1,7,8]),
    ('Attention có thể hiểu đơn giản là gì?',
     'Có thể hiểu là cách mô hình chú ý nhiều hơn tới phần lịch sử có liên quan khi đưa ra dự đoán. Đây là giải thích khái quát để hiểu SAKT, AKT và simpleKT.',[7,8]),
    ('Các mô hình cần thông tin gì để dự đoán?',
     'Chúng dùng lịch sử kỹ năng của câu hỏi và đáp án đúng hoặc sai. AKT và simpleKT còn dùng thêm mã câu hỏi.',[7]),
    ('Kết quả mà mô hình trả ra là gì?',
     'Một xác suất trả lời đúng. Ví dụ minh họa, giá trị 0,8 nghĩa là mô hình dự đoán học viên có 80% khả năng làm đúng câu đang xét.',[1,13]),
    ('Bốn mô hình có tự chọn bài luyện không?',
     'Chúng cung cấp xác suất dự đoán. Một quy tắc riêng như TC hoặc GEG dùng những xác suất đó để chọn câu trong danh sách ứng viên.',[10,13]),
    ('BKT giữ vai trò gì trong đề tài?',
     'BKT làm môi trường mô phỏng: tạo đáp án và cập nhật trạng thái thành thạo. Bốn mô hình KT chủ yếu cung cấp dự đoán để hướng dẫn việc chọn bài.',[9,10]),
    ('Mô hình có được huấn luyện lại sau mỗi câu luyện không?',
     'Không. Trọng số mô hình được giữ cố định khi chạy mô phỏng; lịch sử đầu vào vẫn được cập nhật bằng các đáp án mô phỏng mới.',[1,12]),

    # 21–30: dữ liệu và cách tổ chức thí nghiệm ở mức dễ giải thích.
    ('Nghiên cứu dùng những bộ dữ liệu nào?',
     'ASSISTments 2009, ASSISTments 2017 và CodeWorkout/CSEDM. Hai bộ ASSIST là thực nghiệm chính; CSEDM cung cấp kiểm tra bổ sung có giới hạn.',[1,3]),
    ('ASSIST2009 và ASSIST2017 là dữ liệu gì?',
     'Đó là dữ liệu tương tác học toán trên hệ thống ASSISTments. Nhóm dùng lịch sử làm bài và đáp án để đánh giá mô hình dự đoán.',[4,5,44]),
    ('CSEDM là dữ liệu gì?',
     'Trong đề tài này, CSEDM là dữ liệu tương tác làm bài lập trình trên CodeWorkout. Nhóm lấy lần chạy chương trình đầu tiên của mỗi học viên ở mỗi câu để tạo dữ liệu đánh giá.',[6]),
    ('Nhóm có phân tích mã nguồn học viên đã viết không?',
     'Không. Nghiên cứu dùng các tương tác và nhãn đúng hoặc sai, không đưa nội dung mã nguồn bài nộp vào mô hình.',[6]),
    ('Một kỹ năng trong nghiên cứu là gì?',
     'Là một thành phần kiến thức cần cho bài tập, được gọi là KC. Một câu hỏi có thể yêu cầu một hoặc nhiều kỹ năng.',[7,11]),
    ('Một bài tập liên quan nhiều kỹ năng được xử lý thế nào?',
     'Trong dữ liệu dự đoán, tương tác được tách theo các kỹ năng và chấm ở vị trí kỹ năng đầu tiên. Trong mô phỏng, BKT xét các kỹ năng mà câu hỏi yêu cầu.',[7,11]),
    ('Dữ liệu học và kiểm tra được tách thế nào?',
     'Nhóm tách theo học viên: khoảng 80% cho phát triển mô hình và 20% cho kiểm tra. Học viên ở tập kiểm tra không thuộc tập phát triển.',[2]),
    ('Mỗi mô hình có bao nhiêu bản để đánh giá?',
     'Mỗi mô hình có năm bản trọng số được chọn từ năm phần chia của tập phát triển. Cả năm được đánh giá trên cùng tập kiểm tra; chúng không phải năm lần huấn luyện hoàn toàn độc lập.',[2]),
    ('Ngân hàng bài tập là gì?',
     'Là tập câu hỏi đủ điều kiện để được chọn khi chạy mô phỏng. Ngân hàng này được xây dựng từ dữ liệu phát triển, không phải lấy toàn bộ câu trong tập kiểm tra.',[12]),
    ('Trước khi bắt đầu luyện mô phỏng, nhóm làm gì?',
     'Nhóm dùng 10 tương tác đầu của học viên để khởi tạo thông tin về mức thành thạo. Sau đó mới bắt đầu chuỗi chọn bài và đáp án mô phỏng.',[10,12]),

    # 31–40: mô tả cách chọn bài bằng lời.
    ('Một lượt luyện mô phỏng diễn ra thế nào?',
     'Mô hình dự đoán cho các câu ứng viên, quy tắc chọn một câu, rồi BKT tạo đáp án và cập nhật mức thành thạo. Quá trình này lặp lại đến hết số bước luyện.',[10,12,13]),
    ('Ai tạo đáp án đúng hoặc sai trong mô phỏng?',
     'BKT tạo đáp án dựa trên trạng thái kỹ năng và các tham số của môi trường. Đáp án đó không do bốn mô hình dự đoán tự quyết định.',[10,11]),
    ('Một lượt luyện chính có bao nhiêu bước?',
     'Có 30 bước chọn bài sau phần khởi tạo bằng lịch sử. Đây là độ dài của lượt mô phỏng chính trong bản nghiên cứu.',[12]),
    ('Mỗi bước có bao nhiêu câu để lựa chọn?',
     'Thiết lập chính dùng danh sách tám câu ứng viên. Quy tắc chọn bài đưa ra quyết định trong danh sách đó.',[12]),
    ('Random chọn bài như thế nào?',
     'Random chọn ngẫu nhiên đều trong danh sách ứng viên. Nó là mốc so sánh để xem cách chọn có hướng dẫn có mang lại kết quả tốt hơn chọn ngẫu nhiên không.',[13,21]),
    ('TC chọn bài như thế nào?',
     'TC chọn câu mà mô hình dự đoán học viên có khả năng làm đúng gần 70% nhất. Đây là cách đặt một mức độ khó mục tiêu.',[13]),
    ('GEG chọn bài như thế nào?',
     'GEG kết hợp xác suất trả lời sai với tham số xác suất học được kỹ năng trong BKT để chấm câu. Nó chọn câu có điểm cao nhất theo quy tắc đó.',[13]),
    ('TC và GEG khác nhau ở điểm nào?',
     'TC tìm câu gần mức 70% khả năng đúng. GEG kết hợp dự đoán đúng hoặc sai với tham số học của kỹ năng, nên hai cách có thể chọn các câu khác nhau.',[13]),
    ('Mastery learning là cách chọn bài gì?',
     'Nó ưu tiên câu chứa kỹ năng mà hệ thống ước lượng học viên chưa thành thạo. Trong nghiên cứu này, cách chọn đó vẫn chạy đủ số bước, không tự dừng khi đạt ngưỡng.',[14]),
    ('Oracle là gì trong nghiên cứu này?',
     'Là cách chọn được biết trạng thái thành thạo thật trong mô phỏng và dùng thông tin đó để chọn câu. Oracle chỉ tối ưu điểm chọn ở bước hiện tại, không bảo đảm kết quả tốt nhất cả chuỗi.',[15]),

    # 41–50: hiểu ý nghĩa chỉ số, không biến thành bài thuộc công thức.
    ('AUC cho biết điều gì?',
     'AUC cho biết mô hình phân biệt câu trả lời đúng và sai tốt đến đâu trên dữ liệu được chấm. AUC cao hơn thường nghĩa là phân biệt hai nhóm này tốt hơn.',[17]),
    ('AUC cao có nghĩa học viên học tốt hơn không?',
     'Chưa thể kết luận như vậy. AUC đo dự đoán trên dữ liệu; muốn biết việc chọn bài giúp học ra sao phải đo thêm kết quả sau chuỗi luyện.',[1,17,47]),
    ('Utility là gì?',
     'Là mức tăng thành thạo kỹ năng sau khi luyện trong mô phỏng. Nghiên cứu tính mức tăng đó trên các kỹ năng thuộc ngân hàng bài tập.',[16]),
    ('Nhóm đo tiến bộ học tập trong mô phỏng như thế nào?',
     'Nhóm so trạng thái thành thạo trước và sau chuỗi luyện, rồi chia số kỹ năng tăng thêm cho tổng số kỹ năng trong ngân hàng. Đây là tiến bộ theo mô phỏng, chưa phải điểm số học thật.',[16]),
    ('Tốt hơn Random được hiểu là gì?',
     'Nghĩa là cách chọn bài đó tạo mức tăng thành thạo trung bình cao hơn cách chọn ngẫu nhiên trong cùng thiết lập. Nhóm còn xem khoảng tin cậy để đánh giá mức chắc chắn của chênh lệch.',[21,41]),
    ('Brier và RMSE dùng để làm gì?',
     'Chúng đo sai số giữa xác suất mô hình dự đoán và đáp án thực tế. Giá trị thấp hơn là tốt hơn; với cùng dữ liệu, RMSE là căn bậc hai của Brier.',[17]),
    ('ECE dùng để làm gì?',
     'ECE kiểm tra xác suất dự đoán có phù hợp với tỉ lệ đúng quan sát được không. Ví dụ, nhóm câu được dự đoán gần 80% thì có thực sự đúng khoảng 80% không; đây là ví dụ giải thích, không phải số liệu nghiên cứu.',[17]),
    ('Rank dùng để làm gì?',
     'Rank đo khả năng phân biệt đúng hoặc sai trong lịch sử của cùng học viên. Nó không trực tiếp cho biết mô hình chọn tốt các câu chưa được đưa ra luyện.',[17]),
    ('Khoảng tin cậy giúp hiểu kết quả thế nào?',
     'Nó giúp thấy mức bất định của chênh lệch giữa hai cách làm. Khi cả khoảng chênh lệch đều dương, kết quả ủng hộ cách đang xét tốt hơn đối chứng trong phạm vi phép so sánh đó.',[21,41,42]),
    ('Chưa thấy khác biệt rõ có nghĩa hai mô hình bằng nhau không?',
     'Không. Điều đó nghĩa là bằng chứng hiện tại chưa đủ để phân biệt chúng rõ ràng. Muốn kết luận tương đương cần một cách kiểm tra riêng.',[32,42]),

    # 51–60: kết luận ở mức có thể trình bày bằng lời khi bảo vệ.
    ('Mô hình nào có AUC trung bình cao nhất?',
     'AKT có AUC trung bình cao nhất trên cả ba bộ dữ liệu được báo cáo. Kết quả này nói về dự đoán, chưa chứng minh AKT chọn bài tốt nhất.',[18,47]),
    ('GEG cho kết quả chính như thế nào?',
     'GEG có mức tăng tốt hơn Random với khoảng tin cậy hoàn toàn dương ở tám trong 12 tổ hợp mô hình và bộ dữ liệu. Cả tám đều thuộc hai bộ ASSIST; mức tăng được báo cáo còn nhỏ.',[21]),
    ('TC có luôn kém chọn ngẫu nhiên không?',
     'Không. Nhiều kết quả TC chưa khác rõ so với Random; riêng SAKT kết hợp TC trên ASSIST2017 có khoảng tin cậy dương.',[25]),
    ('Kết quả trên CSEDM cho biết điều gì?',
     'Chưa đủ bằng chứng để nói GEG hoặc TC cải thiện rõ so với Random trên CSEDM. Vì vậy, nghiên cứu xem bộ này là kiểm tra bổ sung và giữ kết luận thận trọng.',[24,44]),
    ('Có mô hình nào chọn bài tốt nhất trong mọi trường hợp không?',
     'Chưa có bằng chứng như vậy. Thứ hạng dự đoán và kết quả chọn bài không ổn định cùng nhau; các so sánh cũng chưa xác lập một mô hình thắng ở mọi thiết lập.',[31,32,47]),
    ('Đổi lần chạy mô phỏng có thể làm kết quả thay đổi không?',
     'Có. Khi tổng hợp ba lần chạy với nguồn ngẫu nhiên khác nhau, mối liên hệ giữa AUC và kết quả chọn bài thay đổi. Vì thế không nên dựa vào một lần chạy để kết luận chắc chắn.',[37,38]),
    ('Hạn chế lớn nhất của nghiên cứu là gì?',
     'Kết quả mới nằm trong môi trường BKT mô phỏng, chưa được xác nhận bằng việc học của học viên thật. Các giả định của môi trường có thể ảnh hưởng kết quả chọn bài.',[43,47]),
    ('Nghiên cứu cần làm gì tiếp theo?',
     'Cần kiểm tra thêm môi trường mô phỏng khác, bổ sung đối chứng BKT trên ASSIST và thử các cách biểu diễn dữ liệu. Bước quan trọng tiếp theo là đánh giá bằng kết quả học quan sát được trên học viên thật.',[29,43,47]),
    ('Website Beyond AUC giúp gì cho đề tài?',
     'Website tập hợp bài học, giải thích mô hình, công thức, kết quả và hỏi đáp bằng tiếng Việt để hiểu đề tài và ôn bảo vệ. Website trình bày nghiên cứu, không tự tạo thêm kết quả thí nghiệm.',[1,45]),
    ('Có thể tóm tắt đề tài trong một câu không?',
     'Beyond AUC kiểm tra liệu dự đoán học viên trả lời đúng tốt hơn có giúp chọn bài luyện tốt hơn trong môi trường mô phỏng hay không.',[1,47])
]
categories=['Hiểu đề tài','Các mô hình','Dữ liệu và thử nghiệm','Cách chọn bài','Cách đánh giá','Kết luận và ứng dụng']
for i,(question,answer,nums) in enumerate(general):
    lesson=1 if i<30 else 2 if i<40 else 3
    note='Vai trò website được mô tả từ các chức năng hiện có; PDF là nguồn cho nội dung nghiên cứu.' if i==58 else None
    add(question,answer,nums,categories[i//10],lesson,source_note=note)
assert len(Q)==60

critical=[
    ('Vì sao nghiên cứu không chỉ đánh giá bằng AUC?',
     'Vì AUC đo khả năng dự đoán đúng hoặc sai, còn hệ thống học cần biết nên chọn bài nào để giúp học tiến bộ. Muốn đánh giá lựa chọn đó, nhóm phải đo thêm mức tăng thành thạo sau chuỗi luyện.',[1,17,47]),
    ('Vì sao dùng DKT, SAKT, AKT và simpleKT thay vì tạo mô hình mới?',
     'Vì câu hỏi của đề tài là chất lượng dự đoán có đi cùng kết quả chọn bài hay không. Bốn mô hình có sẵn cung cấp các bộ dự đoán để so sánh; đóng góp chính nằm ở cách đánh giá, không phải đề xuất kiến trúc mới.',[1,7,8]),
    ('Vì sao dùng BKT tạo đáp án thay vì để các mô hình tự tạo?',
     'Vì nghiên cứu tách bộ dự đoán khỏi môi trường sinh đáp án: các mô hình hướng dẫn chọn bài, còn BKT tạo phản hồi và thay đổi mức thành thạo. Kết quả vẫn phụ thuộc giả định của BKT, nên chưa thể khái quát cho mọi môi trường.',[10,11,43]),
    ('Vì sao mới thử trong mô phỏng mà chưa kết luận trên học viên thật?',
     'Vì bằng chứng hiện có chỉ đo thay đổi thành thạo trong BKT mô phỏng. Mô phỏng cho phép so các cách chọn bài trong môi trường có kiểm soát, nhưng muốn nói học viên thật học tốt hơn thì cần đánh giá thực tế.',[1,43,47]),
    ('Vì sao phải so với cách chọn ngẫu nhiên Random?',
     'Vì cần một mốc để biết cách chọn có hướng dẫn có mang lại lợi ích hơn chọn ngẫu nhiên hay không. Random cũng có thể giúp tăng thành thạo trong mô phỏng, nên chỉ thấy có tiến bộ là chưa đủ.',[21,27,28]),
    ('Vì sao sử dụng cách chọn bài GEG?',
     'Vì GEG cho phép kết hợp dự đoán đúng hoặc sai với tham số xác suất học của kỹ năng trong BKT, rồi đánh giá kết quả chọn bài. Đây là một quy tắc gần đúng để kiểm tra, chưa phải cách chọn được chứng minh tối ưu.',[13,43]),
    ('Vì sao AKT có AUC cao nhất nhưng chưa chắc chọn bài tốt nhất?',
     'Vì nhận ra câu nào dễ đúng khác với chọn câu giúp tăng thành thạo nhiều hơn. Kết quả chọn bài còn phụ thuộc quy tắc chọn và môi trường mô phỏng; các so sánh hiện tại chưa xác lập AKT thắng trong mọi trường hợp.',[18,31,32,47]),
    ('Vì sao kết quả CSEDM cần được diễn giải thận trọng?',
     'Vì các khoảng tin cậy hiện tại chưa cho thấy GEG hoặc TC khác rõ so với Random. Bộ này còn có ngân hàng câu nhỏ và hạn chế về thứ tự, thời điểm phản hồi; nghiên cứu vì vậy chỉ xem đây là kiểm tra bổ sung.',[6,24,26,44]),
    ('Vì sao cần kiểm tra thêm nhiều lần chạy mô phỏng?',
     'Vì đáp án và quá trình học trong mô phỏng có yếu tố ngẫu nhiên, nên một lần chạy có thể cho bức tranh chưa ổn định. Nghiên cứu cho thấy mối liên hệ AUC với kết quả chọn bài thay đổi khi tổng hợp ba lần chạy.',[12,37,38]),
    ('Vì sao chưa thể khẳng định mô hình nào tốt nhất hoặc đưa ngay vào dạy thật?',
     'Vì kết quả còn phụ thuộc dữ liệu, quy tắc chọn bài và giả định mô phỏng, đồng thời chưa có kiểm chứng trên học viên thật. Kết luận hiện tại là cần đánh giá cả dự đoán lẫn kết quả chọn bài trước khi quyết định áp dụng.',[32,43,44,47])
]
for question,answer,nums in critical:
    add(question,answer,nums,'Vì sao — luyện bảo vệ',lesson=3,critical=True)

assert len(Q)==70 and len({q['question'] for q in Q})==70
assert all(q['question'].startswith('Vì sao ') for q in Q if q['kind']=='critical')
assert all(15<=len(q['answer'][0].split())<=90 for q in Q)
catalog=dict(
    version=5,canonical_source=D['meta']['canonicalFile'],
    canonical_sha256=D['meta']['canonicalSha256'],language='vi',answer_style='direct',
    critical_priority_note='10 câu “Vì sao…” để luyện trả lời hội đồng; câu trả lời ngắn theo phạm vi bản Revised.',
    questions=Q)
(P/'content/questions_vi.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Written 60 simple questions + 10 Why defense questions; one direct answer each.')
