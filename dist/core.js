(function(g){
 'use strict';
 const normalize=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
 const escape=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 function bkt({b,g:guess,s,T}){
  const vv=[b,guess,s,T];if(vv.some(x=>!Number.isFinite(x)||x<0||x>1)||guess+s>=1)return null;
  const p=guess+(1-s-guess)*b;
  const yes=p>0?b*(1-s)/p:null;
  const no=p<1?b*s/(1-p):null;
  return {p,yes,no,afterYes:yes===null?null:yes+(1-yes)*T,afterNo:no===null?null:no+(1-no)*T};
 }
 function search(index,query){
  const q=normalize(query).trim().split(/\s+/).filter(Boolean);if(!q.length)return [];
  return index.map(item=>{const title=normalize(item.title),text=normalize(item.text);if(!q.every(t=>title.includes(t)||text.includes(t)))return null;return {...item,score:q.reduce((a,t)=>a+(title.includes(t)?5:1)+(title.startsWith(t)?2:0),0)}}).filter(Boolean).sort((a,b)=>b.score-a.score);
 }
 function datasets(claim){
  const text=claim.statement+' '+claim.scope+' '+claim.evidence.map(e=>e.source_id).join(' '),out=[];
  if(/A09|A2009|ASSIST(?:ments)?\s*2009/i.test(text))out.push('ASSIST2009');
  if(/A17|A2017|ASSIST(?:ments)?\s*2017/i.test(text))out.push('ASSIST2017');
  if(/\bCS_|AUDIT_CS|CSEDM|CodeWorkout/i.test(text))out.push('CSEDM');return out;
 }
 const api={normalize,escape,bkt,search,datasets};if(typeof module!=='undefined'&&module.exports)module.exports=api;else g.BeyondCore=api;
})(globalThis);
