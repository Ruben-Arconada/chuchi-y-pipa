const atlas=ATLAS_DATA,sheet=new Image(),$=id=>document.getElementById(id);
const display=$('display'), ctx=display.getContext('2d',{alpha:false});
ctx.imageSmoothingEnabled=false;
const storageKey='chuchi.pipa.v1';
let saved;
try{saved=JSON.parse(localStorage.getItem(storageKey))}catch{}
const valid=saved&&Number.isInteger(saved.day)&&saved.day>=1&&saved.day<=99&&Number.isInteger(saved.mask)&&saved.mask>=0&&saved.mask<8;
let s=valid?fresh(saved.day,saved.mask,saved.roles&7):fresh(),tick=0,delay=0,held=null,pending=null,mute=false,sound,stepMs=120;
function save(){
 try{localStorage.setItem(storageKey,JSON.stringify({day:s.day,mask:s.mask,roles:s.roles}))}
 catch{$('storage').hidden=false}
}
function play(note){
 if(mute||!sound||note===undefined)return;
 const list=note==='win'?[523,659,784,1047]:[({'ding':784,'hint':392,0:523,1:659})[note]];
 list.forEach((f,i)=>{
   const a=sound.createOscillator(),v=sound.createGain(),now=sound.currentTime+i*.12;
   a.type='sine';a.frequency.value=f;v.gain.setValueAtTime(.001,now);v.gain.exponentialRampToValueAtTime(.10,now+.015);v.gain.exponentialRampToValueAtTime(.001,now+.29);
   a.connect(v);v.connect(sound.destination);a.start(now);a.stop(now+.31)
 })
}
function draw(k,x,y){
 const [a,b,w,h]=atlas[k];ctx.drawImage(sheet,a,b,w,h,x,y,w,h)
}
function petSprite(i,pose,x,lift){
 dressPet(i,pose,x,184-lift)
}
function hugScene(t){
 // Fixed steps shared by the approach and the return. The pose changes at contact.
 const n=Math.min(t,23-t,6);
 const dx=[0,5,16,32,49,61,68][n],lift=[0,4,8,10,8,4,0][n];
 const together=n===6;
 const bounce=together&&t%6<3?2:0;
 if(!care.inside)draw('grass',64,172);
 for(let i=0;i<2;i++){
   const x=i?354-dx:126+dx;
   if(!care.inside)draw('shadow',x-58,174)
   petSprite(i,together?'joy':n>2?'wave':'up',x,lift+bounce);
   draw(pets[i],x-44,185)
 }
 if(together){
   draw('embrace',205,148-bounce);
   draw('love',238,40-bounce);
   for(let i=0;i<3;i++){
     const a=(t-6+i*4)%12;
     draw('small',104-a*3,156-a*8);draw('small',356+a*3,156-a*8)
   }
   draw('star',122,88+bounce*2);draw('star',342,88+bounce*2)
 }
}
function drawGarden(p,t,home,garden,done,happy){
 const bloom=count(s)===3?3+(s.day-1)%3:count(s);
 draw('pot'+bloom,206,108);
 const talking=home||garden?greetingPet():-1;
 const cx=[126,354],social=talking<0&&home&&s.buddy<0&&!s.glow&&tick%112>=88,which=(tick>>4)%2;
 for(let i=0;i<2;i++){
   const x=cx[i],active=(s.glow&&s.pet===i)||(p==='memory'&&(role(s,s.act)^(s.act===2?1:0))===i);
   let pose=tick%8<4?'idle':'up';
   if((tick+i*23)%41===1)pose='blink';
   if(social)pose=i===which?'wave':'joy';
   if(active||talking===i)pose='wave';
   if(happy)pose='joy';
   const lift=(active&&s.glow>2||happy&&t%6<3)?6:0;
   petSprite(i,pose,x,lift);
   if((home||garden)&&care.siblings[i].toy){
    const close=s.buddy===i;
    place('toy'+i,x+(i?1:-1)*(close?32:63),close?149-lift:158,50,56)
   }
   draw(pets[i],x-44,183);
   if(talking===i||(active&&(home||garden))||happy||social)draw('small',x-10,46-(tick%4)*2);
   if(s.buddy===1-i&&!s.glow)draw('small',x-10,46-(tick%4)*2);
   if(p==='pick'||(s.turn===i&&['share','catch'].includes(p)))draw('arrow',x-14,45+(tick%4<2?0:4));
   if(home&&(s.mask===7||tick%28<7))draw('star',x+(i?66:-80),88+(tick%4)*2);
 }
 if(home||garden){
   if(garden||social){
     draw('star',198,96+(tick%4)*2);draw('star',266,120-(tick%4)*2);
   }
   if(social)draw('small',172+(tick%112-88)*5,84);
   if(garden&&s.glow)for(let i=0;i<5;i++)draw('small',36+i*94,52+((10-s.glow)*10+i*41)%118)
 }else if(!done){
   const from=cx[s.first],to=cx[1-s.first];
   if(p==='pick'||p==='memory')draw(items[s.act],220,64);
   if(p==='share'||p==='pass'){
     draw('fruit',from-20,132);
     const f=p==='pass'?Math.min(1,t/7):.28;
     draw('fruit',Math.round(from+(to-from)*f)-20,Math.round(132-80*4*f*(1-f)))
   }
   if(p==='flight'||p==='catch'){
     const f=p==='catch'?1:t/6,start=cx[1-s.turn],end=cx[s.turn];
     draw('ball',Math.round(start+(end-start)*f)-20,Math.round(127-82*4*f*(1-f)))
   }
   if(p==='listen'||p==='echo'||p==='duet'){
     for(let i=0;i<3;i++){
       const shown=p==='echo'||p==='duet'||t>=3+6*i;
       if(shown)draw(p==='echo'&&i<s.step?'love':'note'+s.seq[i],178+i*44,56);
       else draw('empty',184+i*44,63)
     }
     if(s.glow){draw('full',cx[s.pet]-12,42)}
   }
 }
}
const calc=createCalculator();
let app=care.anySleeping()?'house':'game',menuPage=0;
if(app==='game')care.enter('play');
const homeKey=zones.length, firstApp=homeKey+1, firstArrow=firstApp+shortcuts.length;
const firstDigit=firstArrow+menuArrows.length,firstRead=firstDigit+keypad.length;
const firstCover=firstRead+readingControls.length;
const firstCount=firstCover+covers.length;
const firstShelf=firstCount+countControls.length,firstCare=firstShelf+shelfArrows.length;
const rects=[...zones,homeZone,...shortcuts.map(e=>e[2]),...menuArrows.map(e=>e[1]),
 ...keypad.map(e=>e[1]),...readingControls.map(e=>e[1]),...covers.map(e=>e[1]),...countControls.map(e=>e[1]),
 ...shelfArrows.map(e=>e[1]),...careZones.map(e=>e[1])];
