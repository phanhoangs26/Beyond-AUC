// Standalone build for GitHub clones / Vercel. No dependency on the local research directory.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {attachQuestions} from './questions.mjs';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export function buildStatic(){
 const dist=path.join(project,'dist');fs.mkdirSync(dist,{recursive:true});
 const data=attachQuestions(JSON.parse(fs.readFileSync(path.join(project,'content/research-snapshot.json'),'utf8')),project);
 for(const file of ['index.html','app.js','core.js','styles.css','questions.css','favicon.svg'])fs.copyFileSync(path.join(project,'src',file),path.join(dist,file));
 const serialized=JSON.stringify(data);
 fs.writeFileSync(path.join(dist,'content.json'),serialized);
 fs.writeFileSync(path.join(dist,'content.js'),'window.BEYOND_DATA='+serialized.replaceAll('<','\\u003c')+';\n');
 fs.copyFileSync(path.join(project,'content/questions_vi.json'),path.join(dist,'documents/Hoi_dap_Beyond_AUC_vi.json'));
 const manifest={version:6,canonicalFile:data.meta.canonicalFile,canonicalSha256:data.meta.canonicalSha256,contentVersion:data.meta.contentVersion,updated:data.meta.updated,scope:data.meta.evidenceScope,questionSource:data.questionMeta.source,counts:{lessons:data.lessons.length,sections:data.lessons.reduce((n,l)=>n+l.sections.length,0),lessonExamples:data.lessons.reduce((n,l)=>n+l.sections.reduce((m,s)=>m+s.examples.length,0),0),terms:data.terms.length,formulaGroups:data.formulas.length,formulaImages:data.formulas.reduce((n,f)=>n+f.formulas.length,0),formulaExamples:data.formulas.reduce((n,f)=>n+f.examples.length,0),claims:data.claims.length,gaps:data.gaps.length,sources:data.sources.length,references:data.theory.length,questions:data.questions.length,slideQuestions:data.questionMeta.slide,generalQuestions:data.questionMeta.general,criticalQuestions:data.questionMeta.critical},inputs:data.sources.map(s=>({id:s.id,path:s.download,sha256:s.sha256}))};
 manifest.questionsSha256=crypto.createHash('sha256').update(fs.readFileSync(path.join(project,'content/questions_vi.json'))).digest('hex');
 fs.writeFileSync(path.join(project,'content-manifest.json'),JSON.stringify(manifest,null,2)+'\n');
 console.log('Build: '+data.questionMeta.total+' câu từ '+data.questionMeta.source.filename+'; '+data.questionMeta.slide+' theo slide, '+data.questionMeta.general+' tổng quát, '+data.questionMeta.critical+' phản biện.');
 return {data,manifest,dist};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))buildStatic();
