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
 const id=i+pose;
 draw(id,x-64,184-atlas[id][3]-lift)
}
function hugScene(t){
 // Fixed steps shared by the approach and the return. The pose changes at contact.
 const n=Math.min(t,23-t,6);
 const dx=[0,5,16,32,49,61,68][n],lift=[0,4,8,10,8,4,0][n];
 const together=n===6;
 const bounce=together&&t%6<3?2:0;
 draw('grass',64,172);
 for(let i=0;i<2;i++){
   const x=i?354-dx:126+dx;
   draw('shadow',x-58,174)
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
 const cx=[126,354],social=home&&s.buddy<0&&!s.glow&&tick%112>=88,which=(tick>>4)%2;
 for(let i=0;i<2;i++){
   const x=cx[i],active=(s.glow&&s.pet===i)||(p==='memory'&&(role(s,s.act)^(s.act===2?1:0))===i);
   let pose=tick%8<4?'idle':'up';
   if((tick+i*23)%41===1)pose='blink';
   if(social)pose=i===which?'wave':'joy';
   if(active)pose='wave';
   if(happy)pose='joy';
   const lift=(active&&s.glow>2||happy&&t%6<3)?6:0;
   petSprite(i,pose,x,lift);
   draw(pets[i],x-44,183);
   if((active&&(home||garden))||happy||social)draw('small',x-10,46-(tick%4)*2);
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
let app='game';
const homeKey=zones.length, firstApp=homeKey+1, firstDigit=firstApp+shortcuts.length;
const rects=[...zones,homeZone,...shortcuts.map(e=>e[2]),...keypad.map(e=>e[1])];
const appNames={game:'El jardín de los dos',menu:'Mi ordenador',calc:'Calculadora'};
function visible(k){
 if(k===homeKey)return app!=='menu';
 if(k<homeKey)return app==='game';
 return k<firstDigit?app==='menu':app==='calc'
}
function available(k){
 return k>=0 && k<rects.length && visible(k) && (k>=homeKey||enabled(s,k))
}
function offset(k){return held?.k===k?3:0}
function miniature(id,x,y,w,h){
 const [a,b,sw,sh]=atlas[id];ctx.drawImage(sheet,a,b,sw,sh,x,y,w,h)
}
function drawMenu(){
 draw('meadow',0,0);
 draw('menuTitle',125,14);draw('star',100,21);draw('star',364,21);
 for(const [i,[name,,[x,y]]] of shortcuts.entries())draw('app'+name,x,y+offset(firstApp+i));
 const top=offset(firstApp),other=offset(firstApp+1);
 miniature('0wave',41,82+top,90,96);miniature('1joy',122,82+top,90,96);
 draw('small',118,80+top);
 draw('pocket',310,78+other);draw('star',282,93+other);draw('star',398,132+other)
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
 const {phase:p,age:t}=s,home=p==='home',garden=p==='garden',done=p==='win',happy=done||p==='duet'||(garden&&s.glow);
 const msg=promptText(s);
 draw('meadow',0,0);
 drawDay();
 draw('p'+msg,121,7);draw('hearts',378,7);
 for(let i=0;i<3;i++)draw(s.mask&(1<<i)?'full':'empty',386+i*27,11);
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
 if(k<firstDigit)return shortcuts[k-firstApp][1];
 const key=keypad[k-firstDigit][0];
 return keyNames[key]||key
}
function render(){
 if(!sheet.naturalWidth)return;
 let announcement;
 if(app==='game')announcement=drawGame();
 if(app==='menu'){drawMenu();announcement='Mi ordenador. Chuchi y Pipa. Calculadora.'}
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
 clearTimeout(pending);pending=null;held=null;app=next;
 $('screen').setAttribute('aria-label',appNames[app]);
 render()
}
function act(k){
 if(!available(k))return;
 if(k===homeKey){play('hint');return switchApp('menu')}
 if(app==='menu'){play('ding');return switchApp(shortcuts[k-firstApp][0])}
 if(app==='calc'){
   const key=keypad[k-firstDigit][0];
   calc.press(key);play(key==='='?'ding':key==='C'?'hint':0);return render()
 }
 const prev=s.day+'-'+s.mask;
 play(tap(s,k));if(prev!==s.day+'-'+s.mask)save();render()
}
function soundOn(){
 if(mute)return;
 try{sound??=new AudioContext();if(sound.state==='suspended')sound.resume()}catch{}
}
function submit(k){
 if(!available(k)||pending!==null)return;
 soundOn();
 if(!delay)return act(k);
 pending=setTimeout(()=>{pending=null;act(k)},delay)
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
 if(!held||held.id!==e.pointerId)return;
 const k=held.k;held=null;
 if(e.type==='pointerup'&&at(e)===k)submit(k);
 render()
}
for(const ev of ['pointerup','pointercancel','lostpointercapture'])$('screen').addEventListener(ev,release);
function loop(){
 if(app==='game'&&!document.hidden&&!document.querySelector('dialog[open]')){
  tick++;const mask=s.mask;
  play(advance(s));if(mask!==s.mask||(s.phase==='win'&&!s.age))save();
  render()
 }
 setTimeout(loop,stepMs)
}
document.addEventListener('keydown',e=>{
 if(app!=='calc'||held||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]'))return;
 if(e.key==='Enter'&&e.target.closest('button'))return;
 const key=({Enter:'=',Backspace:'⌫',Delete:'C',c:'C','/':'÷','*':'×','-':'−','.':','})[e.key]||e.key;
 const n=keypad.findIndex(([v])=>v===key);
 if(n<0)return;
 e.preventDefault();submit(firstDigit+n)
});
$('audio').onclick=()=>{
 mute=!mute;$('audio').setAttribute('aria-pressed',String(!mute));$('audioname').textContent=mute?'Silencio':'Sonido';
 if(!mute){soundOn();play('ding')}
};
$('zoom').onclick=()=>{
 const on=document.body.classList.toggle('zoom');
 $('zoomname').textContent=on?'Salir':'Ampliar';$('zoom').setAttribute('aria-pressed',String(on))
};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('zoom')&&!document.querySelector('dialog[open]'))$('zoom').click()});
for(const id of ['help','test'])$(id).onclick=()=>$(id+'panel').showModal();
$('boxes').onchange=render;
$('delay').onchange=e=>delay=+e.target.value;
$('speed').onchange=e=>stepMs=+e.target.value;
$('reset').onclick=()=>{clearTimeout(pending);pending=null;held=null;s=fresh();save();switchApp('game');$('testpanel').close()};
sheet.onload=()=>{render();loop()};sheet.src='data:image/png;base64,BASE64';