const appNames={game:'Chuchi y Pipa',house:'Mi casa',menu:'Mi ordenador',calc:'Calculadora',read:'A leer',stories:'Cuentos',count:'A contar'};
$('screen').setAttribute('aria-label',appNames[app]);
const countKey='chuchi.pipa.contar.v1';
let lastTask;
try{lastTask=Number(localStorage.getItem(countKey))}catch{}
const counting=createCounting(lastTask);
const readingKey='chuchi.pipa.lectura.v1';
const storyKey='chuchi.pipa.cuentos.v1';
let preferences,bookmarks;
try{preferences=JSON.parse(localStorage.getItem(readingKey))}catch{}
try{bookmarks=JSON.parse(localStorage.getItem(storyKey))}catch{}
const reader=createReader(preferences);
const library=createLibrary(bookmarks);
const readingApp=()=>app==='read'||app==='stories';
const onPage=i=>Math.floor(i/appsPerPage)===menuPage;
function visible(k){
 if(k===homeKey)return app!=='menu';
 if(k<homeKey)return app==='game'&&!care.anySleeping();
 if(k<firstArrow)return app==='menu'&&onPage(k-firstApp);
 if(k<firstDigit)return app==='menu'&&menuPages>1;
 if(k<firstRead)return app==='calc';
 if(k>=firstCare){
  if(app==='game'&&!['home','garden'].includes(s.phase))return false;
  return (app==='game'||app==='house')&&care.controls().includes(careZones[k-firstCare][0])
 }
 if(k>=firstShelf)return app==='stories'&&!library.view()&&books.length>3;
 if(k>=firstCount)return app==='count';
 if(k>=firstCover)return app==='stories'&&!library.view()&&Math.floor((k-firstCover)/3)===library.shelf;
 const key=readingControls[k-firstRead][0];
 if(app==='stories')return !!library.view()&&!['left','right'].includes(key);
 if(app!=='read')return false;
 return !['left','right'].includes(key)||!reader.view().solved
}
function available(k){
 if(k>=firstCount&&k<firstShelf&&counting.view().solved&&['left','right'].includes(countControls[k-firstCount][0]))return false;
 return k>=0 && k<rects.length && visible(k) && (k>=homeKey||enabled(s,k))
}
function offset(k){return held?.k===k?3:0}
function miniature(id,x,y,w,h){
 const [a,b,sw,sh]=atlas[id];ctx.drawImage(sheet,a,b,sw,sh,x,y,w,h)
}
function drawMenu(){
 draw('meadow',0,0);
 draw('menuTitle',125,14);draw('star',100,21);draw('star',364,21);
 const names=[];
 for(const [i,[name,label,[x,top]]] of shortcuts.entries()){
  if(!onPage(i))continue;
  const y=top+offset(firstApp+i);
  names.push(label);
  draw('app'+name,x,y);
  if(name==='game'){
   for(let j=0;j<2;j++)dressPet(j,care.siblings[j].asleep?'blink':j?'joy':'wave',x+47+j*77,y+111,.66);
   draw('small',x+73,y+13)
  }else if(name==='house'){
   draw('cottage',x+24,y+12);draw('star',x+16,y+33);draw('star',x+139,y+21)
  }else if(name==='calc'){
   draw('pocket',x+46,y+13);draw('star',x+18,y+28);draw('star',x+134,y+70)
  }else if(name==='read'){
   draw('letterA',x+31,y+23);draw('lettera',x+87,y+48);
   draw('star',x+114,y+22);draw('star',x+14,y+78)
  }else if(name==='stories'){
   draw('storyBook',x+23,y+16);
   draw('small',x+76,y+8);draw('star',x+8,y+66);draw('star',x+144,y+26)
  }else if(name==='count'){
   draw('abacus',x+26,y+14);draw('star',x+10,y+16);draw('star',x+142,y+74)
  }
  if(names.length===1&&i===shortcuts.length-1){
   miniature('0wave',56,102,96,102);miniature('1joy',330,101,96,102)
  }
 }
 if(menuPages>1){
  draw('menuBack',3,114+offset(firstArrow));draw('menuArrow',427,114+offset(firstArrow+1));
  for(let n=0;n<menuPages;n++){
   const x=240+(n-(menuPages-1)/2)*23;
   ctx.fillStyle='#503550';ctx.beginPath();ctx.arc(x,251,7,0,Math.PI*2);ctx.fill();
   ctx.fillStyle=n===menuPage?'#fe7098':'#fff9e2';ctx.beginPath();ctx.arc(x,251,5,0,Math.PI*2);ctx.fill()
  }
 }
 return 'Mi ordenador. Página '+(menuPage+1)+' de '+menuPages+'. '+names.join('. ')
}

