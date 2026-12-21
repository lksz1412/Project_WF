import {spawn} from 'node:child_process'
import path from 'node:path'
import fs from 'node:fs'
import os from 'node:os'
import {pathToFileURL} from 'node:url'
const chrome='C:/Program Files/Google/Chrome/Application/chrome.exe'
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'hud35-mobile-'))
const proc=spawn(chrome,['--headless=new','--disable-gpu','--disable-background-networking','--disable-extensions','--no-first-run','--no-default-browser-check','--disable-component-update','--disable-sync','--disable-lcd-text','--force-device-scale-factor=2','--window-size=1280,900','--remote-debugging-pipe','--user-data-dir='+profile,'about:blank'],{windowsHide:true,stdio:['ignore','ignore','pipe','pipe','pipe']})
let pending=new Map(),serial=0,queue='',sessionId,issues=[]
proc.stderr.on('data',d=>{if(/ERROR|FATAL/i.test(d.toString()))console.error(d.toString().slice(0,170))})
proc.stdio[4].setEncoding('utf8').on('data',block=>{
 queue+=block.toString('utf8')
 const msgs=queue.split('\0');queue=msgs.pop()
 for(const str of msgs){
  const m=JSON.parse(str)
  if(m.id&&pending.has(m.id)){const {resolve,reject,timer}=pending.get(m.id);clearTimeout(timer);pending.delete(m.id);m.error?reject(Error(m.error.message)):resolve(m.result)}
  if(m.method==='Runtime.exceptionThrown')issues.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)
  if(m.method==='Network.requestWillBeSent'&&/^https?:/i.test(m.params.request.url))issues.push(m.params.request.url.slice(0,100))
 }
})
const cmd=(method,params={},sid=sessionId)=>new Promise((resolve,reject)=>{
 let id=++serial
 const timer=setTimeout(()=>reject(Error('Timeout '+method)),18000)
 pending.set(id,{resolve,reject,timer})
 proc.stdio[3].write(JSON.stringify({method,params,id,sessionId:sid})+'\0')
})
const evaluate=async expression=>{
 const r=await cmd('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})
 if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text)
 return r.result.value
}
const delay=ms=>new Promise(resolve=>setTimeout(resolve,ms))
const size=(w,h,d=1)=>cmd('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:d,mobile:w<768,screenWidth:w,screenHeight:h})
const shot=async (name,clip)=>{const pic=await cmd('Page.captureScreenshot',{format:'png',captureBeyondViewport:!!clip,clip});fs.writeFileSync(path.join(process.argv[3],name+'.png'),Buffer.from(pic.data,'base64'))}
const touch=async selector=>{
 const pt=await evaluate('(()=>{let b=document.querySelector('+JSON.stringify(selector)+');if(!b)throw Error("missing");b.scrollIntoView({block:"center",behavior:"instant"});let r=b.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}})()')
 await delay(70)
 await cmd('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[pt]})
 await cmd('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})
 await delay(150)
}
const stop=async()=>{try{await Promise.race([cmd('Browser.close',{},null),delay(1000)])}catch{}for(const p of pending.values())clearTimeout(p.timer);for(const i of [2,3,4])proc.stdio[i].destroy();proc.unref()}
try{
 console.log('browser',(await cmd('Browser.getVersion')).product)
 const {targetId}=await cmd('Target.createTarget',{url:'about:blank'})
 sessionId=(await cmd('Target.attachToTarget',{targetId,flatten:true})).sessionId
 await cmd('Runtime.enable');await cmd('Page.enable');await cmd('Network.enable')
 await cmd('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:5})
 await size(390,844,2)
 if(process.argv[2]){
  fs.mkdirSync(process.argv[3],{recursive:true})
  const url=pathToFileURL(process.argv[2]).href
  await cmd('Page.navigate',{url})
  for(let i=0;i<100;i++){await delay(80); if(await evaluate('document.readyState==="complete" && !!document.getElementById("assets")'))break}
  await delay(300)
  console.log('title',await evaluate('document.title'))
  await shot('phone')
  const check=(pass,label)=>{if(!pass)throw Error('Check failed '+label)}
const waitReady=async()=>{for(let i=0;i<80;i++){if(await evaluate('document.querySelector("#comparison")?.getAttribute("aria-busy")==="false" && !document.querySelector("#viewer").hidden && document.querySelector("#load-error").hidden && document.querySelector("#context-image").naturalWidth>0'))return; await delay(40)}throw Error('load')}
const choose=async (id,value)=>{await evaluate(`(()=>{const q=document.getElementById('${id}');q.value='${value}';q.dispatchEvent(new Event('change',{bubbles:true}))})()`);await waitReady()}
const inspect=async () => evaluate(`(()=>{
 const $=id=>document.getElementById(id), c=$('after-canvas'), p=$('before-canvas');
 return {item:$('theme').value+'/'+$('resolution').value,badge:$('badge').innerText, pair:!$('before-figure').hidden,
 error:!$('load-error').hidden,size:[c.width,c.height],doc:[document.documentElement.scrollWidth,document.documentElement.clientWidth],
 top:Math.round(p.getBoundingClientRect().top),bottom:Math.round(c.getBoundingClientRect().bottom),pan:[$('after-pan').clientWidth,$('after-pan').scrollWidth], region:document.querySelector('[aria-selected="true"]')?.dataset.region, changed:!$('before-figure').hidden && c.toDataURL()!==p.toDataURL()}
})()`)
await waitReady()
const dims=[[320,640],[360,800],[390,844],[430,932],[640,900],[1280,900]]
for(const [w,h] of dims){
 await size(w,h,w===390||w===1280?2:1);await delay(120)
 for(const theme of ['light','dark']){
  await choose('appearance',theme);await delay(70)
  const o=await inspect()
  console.log(w,theme,o.doc,o.top,o.bottom,o.pan)
  check(o.doc[0]===o.doc[1],'overflow '+w)
  if(w===1280){
    const h=await evaluate("(()=>{let st=document.createElement('style');st.id='neutralChrome';st.textContent='canvas,img{visibility:hidden!important}';document.head.append(st);return Math.round(document.body.getBoundingClientRect().bottom)})()")
    await delay(70); await shot('chrome-'+theme,{x:0,y:0,width:1280,height:h,scale:1})
    await evaluate("document.getElementById('neutralChrome').remove()")
  }
  if(w===390||w===640||w===1280||w===320)await shot('w'+w+theme)
 }
}
await size(390,844,2);await delay(180)
const flow=['horde/uhd','horde/qhd','horde/fhd','orc/fhd','tauren/fhd','tauren/qhd','tauren/uhd','alliance/uhd']
for(const [i,k] of flow.entries()){
 if(i)await touch('#next')
 await waitReady()
 let r=await inspect();console.log('Pair',i+1,r.item,r.changed,r.size,r.region)
 check(r.item===k&&r.pair&&r.changed&&!r.error,'pair '+k)
 if([3,5,7].includes(i)){await evaluate('window.scrollTo(0,0)');await delay(80);await shot('pair'+i)}
}
await touch('#next');await waitReady();check((await inspect()).item===flow[0],'wrap')
await touch('#previous');await waitReady();check((await inspect()).item===flow[7],'prev')
await touch('#next');await waitReady()
for(const region of ['right','strip','full','left']){await touch('#tab-'+region);await waitReady();check((await inspect()).region===region,region)}
await touch('#swap')
const readSingle=()=>evaluate("document.getElementById('single-canvas').toDataURL()")
const start=await readSingle();await touch('#single-canvas');check(await readSingle()!==start,'tap before');await touch('#single-canvas');check(await readSingle()===start,'tap after')
await touch('#paired');await touch('#tab-full');await waitReady();await choose('zoom','1')
await evaluate("document.getElementById('before-pan').scrollLeft=518");await delay(120)
const pos=await evaluate("['before-pan','after-pan'].map(id=>document.getElementById(id).scrollLeft)")
console.log('synchronized',pos);check(pos[0]>0 && pos[0]===pos[1],'paired pan')
await touch('#tab-left');await touch('#meter-details summary');await touch('#chat-details summary')
await delay(100)
check(await evaluate("document.getElementById('chat-image').naturalWidth>0"),'chat')
await evaluate('window.scrollTo(0,0)')
const coverage=await evaluate(`(async()=>{
 let pairs=0,fresh=0,same=0,all=0;
 const $=id=>document.getElementById(id),change=(id,value)=>{const el=$(id);el.value=value;el.dispatchEvent(new Event('change'))}
 const delay=t=>new Promise(r=>setTimeout(r,t))
 const assets=JSON.parse($('assets').textContent)
 for(let opt of $('theme').options){
  change('theme',opt.value)
  for (const res of ['fhd','qhd','uhd']){
   change('resolution',res)
   for(let i=0;i<100 && $('comparison').getAttribute('aria-busy')==='true';i++)await delay(10)
   const k=opt.value+'/'+res,expected=!!assets[k+'/before'];
   if(!$('load-error').hidden || $('comparison').getAttribute('aria-busy')!=='false'|| expected===$('before-figure').hidden)throw Error(k+' state '+JSON.stringify([$('load-error').hidden,$('comparison').getAttribute('aria-busy'),expected,$('before-figure').hidden]))
   await Promise.all([$('context-image').decode(),$('meter-image').decode()])
   if($('context-image').naturalWidth!==({fhd:1920,qhd:2560,uhd:3840})[res] || $('meter-image').naturalWidth<100)throw Error(k+' size')
   if(document.documentElement.scrollWidth>document.documentElement.clientWidth)throw Error(k+' overflow')
   if(expected){pairs++; if($('before-canvas').toDataURL()===$('after-canvas').toDataURL())same++}
   if($('badge').innerText.includes('신규'))fresh++
   all++
  }
 }
 return {pairs,same,all,fresh}
})()`)
console.log('Coverage',coverage);check(coverage.all===42&&coverage.pairs===13&&coverage.fresh===8,'matrix')
await size(640,900);await delay(100)
const access=await evaluate(`(()=>{
 const css=document.createElement('style')
 css.innerText='*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important} p{margin-bottom:2em!important}'
 document.head.append(css)
 return {doc:document.documentElement.scrollWidth, viewport:document.documentElement.clientWidth, bad:[...document.querySelectorAll("button,select,summary")].filter(x=>x.offsetWidth && (x.offsetWidth<24||x.offsetHeight<24)).map(x=>x.id),body:getComputedStyle(document.body).fontSize}
})()`)
console.log('spacing test',access);check(access.doc<=access.viewport&&!access.bad.length,'access')
await size(390,844,2)
await cmd('Emulation.setScriptExecutionDisabled',{value:true})
await cmd('Page.reload',{ignoreCache:true});await delay(700);await shot('fallback')

  console.log('issues',issues)
  if(issues.length)throw Error('Browser exceptions')
 }
}finally{await stop()}

