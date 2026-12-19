async page=>{
 const p=await page.context().browser().newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const errors=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name,exact:true});
 const tap=async(...names)=>{for(const name of names)await btn(name).tap({timeout:3500})};
 const shot=name=>p.screenshot({path:'output/playwright/bath-'+name+'.png'});
 const saved=()=>p.evaluate(()=>localStorage.getItem(careKey));
 async function step(name,next,picture){
  await btn(next).waitFor({timeout:3500});
  const status=await p.getByRole('status').textContent();
  if(!status.includes(name))throw Error(name+' expected, got '+status);
  await shot(picture)
 }
 try{
  await p.goto(page.url());
  await p.waitForFunction(()=>navigator.serviceWorker?.controller,null,{timeout:15000});
  await p.context().setOffline(true);await p.reload();
  await tap('Sonido','Ampliar','Casa','Baño','Chuchi');await shot('menu');
  await tap('Bañera');await step('Chuchi','Enjabonar','start');
  await tap('Enjabonar');await step('Chuchi','Aclarar','chuchi');
  await tap('Patito','Aclarar');await step('Chuchi','Secar','rinse');
  await tap('Secar');await step('Chuchi','Volver al baño','dry');
  await tap('Volver al baño','Pipa','Bañarse','Enjabonar');await step('Pipa','Aclarar','pipa');
  await tap('Volver','Casa','Ropa','Pipa','Peto','Ropa amarillo','Pelo menta');
  await tap('Casa','Dormir','Dormir a Chuchi','Casa','Baño');
  const before=await saved();
  await tap('Bañarse','Enjabonar');await step('Pipa','Aclarar','color');
  await tap('Aclarar','Secar','Volver al baño');
  if(!before||before!==await saved())throw Error('Bath changed the saved siblings');
  await tap('Pipí','Tirar de la cadena','Lavarse las manos','Casa','Dormir');
  await btn('Despertar a Chuchi').waitFor({timeout:3500});
  if(errors.length)throw Error(errors.join(', '));
  return {offline:true,errors}
 }catch(err){await shot('failed');throw Error(err+' '+errors.join(', '))}
 finally{await p.context().setOffline(false);await p.close()}
}
