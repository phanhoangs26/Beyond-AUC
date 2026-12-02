import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {project} from './build-content.mjs';
import {attachQuestions} from './questions.mjs';
const dist=path.join(project,'dist'),D=JSON.parse(fs.readFileSync(path.join(dist,'content.json'),'utf8')),M=JSON.parse(fs.readFileSync(path.join(project,'content-manifest.json'),'utf8'));
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
let checks=0;const check=(ok,message)=>{checks++;if(!ok)throw Error(message)};
check(D.meta.canonicalFile==='Beyond_AUC_Revised.pdf'&&D.meta.paperPages===8,'Sai bản nghiên cứu chính');
check(D.meta.canonicalSha256==='1a6c55ba7b8946cdf8ddce58631476167b1af296972d26d461275fd162657784','Sai hash Revised');
check(M.canonicalSha256===D.meta.canonicalSha256,'Manifest lệch nguồn chính');
check(D.lessons.length===3&&D.formulas.length===11,'Thiếu bài học/hồ sơ');
const sets=Object.fromEntries(['terms','formulas','claims','sources','gaps'].map(k=>[k,new Set(D[k].map(x=>x.id))]));
for(const k of Object.keys(sets))check(sets[k].size===D[k].length,'Trùng mã '+k);
for(const input of M.inputs)check(hash(path.join(dist,input.path))===input.sha256,'Nguồn khác bản đã kiểm: '+input.id);
for(const d of D.documents)check(d.id==='REV'&&hash(path.join(dist,d.href))===d.sha256,'Tài liệu khác bản chuẩn');
for(const s of D.sources)check(s.id==='REV'||/^REV-T[1-5]$/.test(s.id),'Nguồn lịch sử lọt vào bản hiện hành');
const validateRefs=refs=>{for(const r of refs||[])check(sets.sources.has(r.source_id)&&Boolean(r.locator),'Nguồn/định vị bị thiếu')};
let images=0,examples=0;
for(const f of D.formulas){validateRefs(f.source_refs);check(f.examples.length>0&&f.assumptions_limits.length>0,'Hồ sơ thiếu ví dụ/giới hạn');for(const q of f.formulas){images++;check(fs.existsSync(path.join(dist,q.image))&&q.origin&&q.plain,'Biểu thức thiếu ảnh/nguồn/giải thích')}for(const id of f.claim_ids)check(sets.claims.has(id),'Liên kết CT→KL hỏng')}
for(const l of D.lessons){check(l.schema_version===4&&l.canonical_sha256===M.canonicalSha256,'Bài học lệch phiên bản');for(const s of l.sections){validateRefs(s.source_refs);for(const [key,set] of [['term_ids','terms'],['formula_ids','formulas'],['claim_ids','claims']])for(const id of s[key]||[])check(sets[set].has(id),'Liên kết bài học hỏng: '+id);for(const ex of s.examples){examples++;check(ex.kind&&ex.steps.length>=3,'Ví dụ thiếu nhãn hoặc bước tính')}}}
for(const c of D.claims){check(c.paper_pages.every(p=>p>=1&&p<=8)&&Boolean(c.limitation),'Claim thiếu phạm vi/giới hạn');validateRefs(c.evidence);for(const g of c.gap_ids)check(sets.gaps.has(g),'Liên kết KL→TH hỏng')}
// Kiểm toàn bộ hàng CSV đóng gói khớp số đã chép từ PDF, không tính lại nghiên cứu.
for(const [id,rows] of Object.entries(D.tables)){
 const lines=fs.readFileSync(path.join(dist,'documents',id+'.csv'),'utf8').trim().split(/\r?\n/),headers=lines.shift().split(',');
 check(lines.length===rows.length,'Số hàng CSV lệch '+id);
 rows.forEach((r,i)=>{const vals=lines[i].split(',');for(const [j,k] of headers.entries())check(typeof r[k]==='number'?Number(vals[j])===r[k]:vals[j]===(r[k]===null?'':String(r[k])),'CSV lệch '+id+' / '+i+' / '+k)});
}
check(D.tables['REV-T3'].filter(r=>r.geg_low>0).length===8,'Sai 8/12 GEG CI dương');
check(D.tables['REV-T3'].filter(r=>r.tc_low>0).length===1,'Sai số TC CI dương');
check(D.tables['REV-T3'].filter(r=>r.dataset==='CSEDM').every(r=>r.normalized===null),'N CSEDM phải không xác định');
check(D.tables['REV-T4'].filter(r=>r.low>0||r.high<0).length===4,'Sai contrast CI loại 0');
check(D.tables['REV-T4'].filter(r=>r.low>0||r.high<0).every(r=>r.dataset==='ASSIST2009'),'Gắn sai dataset contrast');
check(D.tables['REV-T5'].length===8&&!D.tables['REV-T5'].some(r=>r.dataset==='CSEDM'),'Sai phạm vi tương quan');
check(D.theory.length===15&&D.theory.every(s=>s.pdf_pages===null),'Phiếu tham khảo nhận quá phạm vi đọc');
const validated=attachQuestions({...D},project);
check(validated.questionMeta.total===119&&validated.questionMeta.slide===89&&validated.questionMeta.general===12&&validated.questionMeta.critical===18,'Thiếu nhóm câu hỏi của bộ HTML chuẩn');
check(JSON.stringify(validated.questions)===JSON.stringify(D.questions),'Hỏi đáp dist khác bản biên tập');
check(new Set(D.questions.map(q=>q.question)).size===D.questions.length,'Trùng câu hỏi');
check(hash(path.join(project,'content/questions_vi.json'))===M.questionsSha256,'Sai hash hỏi đáp');
check(D.questionMeta.source.sha256===M.questionSource.sha256,'Sai nguồn câu hỏi trong manifest');
for(const q of D.questions)check(q.source_refs.some(r=>r.source_id==='ALGOVENTURE-HTML')&&q.english.question&&q.english.answer.length===1,'Q&A thiếu nguồn hoặc bản tiếng Anh');
const researchOnly={...D};for(const field of ['questions','questionMeta','qaSlides','qaChapters','qaReports','qaDeck'])delete researchOnly[field];
for(const forbidden of ['P2B','A09_PRED','A17_IRT','common_all_scored','b8e57193bd76a4fbd4a897ffcb49c643d1becd43eb3cd3a06c873d5b7cfda25f'])check(!JSON.stringify(researchOnly).includes(forbidden),'Nội dung cũ lọt vào phần nghiên cứu Revised: '+forbidden);
check(!JSON.stringify(D).includes('"student_id":'),'Có dữ liệu định danh learner');
const sealed=JSON.parse(fs.readFileSync(path.join(project,'content/assets-sha256.json'),'utf8'));
for(const [file,expected] of Object.entries(sealed.files))check(hash(path.join(dist,file))===expected,'Asset khác bản đã khóa: '+file);
for(const file of fs.readdirSync(path.join(dist,'documents')))check(file==='Beyond_AUC_Revised.pdf'||file==='Hoi_dap_Beyond_AUC_vi.json'||/^REV-T[1-5]\.csv$/.test(file),'Tài liệu cũ còn xuất bản: '+file);
const report={passed:true,checks,canonicalFile:D.meta.canonicalFile,canonicalSha256:M.canonicalSha256,questionSource:D.questionMeta.source,formulaImages:images,lessonExamples:examples,counts:M.counts,scope:'Kiểm đóng gói phần nghiên cứu theo PDF Revised và đối chiếu đủ câu hỏi/đáp án Việt–Anh/bối cảnh với bộ HTML chuẩn; chưa chạy lại thí nghiệm hoặc xác minh mọi kết luận trong Report/slide.'};
fs.writeFileSync(path.join(project,'verification.json'),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report,null,2));
