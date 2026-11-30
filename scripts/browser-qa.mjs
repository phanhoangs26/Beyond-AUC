import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const require=createRequire(import.meta.url);
const {chromium}=require(path.join(process.argv[2],'playwright'));
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const out=path.join(project,'qa');fs.mkdirSync(out,{recursive:true});
const data=JSON.parse(fs.readFileSync(path.join(project,'dist/content.json'),'utf8'));
const base=pathToFileURL(path.join(project,'dist/index.html')).href;
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--no-first-run','--disable-extensions','--disable-background-networking']});
const context=await browser.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:1});
const page=await context.newPage();const errors=[],failed=[],checks=[];
page.on('pageerror',err=>errors.push(err.message));
page.on('requestfailed',req=>failed.push(req.url()));
const record=(name)=>{checks.push(name);console.log('PASS '+name)};
async function go(hash){await page.goto(base+'#'+hash);await page.locator('#main').waitFor();await page.waitForFunction(()=>document.querySelector('#main').children.length>0);}
async function screenshot(name,fullPage=true){await page.waitForFunction(()=>!document.getElementById('toast').classList.contains('show'));await page.evaluate(()=>window.scrollTo(0,0));await page.screenshot({path:path.join(out,name+'.png'),fullPage});}
try{
 await go('home');assert.equal(await page.locator('.lesson-card').count(),3);await screenshot('desktop-home');record('Trang chủ có ba bài và mở trực tiếp từ file');
 await page.getByRole('button',{name:'Tìm trong thư viện',exact:true}).click();await page.getByRole('textbox',{name:'Tìm toàn thư viện'}).fill('cap nhat niem tin');assert.ok(await page.locator('.search-result').count()>0);await screenshot('desktop-search',false);await page.keyboard.press('Escape');assert.equal(await page.locator('#search-dialog').evaluate(el=>el.open),false);record('Tìm kiếm không dấu và đóng bằng Escape');
 await page.getByRole('button',{name:'Tìm trong thư viện',exact:true}).click();await page.getByRole('textbox',{name:'Tìm toàn thư viện'}).fill('train chong lan');assert.ok(await page.locator('.search-result[href*="/section-"]').count()>0);await page.locator('.search-result[href*="/section-"]').first().click();assert.match(page.url(),/section-/);record('Tìm được nội dung bên trong bài và mở đúng mục');
 await go('learn');assert.equal(await page.locator('.outline-item').count(),14);await page.locator('.outline-item summary').first().click();assert.equal(await page.locator('.outline-item[open]').count(),1);record('Lộ trình có 14 đề cương được ghi nhãn');
 let examples=0;
 for(const l of data.lessons){await go('lesson/'+l.id);assert.equal(await page.locator('.article-section').count(),l.sections.length);examples+=await page.locator('.example').count();}
 assert.equal(examples,19);record('Ba bài giữ đủ 26 phần và 19 ví dụ');
 await go('lesson/P2-L01');await page.locator('[data-complete]').first().click();assert.match(await page.locator('#progress-label').innerText(),/1\/3/);await page.reload();assert.match(await page.locator('#progress-label').innerText(),/1\/3/);await page.locator('[data-check]').first().check();await page.reload();assert.equal(await page.locator('[data-check]').first().isChecked(),true);await screenshot('desktop-lesson');record('Tiến độ bài và tự kiểm tra được lưu qua tải lại');
 await page.locator('[data-complete]').first().click();
 await go('glossary');await page.locator('[data-filter="terms"]').fill('tri thuc');assert.ok(await page.locator('.term-card').count()>0);await page.locator('[data-quick]').first().click();assert.equal(await page.locator('#detail-dialog').evaluate(el=>el.open),true);await page.getByRole('button',{name:'Đóng tra cứu'}).click();await page.locator('[data-filter="terms"]').fill('zzzzzzzz');assert.equal(await page.locator('.empty').count(),1);await page.getByRole('button',{name:'Xóa bộ lọc'}).click();assert.equal(await page.locator('.term-card').count(),74);record('Thuật ngữ: lọc không dấu, tra nhanh, trạng thái không có kết quả');
 await go('formulas');assert.equal(await page.locator('.formula-card').count(),11);await screenshot('desktop-formulas');
 let images=0;
 for(const f of data.formulas){await go('formula/'+f.id);assert.equal(await page.locator('.math-block').count(),f.formulas.length);await page.locator('.math-image img').evaluateAll(async imgs=>{await Promise.all(imgs.map(img=>{img.loading='eager';return img.decode()}))});assert.equal(await page.locator('.math-image img').evaluateAll(imgs=>imgs.filter(x=>x.naturalWidth===0).length),0);images+=f.formulas.length;}
 assert.equal(images,46);record('11 hồ sơ và 46 hình công thức đều hiển thị');
 await go('formula/CT-03');assert.match(await page.locator('#calc-output').innerText(),/0,978378/);await screenshot('desktop-formula-bkt');await page.locator('#calc-b').focus();await page.keyboard.press('End');assert.match(await page.locator('#calc-output').innerText(),/1,000000/);await page.keyboard.press('Home');assert.match(await page.locator('#calc-output').innerText(),/0,200000/);record('Ví dụ BKT tương tác cho đúng giá trị mặc định và biên');
 await go('evidence');assert.equal(await page.locator('.claim-card').count(),47);await page.locator('[data-claim-dataset]').selectOption('ASSIST2017');assert.ok(await page.locator('.claim-card').count()>0);assert.ok(await page.locator('.claim-card').count()<47);record('Bộ lọc kết luận theo dataset hoạt động');
 await go('evidence/tables');for(const id of ['A09_PRED','A17_PRED','CS_PRED']){await page.locator('[data-prediction="'+id+'"]').click();assert.equal(await page.locator('.data-table tbody tr').count(),5);assert.match(await page.locator('.data-caption').innerText(),/common_all_scored/)}await screenshot('desktop-evidence-tables');record('Ba bảng dự đoán giữ panel matched và năm mô hình');
 for(const claim of data.claims){await go('claim/'+claim.id);assert.ok((await page.locator('#main').innerText()).includes(claim.statement));assert.equal(await page.locator('.proof-box').count(),1+claim.evidence.length)}record('47 kết luận mở đủ nguồn và giới hạn');
 const withPreview=data.claims.find(x=>x.evidence.some(v=>v.preview));await go('claim/'+withPreview.id);await screenshot('desktop-proof');
 await go('sources/theory');assert.equal(await page.locator('.source-sheet').count(),14);await go('sources/limits');assert.equal(await page.locator('.gap-card').count(),12);assert.match(await page.locator('#TH-01').innerText(),/14 phiếu/);await screenshot('desktop-limits');record('Nguồn lý thuyết và giới hạn cập nhật đúng TH-01');
 await go('sources/registry');await page.locator('[data-filter="registry"]').fill('P2B');assert.equal(await page.locator('.data-table tbody tr').count(),1);await page.getByRole('link',{name:'Xem nguồn',exact:true}).click();assert.match(await page.locator('#main').innerText(),/b8e57193/);record('Chỉ mục và hash bản chuẩn truy cập được');
 await page.setViewportSize({width:390,height:844});
 for(const route of ['home','learn','glossary','formulas','formula/CT-03','lesson/P2-L03','evidence/tables','claim/'+withPreview.id,'sources/limits']){await go(route);const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);assert.equal(overflow,false,'Tràn trang trên mobile: '+route)}
 await go('home');await screenshot('mobile-home');await page.getByRole('button',{name:'Mở điều hướng'}).click();assert.equal(await page.locator('.sidebar.open').count(),1);await page.locator('.sidebar').getByRole('link',{name:'Hồ sơ công thức 11'}).click();assert.equal(await page.locator('.sidebar.open').count(),0);await screenshot('mobile-formulas');await go('formula/CT-03');await screenshot('mobile-bkt');record('Bố cục 390px không tràn; menu điện thoại đóng sau điều hướng');
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);record('Không có lỗi JavaScript hoặc tài nguyên bị lỗi');
 const report={passed:true,browser:'Chrome headless (đã cài trên máy)',mode:'file://, không cần máy chủ',viewports:['1440×1000','390×844'],checks,routeScope:{lessons:3,formulas:11,claims:47},consoleErrors:errors,failedResources:failed};fs.writeFileSync(path.join(out,'browser-verification.json'),JSON.stringify(report,null,2)+'\n');
 console.log(JSON.stringify(report,null,2));
}catch(err){await screenshot('failure').catch(()=>{});fs.writeFileSync(path.join(out,'browser-failure.json'),JSON.stringify({error:err.message,errors,failed,checks},null,2));throw err}
finally{await browser.close()}
