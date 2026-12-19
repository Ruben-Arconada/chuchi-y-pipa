async page=>{
 const events=[],errors=[];
 page.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>page.getByRole('button',{name,exact:true});
 const click=async name=>{await btn(name).click({timeout:5000});events.push(await page.getByRole('status').textContent())};
 const shot=async n=>page.screenshot({path:'output/playwright/'+n+'.png'});
 const wait=async t=>page.getByRole('status').filter({hasText:t}).waitFor({state:'attached',timeout:6500});
 await page.setViewportSize({width:1280,height:850});await wait('Qué hacemos');await shot('bunny');
 await click('Chuchi');await wait('Toca a Pipa para un abrazo');await shot('hug-hint');
 await click('Pipa');await wait('Abrazo de hermanos');await page.waitForTimeout(1150);await shot('hug');
 await wait('Qué hacemos');await click('Pipa');await click('Chuchi');await wait('Abrazo de hermanos');await wait('Qué hacemos');
 return {events,errors}
}
