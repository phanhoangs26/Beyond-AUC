"""Đọc dữ liệu JSON trong HTML do người dùng cung cấp; không chạy script của HTML."""
from pathlib import Path
from html.parser import HTMLParser
import sys,re,json,hashlib

P=Path(__file__).resolve().parents[1]
SOURCE_ID='ALGOVENTURE-HTML'
class DataScripts(HTMLParser):
    def __init__(self):super().__init__();self.scripts=[];self.current=None
    def handle_starttag(self,tag,attrs):
        if tag=='script':self.current=[]
    def handle_data(self,value):
        if self.current is not None:self.current.append(value)
    def handle_endtag(self,tag):
        if tag=='script' and self.current is not None:
            self.scripts.append(''.join(self.current));self.current=None

def literal(scripts,name):
    for text in scripts:
        match=re.search(r'\bconst\s+'+re.escape(name)+r'\s*=\s*',text)
        if match:
            value,_=json.JSONDecoder().raw_decode(text[match.end():])
            return value
    raise ValueError('Thiếu dữ liệu JSON: '+name)

def write(file,value):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

def main():
    if len(sys.argv)!=2:raise SystemExit('Usage: python scripts/import-defense-html.py PATH_TO_HTML')
    html=Path(sys.argv[1]);raw=html.read_bytes();parser=DataScripts();parser.feed(raw.decode('utf-8-sig'))
    questions=literal(parser.scripts,'QUESTIONS');slides=literal(parser.scripts,'SLIDES')
    chapters=literal(parser.scripts,'chapters');ids=literal(parser.scripts,'reportIds')
    names=literal(parser.scripts,'reportNames');deck=literal(parser.scripts,'deckURL')
    deck_id=re.search(r'/design/([^/]+)',deck)
    if not deck_id:raise ValueError('Không đọc được mã thiết kế từ nguồn')
    deck_view='https://www.canva.com/design/'+deck_id.group(1)+'/view'
    research=json.loads((P/'content/research-snapshot.json').read_text(encoding='utf-8'))
    source=dict(id=SOURCE_ID,filename=html.name,title='AlgoVenture · Phòng ôn bảo vệ',sha256=hashlib.sha256(raw).hexdigest(),imported_on='2026-12-02',question_count=len(questions),slide_count=len(slides),scope='Bộ câu hỏi chuẩn do người dùng cung cấp; các đáp án dẫn slide/Report theo nguồn này, không tự nhận là số liệu của PDF Revised.')
    reports=[dict(id=f'R{i+1}',title=f'Report {i+1} · {name[0]}',english_title=name[1],href=f'https://drive.google.com/file/d/{ids[i]}/view') for i,name in enumerate(names)]
    report_map={r['id']:r for r in reports}
    report_map['RBL']=dict(id='RBL',title='Tài liệu đăng ký RBL',href=None)
    raw_snapshot=dict(source=source,questions=questions,slides=slides,chapters=chapters,reports=reports,deck_url=deck_view)
    output=[];seen={};slide_numbers={s['slide'] for s in slides}
    for q in questions:
        for language in ['vi','en']:
            if len(q.get(language,[]))!=2 or not all(isinstance(v,str) and v.strip() for v in q[language]):raise ValueError('Câu thiếu bản dịch/đáp án: '+str(q.get('id')))
        kind='slide' if q.get('slide') else 'critical' if q.get('group')=='weak' else 'general'
        if q.get('slide') and q['slide'] not in slide_numbers:raise ValueError('Câu dẫn slide không có trong bộ nguồn')
        category=next((c[2] for c in chapters if q.get('slide') and c[0]<=q['slide']<=c[1]),'Phản biện và giới hạn' if kind=='critical' else 'Tổng quát về đề tài')
        context=q.get('context',{})
        # Chỉ gộp khi cả câu hỏi, đáp án, hai ngôn ngữ và bối cảnh trùng; không làm mất câu gần nghĩa.
        key=tuple(v.strip() for v in [*q['vi'],*q['en'],context.get('vi',''),context.get('en','')])
        origin=dict(source_id=SOURCE_ID,question_id=q['id'],slide=q.get('slide'),source_label=q['source'],group=kind)
        if key in seen:
            seen[key]['origins'].append(origin)
            continue
        number=len(output)+1
        refs=[dict(source_id=SOURCE_ID,locator='Câu '+str(q['id']+1)+' trong bộ HTML',href=None,title=source['title'])]
        if q.get('slide') or 'Canva' in q['source']:
            refs.append(dict(source_id='CANVA-DECK',locator='Slide '+str(q['slide'])+' của bộ HTML' if q.get('slide') else q['source'],href=deck_view,title='Bài trình bày AlgoVenture'))
        for report_id in dict.fromkeys(re.findall(r'\b(RBL|R[1-6])\b',q['source'])):
            report=report_map[report_id];refs.append(dict(source_id=report_id,locator=q['source'],href=report['href'],title=report['title']))
        entry=dict(id=f'AV-{number:03}',number=number,kind=kind,category=category,question=q['vi'][0].strip(),short_answer=q['vi'][1].strip(),answer=[q['vi'][1].strip()],context=context.get('vi','').strip(),english=dict(question=q['en'][0].strip(),answer=[q['en'][1].strip()],context=context.get('en','').strip()),slide=q.get('slide'),original_question=bool(q.get('original')),source_label=q['source'],source_refs=refs,origins=[origin],claim_ids=[],formula_ids=[],term_ids=[],gap_ids=[],lesson_ids=[])
        seen[key]=entry;output.append(entry)
    counts={k:sum(q['kind']==k for q in output) for k in ['slide','general','critical']}
    catalog=dict(version=6,canonical_sha256=research['meta']['canonicalSha256'],language='vi',languages=['vi','en'],answer_style='bilingual-source',source=source,deck=dict(id='CANVA-DECK',href=deck_view,title='Bài trình bày AlgoVenture',numbering_note='Số slide theo bộ HTML 45 slide; thiết kế Canva hiện hành có thể có thứ tự trang khác.'),reports=[*reports,report_map['RBL']],slides=slides,chapters=[dict(id=f'chapter-{i+1}',start=c[0],end=c[1],title=c[2],english_title=c[3]) for i,c in enumerate(chapters)],counts=counts,questions=output)
    receipt=dict(source_file=html.name,source_sha256=source['sha256'],raw_questions=len(questions),imported_questions=len(output),merged_duplicates=len(questions)-len(output),counts=counts,languages=['vi','en'],contexts=sum(bool(q['context']) for q in output),all_source_ids=sorted(q['id'] for q in questions),method='Trích JSON literal bằng parser; không thực thi JavaScript nguồn; giữ nguyên câu hỏi, đáp án, bối cảnh và nguồn dẫn. Chỉ gộp bản trùng hoàn toàn.')
    write(P/'content/defense/source.json',raw_snapshot)
    write(P/'content/defense/import-receipt.json',receipt)
    write(P/'content/questions_vi.json',catalog)
    print(json.dumps(receipt,ensure_ascii=False))

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8');main()
