async page=>{
 const browser=page.context().browser();
 const p=await browser.newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const errors=[];p.on('pageerror',err=>errors.push(String(err)));
 try{
  await p.goto(page.url());
  const btn=name=>p.getByRole('button',{name,exact:true});
  const wait=t=>p.getByRole('status').filter({hasText:t}).waitFor({state:'attached',timeout:4000});
  await wait('Qué hacemos');
  await btn('Pruebas').tap();await p.getByLabel('Retardo al soltar').selectOption('240');await p.getByLabel('Cadencia de animación').selectOption('200');await p.getByLabel('Mostrar zonas táctiles').check();await btn('Volver al juego').tap();await btn('Ampliar').tap();
  await p.screenshot({path:'output/playwright/zonas.png'});
  const cdp=await p.context().newCDPSession(p);
  const center=async(name,id)=>{let b=await btn(name).boundingBox();return {x:b.x+b.width/2,y:b.y+b.height/2,id}};
  const touch=(type,touchPoints)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints});
  const a=await center('Merienda',1),b=await center('Pelota',2);
  await touch('touchStart',[a]);await touch('touchStart',[a,b]);await p.waitForTimeout(500);await wait('Qué hacemos');
  await touch('touchEnd',[a]);await touch('touchEnd',[]);await wait('Qué hacemos');await wait('reparte la fruta');
  await btn('Chuchi').tap();await wait('Dale la otra a Pipa');
  await btn('Pipa').tap();await wait('rico compartir');
  return {ok:true,errors}
 }finally{await p.close()}
}
