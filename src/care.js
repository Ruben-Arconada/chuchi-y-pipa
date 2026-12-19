// The play area shares one day and three games between the living room and the garden.
const rooms=[['salon','Salón'],['cocina','Cocina'],['dormitorio','Dormir'],
             ['jardin','Jardín'],['bano','Baño'],['ropa','Ropa']];
const outfits=['De siempre','De rayas','Peto','Vestido','Pijama'];
const fabrics=['Turquesa','Rosa','Azul','Amarillo','Violeta'];
const furs=[['Rosa','Crema','Canela','Menta','Lila'],['Lila','Crema','Canela','Menta','Rosa']];
const meals=['Pera','Sopa','Bocadillo'],toys=['Tito','Lola'];
const bathNext={bath:'soap',soap:'rinse',rinse:'dry',dry:'finishBath'};
const bathNames={tub:'Bañera',bath:'Bañarse',soap:'Enjabonar',rinse:'Aclarar',dry:'Secar',duck:'Patito',
                 leaveBath:'Volver',finishBath:'Volver al baño'};
const shelfArrows=[['Cuentos anteriores',[60,2,52,50]],['Más cuentos',[418,2,52,50]]];
const careZones=[
 ['casa',[373,2,104,48]],
 ...rooms.map(([id],i)=>[id,[10+(i%3)*156,54+106*Math.floor(i/3),148,100]]),
 ...[0,1].flatMap(i=>[
  ['pet'+i,[10+i*232,52,226,159]],['bed'+i,[8+i*232,213,162,55]],['toy'+i,[174+i*232,213,60,55]],
  ['select'+i,[6,164+i*54,163,51]],['wc'+i,[6+i*158,213,152,55]],
  ['bathPet'+i,[4+i*156,52,152,159]]
 ]),
 ...['style','fabric','fur'].flatMap((key,r)=>Array.from({length:5},(_,i)=>[key+i,[180+59*i,73+72*r,55,50]])),
 ...meals.map((_,i)=>['food'+i,[6+i*158,213,152,55]]),
 ['flush',[86,211,308,56]],['wash',[86,211,308,56]],
 ['tub',[316,78,164,132]],['bath',[322,213,152,55]],['duck',[353,66,95,94]],
 ['leaveBath',[6,213,154,55]],['finishBath',[86,211,308,56]],
 ...['soap','rinse','dry'].map(key=>[key,[168,213,306,55]]),
 ['beds',[6,213,152,55]],['ball',[164,213,152,55]],['eat',[322,213,152,55]]
];
function createCare(data){
 const index=(x,n,def=0)=>Number.isInteger(x)&&x>=0&&x<n?x:def;
 const siblings=pets.map((_,i)=>{
  const v=data?.siblings?.[i];
  return {style:index(v?.style,outfits.length),fabric:index(v?.fabric,fabrics.length,i),
          fur:index(v?.fur,furs[i].length),asleep:v?.asleep===true,toy:v?.toy===true,meal:index(v?.meal,meals.length,-1)}
 });
 const anySleeping=()=>siblings.some(v=>v.asleep);
 const awake=()=>siblings.findIndex(v=>!v.asleep);
 let room=anySleeping()?'dormitorio':'map',inside=data?.inside===true,who=0;
 let action='',age=0,duckJump=0;
 const snapshot=()=>({siblings,inside});
 const label=id=>{
  const i=Number(id.at(-1)),v=siblings[i],group=id.slice(0,-1);
  if(id==='casa')return 'Casa';
  if(group==='bed'&&v)return (v.asleep?'Despertar a ':'Dormir a ')+pets[i];
  if(group==='toy')return (v.toy?'Guardar a ':'Dar a ')+toys[i]+(v.toy?'':' a '+pets[i]);
  if(group==='select'||group==='pet'||group==='bathPet')return v.asleep&&room!=='ropa'?pets[i]+' duerme':pets[i];
  if(group==='style')return outfits[i];
  if(group==='fabric')return 'Ropa '+fabrics[i].toLowerCase();
  if(group==='fur')return 'Pelo '+furs[who][i].toLowerCase();
  if(group==='food')return meals[i];
  if(group==='wc')return i?'Caca':'Pipí';
  if(bathNames[id])return bathNames[id];
  return rooms.find(([key])=>id===key)?.[1]||{flush:'Tirar de la cadena',wash:'Lavarse las manos',beds:'Dormitorio',ball:'Pelota',eat:'Comer'}[id]
 };
 function controls(){
  const kids=['pet0','pet1'];
  if(room==='map')return rooms.map(([key])=>key);
  if(room==='play')return anySleeping()?['casa',...kids,'beds','ball','eat']:['casa'];
  if(room==='dormitorio')return ['casa','bed0','toy0','bed1','toy1'];
  if(room==='ropa')return ['casa','select0','select1',...careZones.map(([key])=>key).filter(k=>/^(style|fabric|fur)/.test(k))];
  if(room==='cocina')return ['casa',...kids,'food0','food1','food2'];
  if(room==='bano'){
   if(action==='wc0'||action==='wc1')return ['casa','flush'];
   if(action==='flush')return ['casa','wash'];
   if(action==='dry')return ['casa','finishBath'];
   if(bathNext[action])return ['casa','leaveBath',bathNext[action],'duck'];
   return ['casa','bathPet0','bathPet1','tub','wc0','wc1','bath']
  }
  return []
 }
 function enter(next){
  if(next==='salon'||next==='jardin'){
   inside=next==='salon';next='play'
  }
  if(awake()<0&&['cocina','bano','play'].includes(next))next='dormitorio';
  if(siblings[who].asleep&&next!=='ropa')who=Math.max(0,awake());
  action='';age=0;duckJump=0;room=next
 }
 function press(id){
  if(!controls().includes(id))return;
  const i=Number(id.at(-1)),v=siblings[i],group=id.slice(0,-1);
  if(id==='duck'){duckJump=9;return 'ding'}
  duckJump=0;
  if(id==='tub'||id==='bath')action='bath';
  else if(id==='leaveBath'||id==='finishBath')enter('bano');
  else if(id==='casa')enter('map');
  else if(rooms.some(([key])=>key===id))enter(id);
  else if(id==='beds'||id==='eat')enter(id==='beds'?'dormitorio':'cocina');
  else if(group==='pet'||group==='select'||group==='bathPet'){
   if(room!=='ropa'&&v.asleep)enter('dormitorio');
   else{who=i;action='pick'}
  }else if(group==='bed'||group==='toy'){
   who=i;
   if(group==='toy')v.toy=!v.toy;
   else v.asleep=!v.asleep;
   action=group
  }else if(['style','fabric','fur'].includes(group)){
   siblings[who][group]=i;action='dress'
  }else if(group==='food'){
   siblings[who].meal=i;action='food'
  }else action=id;
  age=0;
  return id==='wash'||id==='dry'||action==='food'?'win':action==='pick'?i:'ding'
 }
 function advance(){
  if(!action)return;
  age++;
  if(duckJump)duckJump--;
  if(!bathNext[action]&&!['wc0','wc1','flush'].includes(action)&&age>=({wash:21,food:19,ball:17,bed:16,toy:16}[action]||8)){action='';age=0}
 }
 return {siblings,anySleeping,awake,snapshot,label,controls,press,enter,advance,
  get room(){return room},get inside(){return inside},get who(){return who},
  get action(){return action},get age(){return age},get duckJump(){return duckJump}}
}
