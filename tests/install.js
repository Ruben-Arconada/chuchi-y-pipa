async page=>{
 const p=await page.context().browser().newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const tap=name=>p.getByRole('button',{name,exact:true}).tap({timeout:4000});
 const shot=name=>p.screenshot({path:'output/playwright/'+name+'.png'});
 const playing=id=>p.waitForFunction(id=>speech?.dataset.clip===id&&!speech.paused&&speech.currentTime>0,id,{timeout:4800});
 try{
  // Exercise Safari's gesture requirement. All taps use the actual media decoder.
  await p.addInitScript(()=>{
   const real=HTMLMediaElement.prototype.play;
   let first=true;
   HTMLMediaElement.prototype.play=function(){
    if(first){first=false;return Promise.reject(new DOMException('Tap first','NotAllowedError'))}
    this.volume=.015;
    return real.call(this)
   }
  });
  await p.goto(page.url(),{timeout:17000});
  await p.waitForFunction(()=>window.navigator.serviceWorker?.controller&&needsWelcome,null,{timeout:12500});
  await shot('iphone-inicio');
  const result=await p.evaluate(async()=>{
   const icon=document.querySelector('link[rel=apple-touch-icon]');
   const manifest=await (await fetch(document.querySelector('link[rel=manifest]').href)).json();
   const iconSizes=[];
   for(const entry of manifest.icons){
    const pic=new Image();pic.src=entry.src;await pic.decode();
    if(pic.naturalWidth+'x'+pic.naturalHeight!==entry.sizes)throw Error(entry.src);
    iconSizes.push(pic.naturalWidth)
   }
   if(!icon.href.endsWith('/apple-touch-icon.png')||manifest.display!=='standalone'||!iconSizes.includes(180))throw Error('icon');
   const decoder=new OfflineAudioContext(1,1,22050);
   for(const [key,base64] of Object.entries(clips)){
    const bytes=Uint8Array.from(atob(base64),c=>c.charCodeAt(0));
    const data=await decoder.decodeAudioData(bytes.buffer);
    if(data.duration<.25||!data.getChannelData(0).some(x=>Math.abs(x)>.05))throw Error('silent: '+key)
   }
   return {iconSizes,clips:Object.keys(clips).length,start:new URL(manifest.start_url,location.href).href}
  });
  await p.touchscreen.tap(...await p.locator('canvas').evaluate(canvas=>{
   const r=canvas.getBoundingClientRect();return [Math.round(r.x+r.width*.5),Math.round(r.y+r.height*.09)]
  }));
  await playing('welcome');
  await shot('iphone-chuchi');
  await p.waitForFunction(()=>greetingPet()===1,null,{timeout:4800});
  await p.waitForTimeout(170);await shot('iphone-pipa');
  await p.waitForFunction(()=>!speech,null,{timeout:4800});
  await tap('Saludo');await playing('welcome');await tap('Sonido');
  if(!await p.evaluate(()=>speech===null&&document.getElementById('hello').disabled))throw Error('mute');
  await tap('Silencio');await tap('Chuchi');await playing('hello-0');
  await p.context().setOffline(true);
  await p.goto(result.start,{timeout:9500});
  await p.waitForFunction(()=>needsWelcome);
  await tap('Saludo');await playing('welcome');await tap('Pipa');await playing('hello-1');
  for(const name of ['Inicio','Más aplicaciones','Cuentos','Mi cohete','Oír la página'])await tap(name);
  await playing('cohete-1');await tap('Página siguiente');
  if(await p.evaluate(()=>speech!==null))throw Error('still playing');
  await p.setViewportSize({width:844,height:390});await tap('Ampliar');
  await shot('iphone-cuento');
  if(errors.length)throw Error(errors.join(', '));
  return {...result,offline:true,errors}
 }finally{await p.context().setOffline(false);await p.close()}
}
