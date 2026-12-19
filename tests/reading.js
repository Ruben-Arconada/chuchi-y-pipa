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
 const checkAudio=async(...expected)=>{
  const actual=await p.evaluate(()=>window.spoken.splice(0));
  if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error('audio '+JSON.stringify({expected,actual}));
  return actual
 };
 try{
  // Identify the embedded recording submitted to the media element. A clip stays
  // active until the app pauses that same element, so missing stops are observable.
  await p.addInitScript(()=>{
   window.spoken=[];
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
  await p.goto(page.url());
  await tap('Inicio');await expect('Página 1 de 3');await shot('inicio');
  await tap('Más aplicaciones');await expect('Página 2 de 3');await shot('menu');
  await tap('Aplicaciones anteriores');await expect('Calculadora');
  await p.keyboard.press('ArrowRight');await expect('A leer');
  await tap('A leer');await expect('luna. Toca el dibujo');await shot('palabra');
  const opening=await p.evaluate(()=>window.spoken.splice(0));
  if(opening.filter(id=>id==='welcome').length!==1)throw Error('welcome '+JSON.stringify(opening));
  await tap('Oír la palabra');await tap('Sílabas');await expect('lu · na');await shot('silabas');
  const spoken=await checkAudio('word-luna','stop:word-luna');
  const other=p.getByRole('button',{name:/^(sol|pan|pez|casa|pato|mesa|gato|sopa|mano|rana|nube|foca|pera|mapa|pelota|tomate|zapato)$/});
  await other.tap({timeout:3000});await expect('Prueba otra vez');
  await tap('luna');await expect('Sale la luna.');await shot('frase');
  await tap('Oír la frase');await tap('Inicio');await expect('Página 2');
  spoken.push(...await checkAudio('phrase-luna','stop:phrase-luna'));
  await tap('A leer');await expect('Sale la luna.');
  await tap('Siguiente palabra');await expect('ca · sa');await tap('Usar mayúsculas');await expect('CA · SA');
  await tap('Oír la palabra');await tap('Sonido');await checkAudio('word-casa','stop:word-casa');
  await tap('Oír la palabra');await expect('Activa el sonido');await checkAudio();await tap('Silencio');
  await p.reload();await tap('Inicio');await tap('Más aplicaciones');await tap('A leer');await expect('CA · SA');
  await p.keyboard.press('ArrowLeft');await expect('LU · NA');
  await tap('Palabra anterior');await expect('ZA · PA · TO');
  await p.setViewportSize({width:844,height:390});await tap('Ampliar');await shot('movil');
  await tap('zapato');await expect('ME ATO EL ZAPATO.');
  await tap('Siguiente palabra');await expect('LU · NA');await tap('Juntar');await expect('LUNA.');
  await tap('Usar minúsculas');await expect('luna.');
  await p.evaluate(()=>window.spoken.length=0);
  const cards=await p.evaluate(()=>lessons.map(({word,sentence})=>[word,sentence]));
  if(cards.length!==18)throw Error('expected 18 cards');
  for(const [word,sentence] of cards){
   await expect(word+'. Toca el dibujo');
   await tap('Oír la palabra');await tap(word);await expect(sentence);
   await tap('Oír la frase');await tap('Siguiente palabra');
   await checkAudio('word-'+word,'stop:word-'+word,'phrase-'+word,'stop:phrase-'+word)
  }
  await expect('luna. Toca el dibujo');
  await tap('Inicio');await tap('Más aplicaciones');await expect('A contar');
  await tap('Más aplicaciones');await expect('Página 1');await tap('Calculadora');
  for(const key of ['2','Sumar','2','Igual'])await tap(key);
  await expect('2 + 2 = 4');
  await tap('Inicio');await tap('Chuchi y Pipa');await expect('Merienda');
  if(errors.length)throw Error(errors.join(', '));
  return {opening,spoken,cards:cards.length,errors}
 }finally{await p.close()}
}
