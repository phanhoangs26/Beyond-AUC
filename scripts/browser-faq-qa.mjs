import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
import assert from 'node:assert/strict';
const require=createRequire(import.meta.url),{chromium}=require(path.join(process.argv[2],'playwright'));
const P=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),out=path.join(P,'qa');fs.mkdirSync(out,{recursive:true});
const D=JSON.parse(fs.readFileSync(path.join(P,'dist/content.json'),'utf8'));
const base=process.env.BEYOND_QA_URL||pathToFileURL(path.join(P,'dist/index.html')).href;
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--no-first-run','--disable-extensions','--disable-background-networking']});
const page=await browser.newPage({viewport:{width:1440,height:1000}});const errors=[],checks=[];page.on('pageerror',x=>errors.push(x.message));
async function go(route){await page.goto(base+'#'+route);await page.locator('main h1').waitFor()}
const pass=s=>{checks.push(s);console.log('PASS '+s)};
try{
 await go('qa');assert.equal(await page.locator('.qa-item').count(),60);await page.locator('.qa-item>summary').first().click();assert.equal(await page.locator('.qa-item[open]').count(),1);assert.equal(await page.locator('#HD-001 .qa-short p').count(),1);assert.equal(await page.locator('#HD-001 .qa-references[open]').count(),0);await page.screenshot({animations:'disabled',path:path.join(out,'faq-general-desktop.png'),fullPage:false});await page.locator('#HD-001 .qa-references>summary').click();assert.equal(await page.locator('#HD-001 .qa-source-links a:visible').count(),D.questions[0].source_refs.length);pass('60 câu hiểu đề tài: một trả lời trực tiếp, nguồn thu gọn nhưng mở được');
 await page.locator('[data-qa-expand]').click();assert.equal(await page.locator('.qa-item[open]').count(),60);await page.locator('[data-qa-expand]').click();assert.equal(await page.locator('.qa-item[open]').count(),0);pass('Mở và thu gọn toàn bộ câu trả lời');
 await page.locator('[data-filter="qa"]').fill('cau hoi khong ton tai zzzz');assert.equal(await page.locator('.empty').count(),1);await page.getByRole('button',{name:'Xóa bộ lọc'}).click();assert.equal(await page.locator('.qa-item').count(),60);
 await page.locator('[data-qa-group]').selectOption('Cách đánh giá');assert.equal(await page.locator('.qa-item').count(),10);await page.locator('[data-filter="qa"]').fill('brier');assert.ok(await page.locator('.qa-item').count()>0);pass('Lọc chủ đề và tìm kiếm không dấu trong câu trả lời');
 await page.locator('[data-filter="qa"]').fill('');await go('qa/critical');assert.equal(await page.locator('.qa-item').count(),10);await page.locator('.qa-item>summary').first().click();assert.equal(await page.locator('#PB-01 .qa-short p').count(),1);assert.equal(await page.locator('.qa-weakness-fields').count(),0);assert.ok((await page.locator('#PB-01 h2').innerText()).startsWith('Vì sao '));await page.screenshot({animations:'disabled',path:path.join(out,'faq-critical-desktop.png'),fullPage:false});pass('10 câu Vì sao: trả lời ngắn, bỏ các mục phân tích dài');
 for(const q of D.questions){await go('question/'+q.id);assert.equal(await page.locator('main h1').innerText(),q.question);assert.equal(await page.locator('.qa-short p').count(),1);assert.equal(await page.locator('.qa-short p').innerText(),q.short_answer);assert.equal(await page.locator('.qa-answer>h3,.qa-weakness-fields,.qa-related').count(),0);assert.equal(await page.locator('.qa-source-links a').count(),q.source_refs.length);assert.equal(await page.locator('.qa-references[open]').count(),0);if(q.kind==='critical')assert.ok(q.question.startsWith('Vì sao '));}
 pass('70 liên kết riêng chỉ hiện một trả lời, giữ đúng nguồn Revised');
 await go('question/PB-03');await page.getByRole('link',{name:'Câu tiếp theo',exact:true}).click();assert.ok(page.url().endsWith('#question/PB-04'));await page.getByRole('link',{name:'Câu trước',exact:true}).click();assert.ok(page.url().endsWith('#question/PB-03'));pass('Điều hướng câu trước và sau');
 await page.getByRole('button',{name:'Tìm trong thư viện',exact:true}).click();await page.getByRole('textbox',{name:'Tìm toàn thư viện'}).fill('PB-01');await page.locator('.search-result[href="#question/PB-01"]').click();assert.ok(page.url().endsWith('#question/PB-01'));pass('Tìm toàn thư viện dẫn đến câu phản biện');
 await page.setViewportSize({width:390,height:844});
 for(const route of ['qa','qa/critical','question/HD-031','question/PB-01']){await go(route);assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false,'Tràn trang '+route)}
 await go('question/PB-01');await page.screenshot({animations:'disabled',path:path.join(out,'faq-critical-mobile.png'),fullPage:true});await go('qa');await page.locator('.qa-item>summary').first().click();await page.screenshot({animations:'disabled',path:path.join(out,'faq-list-mobile.png'),fullPage:false});pass('Danh sách và câu trả lời không tràn trên điện thoại');
 assert.deepEqual(errors,[]);pass('Không có lỗi JavaScript');
 fs.writeFileSync(path.join(out,'faq-browser-verification.json'),JSON.stringify({passed:true,mode:base,questions:70,general:60,critical:10,viewports:['1440×1000','390×844'],checks,errors},null,2));
}catch(error){await page.screenshot({animations:'disabled',path:path.join(out,'faq-failure.png'),fullPage:false}).catch(()=>{});throw error}
finally{await browser.close()}
