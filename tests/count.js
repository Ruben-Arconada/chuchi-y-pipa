async page=>{
 const p=await page.context().browser().newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name:String(name),exact:true});
 const tap=name=>btn(name).tap({timeout:3000});
 const shot=name=>p.screenshot({path:'output/playwright/count-'+name+'.png'});
 const expect=async value=>{
  const output=await p.getByRole('status').textContent();
  if(!output.includes(value))throw Error(value+' expected, got '+output)
 };
 try{
  await p.addInitScript(()=>{
   const original=CanvasRenderingContext2D.prototype.drawImage;
   CanvasRenderingContext2D.prototype.drawImage=function(image,...args){
    if(args.some(v=>!Number.isFinite(v)))throw Error('invalid image position');
    if(typeof counting!=='undefined'&&app==='count'&&args.length===8){
     const key='pic_'+counting.view().picture;
     if(atlas.countTray.every((v,i)=>v===args[i]))window.pictures=0;
     if(atlas[key].every((v,i)=>v===args[i]))window.pictures++
    }
    return original.call(this,image,...args)
   }
  });
  await p.goto(page.url());
  await tap('Sonido');await tap('Ampliar');await tap('Inicio');
  await tap('Aplicaciones anteriores');await expect('Página 3 de 3');
  await shot('menu');await tap('A contar');await expect('¿Cuántos hay?');
  const tasks=await p.evaluate(()=>mathTasks);
  if(tasks.length!==18)throw Error('task count');
  for(const [i,t] of tasks.entries()){
   const pictures=await p.evaluate(()=>window.pictures);
   if(pictures!==(t.op==='+'?t.a+t.b:t.a))throw Error('pictures '+i+' '+pictures);
   const answer=t.op==='count'?t.a:t.op==='+'?t.a+t.b:t.a-t.b;
   if(!t.choices.includes(answer))throw Error('wrong choices');
   if(t.op!=='count')await expect(t.a+' '+t.op+' '+t.b+' = ?');
   if([0,5,8,11,14,15,17].includes(i))await shot('task-'+i);
   await tap(t.choices.find(v=>v!==answer));await expect('Prueba otra vez');
   if(i===14)await shot('retry');
   await tap(answer);await expect('¡Muy bien!');
   if(!await btn(answer).isDisabled())throw Error('answer after win');
   if(i===8)await shot('solved');
   if(i===9){
    await tap('Inicio');await expect('A contar');await tap('A contar');await expect('¡Muy bien!');
    await p.reload();await tap('Sonido');await tap('Ampliar');await tap('Inicio');
    await tap('Aplicaciones anteriores');await tap('A contar');await expect('4 + 2 = ?')
   }
   await tap('Ejercicio siguiente')
  }
  await expect('¿Cuántos hay?');await tap('Ejercicio anterior');await expect('10 − 4 = ?');
  await p.keyboard.press('ArrowRight');await expect('¿Cuántos hay?');
  await tap('Inicio');await tap('Más aplicaciones');await expect('Página 1 de 3');
  if(errors.length)throw Error(errors.join(', '));
  return {tasks:tasks.length,errors}
 }finally{await p.close()}
}
