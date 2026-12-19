async page=>{
 const p=await page.context().browser().newPage({viewport:{width:1280,height:850},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name,exact:true});
 const tap=name=>btn(name).tap({timeout:3000});
 const shot=name=>p.screenshot({path:'output/playwright/cuento-'+name+'.png'});
 const expect=async value=>{
  const output=await p.getByRole('status').textContent();
  if(!output.includes(value))throw Error(value+' expected, got '+output)
 };
 const checkAudio=async(...expected)=>{
  const actual=await p.evaluate(()=>window.spoken.splice(0));
  if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error('audio '+JSON.stringify({expected,actual}));
  return actual
 };
 try{
  await p.addInitScript(()=>{
   window.spoken=[];
   window.lines=[];
   const original=CanvasRenderingContext2D.prototype.fillText;
   CanvasRenderingContext2D.prototype.fillText=function(text,x,y,max){
    if(x===132)window.lines.push({text,size:parseInt(this.font.match(/(\d+)px/)[1]),width:this.measureText(text).width,y});
    return original.apply(this,arguments)
   };
   const playing=new WeakMap();
   HTMLMediaElement.prototype.play=async function(){
    const data=this.src.replace(/^data:audio\/mpeg;base64,/,'');
    const id=Object.keys(clips).find(k=>clips[k]===data)||'unknown';
    playing.set(this,id);window.spoken.push(id)
   };
   HTMLMediaElement.prototype.pause=function(){
    if(playing.has(this))window.spoken.push('stop:'+playing.get(this));
    playing.delete(this)
   }
  });
  const enter=async()=>{
   await tap('Inicio');await tap('Más aplicaciones');await tap('Cuentos');
   await p.evaluate(()=>window.spoken.length=0)
  };
  await p.goto(page.url());await enter();
  await expect('Mis cuentos');await shot('portadas');
  await tap('El barco');await expect('Soy Chuchi. Al salir de casa vi el cielo en un charco.');await shot('barco');
  await tap('Oír la página');await tap('Página siguiente');await expect('¿Y si se hundía?');
  const spoken=await checkAudio('barco-1','stop:barco-1');
  await tap('Oír la página');await tap('Oír la página');await tap('Mis cuentos');
  await checkAudio('barco-2','stop:barco-2','barco-2','stop:barco-2');
  await tap('Mi cohete');await expect('Soy Pipa. Anoche, la Luna me siguió hasta casa.');
  await tap('Página siguiente');await shot('cohete');
  await tap('Usar mayúsculas');await expect('HICE UN COHETE CON UNA VENTANA REDONDA.');await shot('mayusculas');
  await tap('Oír la página');await tap('Sonido');await checkAudio('cohete-2','stop:cohete-2');
  await tap('Oír la página');await expect('Activa el sonido');await checkAudio();await tap('Silencio');
  await tap('Inicio');await tap('A leer');await expect('LUNA.');
  await tap('Inicio');await tap('Cuentos');await tap('El tesoro');await expect('ESTA MAÑANA');
  await tap('Usar minúsculas');await expect('Esta mañana encontré medio mapa');
  await tap('Volver a los cuentos');await tap('El tesoro');
  for(let n=0;n<4;n++)await p.keyboard.press('ArrowRight');
  await expect('me · sa');await shot('pista');
  await tap('Oír la página');
  await tap('Inicio');await tap('Cuentos');await shot('marcas');
  await checkAudio('tesoro-5','stop:tesoro-5');
  await p.reload();await enter();
  await tap('El barco');await expect('Página 2 de 5');await tap('Página anterior');await expect('Soy Chuchi.');
  for(let n=2;n<=5;n++)await tap('Página siguiente');
  await expect('Ahora te espero yo en la otra orilla.');await shot('fin');
  await tap('Fin');await tap('El barco');await expect('Página 1 de 5');await tap('Mis cuentos');
  await tap('Mi cohete');await expect('Página 2 de 5');await tap('Página siguiente');await expect('seguirla a ella.');
  await tap('Página siguiente');await expect('¿Otra nave?');
  await tap('Página siguiente');await expect('Nos apretamos un poco.');await tap('Fin');
  await tap('El tesoro');await expect('Página 5 de 12');await tap('Página siguiente');await expect('¡Mesa!');
  await p.setViewportSize({width:844,height:390});await tap('Ampliar');
  for(let n=7;n<=12;n++){
   await tap('Página siguiente');await expect('Página '+n+' de 12');
   if(n===9)await expect('¡Somos nosotros cuando éramos bebés!');
   await tap('Usar mayúsculas');await shot('movil-'+n);await tap('Usar minúsculas')
  }
  await expect('Esta vez le dejamos a mamá medio mapa en cada zapato.');
  await tap('Fin');await tap('El tesoro');await expect('Página 1 de 12');
  await tap('Mis cuentos');
  await tap('Cuentos anteriores');
  await expect('Dos pipas');
  if(await btn('El barco').isVisible())throw Error('Hidden shelf is interactive');
  await tap('Más cuentos');await expect('El barco');
  let audioPages=0;
  for(const [title,id,count] of [
   ['El barco','barco',5],['Mi cohete','cohete',5],['El tesoro','tesoro',12],
   ['Dos pipas','pipas',6],['El faro','faro',7],['La mancha','mancha',7]
  ]){
   if(id==='pipas'){
    await tap('Más cuentos');await expect('Dos pipas');await shot('portadas-2');
   }
   await tap(title);
   for(let i=1;i<=count;i++){
    if(i===2&&id==='faro'){
     await tap('Mis cuentos');await tap('Cuentos anteriores');await expect('El barco');
     await tap('Más cuentos');await tap(title)
    }
    await expect('Página '+i+' de '+count);
    if(i===count&&['pipas','faro','mancha'].includes(id))await shot(id);
    await tap('Usar mayúsculas');await tap('Usar minúsculas');
    await tap('Oír la página');await tap(i===count?'Fin':'Página siguiente');
    await checkAudio(id+'-'+i,'stop:'+id+'-'+i);
    audioPages++
   }
  }
  await tap('Inicio');await tap('Aplicaciones anteriores');await expect('Mi casa');
  const lines=await p.evaluate(()=>window.lines);
  const clipped=lines.filter(l=>l.size<18||l.width>328||l.y<76||l.y>185);
  if(!lines.length||clipped.length)throw Error('text fit '+JSON.stringify(clipped.slice(0,3)));
  if(errors.length)throw Error(errors.join(', '));
  return {spoken,audioPages,minSize:Math.min(...lines.map(l=>l.size)),maxWidth:Math.max(...lines.map(l=>l.width)),errors}
 }finally{await p.close()}
}
