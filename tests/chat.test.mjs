import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {answerQuestion,selectPages} from '../lib/chat.mjs';
import handler from '../api/chat.mjs';
const env={GEMINI_API_KEY:'mock-secret'};
const pages=JSON.parse(readFileSync(new URL('../lib/knowledge-base.json',import.meta.url)));
const mock=(result, inspect=()=>{})=>async(url,options)=>{inspect(url,options);return {ok:true,json:async()=>({candidates:[{content:{parts:[{text:JSON.stringify(result)}]}}]})};};
test('Grounded answer with validated links; no draft pages by default',async()=>{
 const a=await answerQuestion('Who is Sam?',[],{env,fetcher:mock({status:'answered',answer:'Sam Naragala is the founder.',sources:['about.html','https://evil.example']},(url,o)=>{
  assert.match(url,/gemini-3.1-flash-lite/);assert.equal(o.headers['x-goog-api-key'],'mock-secret');
  const payload=JSON.parse(o.body);const data=JSON.parse(payload.contents[0].parts[0].text);
  assert.ok(data.website.some(p=>p.text.includes('Sam Naragala')));assert.ok(!data.website.some(p=>p.draft));
 })});assert.deepEqual(a.sources,[{id:'about.html',title:'About Us'}]);
});
test('Missing source => fallback',async()=>{const a=await answerQuestion('What is your office parking arrangement?',[],{env,fetcher:mock({status:'answered',answer:'Free parking',sources:['unknown']})});assert.match(a.answer,/couldn’t confirm/);});
test('Sensitive question blocked without provider call',async()=>{const a=await answerQuestion('My TFN is 123456789',[],{env,fetcher:()=>{throw Error('should not call');}});assert.match(a.answer,/do not share/);});
test('Missing key handled for provider-dependent enquiry',async()=>{await assert.rejects(answerQuestion('What is your office parking arrangement?',[],{env:{}}),{code:'NOT_CONFIGURED'});});
test('Quota error handled for provider-dependent enquiry',async()=>{await assert.rejects(answerQuestion('What is your office parking arrangement?',[],{env,fetcher:async()=>({ok:false,status:429})}),{code:'QUOTA'});});
test('Drafts opt in and previous question context',async()=>{await answerQuestion('what about that?', ['cash flow'],{env:{...env,CHAT_INCLUDE_DRAFTS:'true'},fetcher:mock({status:'unknown',answer:'',sources:[]},(_,o)=>{const d=JSON.parse(JSON.parse(o.body).contents[0].parts[0].text);assert.equal(d.previousQuestions[0],'cash flow');assert.equal(d.website.filter(p=>p.draft).length,3);})});});
test('Endpoint validation and method',async()=>{for(const [method,body,status] of [['GET',{},405],['POST',{message:''},400],['POST',{message:'a'.repeat(601)},400]]){const res={setHeader(){},end(s){this.body=JSON.parse(s);}};await handler({method,body,headers:{'content-type':'application/json'}},res);assert.equal(res.statusCode,status);}});
test('All original service labels plus additions with no provider needed',async()=>{
 const a=await answerQuestion('services?',[],{env:{}});
 for(const name of ['Tax & Compliance','Business Advisory','Bookkeeping','Payroll & Super','Business Plans','SMSF Administration','Virtual CFO','Budgeting & Cash Flow','Individual Tax Returns','Accounting Services','Company Secretarial'])assert.ok(a.answer.includes(name),name);
 assert.equal(a.sources[0].id,'services.html');
});
test('All 10 service details available without provider and with exact source link',async()=>{
 const details=pages.filter(p=>p.id.startsWith('service-'));assert.equal(details.length,10);
 for(const p of details){const a=await answerQuestion('Tell me about '+p.title,[],{env:{}});assert.equal(a.sources[0].id,p.id);assert.ok(a.answer.length>100);}
});
test('Actual pricing data and review note returned without provider',async()=>{
 for(const [q,price] of [['pricing','$150'],['How much is an investment and rental return?','$299'],['How much is a sole trader return?','$599'],['How much is a company tax return?','$999'],['How much does BAS preparation cost?','$150'],['How much for payroll?','$9.99'],['How much for SMSF setup?','$1,699'],['How much is company secretarial?','$250'],['How much is basic tax advice?','$250'],['How much is advanced tax advice?','$499'],['How much is Xero setup?','$150'],['How much does ABN registration cost?','$199']]){
  const a=await answerQuestion(q,[],{env:{}});assert.equal(a.sources[0].id,'pricing.html',q);assert.ok(a.answer.includes(price),q+': '+a.answer);assert.match(a.answer,/indicative reference fees/);
 }
});
test('Pricing table has 24 rows and all package rates',()=>{
 const p=pages.find(p=>p.id==='pricing.html');assert.equal(p.text.split('\n').filter(l=>l.includes(' | ')&&/\$\d|Complimentary/.test(l)).length,24);
 for(const rate of ['$150','$299','$599'])assert.ok(p.text.includes('Starting from '+rate));
});
test('Pricing FAQs answer from public snapshot',async()=>{
 const a=await answerQuestion('Do fees include GST?',[],{env:{}});assert.match(a.answer,/excludes GST/);assert.equal(a.sources[0].id,'pricing.html');
 const b=await answerQuestion('Is the initial consultation free?',[],{env:{}});assert.match(b.answer,/free discovery phone call|complimentary/);assert.equal(b.sources[0].id,'pricing.html');
});
test('Privacy policy direct link without provider',async()=>{const a=await answerQuestion('privacy policy',[],{env:{}});assert.equal(a.sources[0].id,'privacy.html');});
test('Semantic retrieval includes pricing and matching detail page',()=>{
 const allowed=pages.filter(p=>!p.draft);
 const r=selectPages(allowed,'What pricing options are there for accounting services?');
 assert.ok(r.some(p=>p.id==='pricing.html'));assert.ok(r.some(p=>p.id==='service-accounting.html'));
 const privacy=selectPages(allowed,'How does your privacy policy deal with overseas disclosure?');
 assert.ok(privacy.some(p=>p.id==='privacy.html'));
});
test('Every fee table row can be located in pricing answers',async()=>{
 const p=pages.find(p=>p.id==='pricing.html');
 for(const line of p.text.split('\n').filter(l=>l.includes(' | ')&&/\$\d|Complimentary/.test(l))){
  const cells=line.split(' | '),expected=cells.find(c=>/\$\d|Complimentary/.test(c));
  const a=await answerQuestion('What is the cost of '+cells[0]+'?',[],{env:{}});
  assert.equal(a.sources[0].id,'pricing.html',cells[0]);
  assert.ok(a.answer.toLowerCase().includes(expected.toLowerCase()),cells[0]+': '+a.answer);
  assert.match(a.answer,/indicative reference fees/);
 }
});
