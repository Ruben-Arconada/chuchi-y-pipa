async page=>{
 const p=await page.context().browser().newPage({viewport:{width:1280,height:850},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name,exact:true});
 const tap=name=>btn(name).tap({timeout:3000});
 const shot=name=>p.screenshot({path:'output/playwright/leer-'+name+'.png'});
 const expect=async value=>{
  const output=await p.getByRole('status').textContent();
  if(!output.includes(value))throw Error(value+' expected, got '+output)
 };
 try{
  // Exercise the speech controls without playing audio or depending on installed voices.
  await p.addInitScript(()=>{
   window.spoken=[];
   Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{
    getVoices:()=>[{lang:'es-ES',localService:true}],
    speak:u=>window.spoken.push([u.lang,u.text,u.rate]),cancel:()=>window.spoken.push('stop')
   }});
   window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}}
  });
  await p.goto(page.url());
  await tap('Inicio');await expect('Página 1 de 2');await shot('inicio');
  await tap('Más aplicaciones');await expect('Página 2 de 2');await shot('menu');
  await tap('Aplicaciones anteriores');await expect('Calculadora');
  await p.keyboard.press('ArrowRight');await expect('A leer');
  await tap('A leer');await expect('luna. Toca el dibujo');await shot('palabra');
  await tap('Oír la palabra');await tap('Sílabas');await expect('lu · na');await shot('silabas');
  const other=p.getByRole('button',{name:/^(sol|pan|pez|casa|pato|mesa|gato|sopa|mano|rana|nube|foca|pera|mapa|pelota|tomate|zapato)$/});
  await other.tap({timeout:3000});await expect('Prueba otra vez');
  await tap('luna');await expect('Sale la luna.');await shot('frase');
  await tap('Oír la frase');await tap('Inicio');await expect('Página 2');
  const spoken=await p.evaluate(()=>window.spoken);
  if(JSON.stringify(spoken)!==JSON.stringify([['es-ES','luna',.78],'stop',['es-ES','Sale la luna.',.78],'stop']))throw Error(JSON.stringify(spoken));
  await tap('A leer');await expect('Sale la luna.');
  await tap('Siguiente palabra');await expect('ca · sa');await tap('Usar mayúsculas');await expect('CA · SA');
  await tap('Sonido');await tap('Oír la palabra');await expect('Activa el sonido');await tap('Silencio');
  await p.reload();await tap('Inicio');await tap('Más aplicaciones');await tap('A leer');await expect('CA · SA');
  await p.keyboard.press('ArrowLeft');await expect('LU · NA');
  await tap('Palabra anterior');await expect('ZA · PA · TO');
  await p.setViewportSize({width:844,height:390});await tap('Ampliar');await shot('movil');
  await tap('zapato');await expect('ME ATO EL ZAPATO.');
  await tap('Siguiente palabra');await expect('LU · NA');await tap('Juntar');await expect('LUNA.');
  await tap('Usar minúsculas');await expect('luna.');
  await p.evaluate(()=>Object.defineProperty(window,'speechSynthesis',{value:undefined}));
  await tap('Oír la palabra');await expect('Sin voz en español');
  await tap('luna');await expect('Sale la luna.');
  await tap('Inicio');await tap('Más aplicaciones');await expect('Página 1');await tap('Calculadora');
  for(const key of ['2','Sumar','2','Igual'])await tap(key);
  await expect('2 + 2 = 4');
  await tap('Inicio');await tap('Chuchi y Pipa');await expect('Merienda');
  if(errors.length)throw Error(errors.join(', '));
  return {spoken,errors}
 }finally{await p.close()}
}
