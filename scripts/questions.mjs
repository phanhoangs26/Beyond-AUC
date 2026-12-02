import fs from 'node:fs';
import path from 'node:path';

export function attachQuestions(data,project){
 const catalog=JSON.parse(fs.readFileSync(path.join(project,'content/questions_vi.json'),'utf8'));
 const original=JSON.parse(fs.readFileSync(path.join(project,'content/defense/source.json'),'utf8'));
 const receipt=JSON.parse(fs.readFileSync(path.join(project,'content/defense/import-receipt.json'),'utf8'));
 if(catalog.source?.id!=='ALGOVENTURE-HTML'||catalog.source.sha256!==original.source.sha256||catalog.source.sha256!==receipt.source_sha256)throw Error('Nguồn bộ hỏi đáp không khớp');
 const input=new Map(original.questions.map(q=>[q.id,q])),seen=new Set(),represented=new Set();
 const counts={slide:0,general:0,critical:0};
 for(const q of catalog.questions){
  if(seen.has(q.id)||!/^AV-\d{3}$/.test(q.id)||!q.question||!q.short_answer||q.answer?.length!==1||q.answer[0]!==q.short_answer)throw Error('Câu hỏi thiếu/trùng nội dung: '+q.id);
  seen.add(q.id);
  if(!Object.hasOwn(counts,q.kind))throw Error('Nhóm không hợp lệ: '+q.id);counts[q.kind]++;
  if(!q.source_refs?.length||!q.origins?.length)throw Error('Câu hỏi thiếu nguồn: '+q.id);
  for(const ref of q.source_refs){if(!ref.source_id||!ref.locator||!ref.title)throw Error('Thiếu định vị nguồn: '+q.id);if(ref.href&&!/^https:\/\//.test(ref.href))throw Error('Đường dẫn nguồn không an toàn: '+q.id)}
  for(const origin of q.origins){
   const src=input.get(origin.question_id);
   if(!src||represented.has(src.id))throw Error('Thiếu hoặc gán trùng câu nguồn: '+q.id);
   represented.add(src.id);
   if(q.question!==src.vi[0].trim()||q.answer[0]!==src.vi[1].trim()||q.context!==(src.context?.vi||'').trim())throw Error('Nội dung tiếng Việt lệch bộ chuẩn: '+q.id);
   if(q.english?.question!==src.en[0].trim()||q.english?.answer?.[0]!==src.en[1].trim()||q.english?.context!==(src.context?.en||'').trim())throw Error('Nội dung tiếng Anh lệch bộ chuẩn: '+q.id);
   if(origin.source_label!==src.source||origin.slide!==(src.slide??null))throw Error('Nguồn/slide lệch: '+q.id);
  }
 }
 if(represented.size!==input.size||catalog.questions.length!==receipt.imported_questions||JSON.stringify(counts)!==JSON.stringify(catalog.counts))throw Error('Mất câu hỏi hoặc sai số lượng sau hợp nhất');
 if(JSON.stringify(catalog.slides)!==JSON.stringify(original.slides))throw Error('Mất tiêu đề/bối cảnh slide gốc');
 data.questions=catalog.questions;
 data.questionMeta={...counts,total:catalog.questions.length,languages:catalog.languages,answerStyle:catalog.answer_style,source:catalog.source,deckNumberingNote:catalog.deck.numbering_note};
 data.qaSlides=catalog.slides;data.qaChapters=catalog.chapters;data.qaReports=catalog.reports;data.qaDeck=catalog.deck;
 return data;
}