// A single combined clip lets both siblings speak on one tap, including on iOS.
const clips=VOICE_BANK,changeAt=VOICE_CHANGE;
let speech=null,voiceHint='',needsWelcome=false;
function stopReading(){
 if(speech){
  speech.onerror=speech.onended=null;
  speech.pause();speech=null
 }
 $('hello').removeAttribute('data-active');
 voiceHint=''
}
function playClip(id,autoplay=false){
 stopReading();
 if(mute){voiceHint='Activa el sonido';return}
 needsWelcome=false;
 const clip=new Audio('data:audio/mpeg;base64,'+clips[id]);
 speech=clip;
 clip.dataset.clip=id;
 if(id==='welcome')$('hello').setAttribute('data-active','');
 function finish(error){
  if(clip!==speech)return;
  speech=null;
  if(error&&autoplay){
   needsWelcome=true
  }else{
   $('hello').removeAttribute('data-active');
   if(error)voiceHint='Sin voz'
  }
  render()
 }
 clip.onended=()=>finish(false);
 clip.onerror=()=>finish(true);
 try{clip.play()?.catch(()=>finish(true))}catch{finish(true)}
}
function greetingPet(){
 const id=speech?.dataset.clip;
 if(id==='welcome')return Number(speech.currentTime>=changeAt);
 if(id==='hello-0'||id==='hello-1')return Number(id.at(-1));
 return -1
}
function readAloud(){
 if(app==='stories'){
  const {book,number}=library.view();
  playClip(book.id+'-'+(number+1))
 }else{
  const {solved,word}=reader.view();
  playClip((solved?'phrase-':'word-')+word)
 }
}
function useReader(key){
 if(key==='listen'){readAloud();return render()}
 stopReading();
 if(app==='stories'&&key!=='case'){
  if(key==='split')library.close();
  else library.move(key==='next'?1:-1);
  try{localStorage.setItem(storyKey,JSON.stringify(library.marks))}catch{}
  play('ding');return render()
 }
 play(reader.press(key));
 const {word,upper,split}=reader.view();
 try{localStorage.setItem(readingKey,JSON.stringify({word,upper,split}))}catch{}
 render()
}
function readingLabel(key){
 const {choices,toggle,upper,solved}=reader.view();
 if(app==='stories')return {case:upper?'Usar minúsculas':'Usar mayúsculas',
   back:library.view().number?'Página anterior':'Volver a los cuentos',split:'Mis cuentos',
   listen:'Oír la página',next:library.view().last?'Fin':'Página siguiente'}[key];
 return {case:upper?'Usar minúsculas':'Usar mayúsculas',left:choices[0],right:choices[1],
   back:'Palabra anterior',split:toggle,listen:solved?'Oír la frase':'Oír la palabra',next:'Siguiente palabra'}[key]
}
const font=size=>'bold '+size+'px "Arial Rounded MT Bold", "Trebuchet MS", system-ui, sans-serif';
function control(name,id){
 const n=readingControls.findIndex(([key])=>key===name);
 const [x,y]=readingControls[n][1];draw(id,x,y+offset(firstRead+n))
}
function drawControls(middle,next){
 control('case','readAa');control('back','readBack');control('split',middle);
 control('listen',voiceHint?(mute?'readMuted':'readNoVoice'):'readListen');
 control('next',next);
}
function drawReading(){
 const {word,chunks,prompt,index,choices,solved,toggle}=reader.view();
 draw('readSky',0,0);
 drawControls('read'+toggle,'readNext');
 ctx.save();
 ctx.textBaseline='middle';ctx.textAlign='center';ctx.font=font(40);
 const gap=21;
 const widths=chunks.map(part=>ctx.measureText(part).width);
 const total=widths.reduce((a,b)=>a+b)+(chunks.length-1)*gap;
 ctx.save();ctx.translate(240,31);ctx.scale(Math.min(1,282/total),1);
 let x=-total/2;
 chunks.forEach((part,i)=>{
   ctx.fillStyle=chunks.length===1?'#452e49':['#84306a','#195c85','#84306a'][i];
   ctx.fillText(part,x+widths[i]/2,0);
   x+=widths[i]+gap;
   if(i<chunks.length-1){
    ctx.fillStyle='#98688c';ctx.beginPath();ctx.arc(x-gap/2,1,3,0,Math.PI*2);ctx.fill()
   }
 });
 ctx.restore();
 ctx.fillStyle='#402e50';ctx.font=font(15);
 ctx.fillText((index+1)+'/'+lessons.length,447,79,49);
 ctx.font=font(solved?23:19);
 ctx.fillText(prompt,240,77,357);
 ctx.restore();
 if(solved){
  draw('found',153,94);draw('pic_'+word,184,101);
  miniature('0joy',24,91,112,119);miniature('1joy',343,91,112,119);
  draw('small',119,101);draw('small',337,97);draw('star',22,129);draw('star',440,125)
 }else{
  for(const [i,name] of ['left','right'].entries()){
   const [x,y]=readingControls[i+1][1];
   control(name,'choice');
   draw('pic_'+choices[i],x+31,y+7+offset(firstRead+i+1))
  }
 }
 return chunks.join(' · ')+'. '+(solved?'¡Muy bien! ':'')+prompt+(voiceHint?' '+voiceHint:'')
}
function drawStories(){
 const current=library.view();
 if(!current){
  draw('meadow',0,0);draw('libraryTitle',125,10);
  miniature('menuBack',60,2+offset(firstShelf),50,50);
  miniature('menuArrow',418,2+offset(firstShelf+1),50,50);
  miniature('counter',361,11,49,32);
  roomText((library.shelf+1)+'/'+Math.ceil(books.length/3),386,26,16,43);
  ctx.save();ctx.fillStyle='#452e49';ctx.textBaseline='middle';ctx.textAlign='center';ctx.font=font(16);
  for(const [i,{id,cover,pages}] of books.entries()){
   if(Math.floor(i/3)!==library.shelf)continue;
   const [x,top]=covers[i][1],y=top+offset(firstCover+i);
   draw('book'+i,x,y);miniature('pic_'+cover,x+27,y+30,104,86);
   const mark=library.marks[id];
   ctx.fillText(mark?'Pág. '+(mark+1)+' de '+pages.length:pages.length+' páginas',x+79,y+171,95)
  }
  ctx.restore();
  return 'Mis cuentos. '+books.slice(library.shelf*3,library.shelf*3+3).map(b=>b.title).join('. ')
 }
 const {book,number,page,last}=current;
 const lines=reader.view().upper?page.lines.map(line=>line.toUpperCase()):page.lines;
 draw('meadow',0,0);
 miniature('counter',55,11,62,28);
 draw('story'+books.indexOf(book),125,9);draw('bookPage',6,55);
 drawControls('shelf',last?'end':'readNext');
 if(page.pet===2){
  miniature('0joy',15,66,48,51);miniature('1joy',61,66,48,51)
 }else{
  miniature(page.pet+(last?'joy':'wave'),42,60,44,47);
  ctx.save();ctx.textBaseline='middle';ctx.textAlign='center';ctx.font=font(15);
  ctx.fillStyle=page.pet?'#5c3277':'#893255';ctx.fillText(pets[page.pet],64,117);
  ctx.restore()
 }
 miniature('pic_'+page.picture,20,127,88,72);
 ctx.save();ctx.fillStyle='#452e49';ctx.textBaseline='middle';ctx.textAlign='center';
 ctx.font=font(16);ctx.fillText((number+1)+'/'+book.pages.length,86,26,54);
 // Keep natural line breaks and use a single point size for the whole paragraph.
 ctx.textAlign='left';
 let size=25;
 ctx.font=font(size);
 while(size>17&&lines.some(line=>ctx.measureText(line).width>328))ctx.font=font(--size);
 const step=Math.round(size*1.33);
 lines.forEach((text,i)=>{
  const y=130+(i-(lines.length-1)/2)*step;
  const [first,second]=text.split(' · ');
  ctx.fillStyle=second?'#84306a':'#392c44';
  ctx.fillText(first,132,y,328);
  if(second){
   ctx.fillStyle='#98688c';ctx.fillText(' · ',132+ctx.measureText(first).width,y);
   ctx.fillStyle='#195c85';ctx.fillText(second,132+ctx.measureText(first+' · ').width,y)
  }
 });
 ctx.restore();
 return book.title+'. Página '+(number+1)+' de '+book.pages.length+'. '+lines.join(' ')+(voiceHint?' '+voiceHint:'')
}
function drawCounting(){
 const {op,a,b,picture,index,solved,retry,answer,choices}=counting.view();
 const plus=op==='+',simple=op==='count';
 const question=simple?'¿Cuántos hay?':plus?'¿Cuántos en total?':'¿Cuántos quedan?';
 const formula=simple?question:a+' '+op+' '+b+' = '+(solved?answer:'?');
 draw('readSky',0,0);draw('countTray',88,66);
 miniature('counter',403,16,70,30);
 ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#422b50';
 ctx.font=font(16);ctx.fillText((index+1)+'/'+mathTasks.length,438,31);
 ctx.font=font(simple?29:34);ctx.fillText(formula,240,30,280);
 for(let i=0;i<2;i++){
  miniature(i+(solved?'joy':'wave'),i?393:3,87,84,89);
  if(solved)draw('small',i?426:34,65)
 }
 // Two groups for addition. In subtraction only the crossed-out items leave.
 function group(n,cx,columns,w){
  const rows=Math.ceil(n/columns);
  const h=Math.round(w*92/112);
  for(let i=0;i<n;i++){
   const row=Math.floor(i/columns),size=Math.min(columns,n-row*columns);
   const x=Math.round(cx+(i%columns-size/2)*w);
   const y=Math.round(115+(row-rows/2)*h);
   const crossed=op==='−'&&i>=answer;
   ctx.globalAlpha=crossed ? .4 : 1;
   miniature('pic_'+picture,x,y,w,h);
   ctx.globalAlpha=1;
   if(crossed){
    ctx.strokeStyle='#bd2751';ctx.lineWidth=4;ctx.lineCap='round';
    ctx.beginPath();ctx.moveTo(x+w*.2,y+h*.86);ctx.lineTo(x+w*.8,y+h*.14);ctx.stroke()
   }
  }
 }
 if(plus){
  const width=Math.min(68,Math.floor(118/Math.min(3,Math.max(a,b))));
  group(a,168,3,width);group(b,312,3,width);
  ctx.font=font(31);ctx.fillText('+',240,115)
 }else group(a,240,5,a>5?51:Math.min(82,Math.floor(284/a)));
 const feedback=solved?'¡Muy bien!':retry?'Prueba otra vez':simple?'Toca el número':question;
 ctx.font=font(18);ctx.fillStyle=solved?'#17633e':retry?'#993352':'#493453';
 ctx.fillText(feedback,240,170);
 for(const [i,[key,[x,top,w]]] of countControls.entries()){
  const y=top+offset(firstCount+i);
  if(key==='next'||key==='back'){draw(key==='next'?'countNext':'countBack',x,y);continue}
  const value=choices[i-1],correct=value===answer;
  const dim=!correct&&(solved||retry);
  draw(dim?'countRetry':solved?'countSolved':'countAnswer',x,y);
  ctx.fillStyle=dim?'#705c7c':'#422b50';ctx.font=font(37);
  ctx.fillText(value,x+w/2,y+26);
  if(solved&&correct)draw('star',x+w-34,y+16)
 }
 ctx.restore();
 return formula+' '+feedback+(solved&&simple?' '+answer:'')
}
function useCounting(key){
 stopReading();play(counting.press(key));
 try{localStorage.setItem(countKey,counting.view().index)}catch{}
 render()
}
function drawCalculator(){
 draw('desk',0,0);
 draw('note0',69,17);draw('note1',110,17);
 const value=calc.display(),formula=calc.expression();
 ctx.save();
 ctx.textAlign='right';ctx.textBaseline='middle';
 ctx.fillStyle='#625576';ctx.font='bold 16px system-ui, sans-serif';
 ctx.fillText(formula,459,19,300);
 ctx.fillStyle='#392d49';
 ctx.font='bold '+(value.length>10?23:32)+'px "Arial Rounded MT Bold",system-ui,sans-serif';
 ctx.fillText(value,459,formula?43:35,300);
 ctx.restore();
 for(const [i,[key,[x,y]]] of keypad.entries()){
  draw(key==='⌫'?'erase':'key'+key,x,y+offset(firstDigit+i))
 }
}
function drawDay(){
 // Use the rounded left end and the numbered part of the day badge, without its sun.
 const [a,b]=atlas.sunBox,[c,d]=atlas['day'+s.day];
 ctx.drawImage(sheet,a,b,8,32,51,7,8,32);
 ctx.drawImage(sheet,c+30,d,58,32,59,7,58,32)
}
function drawGame(){
 if(care.anySleeping())return drawSolo();
 const {phase:p,age:t}=s,home=p==='home',garden=p==='garden',done=p==='win',happy=done||p==='duet'||(garden&&s.glow);
 const msg=promptText(s);
 draw(care.inside?'salon':'meadow',0,0);
 const talking=home||garden?greetingPet():-1;
 if(talking>=0||needsWelcome&&(home||garden)){
   header(greetings[talking]||'Toca para oír el saludo')
 }else{
   drawDay();
   draw('p'+msg,121,7);
   if(home||garden)careButton('casa','green','Casa','door');
   const x=home||garden?193:378,y=home||garden?44:7;
   draw('hearts',x,y);
   for(let i=0;i<3;i++)draw(s.mask&(1<<i)?'full':'empty',x+8+i*27,y+4)
 }
 if(p==='hug')hugScene(t);
 else drawGarden(p,t,home,garden,done,happy);
 const labels=row(s);
 for(let i=0;i<3;i++){
   const x=zones[2+i][0],y=216+(held?.k===2+i?3:0);
   if(labels[i]){
     const caption=i===1&&!home&&!garden;
     const center=labels[2]||done||p==='hug'?240:319;
     if(caption)draw('c'+labels[i],center-atlas['c'+labels[i]][2]/2,y+7);
     else draw('b'+labels[i],x,y);
   }
   if(home&&(s.mask&(1<<i)))draw('full',x+130,207);
   if(!labels[i]&&(done||p==='hug'))draw('full',x+64,228);
 }
 return [msg,...labels].join(' ')
}
function labelFor(k){
 if(k<2)return pets[k];
 if(k===5)return 'Planta';
 if(k<homeKey)return row(s)[k-2];
 if(k===homeKey)return 'Inicio';
 if(k<firstArrow)return shortcuts[k-firstApp][1];
 if(k<firstDigit)return menuArrows[k-firstArrow][0];
 if(k>=firstCare)return care.label(careZones[k-firstCare][0]);
 if(k>=firstShelf)return shelfArrows[k-firstShelf][0];
 if(k>=firstCount){
  const {choices}=counting.view();
  return {left:String(choices[0]),right:String(choices[1]),back:'Ejercicio anterior',next:'Ejercicio siguiente'}[countControls[k-firstCount][0]]
 }
 if(k>=firstCover)return covers[k-firstCover][0];
 if(k>=firstRead)return readingLabel(readingControls[k-firstRead][0]);
 const key=keypad[k-firstDigit][0];
 return keyNames[key]||key
}
function render(){
 if(!sheet.naturalWidth)return;
 let announcement;
 if(app==='game')announcement=drawGame();
 if(app==='house')announcement=drawCare();
 if(app==='menu')announcement=drawMenu();
 if(app==='read')announcement=drawReading();
 if(app==='stories')announcement=drawStories();
 if(app==='count')announcement=drawCounting();
 if(app==='calc'){drawCalculator();announcement=(calc.expression()+' '+calc.display()).trim()}
 if(app!=='menu')draw('house',4,3+offset(homeKey));
 if($('boxes').checked){
   ctx.strokeStyle='#fc145c';ctx.lineWidth=2;
   rects.forEach(([x,y,w,h],k)=>{if(available(k))ctx.strokeRect(x+1,y+1,w-2,h-2)})
 }
 if($('status').textContent!==announcement)$('status').textContent=announcement;
 buttons.forEach((b,k)=>{
   const hide=!visible(k);
   if(b.hidden!==hide)b.hidden=hide;
   if(hide)return;
   const label=labelFor(k);
   if(b.ariaLabel!==label)b.ariaLabel=label;
   const off=!available(k);
   if(b.disabled!==off)b.disabled=off
 })
}
function switchApp(next){
 stopReading();
 if(app==='stories')library.close();
 clearTimeout(pending);pending=null;held=null;app=next;
 $('screen').setAttribute('aria-label',appNames[app]);
 render()
}
function act(k){
 if(!available(k))return;
 if(k===homeKey){play('hint');return switchApp('menu')}
 if(app==='menu'){
   play('ding');
   if(k<firstArrow){
    let dest=shortcuts[k-firstApp][0];
    if(dest==='house')care.enter('map');
    if(dest==='game'){
     care.enter('play');
     if(care.room!=='play')dest='house'
    }
    return switchApp(dest)
   }
   menuPage=(menuPage+(k===firstArrow?-1:1)+menuPages)%menuPages;
   return render()
 }
 if(k>=firstCare)return useCare(careZones[k-firstCare][0]);
 if(k>=firstShelf){library.turn(k===firstShelf?-1:1);play('ding');return render()}
 if(k>=firstCount)return useCounting(countControls[k-firstCount][0]);
 if(k>=firstCover){library.open(k-firstCover);play('ding');return render()}
 if(readingApp())return useReader(readingControls[k-firstRead][0]);
 if(app==='calc'){
   const key=keypad[k-firstDigit][0];
   calc.press(key);play(key==='='?'ding':key==='C'?'hint':0);return render()
 }
 const prev=s.day+'-'+s.mask;
 const greeting=k<2&&(s.phase==='home'||s.phase==='garden');
 const note=tap(s,k);
 stopReading();
 if(greeting&&note===k){
  if(!needsWelcome&&!mute)playClip('hello-'+k)
 }
 else play(note);
 if(prev!==s.day+'-'+s.mask)save();render()
}
function soundOn(){
 if(mute)return;
 try{sound??=new AudioContext();if(sound.state==='suspended')sound.resume()}catch{}
}
function submit(k){
 if(!available(k)||pending!==null)return;
 soundOn();
 const firstTap=needsWelcome;
 function run(){
  pending=null;act(k);
  if(firstTap&&!mute){playClip('welcome');render()}
 }
 if(!delay)return run();
 pending=setTimeout(run,delay)
}
const buttons=rects.map(([x,y,w,h],k)=>{
 const b=document.createElement('button');b.className='hit';b.hidden=true;b.type='button';
 Object.assign(b.style,{left:x/4.8+'%',top:y/2.72+'%',width:w/4.8+'%',height:h/2.72+'%'});
 b.addEventListener('click',e=>{if(e.detail===0&&!held)submit(k)});
 $('screen').append(b);return b
});
function at(e){
 const q=display.getBoundingClientRect();
 const x=(e.clientX-q.left)*480/q.width,y=(e.clientY-q.top)*272/q.height;
 return rects.findIndex(([a,b,w,h],k)=>visible(k)&&x>=a&&x<a+w&&y>=b&&y<b+h)
}
$('screen').addEventListener('pointerdown',e=>{
 if(!e.isPrimary||e.button!==0||held||pending!==null)return;
 const k=at(e);if(!available(k))return;
 held={id:e.pointerId,k};$('screen').setPointerCapture(e.pointerId);e.preventDefault();soundOn();render()
});
function release(e){
 if(e.type==='pointerup'&&e.isPrimary&&!held&&needsWelcome&&at(e)===-1){
  playClip('welcome');return render()
 }
 if(!held||held.id!==e.pointerId)return;
 const k=held.k;held=null;
 if(e.type==='pointerup'&&at(e)===k)submit(k);
 render()
}
for(const ev of ['pointerup','pointercancel','lostpointercapture'])$('screen').addEventListener(ev,release);
function loop(){
 if((app==='game'||app==='house')&&!document.hidden&&!document.querySelector('dialog[open]')){
  tick++;const mask=s.mask;
  care.advance();
  if(app==='game'&&!care.anySleeping()){
   play(advance(s));if(mask!==s.mask||(s.phase==='win'&&!s.age))save()
  }
  render()
 }
 setTimeout(loop,stepMs)
}
document.addEventListener('keydown',e=>{
 if(held||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]')||optionsOpen())return;
 if(app==='count'&&['ArrowLeft','ArrowRight'].includes(e.key)){
  e.preventDefault();submit(firstCount+(e.key==='ArrowLeft'?0:3));return
 }
 if((app==='menu'||readingApp())&&['ArrowLeft','ArrowRight'].includes(e.key)){
  e.preventDefault();
  const back=e.key==='ArrowLeft';
  if(app==='menu')submit(firstArrow+(back?0:1));
  else if(app==='stories'&&!library.view())submit(firstShelf+(back?0:1));
  else submit(firstRead+readingControls.findIndex(([k])=>k===(back?'back':'next')));
  return
 }
 if(app!=='calc')return;
 if(e.key==='Enter'&&e.target.closest('button'))return;
 const key=({Enter:'=',Backspace:'⌫',Delete:'C',c:'C','/':'÷','*':'×','-':'−','.':','})[e.key]||e.key;
 const n=keypad.findIndex(([v])=>v===key);
 if(n<0)return;
 e.preventDefault();submit(firstDigit+n)
});
$('hello').onclick=()=>{playClip('welcome');render()};
$('audio').onclick=()=>{
 mute=!mute;$('audio').setAttribute('aria-pressed',String(!mute));$('audioname').textContent=mute?'Silencio':'Sonido';
 $('hello').disabled=mute;
 needsWelcome=false;stopReading();render();
 if(!mute){soundOn();play('ding')}
};
const options=$('options'),tools=$('tools');
const landscape=matchMedia('(orientation:landscape) and (any-pointer:coarse)');
const optionsOpen=()=>options.getAttribute('aria-expanded')==='true';
// The button and its shadow fit in a 52 px strip above the canvas on tablets.
const gameArea=document.querySelector('main');
const measureArea=new ResizeObserver(([{contentRect:{width,height}}])=>{
 gameArea.classList.toggle('headroom',height-width*272/480>=104)
});
function closeOptions(refocus=false){
 if(!optionsOpen())return;
 options.setAttribute('aria-expanded','false');
 if(refocus)options.focus({preventScroll:true})
}
function fitControls(){
 const compact=landscape.matches&&document.body.classList.contains('zoom');
 const focus=tools.contains(document.activeElement);
 closeOptions();
 document.body.classList.toggle('compact',compact);
 if(compact)measureArea.observe(gameArea);
 else{measureArea.disconnect();gameArea.classList.remove('headroom')}
 if(focus)(compact?options:$('zoom')).focus({preventScroll:true})
}
landscape.addEventListener('change',fitControls);
options.onclick=()=>options.setAttribute('aria-expanded',String(!optionsOpen()));
// Restore focus before launching a dialog so it returns to a visible button.
$('simulator').addEventListener('click',e=>{if(e.target.closest('button'))closeOptions(true)},true);
function dismissOptions(e){
 if(optionsOpen()&&!e.target.closest('#options,#simulator'))closeOptions()
}
// Wait until the game has handled a tap at the original canvas size.
for(const event of ['pointerup','click','focusin'])document.addEventListener(event,dismissOptions);
$('zoom').onclick=()=>{
 const on=document.body.classList.toggle('zoom');
 $('zoomname').textContent=on?'Salir':'Ampliar';$('zoom').setAttribute('aria-pressed',String(on));
 fitControls()
};
document.addEventListener('keydown',e=>{
 if(e.key!=='Escape'||document.querySelector('dialog[open]'))return;
 if(optionsOpen())closeOptions(true);
 else if(document.body.classList.contains('zoom'))$('zoom').click()
});
for(const id of ['help','test'])$(id).onclick=()=>{stopReading();$(id+'panel').showModal()};
document.addEventListener('visibilitychange',()=>{if(document.hidden)stopReading()});
$('boxes').onchange=render;
$('delay').onchange=e=>delay=+e.target.value;
$('speed').onchange=e=>stepMs=+e.target.value;
$('freespace').oninput=e=>{
 const value=e.target.value.trim().replace(',','.');
 const diff=Number(value)-SD_REFERENCE_BYTES/1048576;
 const size=Math.abs(diff).toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2});
 $('balance').textContent=!value?'':!/^\d+(\.\d+)?$/.test(value)||!Number.isFinite(diff)?'Escribe una cantidad en MiB.':
   (diff<0?'Faltarían unos ':'Quedarían unos ')+size+' MiB con los recursos estimados.'
};
$('reset').onclick=()=>{clearTimeout(pending);pending=null;held=null;s=fresh();save();care.enter('play');switchApp(care.room==='play'?'game':'house');$('testpanel').close()};
sheet.onload=()=>{
 if(!care.anySleeping()){
  if(document.hidden)needsWelcome=true;
  else playClip('welcome',true)
 }
 render();loop()
};
sheet.src='data:image/png;base64,BASE64';
if('serviceWorker' in navigator&&window.isSecureContext&&location.pathname.startsWith('/chuchi-y-pipa/')){
 navigator.serviceWorker.register('./sw.js?v=VERSION_KEY',{scope:'./',updateViaCache:'none'}).catch(()=>{})
}
