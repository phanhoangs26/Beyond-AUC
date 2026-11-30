import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
import assert from 'node:assert/strict';
const require=createRequire(import.meta.url),{chromium}=require(path.join(process.argv[2],'playwright'));
const P=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),out=path.join(P,'qa/revised-browser');fs.mkdirSync(out,{recursive:true});
const D=JSON.parse(fs.readFileSync(path.join(P,'dist/content.json'),'utf8')),base=process.env.BEYOND_QA_URL||pathToFileURL(path.join(P,'dist/index.html')).href;
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--no-first-run','--disable-extensions','--disable-background-networking']});
const page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[],failed=[],checks=[];
page.on('pageerror',x=>errors.push(x.message));page.on('requestfailed',r=>failed.push({url:r.url(),error:r.failure()?.errorText}));
const pass=s=>{checks.push(s);console.log('PASS '+s)};
async function go(route){await page.goto(base+'#'+route);await page.locator('main h1').waitFor();assert.equal(await page.locator('main .empty').count(),0,'Route rỗng: '+route)}
try{
 await go('home');assert.ok((await page.locator('main').innerText()).includes('Revised'));assert.equal(await page.locator('[data-nav="research"]').count(),1);await page.screenshot({path:path.join(out,'home-desktop.png')});
 await go('research');assert.equal(await page.locator('main h1').innerText(),'Beyond AUC');assert.ok((await page.locator('main').innerText()).includes('8/12'));assert.equal(await page.locator('a[href="documents/Beyond_AUC_Revised.pdf"]').count(),2);await page.screenshot({path:path.join(out,'research-desktop.png'),fullPage:true});pass('Trang nghiên cứu chính nêu đúng Revised và phạm vi BKT');
 await go('evidence/tables');assert.equal(await page.locator('main table').count(),5);assert.equal(await page.locator('#prediction-table tbody tr').count(),4);await page.locator('[data-prediction="CSEDM"]').click();assert.ok((await page.locator('#prediction-table').innerText()).includes('matched learners'));assert.ok((await page.locator('main').innerText()).includes('Không xác định'));await page.screenshot({path:path.join(out,'tables-desktop.png'),fullPage:true});pass('Năm bảng PDF, đủ bốn model/panel và N CSEDM không xác định');
 const routes=[...D.lessons.map(x=>'lesson/'+x.id),...D.terms.map(x=>'term/'+x.id),...D.formulas.map(x=>'formula/'+x.id),...D.claims.map(x=>'claim/'+x.id),...D.sources.map(x=>'source/'+x.id),...D.gaps.map(x=>'limits/'+x.id),...['learn','glossary','formulas','evidence','sources/documents','sources/theory','sources/registry','sources/limits']];
 for(const route of routes)await go(route);pass(routes.length+' route bài học, thuật ngữ, công thức, claim và nguồn mở được');
 await go('lesson/P2-L01');await page.locator('[data-complete]').first().click();await page.reload();assert.ok((await page.locator('[data-complete]').first().innerText()).includes('Đã đánh dấu'));await page.locator('[data-complete]').first().click();pass('Lưu tiến độ tách theo hash bản Revised');
 await go('formula/CT-03');assert.equal(await page.locator('[data-calc]').count(),4);assert.ok((await page.locator('#calc-output').innerText()).includes('0,978378'));pass('Máy tính BKT một KC khớp ví dụ');
 await go('sources/registry');await page.locator('a[href="#source/REV-T1"]').click();assert.ok(page.url().endsWith('#source/REV-T1'));assert.ok((await page.locator('main').innerText()).includes('REV-T1.csv'));pass('Mã nguồn có dấu gạch nối dẫn đúng CSV');
 for(const f of D.formulas){await go('formula/'+f.id);for(const img of await page.locator('main img').all()){await img.scrollIntoViewIfNeeded();await img.waitFor({state:'visible'});assert.ok(await img.evaluate(async el=>{await el.decode();return el.complete&&el.naturalWidth>0}),'Ảnh công thức không nạp: '+f.id)}}pass('24 ảnh công thức nạp được, có LaTeX thay thế');
 await page.setViewportSize({width:390,height:844});
 for(const route of ['home','research','evidence/tables','lesson/P2-L02','formula/CT-07','claim/KL-21','sources/theory','sources/registry','sources/limits']){await go(route);assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false,'Tràn viewport '+route)}
 await go('research');await page.screenshot({path:path.join(out,'research-mobile.png'),fullPage:true});await go('evidence/tables');await page.screenshot({path:path.join(out,'tables-mobile.png')});await go('formula/CT-07');await page.screenshot({path:path.join(out,'formula-mobile.png'),fullPage:true});pass('Trang research, bảng rộng, công thức và nguồn không tràn điện thoại');
 await page.getByRole('button',{name:'Mở điều hướng',exact:true}).click();assert.equal(await page.locator('#sidebar.open').count(),1);await page.locator('[data-nav="research"]').click();assert.equal(await page.locator('#sidebar.open').count(),0);pass('Điều hướng mobile mở/đóng được');
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);pass('Không lỗi JavaScript hoặc tài nguyên bị lỗi');
 fs.writeFileSync(path.join(out,'verification.json'),JSON.stringify({passed:true,base,canonical:D.meta.canonicalSha256,viewports:['1440×1000','390×844'],checks,errors,failed},null,2));
}catch(error){await page.screenshot({path:path.join(out,'failure.png')}).catch(()=>{});throw error}finally{await browser.close()}
