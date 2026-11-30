import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import {build} from './build-content.mjs';
const {dist}=build();
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.pdf':'application/pdf','.csv':'text/csv; charset=utf-8'};
const server=http.createServer((req,res)=>{
 res.setHeader('X-Content-Type-Options','nosniff');res.setHeader('Cache-Control','no-store');
 if(!['GET','HEAD'].includes(req.method)){res.writeHead(405,{Allow:'GET, HEAD'});res.end();return}
 let requested;
 try{requested=decodeURIComponent(new URL(req.url,'http://localhost').pathname)}catch{res.writeHead(400);res.end('Invalid URL');return}
 if(requested.includes('\0')||requested.includes('\\')){res.writeHead(400);res.end();return}
 const file=path.resolve(dist,'.'+(requested==='/'?'/index.html':requested));
 if(file!==dist&&!file.startsWith(dist+path.sep)){res.writeHead(403);res.end();return}
 let stat;try{stat=fs.statSync(file)}catch{res.writeHead(404,{'Content-Type':'text/plain; charset=utf-8'});res.end('Không tìm thấy tệp');return}
 if(!stat.isFile()){res.writeHead(404);res.end();return}
 res.writeHead(200,{'Content-Type':mime[path.extname(file)]||'application/octet-stream','Content-Length':stat.size});
 if(req.method==='HEAD')res.end();else fs.createReadStream(file).pipe(res);
});
let port=Number(process.env.BEYOND_AUC_PORT||4173);
server.on('error',err=>{if(err.code==='EADDRINUSE'&&port<4183){port++;server.listen(port,'127.0.0.1')}else{console.error(err.message);process.exitCode=1}});
server.on('listening',()=>console.log('Local: http://127.0.0.1:'+port+'\nMáy chủ chỉ phục vụ thư mục dist. Ctrl+C để dừng.'));
server.listen(port,'127.0.0.1');
process.on('SIGINT',()=>server.close(()=>process.exit(0)));
process.on('SIGTERM',()=>server.close(()=>process.exit(0)));
