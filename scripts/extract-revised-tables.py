from pathlib import Path
import json,re,csv,hashlib,sys
from pypdf import PdfReader
sys.stdout.reconfigure(encoding='utf-8')
P=Path(__file__).resolve().parents[1];Q=P/'qa/revised-audit';O=P/'content/revised';O.mkdir(parents=True,exist_ok=True)
source=P/'dist/documents/Beyond_AUC_Revised.pdf'
d={'pages':[p.extract_text() or '' for p in PdfReader(source).pages],'sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
assert d['sha256']=='1a6c55ba7b8946cdf8ddce58631476167b1af296972d26d461275fd162657784','Source PDF differs from reviewed Revised'
datasets=['ASSIST2009','ASSIST2017','CSEDM'];models=['AKT','DKT','SAKT','simpleKT']
def sections(text):
 pat=r'(ASSIST2009|ASSIST2017|CSEDM) (AKT|DKT|SAKT|simpleKT)\s*\n'
 hits=list(re.finditer(pat,text));return [(m.group(1),m.group(2),text[m.end():hits[i+1].start() if i+1<len(hits) else len(text)]) for i,m in enumerate(hits)]
def nums(s):return re.findall(r'[-−]?\d+\.\d+',s)
def num(s):return float(s.replace('−','-'))
t1=[dict(dataset='ASSIST2009',events=282619,learners=3852,dev=3082,test=770,questions=13814,kcs=118,primary=531,sensitivity=354),dict(dataset='ASSIST2017',events=864711,learners=1708,dev=1366,test=342,questions=488,kcs=83,primary=337,sensitivity=330),dict(dataset='CSEDM',events=24032,learners=506,dev=405,test=101,questions=50,kcs=18,primary=101,sensitivity=100)]
t2=[]
for ds,model,body in sections(d['pages'][3].split('4 RESULTS')[0]):
 values=nums(body);assert len(values)==10,(ds,model,values)
 row=dict(dataset=ds,model=model,panel='full_test' if ds!='CSEDM' else 'matched_learners',source_page=4)
 for i,key in enumerate(['auc','rmse','brier','ece','rank']):row[key]=num(values[i*2]);row[key+'_sd']=num(values[i*2+1])
 t2.append(row)
assert len(t2)==12
t3=[]
for ds,model,body in sections(d['pages'][4].split('Table 4.')[0]):
 values=nums(body);expected=8 if ds=='CSEDM' else 9;assert len(values)==expected,(ds,model,values)
 vals=list(map(num,values));row=dict(dataset=ds,model=model,geg=vals[0],geg_sd=vals[1],geg_low=vals[2],geg_high=vals[3],normalized=None if ds=='CSEDM' else vals[4],tc=vals[-4],tc_sd=vals[-3],tc_low=vals[-2],tc_high=vals[-1],simulation_seed=42,bootstrap_draws=1000 if ds=='ASSIST2009' else 2000,ci_adjustment='unadjusted',source_page=5)
 t3.append(row)
assert len(t3)==12
t4=[]
text=d['pages'][4].split('Table 4.')[1].split('4.2 Association')[0]
pat=r'(AKT|DKT|SAKT|simpleKT)\s*[–−-]\s*(AKT|DKT|SAKT|simpleKT)\s+([^\n]+)'
for m in re.finditer(pat,text):
 vals=list(map(num,nums(m.group(3))));assert len(vals)==9,(m.group(0),vals)
 for i,ds in enumerate(datasets):t4.append(dict(dataset=ds,model_A=m.group(1),model_B=m.group(2),effect=vals[3*i],low=vals[3*i+1],high=vals[3*i+2],bootstrap_draws=2000,ci_adjustment='unadjusted',source_page=5))
assert len(t4)==18,len(t4)
t5=[]
text=d['pages'][5].split('0.72 0.73')[0]
for line in text.splitlines():
 if not line.startswith(('ASSIST2009 ','ASSIST2017 ')):continue
 vals=list(map(num,nums(line)));assert len(vals)==5,line
 ds=line.split()[0];metric='rank' if 'Within-learner' in line else line.split()[1].lower();t5.append(dict(dataset=ds,metric=metric,rho=vals[0],fold_low=vals[1],fold_high=vals[2],model_low=vals[3],model_high=vals[4],checkpoints=20,bootstrap_draws=1200,source_page=6))
assert len(t5)==8
tables={'REV-T1':t1,'REV-T2':t2,'REV-T3':t3,'REV-T4':t4,'REV-T5':t5}
for key,rows in tables.items():
 with (O/(key+'.csv')).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
(O/'tables.json').write_text(json.dumps(tables,ensure_ascii=False,indent=2),encoding='utf8')
receipt={'source':'Beyond_AUC_Revised.pdf','sha256':d['sha256'],'method':'Bảng 2–5 trích từ text PDF và giữ số đã in; Bảng 1 chép có kiểm đọc. Đã đối chiếu ảnh trang 2,4,5,6. Không phải tính lại từ train outputs.','rows':{k:len(v) for k,v in tables.items()},'geg_positive_CIs':sum(r['geg_low']>0 for r in t3),'pairwise_CIs_excluding_zero':sum(r['low']>0 or r['high']<0 for r in t4)}
(O/'table-extraction-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(receipt,ensure_ascii=False))
