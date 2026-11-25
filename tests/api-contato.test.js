const assert = require('node:assert');
const handler = require('../api/contato.js');
function mkRes(){ const r={code:0,headers:{},body:null}; r.setHeader=(k,v)=>{r.headers[k]=v}; r.status=(c)=>{r.code=c;return r}; r.json=(b)=>{r.body=b;return r}; return r; }
const base={method:'POST',headers:{host:'cfsjtech.vercel.app',origin:'https://cfsjtech.vercel.app','x-forwarded-for':'1.1.1.1'}};
const good={nome:'Teste <b>',contato:'a@b.com',tipo:'Rede e Wi-Fi',mensagem:'Wi-Fi caindo\nno quarto',equipamento:'',urgencia:''};
console.error = () => {};
(async()=>{
  let sent=null; global.fetch=async(u,o)=>{sent=JSON.parse(o.body);return {ok:true,status:200}};
  let r=mkRes(); await handler({...base,method:'GET'},r); assert.equal(r.code,405);
  r=mkRes(); await handler({...base,body:good},r); assert.equal(r.code,503);
  process.env.RESEND_API_KEY='x'; process.env.CONTACT_TO='dono@exemplo.com';
  r=mkRes(); await handler({...base,body:good},r); assert.equal(r.code,200); assert.equal(sent.reply_to,'a@b.com'); assert.ok(sent.html.includes('&lt;b&gt;'));
  r=mkRes(); await handler({...base,body:{...good,nome:''}},r); assert.equal(r.code,400);
  r=mkRes(); await handler({...base,body:{...good,site:'spam'}},r); assert.equal(r.code,200);
  r=mkRes(); await handler({...base,headers:{...base.headers,origin:'https://evil.com'},body:good},r); assert.equal(r.code,403);
  global.fetch=async()=>({ok:false,status:422}); r=mkRes(); await handler({...base,headers:{...base.headers,'x-forwarded-for':'2.2.2.2'},body:good},r); assert.equal(r.code,502);
  for(let i=0;i<6;i++){r=mkRes(); await handler({...base,headers:{...base.headers,'x-forwarded-for':'3.3.3.3'},body:good},r);} assert.equal(r.code,429);
  console.log('api/contato: 8 verificações passaram');
})();
