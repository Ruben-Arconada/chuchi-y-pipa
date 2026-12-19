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
 try{
  await p.addInitScript(()=>{
   window.spoken=[];
   window.lines=[];
   const original=CanvasRenderingContext2D.prototype.fillText;
   CanvasRenderingContext2D.prototype.fillText=function(text,x,y,max){
    if(x===132)window.lines.push({text,size:parseInt(this.font.match(/(\d+)px/)[1]),width:this.measureText(text).width,y});
    return original.apply(this,arguments)
   };
   Object.defineProperty(window,'speechSynthesis',{value:{
    getVoices:()=>[{lang:'es-ES',localService:true}],
    speak:u=>window.spoken.push(u.text),cancel:()=>window.spoken.push('stop')
   }});
   window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}}
  });
  const enter=async()=>{await tap('Inicio');await tap('Más aplicaciones');await tap('Cuentos')};
  await p.goto(page.url());await enter();
  await expect('Mis cuentos');await shot('portadas');
  await tap('El barco');await expect('Soy Chuchi.');await shot('barco');
  await tap('Oír la página');await tap('Página siguiente');await expect('Hago un barco');
  const spoken=await p.evaluate(()=>window.spoken);
  if(spoken[0]!=='Soy Chuchi. Mi hermana Pipa y yo vemos un charco.'||spoken[1]!=='stop')throw Error('voice');
  await tap('Mis cuentos');await tap('Mi cohete');await expect('Soy Pipa.');await tap('Página siguiente');await shot('cohete');
  await tap('Usar mayúsculas');await expect('¡YA TENGO UN COHETE!');await shot('mayusculas');
  await tap('Inicio');await tap('A leer');await expect('LUNA.');
  await tap('Inicio');await tap('Cuentos');await tap('El tesoro');await expect('UNA MAÑANA');
  await tap('Usar minúsculas');await expect('Una mañana');
  await tap('Volver a los cuentos');await tap('El tesoro');
  for(let n=0;n<4;n++)await p.keyboard.press('ArrowRight');
  await expect('me · sa');await shot('pista');
  await tap('Inicio');await tap('Cuentos');await shot('marcas');
  await p.reload();await enter();
  await tap('El barco');await expect('Página 2 de 3');await tap('Página anterior');await expect('Soy Chuchi.');
  await tap('Página siguiente');await tap('Página siguiente');await expect('¡Ya tenemos capitán!');await shot('fin');
  await tap('Fin');await tap('El barco');await expect('Página 1 de 3');await tap('Mis cuentos');
  await tap('Mi cohete');await expect('Página 2 de 4');await tap('Página siguiente');await expect('¿Quién llama');
  await tap('Página siguiente');await expect('¡Es Chuchi!');await tap('Fin');
  await tap('El tesoro');await expect('Página 5 de 11');await tap('Página siguiente');await expect('¡Mesa!');
  await p.setViewportSize({width:844,height:390});await tap('Ampliar');
  for(let n=7;n<=11;n++){
   await tap('Página siguiente');await expect('Página '+n+' de 11');
   await tap('Usar mayúsculas');await shot('movil-'+n);await tap('Usar minúsculas')
  }
  await expect('¡Esta vez le tocaba a mamá!');await tap('Fin');await tap('El tesoro');await expect('Página 1 de 11');
  await tap('Mis cuentos');
  for(const [title,count] of [['El barco',3],['Mi cohete',4],['El tesoro',11]]){
   await tap(title);
   for(let i=1;i<=count;i++){
    await expect('Página '+i+' de '+count);
    await tap('Usar mayúsculas');await tap('Usar minúsculas');
    await tap(i===count?'Fin':'Página siguiente')
   }
  }
  await tap('Inicio');await tap('Aplicaciones anteriores');await expect('Calculadora');
  const lines=await p.evaluate(()=>window.lines);
  const clipped=lines.filter(l=>l.size<18||l.width>328||l.y<76||l.y>185);
  if(!lines.length||clipped.length)throw Error('text fit '+JSON.stringify(clipped.slice(0,3)));
  if(errors.length)throw Error(errors.join(', '));
  return {spoken,minSize:Math.min(...lines.map(l=>l.size)),maxWidth:Math.max(...lines.map(l=>l.width)),errors}
 }finally{await p.close()}
}
