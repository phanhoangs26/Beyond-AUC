import fs from 'node:fs';
import path from 'node:path';
export function attachQuestions(data,project){
 const catalog=JSON.parse(fs.readFileSync(path.join(project,'content/questions_vi.json'),'utf8'));
 if(catalog.canonical_sha256!==data.meta.canonicalSha256)throw Error('Hỏi đáp không cùng bản chuẩn');
 const sets={claim_ids:new Set(data.claims.map(x=>x.id)),formula_ids:new Set(data.formulas.map(x=>x.id)),term_ids:new Set(data.terms.map(x=>x.id)),gap_ids:new Set(data.gaps.map(x=>x.id)),lesson_ids:new Set(data.lessons.map(x=>x.id))};
 const seen=new Set();
 for(const q of catalog.questions){
  if(seen.has(q.id)||!q.question||!q.short_answer||!q.answer?.length||!q.claim_ids.length)throw Error('Câu hỏi thiếu nội dung hoặc trùng mã: '+q.id);seen.add(q.id);
  for(const [field,ids] of Object.entries(sets))for(const id of q[field]||[])if(!ids.has(id))throw Error('Liên kết hỏi đáp hỏng: '+q.id+' / '+id);
  for(const ref of q.source_refs)if(ref.source_id!==data.meta.canonicalSourceId||!ref.paper_pages.length||ref.paper_pages.some(p=>p<1||p>data.meta.paperPages))throw Error('Câu hỏi thiếu định vị nguồn: '+q.id);
  if(q.kind==='critical')for(const field of ['why_it_matters','current_evidence','missing_evidence','proposed_next_step'])if(!q[field])throw Error('Phản biện thiếu trường '+field+': '+q.id);
 }
 const general=catalog.questions.filter(q=>q.kind==='general').length,critical=catalog.questions.filter(q=>q.kind==='critical').length;
 if(general<60||critical<10)throw Error('Cần ít nhất 60 câu nền tảng và 10 phản biện riêng');
 data.questions=catalog.questions;data.questionMeta={general,critical,total:catalog.questions.length,priorityNote:catalog.critical_priority_note};
 return data;
}
