async page=>{
 const events=[],errors=[];
 page.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>page.getByRole('button',{name,exact:true});
 const txt=()=>page.getByRole('status').textContent();
 const click=async name=>{await btn(name).click({timeout:5000});events.push(await txt())};
 const shot=async n=>page.screenshot({path:'output/playwright/'+n+'.png'});
 const wait=async t=>page.getByRole('status').filter({hasText:t}).waitFor({state:'attached',timeout:6000});
 const point=await btn('Merienda').boundingBox();
 await page.mouse.move(point.x+35,point.y+22);await page.mouse.down();await page.waitForTimeout(500);
 await wait('Qué hacemos');await page.mouse.move(2,2);await page.mouse.up();await wait('Qué hacemos');
 await click('Merienda');await click('Pipa');await click('Pipa');await click('Chuchi');await wait('Qué hacemos');
 await click('Chuchi');await click('Pelota');await click('Chuchi');
 for(const pet of ['Pipa','Chuchi','Pipa']){await wait('¡Toca a '+pet);await click(pet)}
 await wait('Qué hacemos');await click('Mimos');await click('Chuchi');await wait('Repite la canción');
 await click('Chuchi');await click('Repetir');await wait('Repite la canción');await shot('echo');
 for(const pet of ['Pipa','Chuchi','Pipa'])await click(pet);
 await wait('Ha florecido');await shot('flower');await page.reload();await wait('Ha florecido');
 await click('Recuerdos');await click('Siguiente');await click('Siguiente');await shot('memory');await click('Volver');
 await click('Otro día');await wait('Qué hacemos');await page.setViewportSize({width:390,height:844});await shot('portrait');
 await page.setViewportSize({width:844,height:390});await shot('mobile');await click('Ampliar');await shot('zoom');
 return {events,errors}
}
