async page=>{
 const p=await page.context().browser().newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name,exact:true});
 const tap=async(...names)=>{for(const name of names)await btn(name).tap({timeout:3500})};
 const expect=async value=>{
  const output=await p.getByRole('status').textContent();
  if(!output.includes(value))throw Error(value+' expected, got '+output)
 };
 const shot=name=>p.screenshot({path:'output/playwright/home-'+name+'.png'});
 const wait=text=>p.getByRole('status').filter({hasText:text}).waitFor({state:'attached',timeout:6500});
 const saved=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(careKey)).siblings);
 const verify=ok=>{if(!ok)throw Error('Incorrect saved care state')};
 try{
  await p.goto(page.url());
  await tap('Sonido','Ampliar');await shot('garden');
  await tap('Opciones','Pruebas');
  await p.locator('#capacity summary').tap();
  await p.locator('#freespace').fill('512,25');
  if(!(await p.locator('#balance').textContent()).includes('Quedarían'))throw Error('Missing storage estimate');
  await p.locator('#freespace').fill('1');
  if(!(await p.locator('#balance').textContent()).includes('Faltarían'))throw Error('Missing storage warning');
  await tap('Volver al juego');
  await tap('Inicio');await shot('menu');await tap('Mi casa');await shot('map');
  await tap('Ropa','Peto','Ropa amarillo','Pelo menta');await expect('Chuchi. Peto');await shot('chuchi');
  await tap('Pipa','Vestido','Ropa violeta','Pelo canela');await shot('pipa');
  await tap('Casa','Salón');await expect('Pelota');await shot('salon');
  await tap('Pelota','Chuchi');await wait('¡Toca a Pipa');
  for(const name of ['Pipa','Chuchi','Pipa']){await wait('¡Toca a '+name);await tap(name)}
  await wait('Qué hacemos');await tap('Casa','Cocina','Pipa','Bocadillo');await expect('¡Qué rico, Pipa!');await shot('kitchen');
  await tap('Chuchi','Sopa','Casa','Baño');await shot('bath');
  await tap('Pipa','Pipí');await expect('Pipa hace pipí');await shot('curtain');
  await tap('Tirar de la cadena');await shot('sink');await tap('Lavarse las manos');await expect('¡Manos limpias!');
  await tap('Chuchi','Caca');await expect('Chuchi hace caca');await tap('Tirar de la cadena','Lavarse las manos');
  await tap('Casa','Dormir');await shot('beds');
  await tap('Dar a Tito a Chuchi','Dormir a Chuchi','Casa','Jardín','Pelota');await shot('solo');
  await tap('Comer','Pera');await expect('¡Qué rico, Pipa!');await tap('Chuchi duerme');
  await tap('Dar a Lola a Pipa','Dormir a Pipa');await shot('asleep');
  await tap('Inicio','Más aplicaciones','Cuentos','Más cuentos','El faro','Página siguiente','Inicio','Aplicaciones anteriores','Chuchi y Pipa');
  await expect('Chuchi duerme con Tito');await expect('Pipa duerme con Lola');
  await p.waitForFunction(()=>navigator.serviceWorker?.controller);
  await p.context().setOffline(true);await p.reload();await tap('Ampliar');await shot('night');
  const [chuchi,pipa]=await saved();
  verify(chuchi.asleep&&pipa.asleep&&chuchi.toy&&pipa.toy&&chuchi.meal===1&&pipa.meal===0);
  verify(chuchi.fur===3&&chuchi.style===2&&chuchi.fabric===3&&pipa.fur===2&&pipa.style===3&&pipa.fabric===4);
  verify(await p.evaluate(()=>speech===null&&!needsWelcome&&s.mask===2));
  await tap('Despertar a Pipa','Guardar a Lola','Casa','Salón');await expect('Chuchi está durmiendo');
  await tap('Dormitorio','Despertar a Chuchi','Casa','Jardín');await expect('Merienda');await shot('changed');
  await tap('Casa','Ropa','Chuchi','Pijama','Pipa','De rayas','Casa','Salón');await shot('clothes');
  await tap('Casa','Dormir','Dormir a Chuchi','Dormir a Pipa','Dar a Lola a Pipa');await shot('sleepwear');
  await tap('Casa','Baño');await expect('Dulces sueños');
  await tap('Casa','Ropa','Chuchi','De siempre','Pelo rosa','Ropa turquesa','Pipa','De siempre','Pelo lila','Ropa rosa','Casa','Dormir');
  await expect('Dulces sueños');await shot('classic');
  await tap('Despertar a Chuchi','Despertar a Pipa','Casa','Salón');await shot('toys');
  if(errors.length)throw Error(errors.join(', '));
  return {offline:true,errors}
 }catch(err){await shot('failed');throw Error(err+' '+errors.join(', '))}finally{await p.context().setOffline(false);await p.close()}
}
