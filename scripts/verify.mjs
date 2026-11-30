import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {project} from './build-content.mjs';
import {attachQuestions} from './questions.mjs';
const root=path.resolve(project,'..'),dist=path.join(project,'dist');
const D=JSON.parse(fs.readFileSync(path.join(dist,'content.json'),'utf8'));
const M=JSON.parse(fs.readFileSync(path.join(project,'content-manifest.json'),'utf8'));
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
let checks=0,sourceInputsVerified=0;const check=(ok,message)=>{checks++;if(!ok)throw Error(message)};
const sets={terms:new Set(D.terms.map(x=>x.id)),formulas:new Set(D.formulas.map(x=>x.id)),claims:new Set(D.claims.map(x=>x.id)),sources:new Set(D.sources.map(x=>x.id))};
for(const x of M.inputs)if(fs.existsSync(path.join(root,x.path))){check(hash(path.join(root,x.path))===x.sha256,'Nguồn thay đổi: '+x.path);sourceInputsVerified++}
for(const x of D.documents)check(hash(path.join(dist,x.href))===x.sha256,'PDF không khớp: '+x.href);
check(hash(path.join(dist,'documents/ICIIT2027_BeyondAUC.pdf'))===M.canonicalSha256,'PDF chuẩn thay đổi');
check(D.lessons.length===3&&D.terms.length===74&&D.formulas.length===11&&D.claims.length===47&&D.gaps.length===12&&D.theory.length===14,'Độ phủ nội dung không khớp');
check(D.gaps.find(x=>x.id==='TH-01').state.includes('14 phiếu'),'Trạng thái TH-01 chưa cập nhật');
let imageCount=0,proofTables=0;
for(const f of D.formulas){for(const q of f.formulas){imageCount++;check(fs.existsSync(path.join(dist,q.image)),'Thiếu ảnh '+q.image);const original=path.join(root,'phase2/_work/formula_assets',path.basename(q.image));if(fs.existsSync(original))check(hash(path.join(dist,q.image))===hash(original),'Ảnh công thức bị đổi')}
 for(const r of f.source_refs)check(sets.sources.has(r.source_id),'Nguồn công thức không hợp lệ: '+r.source_id)}
check(imageCount===46,'Thiếu biểu thức');
for(const l of D.lessons){check(l.schema_version===3&&l.canonical_sha256===M.canonicalSha256,'Bài học chưa đúng bản chuẩn');
 for(const sec of l.sections){for(const [key,setName] of [['term_ids','terms'],['formula_ids','formulas'],['claim_ids','claims']])for(const id of sec[key]||[])check(sets[setName].has(id),'Liên kết hỏng: '+id);
  for(const q of sec.equations||[]){const f=D.formulas.find(f=>f.id===q.formula_id);check(f?.formulas[q.expression_index]?.latex===q.latex,'Biểu thức bài học lệch hồ sơ CT')}
  for(const ref of sec.source_refs||[])check(sets.sources.has(ref.source_id),'Nguồn bài học bị thiếu');
  for(const ex of sec.examples||[])check(ex.steps.length>0&&Boolean(ex.kind),'Ví dụ thiếu phạm vi hoặc bước tính');
 }}
for(const c of D.claims)for(const ref of c.evidence){check(sets.sources.has(ref.source_id),'Kết luận thiếu nguồn');if(ref.preview){proofTables++;check(ref.preview.totalRows>0&&ref.preview.rows.length>0,'Preview bằng chứng rỗng');check(ref.preview.rows.every(r=>r.length===ref.preview.headers.length),'Cột bằng chứng lệch')}}
for(const [id,rows] of Object.entries(D.tables)){const selected=rows.filter(r=>r.panel==='common_all_scored');check(selected.length===5,'Panel nguồn không đủ năm mô hình '+id);check(selected.every(r=>Number.isFinite(+r.auc_mean)),'Metric không phải số')}
check(!JSON.stringify(D).includes('"student_id":'),'Đã đưa dữ liệu từng học viên vào bundle');
const validated=attachQuestions({...D},project);
check(validated.questionMeta.general>=60&&validated.questionMeta.critical>=10,'Thiếu 60 câu và 10 phản biện riêng');
check(JSON.stringify(validated.questions)===JSON.stringify(D.questions),'Hỏi đáp trong dist không khớp bản biên tập');
check(hash(path.join(project,'content/questions_vi.json'))===M.questionsSha256,'Hash hỏi đáp không khớp');
check(new Set(D.questions.map(q=>q.question)).size===D.questions.length,'Trùng nguyên câu hỏi');
for(const q of D.questions){check(q.source_refs.every(ref=>D.claims.find(c=>c.id===ref.claim_id)?.paper_locator===ref.locator),'Định vị nguồn hỏi đáp bị sai');check(q.answer.join(' ').length>180,'Câu trả lời chưa có giải thích: '+q.id)}
const sealed=JSON.parse(fs.readFileSync(path.join(project,'content/assets-sha256.json'),'utf8'));
for(const [file,expected] of Object.entries(sealed.files))check(hash(path.join(dist,file))===expected,'Asset khác bản đã khóa: '+file);
const report={passed:true,checks,formulaImages:imageCount,evidenceTablePreviews:proofTables,counts:M.counts,sourceInputsVerified,sourceInputReceipts:M.inputs.length,canonicalUnchanged:true,individualLearnerDataIncluded:false,scope:'Kiểm đóng gói và truy nguồn nội dung; khi thiếu kho phase2 chỉ kiểm snapshot/assets đã khóa, không nhận vừa kiểm lại nguồn gốc hoặc chạy lại train/rollout/bootstrap.'};
fs.writeFileSync(path.join(project,'verification.json'),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report,null,2));
