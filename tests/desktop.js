async page=>{
 const errors=[];
 page.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>page.getByRole('button',{name,exact:true});
 const txt=()=>page.getByRole('status').textContent();
 const click=async name=>btn(name).click({timeout:3000});
 const shot=async n=>page.screenshot({path:'output/playwright/'+n+'.png'});
 const expect=async value=>{const output=await txt();if(!output.includes(value))throw new Error(value+' expected, got '+output)};
 await page.setViewportSize({width:1280,height:850});
 await page.reload();await btn('Inicio').waitFor();
 await click('Pelota');await click('Pipa');await click('Inicio');
 await expect('Mi ordenador');await shot('ordenador');
 await click('Aplicaciones anteriores');await click('Calculadora');await expect('0');
 for(const k of ['2','Sumar','3','Igual'])await click(k);
 await expect('2 + 3 = 5');await shot('calculadora');
 await click('Inicio');await click('Más aplicaciones');await click('Chuchi y Pipa');await page.getByRole('status').filter({hasText:'¡Toca a Chuchi'}).waitFor({state:'attached',timeout:2000});
 await click('Inicio');await click('Aplicaciones anteriores');await click('Calculadora');await expect('2 + 3 = 5');
 await click('Borrar todo');
 await page.keyboard.type('12.6/3=');await expect('12,6 ÷ 3 = 4,2');
 await click('Dividir');await click('0');await click('Igual');await expect('No se divide por cero');
 await click('Borrar una cifra');await expect('0');
 await page.reload();await btn('Inicio').waitFor();
 const sizes=[];
 for(const [width,height] of [[320,568],[390,844],[568,320],[667,375],[844,390],[1024,768],[1280,850]]){
  await page.setViewportSize({width,height});
  const fit=await page.evaluate(()=>{
   const root=document.documentElement;
   const box=document.querySelector('.case').getBoundingClientRect();
   const bar=document.querySelector('nav').getBoundingClientRect();
   return {top:box.y,foot:bar.bottom,width:root.scrollWidth,height:root.scrollHeight}
  });
  if(fit.top<0||fit.foot>height+1||fit.width>width+1)throw Error(JSON.stringify({width,height,fit}));
  sizes.push(fit);
  if(width===390||width===844)await shot('jardin-'+width)
 }
 const p=await page.context().browser().newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 try {
  await p.goto(page.url());
  const tap=async name=>p.getByRole('button',{name,exact:true}).tap({timeout:3000});
  for(const name of ['Ampliar','Inicio','Aplicaciones anteriores','Calculadora','9','Multiplicar','7','Igual'])await tap(name);
  if(await p.getByRole('status').textContent()!=='9 × 7 = 63')throw Error('touch');
  await p.screenshot({path:'output/playwright/cuentas-movil.png'});
  await tap('Inicio');await tap('Más aplicaciones');await tap('Chuchi y Pipa');await tap('Mimos');await tap('Opciones');await tap('Salir')
 }finally{await p.close()}
 return {sizes,errors}
}
