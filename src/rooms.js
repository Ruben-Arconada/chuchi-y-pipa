const wearOrigin=WEAR_ORIGIN;
const careKey='chuchi.pipa.casa.v1';
let care;
try{care=createCare(JSON.parse(localStorage.getItem(careKey)))}catch{care=createCare()}
function saveCare(){
 try{localStorage.setItem(careKey,JSON.stringify(care.snapshot()))}
 catch{$('storage').hidden=false}
}
// All room controls, including dynamically changing labels, use the same rectangles
// for pointer input, keyboard access, visual feedback and the panel inventory.
const careIndex=Object.fromEntries(careZones.map(([id],i)=>[id,i]));
function careRect(id){
 const i=careIndex[id],[x,y,w,h]=careZones[i][1];
 return [x,y+offset(firstCare+i),w,h]
}
function roomText(str,x,y,size,limit,color='#462f4c'){
 ctx.save();ctx.textBaseline='middle';ctx.textAlign='center';ctx.font=font(size);
 ctx.fillStyle=color;ctx.fillText(str,x,y,limit);ctx.restore()
}
function place(key,cx,cy,w,h){
 const sw=atlas[key][2],sh=atlas[key][3],scale=Math.min(w/sw,h/sh);
 const dw=Math.round(sw*scale),dh=Math.round(sh*scale);
 miniature(key,Math.round(cx-dw/2),Math.round(cy-dh/2),dw,dh)
}
function careButton(id,base,label,icon){
 const [x,y,w,h]=careRect(id);
 miniature(base,x,y,w,h);
 const margin=icon&&label?40:0;
 if(icon)place(icon,label?x+25:x+w/2,y+h/2-2,label?37:w-11,h-11);
 if(label)roomText(label,x+(w+margin)/2,y+h/2-2,id==='casa'?17:19,w-margin-12)
}
function header(title,night=false){
 miniature('prompt',59,7,305,36);
 roomText(title,211,24,19,288,night?'#644683':'#462f4c');
 careButton('casa','green','Casa','door')
}
function drawHouse(){
 draw('salon',0,0);
 ctx.fillStyle='#45283e39';ctx.fillRect(0,0,480,272);
 miniature('prompt',125,6,230,40);roomText('Mi casa',240,25,22,208);
 for(const [i,[id,label]] of rooms.entries()){
  const [x,y,w]=careRect(id),cx=x+w/2;
  draw('room'+['Peach','Coral','Lilac','Mint','Sky','Cream'][i],x,y);
  if(id==='dormitorio'){
   miniature('bed0',cx-41,y+10,82,57);
   miniature('toy0',cx-15,y+9,30,34);
   miniature('quilt0',cx-38,y+40,76,23);
   place('moon',cx+46,y+22,27,27)
  }else if(id==='ropa'){
   place('wardrobe',cx-8,y+36,62,60);place('style3',cx+24,y+49,45,43)
  }else if(id==='cocina'){
   place('pic_sopa',cx,y+35,81,62)
  }else if(id==='bano'){
   place('toilet',cx,y+36,58,62);place('bubble',cx+34,y+19,16,16);place('bubble',cx+27,y+30,9,9)
  }else if(id==='jardin'){
   place('pot4',cx-8,y+36,50,59);place('ball',cx+24,y+51,32,32);place('sun',cx+25,y+19,27,27)
  }else place('sofa',cx,y+38,79,56);
  if(care.awake()<0&&!['ropa','dormitorio'].includes(id))place('moon',x+125,y+22,26,26);
  roomText(label,cx,y+79,19,w-12)
 }
 return 'Mi casa. '+rooms.map(r=>r[1]).join('. ')
}
// Reuse the same small wardrobe overlays for every expression.
function dressPet(i,pose,cx,bottom,scale=1){
 const v=care.siblings[i],base=i+pose+(v.fur||'');
 const x=Math.round(cx-64*scale),h=Math.round(atlas[base][3]*scale);
 miniature(base,x,bottom-h,Math.round(128*scale),h);
 if(!v.style&&v.fabric===i)return;
 const key='wear'+i+v.style+v.fabric,[dx,dy]=wearOrigin[key];
 miniature(key,x+Math.round(dx*scale),bottom-Math.round((112-dy)*scale),
    Math.round(atlas[key][2]*scale),Math.round(atlas[key][3]*scale))
}
function sleepy(i,cx,y){
 const lift=Math.floor(tick/5)%3;
 roomText('z',cx+48,y+8-lift*2,16,20,'#fffada');
 roomText('Z',cx+59,y-4-lift*2,19,21,'#fffada')
}
function bedScene(i,cx){
 const v=care.siblings[i],asleep=v.asleep;
 draw('bed'+i,cx-98,68);
 const lift=asleep?(tick%24<12?2:0):(tick%8<4?2:0);
 dressPet(i,asleep?'blink':tick%41<2?'blink':'idle',cx+(v.toy?9:0),asleep?174-lift:176-lift,.86);
 if(v.toy&&!asleep)place('toy'+i,cx-48,146-lift,60,68);
 if(asleep){
  draw('quilt'+i,cx-92,138-lift);
  sleepy(i,cx,73);
  if(v.toy)place('toy'+i,cx-49,139-lift,53,60)
 }
 miniature(i?'purple':'pink',cx-43,182,86,24);
 roomText(pets[i],cx,193,16,76)
}
function drawBedroom(){
 draw('dormitorio',0,0);
 let msg=care.awake()<0?'Dulces sueños':care.anySleeping()?pets[1-care.awake()]+' duerme':'Las camitas';
 if(care.action==='toy')msg=care.siblings[care.who].toy?pets[care.who]+' abraza a '+toys[care.who]:'¡Hasta luego, '+toys[care.who]+'!';
 if(care.action==='bed')msg=(care.siblings[care.who].asleep?'Buenas noches, ':'¡Buenos días, ')+pets[care.who]+(care.siblings[care.who].asleep?'':'!');
 header(msg,true);
 for(let i=0;i<2;i++){
  const v=care.siblings[i];
  bedScene(i,i?354:126);
  careButton('bed'+i,v.asleep?'peach':'blue',v.asleep?'Despertar':'Dormir',v.asleep?'sun':'moon');
  careButton('toy'+i,v.toy?'green':'ivory','','toy'+i);
  if(v.toy)draw('small',211+i*232,211);
 }
 return msg+'. '+care.siblings.map((v,i)=>pets[i]+(v.asleep?' duerme':' en su cama')+(v.toy?' con '+toys[i]:'')).join('. ')
}
function drawWardrobe(){
 const {who,siblings}=care,v=siblings[who];
 draw('salon',0,0);
 header('El armario de '+pets[who]);
 miniature('mirror',13,47,146,115);
 dressPet(who,v.asleep?'blink':care.action==='dress'?'joy':tick%41===1?'blink':'idle',86,155,.78);
 if(v.asleep)sleepy(who,83,70);
 for(let i=0;i<2;i++)careButton('select'+i,who===i?'green':'ivory',pets[i],'note'+i);
 for(const [r,[group,title,value]] of [
  ['style','Ropa',outfits[v.style]],['fabric','Color',fabrics[v.fabric]],['fur','Pelo',furs[who][v.fur]]
 ].entries()){
  const y=48+72*r;
  miniature('prompt',181,y,289,25);
  roomText(title+' · '+value,325,y+12,16,266);
  for(let i=0;i<5;i++){
   const id=group+i,[x,top,w,h]=careRect(id);
   miniature(v[group]===i?'green':'ivory',x,top,w,h);
   place(group==='fur'?'fur'+who+i:id,x+27,top+23,43,38);
   if(v[group]===i)miniature('full',x+38,top+1,17,17)
  }
 }
 return pets[who]+'. '+outfits[v.style]+'. Ropa '+fabrics[v.fabric].toLowerCase()+'. Pelo '+furs[who][v.fur].toLowerCase()
}
const foodImages=['pic_pera','pic_sopa','sandwich'];
function drawCarePair(){
 const {who,action,age,room}=care;
 for(const [i,cx] of [126,354].entries()){
  const v=care.siblings[i];
  if(v.asleep){
  miniature('roomCream',cx-78,76,156,111);place('moon',cx,111,46,46);
   roomText(pets[i]+' duerme',cx,154,17,141);continue
  }
  const picked=i===who,chew=picked&&action==='food',wash=picked&&action==='wash';
  const pose=chew||wash?'joy':picked&&action==='pick'?'wave':tick%43===i?'blink':'idle';
  dressPet(i,pose,cx,183-(chew?age%4<2?5:0:tick%8<4?2:0));
  miniature(picked?'green':'ivory',cx-62,178,124,33);
  roomText(pets[i],cx,193,17,91);
  if(picked)miniature('full',cx-58,184,20,20);
  if(picked&&!chew&&!wash)draw('arrow',cx-14,41+(tick%8<4?2:0));
  if(room==='cocina'&&v.meal!==-1){
   if(chew&&age<13){
    const size=60-3*age;
    place(foodImages[v.meal],cx,163-Math.min(29,age*6),size,size)
   }else{
    place(foodImages[v.meal],cx+48,192,28,26);
    if(chew)draw('small',cx-10,57-age)
   }
  }
  if(wash){
   place('sink',cx,151,98,62);
   for(let j=0;j<7;j++){
    const t=(age+j*4)%18;
    place('bubble',cx-36+j*12,154-t*4,11+t/2,11+t/2)
   }
  }
 }
}
function drawKitchen(){
 draw('cocina',0,0);
 const who=pets[care.who];
 const msg=care.action==='food'?'¡Qué rico, '+who+'!':'¿Qué come '+who+'?';
 header(msg);drawCarePair();
 for(let i=0;i<3;i++)careButton('food'+i,['green','peach','blue'][i],meals[i],foodImages[i]);
 return msg+' Toca a uno y elige su comida.'
}
function drawBathroom(){
 draw('bano',0,0);
 const {action,who}=care;
 const msg=action==='wash'?'¡Manos limpias!':action==='flush'?'Ahora, agua y jabón':action==='wc0'||action==='wc1'?'Un ratito de intimidad':'¿Qué necesita '+pets[who]+'?';
 header(msg);
 if(action==='wc0'||action==='wc1'){
  draw('curtain',140,51);
  careButton('flush','blue','Tirar de la cadena','bubble')
 }else if(action==='flush'){
  dressPet(who,'idle',240,177);
  draw('sink',186,140);
  careButton('wash','green','Lavarse las manos','sink')
 }else{
  place('toilet',240,140,85,110);drawCarePair();
  careButton('wc0','peach','Pipí','toilet');careButton('wc1','blue','Caca','toilet')
 }
 return msg+'. '+pets[who]+(action==='wc0'?' hace pipí.':action==='wc1'?' hace caca.':'')
}
function drawSolo(){
 const i=care.awake(),cx=i?354:126,sleep=1-i;
 draw(care.inside?'salon':'meadow',0,0);
 const msg=care.action==='ball'?'¡Muy bien, '+pets[i]+'!':pets[sleep]+' está durmiendo';
 header(msg);
 const sx=i?126:354;
 miniature('roomCream',sx-81,68,162,134);
 place('bed'+sleep,sx,125,124,84);
 dressPet(sleep,'blink',sx,143,.50);
 place('quilt'+sleep,sx,140,110,35);
 if(care.siblings[sleep].toy)place('toy'+sleep,sx-33,129,32,36);
 roomText('Ver la cama',sx,175,17,144);
 dressPet(i,care.action==='pick'?'wave':care.action==='ball'?'joy':'idle',cx,184-(tick%8<4?2:0));
 if(care.siblings[i].toy)place('toy'+i,cx+(i?63:-63),158,50,56);
 draw(pets[i],cx-44,183);
 const t=care.action==='ball'?care.age/16:0;
 draw('ball',cx+(i?-94:54),Math.round(134-85*Math.abs(Math.sin(t*2*Math.PI))));
 careButton('beds','blue','Dormir','moon');careButton('ball','rose','Pelota','ball');careButton('eat','green','Comer','pic_pera');
 return msg
}
function drawCare(){
 return ({map:drawHouse,dormitorio:drawBedroom,cocina:drawKitchen,bano:drawBathroom,ropa:drawWardrobe})[care.room]()
}
function useCare(id){
 stopReading();
 const note=care.press(id);
 if(id==='bed0'||id==='bed1'){
  // Sleeping stops a shared round but never resets the earned hearts.
  s=fresh(s.day,s.mask,s.roles)
 }
 saveCare();
 if(care.action==='pick'&&care.room==='play')playClip('hello-'+care.who);
 else play(note);
 const next=care.room==='play'?'game':'house';
 if(app===next)return render();
 switchApp(next)
}
