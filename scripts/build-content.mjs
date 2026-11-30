import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {attachQuestions} from './questions.mjs';
import {buildStatic} from './build-static.mjs';
import {sealAssets} from './seal-assets.mjs';

const here=path.dirname(fileURLToPath(import.meta.url));
export const project=path.resolve(here,'..');
const root=path.resolve(project,'..'), phase=path.join(root,'phase2'), dist=path.join(project,'dist');
const load=rel=>JSON.parse(fs.readFileSync(path.join(phase,rel),'utf8'));
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const canonical='b8e57193bd76a4fbd4a897ffcb49c643d1becd43eb3cd3a06c873d5b7cfda25f';
const receipts=[];
function capture(rel){const full=path.join(phase,rel);receipts.push({path:'phase2/'+rel,sha256:sha(full)});return load(rel)}
function csv(text){
 const rows=[];let row=[],cell='',quoted=false;
 for(let i=0;i<text.length;i++){
  const c=text[i];
  if(c==='"'){if(quoted&&text[i+1]==='"'){cell+='"';i++}else quoted=!quoted}
  else if(c===','&&!quoted){row.push(cell);cell=''}
  else if((c==='\n'||c==='\r')&&!quoted){if(c==='\r'&&text[i+1]==='\n')i++;row.push(cell);if(row.some(x=>x!==''))rows.push(row);row=[];cell=''}
  else cell+=c;
 }
 if(cell||row.length){row.push(cell);rows.push(row)}
 const headers=rows.shift()?.map(x=>x.replace(/^\uFEFF/,''))||[];
 return rows.map(values=>Object.fromEntries(headers.map((key,i)=>[key,values[i]??''])));
}
function copy(from,to){fs.mkdirSync(path.dirname(to),{recursive:true});fs.copyFileSync(from,to)}
export function build(){
 if(!fs.existsSync(path.join(phase,'lessons/01_Bai_toan_va_dong_gop.json')))return buildStatic();
 if(sha(path.join(root,'ICIIT2027_BeyondAUC.pdf'))!==canonical)throw Error('Bản chuẩn đã thay đổi; cần đối chiếu nội dung trước khi build.');
 receipts.length=0;fs.mkdirSync(dist,{recursive:true});
 const names=['01_Bai_toan_va_dong_gop','02_GEG_va_nen_tang_toan','03_Doc_ket_qua_BKT_IRT'];
 const lessons=names.map(n=>capture('lessons/'+n+'.json'));
 const glossary=capture('knowledge_base/glossary_vi.json'), formulas=capture('knowledge_base/formula_profiles_vi.json');
 const claims=capture('knowledge_plan/claim_evidence.json'), baselineGaps=capture('knowledge_plan/evidence_gaps.json');
 const sources=capture('knowledge_base/source_registry.json'), outline=capture('knowledge_plan/curriculum_outline.json');
 const theory=capture('theory_audit/source_audit_vi.json'), addendum=capture('lessons/theory_source_addendum.json');
 const readiness=capture('theory_audit/web_readiness_vi.json');
 for(const expected of readiness.available_now){const full=path.join(root,expected.path);if(sha(full)!==expected.sha256)throw Error('Nguồn thay đổi: '+expected.path)}
 const gaps=baselineGaps.gaps.map(g=>g.id==='TH-01'?{...g,state:theory.gap_delta.state,evidence:theory.gap_delta.evidence,action:theory.gap_delta.remaining.join(' '),gate:theory.gap_delta.first_web_gate,updated:'30/11/2026'}:g);
 for(const f of formulas.profiles){f.formulas.forEach((q,i)=>{q.image='assets/formulas/'+f.id+'_'+(i+1)+'.png';const source=path.join(phase,'_work/formula_assets',f.id+'_'+(i+1)+'.png');q.displayWidth=Math.round(fs.readFileSync(source).readUInt32BE(16)*.55);copy(source,path.join(dist,q.image))});
  f.source_crops=f.source_crops.map(c=>{const name=typeof c==='string'?c:(c.key||c.file||c.id);return c});}
 for(const file of fs.readdirSync(path.join(phase,'_work/formula_assets')).filter(x=>/^P(?:0|2B)_.*\.png$/.test(x)))copy(path.join(phase,'_work/formula_assets',file),path.join(dist,'assets/formulas',file));
 const docs=[['P2B','Bản nghiên cứu chuẩn','ICIIT2027_BeyondAUC.pdf',path.join(root,'ICIIT2027_BeyondAUC.pdf')],
 ['DOC-LESSONS','Ba bài học mẫu','Ba_bai_hoc_mau_Phase_2.pdf'],['DOC-GLOSSARY','Bảng thuật ngữ','Bang_thuat_ngu_Phase_2.pdf'],['DOC-FORMULAS','Hồ sơ công thức','Ho_so_11_nhom_cong_thuc_Phase_2.pdf'],['DOC-CLAIMS','Kết luận và bằng chứng','Bang_ket_luan_bang_chung_Phase_2.pdf'],['DOC-OUTLINE','Đề cương chi tiết','De_cuong_chi_tiet_Phase_2.pdf'],['DOC-THEORY','Thẩm định nguồn lý thuyết','Tham_dinh_nguon_ly_thuyet_va_chuyen_web_Phase_2.pdf']].map(([id,title,file,from])=>{
  from??=path.join(phase,'output/pdf',file);const href='documents/'+file;copy(from,path.join(dist,href));return {id,title,href,sha256:sha(from)};
 });
 const safeCSVs=['A09_PRED','A17_PRED','CS_PRED'];
 const tables={};
 for(const id of safeCSVs){const s=sources.find(s=>s.id===id),p=path.join(root,s.path);if(sha(p)!==s.sha256)throw Error('Bảng nguồn đổi: '+id);const data=csv(fs.readFileSync(p,'utf8'));
  if(Object.keys(data[0]).some(k=>/^(student_id|user_id|learner_id)$/i.test(k)))throw Error('Không đóng gói bảng từng học viên');
  tables[id]=data;copy(p,path.join(dist,'documents',id+'.csv'));s.download='documents/'+id+'.csv';}
 for(const s of sources){if(s.id==='P2B')s.download='documents/ICIIT2027_BeyondAUC.pdf'}
 const parsed=new Map();
 for(const c of claims.claims)for(const e of c.evidence){
  const s=sources.find(x=>x.id===e.source_id);if(!s)throw Error('Thiếu nguồn '+e.source_id);
  if(!s.path.endsWith('.csv'))continue;
  if(!parsed.has(s.id)){
   const file=path.join(root,s.path);if(sha(file)!==s.sha256)throw Error('Nguồn bằng chứng đổi: '+s.id);
   const rows=csv(fs.readFileSync(file,'utf8'));
   if(rows[0]&&Object.keys(rows[0]).some(k=>/^(student_id|user_id|learner_id|prediction|label)$/i.test(k)))throw Error('Nguồn không phải bảng tổng hợp: '+s.id);
   parsed.set(s.id,rows);
  }
  const rows=parsed.get(s.id),filters=e.filters||{};
  const match=(actual,expected)=>Array.isArray(expected)?expected.some(v=>match(actual,v)):String(actual??'').trim()===String(expected).trim();
  const selected=rows.filter(row=>Object.entries(filters).every(([k,v])=>match(row[k],v)));
  const headers=e.columns?.length?e.columns:Object.keys(rows[0]||{}).slice(0,8);
  if(!selected.length)throw Error('Không tìm được hàng cho '+c.id+' / '+s.id+' '+JSON.stringify(filters));
  if(headers.some(h=>!(h in selected[0])))throw Error('Không tìm được cột '+c.id+' / '+s.id);
  e.preview={headers,rows:selected.slice(0,6).map(r=>headers.map(h=>r[h])),totalRows:selected.length};
 }
 const data={meta:{title:'Beyond AUC',language:'vi',contentVersion:'Phase 2 · bản bài học 3',canonicalSha256:canonical,updated:'30/11/2026'},lessons,terms:glossary.terms,formulas:formulas.profiles,claims:claims.claims,verificationLegend:claims.verification_legend,gaps,sources,outline:outline.lessons,theory:theory.source_sheets,bibliography:theory.bibliography_register,theoryCounts:theory.counts,addendum,documents:docs,tables};
 fs.mkdirSync(path.join(project,'content'),{recursive:true});
 fs.writeFileSync(path.join(project,'content/research-snapshot.json'),JSON.stringify(data));
 attachQuestions(data,project);
 fs.copyFileSync(path.join(project,'content/questions_vi.json'),path.join(dist,'documents/Hoi_dap_Beyond_AUC_vi.json'));
 const content=JSON.stringify(data);
 fs.writeFileSync(path.join(dist,'content.js'),'/* Nội dung nguồn đã khóa; không chỉnh trực tiếp file sinh tự động. */\nwindow.BEYOND_DATA='+content.replaceAll('<','\\u003c')+';\n');
 fs.writeFileSync(path.join(dist,'content.json'),content);
 for(const file of ['index.html','app.js','core.js','styles.css','questions.css','favicon.svg'])copy(path.join(project,'src',file),path.join(dist,file));
 const manifest={version:2,canonicalSha256:canonical,inputs:receipts,counts:{lessons:lessons.length,terms:glossary.terms.length,profiles:formulas.profiles.length,expressions:formulas.profiles.reduce((a,f)=>a+f.formulas.length,0),examples:formulas.profiles.reduce((a,f)=>a+f.examples.length,0),claims:claims.claims.length,gaps:gaps.length,sourceRecords:sources.length,theory:theory.source_sheets.length,outline:outline.lessons.length,questions:data.questions.length,generalQuestions:data.questionMeta.general,criticalQuestions:data.questionMeta.critical},questionsSha256:sha(path.join(project,'content/questions_vi.json')),individualLearnerDataIncluded:false,originalFilesChanged:false};
 fs.writeFileSync(path.join(project,'content-manifest.json'),JSON.stringify(manifest,null,2)+'\n');
 sealAssets(project);
 console.log('Đã tạo thư viện tại '+dist+' | '+lessons.length+' bài, '+glossary.terms.length+' thuật ngữ, '+formulas.profiles.length+' nhóm công thức.');
 return {data,manifest,dist};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))build();
