const {test}=require('node:test');
const assert=require('node:assert/strict');
const C=require('../src/core.js');
test('Ví dụ BKT: hai nhánh đúng/sai dùng cùng prior và chuyển học đúng',()=>{
 const r=C.bkt({b:.8,g:.1,s:.1,T:.2});
 assert.ok(Math.abs(r.p-.74)<1e-12);
 assert.ok(Math.abs(r.afterYes-.9783783783783784)<1e-12);
 assert.ok(Math.abs(r.afterNo-.4461538461538462)<1e-12);
});
test('Nhánh đáp án bất khả thi được hiển thị không xác định, không NaN',()=>{
 const r=C.bkt({b:0,g:0,s:.1,T:.2});assert.equal(r.yes,null);assert.equal(r.afterYes,null);assert.equal(r.afterNo,.2);
 assert.equal(C.bkt({b:.8,g:.6,s:.6,T:.2}),null);
});
test('Tìm tiếng Việt không dấu, nhiều từ; ưu tiên tiêu đề',()=>{
 const rows=[{title:'CT-03 · Cập nhật niềm tin',text:'BKT Bayes'},{title:'BKT',text:'Ví dụ niềm tin cập nhật'}];
 const found=C.search(rows,'cap nhat niem tin');assert.equal(found.length,2);assert.equal(found[0].title,rows[0].title);
 assert.equal(C.search(rows,'khong ton tai').length,0);
});
test('Bộ lọc dataset không gán CSEDM cho một nguồn toán',()=>{
 assert.deepEqual(C.datasets({statement:'Kết quả toán',scope:'Panel matched',evidence:[{source_id:'A17_PRED'}]}),['ASSIST2017']);
 assert.deepEqual(C.datasets({statement:'CSEDM bổ sung',scope:'',evidence:[{source_id:'CS_BASE'}]}),['CSEDM']);
});
test('Văn bản nguồn được escape trước khi đưa vào HTML',()=>{
 assert.equal(C.escape('<img src=x onerror="x">'), '&lt;img src=x onerror=&quot;x&quot;&gt;');
 assert.equal(C.escape('a & b'), 'a &amp; b');
});
