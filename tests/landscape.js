async page=>{
 const browser=page.context().browser();
 const p=await browser.newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const errors=[],sizes=[];
 p.on('pageerror',err=>errors.push(String(err)));
 const btn=name=>p.getByRole('button',{name,exact:true});
 const tap=name=>btn(name).tap({timeout:3000});
 const shot=name=>p.screenshot({path:'output/playwright/landscape-'+name+'.png'});
 const check=(ok,message)=>{if(!ok)throw Error(message)};
 const expanded=async open=>{
  await p.waitForFunction(open=>document.querySelector('#options').getAttribute('aria-expanded')===String(open),open,{timeout:2000});
  check(await btn('Salir').isVisible()===open,'toolbar visibility');
 };
 async function fit(width,height,left=0,right=0,bottom=0,top=0){
  await p.setViewportSize({width,height});
  await btn('Opciones').waitFor({timeout:3000});
  const result=await p.evaluate(async ({left,right,bottom,top})=>{
   for(const [side,n] of Object.entries({left,right,bottom,top}))
    document.body.style.setProperty('--inset-'+side,n+'px');
   await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
   const rect=id=>document.getElementById(id).getBoundingClientRect();
   const c=rect('display'),b=rect('options'),root=document.documentElement;
   return {w:c.width,h:c.height,left:c.left,top:c.top,right:c.right,bottom:c.bottom,
    btnLeft:b.left,btnRight:b.right,btnWidth:b.width,btnTop:b.top,btnHeight:b.height,
    overflow:root.scrollWidth>innerWidth||root.scrollHeight>innerHeight};
  },{left,right,bottom,top});
  const rail=height-top-bottom-(width-left-right)*272/480>=104?0:48;
  const want=Math.min(width-left-right-rail,(height-top-bottom)*480/272);
  const msg=JSON.stringify({width,height,result,want});
  check(!result.overflow&&Math.abs(result.w-want)<1&&Math.abs(result.h-want*272/480)<1,msg);
  check(result.top>=top-.1&&result.left>=left-.1&&result.bottom<=height-bottom+.1,msg);
  check(result.btnWidth>=44&&result.btnHeight>=44&&result.btnTop>=top&&
        (result.right<=result.btnLeft||result.top>=result.btnTop+result.btnHeight)&&result.btnRight<=width-right+.1,msg);
  sizes.push([width,height,Math.round(result.w),Math.round(result.h)])
 }
 try{
  await p.goto(page.url());
  await btn('Inicio').waitFor();
  check(!await btn('Opciones').isVisible(),'before zoom');
  await tap('Sonido');await tap('Ampliar');await expanded(false);
  await fit(844,390);await shot('phone');
  await fit(844,390,47,47,21);await shot('safe');
  await tap('Opciones');await expanded(true);
  check(await p.evaluate(()=>document.querySelector('#display').getBoundingClientRect().right<=
   document.querySelector('#simulator').getBoundingClientRect().left),'controls cover the game');
  await tap('Silencio');await expanded(false);
  await tap('Opciones');await shot('options');await p.touchscreen.tap(26,146);await expanded(false);
  await tap('Opciones');await tap('Sonido');await expanded(false);
  await tap('Opciones');await tap('Inicio');await expanded(false);
  await tap('Aplicaciones anteriores');await tap('Calculadora');await tap('8');await tap('Multiplicar');
  await tap('Opciones');await tap('9');await expanded(false);await tap('Igual');
  check(await p.getByRole('status').textContent()==='8 × 9 = 72','a tap was lost on dismissal');
  await tap('Opciones');await tap('Cómo jugar');await p.locator('#helppanel[open]').waitFor({timeout:3000});
  await p.keyboard.press('Escape');await expanded(false);check(await btn('Opciones').isVisible(),'dialog escaped zoom');
  await tap('Opciones');await tap('Pruebas');await tap('Volver al juego');await expanded(false);
  await tap('Opciones');await p.keyboard.press('Escape');await expanded(false);
  await fit(568,320);await fit(667,375);await fit(932,430,59,59,21);
  await fit(812,310,44,44,21);await fit(740,258,20,20,12);await tap('Opciones');await tap('Pruebas');await tap('Volver al juego');
  await fit(1024,768);await shot('tablet');
  await tap('Opciones');await expanded(true);await tap('Opciones');await expanded(false);
  await fit(1180,820,0,0,20,24);await fit(1366,1024,0,0,20,24);
  await fit(844,390);await tap('Opciones');await p.setViewportSize({width:390,height:844});
  await btn('Opciones').waitFor({state:'hidden',timeout:3000});
  check(await btn('Salir').isVisible(),'portrait controls missing');
  await fit(844,390);await expanded(false);await tap('Opciones');await tap('Salir');
  check(await btn('Ampliar').isVisible()&&!await btn('Opciones').isVisible(),'exit zoom');
  await tap('Ampliar');await p.keyboard.press('Escape');await btn('Ampliar').waitFor({timeout:3000});
  await page.setViewportSize({width:1280,height:850});await page.reload();
  await page.getByRole('button',{name:'Ampliar'}).click();
  check(await page.getByRole('button',{name:'Salir'}).isVisible()&&!await page.locator('#options').isVisible(),'desktop changed');
  await page.getByRole('button',{name:'Salir'}).click();
  check(!errors.length,errors.join(', '));
  return {sizes,errors}
 }finally{await p.close()}
}
