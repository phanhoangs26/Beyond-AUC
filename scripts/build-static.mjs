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
 const manifest=JSON.parse(fs.readFileSync(path.join(project,'content-manifest.json'),'utf8'));
 manifest.version=2;manifest.counts.questions=data.questions.length;manifest.counts.generalQuestions=data.questionMeta.general;manifest.counts.criticalQuestions=data.questionMeta.critical;
 manifest.questionsSha256=crypto.createHash('sha256').update(fs.readFileSync(path.join(project,'content/questions_vi.json'))).digest('hex');
 fs.writeFileSync(path.join(project,'content-manifest.json'),JSON.stringify(manifest,null,2)+'\n');
 console.log('Standalone build: '+data.questionMeta.general+' câu nền tảng + '+data.questionMeta.critical+' phản biện; không cần thư mục phase2.');
 return {data,manifest,dist};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))buildStatic();
