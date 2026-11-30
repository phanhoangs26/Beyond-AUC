import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
export function sealAssets(project){
 const dist=path.join(project,'dist'),files={};
 for(const dir of ['assets/formulas','assets/research','documents'])for(const file of fs.readdirSync(path.join(dist,dir))){
  const full=path.join(dist,dir,file);if(!fs.statSync(full).isFile()||file==='Hoi_dap_Beyond_AUC_vi.json')continue;
  files[dir+'/'+file]=crypto.createHash('sha256').update(fs.readFileSync(full)).digest('hex');
 }
 fs.writeFileSync(path.join(project,'content/assets-sha256.json'),JSON.stringify({algorithm:'SHA-256',files},null,2)+'\n');
}
