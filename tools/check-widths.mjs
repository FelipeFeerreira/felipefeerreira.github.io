// Uso: node tools/check-widths.mjs "file://$PWD/" rotulo   (PT e EN, 320 a 1440 px; prints em /tmp/opencode/site-pessoal-shots)
import { spawn } from 'node:child_process'; import fs from 'node:fs';
const base=process.argv[2], tag=process.argv[3], dir='/tmp/opencode/site-pessoal-shots'; fs.mkdirSync(dir,{recursive:true});
const port=9444, proc=spawn('/usr/bin/google-chrome',['--headless=new',`--remote-debugging-port=${port}`,'--user-data-dir=/tmp/opencode/site2/prof-'+Date.now(),'--no-first-run','--hide-scrollbars','--disable-gpu','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms)); let ver; for(let i=0;i<100&&!ver;i++){try{ver=await (await fetch(`http://127.0.0.1:${port}/json/version`)).json()}catch{await sleep(150)}}
const ws=new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r=>ws.addEventListener('open',r)); let id=0; const P=new Map();
ws.addEventListener('message',e=>{const m=JSON.parse(e.data); if(P.has(m.id)){P.get(m.id)(m);P.delete(m.id)}});
const send=(method,params={},sessionId)=>new Promise(r=>{P.set(++id,r);ws.send(JSON.stringify({id,method,params,sessionId}))});
const {result:{targetId}}=await send('Target.createTarget',{url:'about:blank'}); const {result:{sessionId:s}}=await send('Target.attachToTarget',{targetId,flatten:true});
const EV=`(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager'); await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})));
const vw=document.documentElement.clientWidth, fs=s=>parseFloat(getComputedStyle(document.querySelector(s)).fontSize);
const a=[...document.querySelectorAll('a')].filter(e=>e.getClientRects().length).map(e=>{const r=e.getBoundingClientRect();return {t:e.textContent.trim(),w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10}});
const over=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>vw+.5||r.left<-.5}).map(e=>e.tagName+'.'+e.className);
return {vw,over:document.documentElement.scrollWidth-vw,fora:over.slice(0,4),h1:fs('h1'),h2:fs('h2'),body:fs('body'),content:Math.round(document.querySelector('main section .projgrid').getBoundingClientRect().width),cols:getComputedStyle(document.querySelector('.projgrid')).gridTemplateColumns.split(' ').length,links:a.length,below44:a.filter(x=>x.h<43.9||x.w<43.9),imgsBroken:[...document.images].filter(i=>!i.naturalWidth).length,topH:Math.round(document.querySelector('.top').getBoundingClientRect().height),height:document.documentElement.scrollHeight}})()`;
for(const page of ['index.html','en.html']) for(const w of [320,390,704,768,1024,1280,1440]){
 await send('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:w<700},s);
 await send('Page.navigate',{url:base+page},s); await sleep(1200);
 const r=await send('Runtime.evaluate',{expression:EV,returnByValue:true,awaitPromise:true},s); const v=r.result.result.value; console.log(page,w,JSON.stringify(v));
 if([320,390,1280].includes(w)){const sh=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:w,height:v.height,scale:1}},s); fs.writeFileSync(`${dir}/${tag}-${page.slice(0,2)}-${w}.png`,Buffer.from(sh.result.data,'base64'))}
}
ws.close(); proc.kill('SIGKILL'); process.exit(0);
