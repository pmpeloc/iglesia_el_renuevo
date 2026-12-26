const [,,out,pp,qr]=process.argv; const puppeteer=require(pp); const QR=require(qr); const fs=require('fs');
(async()=>{
 fs.writeFileSync(out+'/../qr.svg',await QR.toString('https://elrenuevo.ar',{type:'svg',margin:0,errorCorrectionLevel:'M',color:{dark:'#112f23',light:'#0000'}}));
 const b=await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--hide-scrollbars']});
 const run=async(n,w,h,d,mob,list)=>{const p=await b.newPage(); await p.setViewport({width:w,height:h,deviceScaleFactor:d,isMobile:mob,hasTouch:mob}); 
  for(const [name,url,sel] of list){ await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:name=='inicio'&&!mob?'no-preference':'reduce'}]); await p.goto('https://elrenuevo.ar'+url,{waitUntil:'networkidle2',timeout:25000});
   await p.evaluate(()=>{for(const e of document.querySelectorAll('.notice,[class*=notice]'))e.style.display='none';for(const e of document.querySelectorAll('main p,main a,main div'))if(/^Aviso:/.test(e.textContent.trim())&&e.children.length<4)e.style.display='none'});
   if(sel) await p.evaluate(s=>{const y=document.querySelector(s).getBoundingClientRect().top+scrollY;scrollTo({top:Math.max(0,y-20),behavior:'instant'})},sel);
   await p.evaluate(async()=>{const y=scrollY;for(const i of document.images)i.loading='eager';for(let k=0;k<document.body.scrollHeight;k+=700){scrollTo({top:k,behavior:'instant'});await new Promise(r=>setTimeout(r,60))}scrollTo({top:y,behavior:'instant'});await Promise.race([Promise.all([...document.images].map(i=>i.decode().catch(()=>0))),new Promise(r=>setTimeout(r,6000))])}); await new Promise(r=>setTimeout(r,name=='inicio'&&!mob?9000:900)); await p.screenshot({path:`${out}/${n}-${name}.png`}); console.log(n,name)}
  await p.close()};
 const L=[['inicio','/'],['reuniones','/','#reuniones'],['primera','/','#primera-vez'],['redes','/','#redes'],['fotos','/','#fotos'],['quienes','/nosotros'],['pie','/','footer']];
 await Promise.all([run('cel',390,844,2.5,true,L.slice(0,4)),run('cel',390,844,2.5,true,L.slice(4))]);
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
