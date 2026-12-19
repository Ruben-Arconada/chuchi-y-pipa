const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=file=>fs.readFileSync(__dirname+'/'+file+'.js','utf8');
const {createCare,careZones,homeZone,zones}=vm.runInNewContext(['desktop','game','care'].map(source).join('\n')+
 '\n({createCare,careZones,homeZone,zones})');
const areas=Object.fromEntries(careZones);
function validate(c){
 const labels=c.controls().map(k=>c.label(k));
 assert.equal(labels.length,new Set(labels).size);
 assert.ok(labels.every(v=>v&&v.length));
 const hit=[homeZone,...c.controls().map(k=>areas[k])];
 if(c.room==='play'&&!c.anySleeping())hit.push(...zones);
 for(const [i,[x,y,w,h]] of hit.entries()){
  assert.ok(x>=0&&y>=0&&w>=44&&h>=44&&x+w<=480&&y+h<=272);
  for(const [a,b,u,v] of hit.slice(i+1))assert.ok(x+w<=a||a+u<=x||y+h<=b||b+v<=y,'Overlap in '+c.room)
 }
}
const safe=createCare({siblings:[{style:-1,fabric:'oops',fur:5,asleep:'yes'},false]});
assert.equal(safe.siblings[0].fur,0);
assert.equal(safe.siblings[0].style,0);
assert.equal(safe.siblings[0].fabric,0);
assert.equal(safe.anySleeping(),false);
let combinations=0;
for(let mask=0;mask<4;mask++){
 const c=createCare();
 function press(...ids){
  for(const id of ids){assert.notEqual(c.press(id),undefined,id+' unavailable in '+c.room);validate(c)}
 }
 validate(c);press('dormitorio','toy0','toy1');
 for(let i=0;i<2;i++)if(mask&(1<<i))press('bed'+i);
 const asleep=()=>c.siblings.reduce((n,v,i)=>n+(v.asleep?1<<i:0),0);
 for(const id of ['jardin','salon','cocina','bano','ropa','dormitorio']){
  press('casa',id);
  if(mask===3&&!['ropa','dormitorio'].includes(id))assert.equal(c.room,'dormitorio');
  if(c.room==='play'&&mask!==0)press('ball');
  if(c.room==='bano'){
   const before=JSON.stringify(c.snapshot());
   assert.equal(c.siblings[c.who].asleep,false);
   for(let i=0;i<2;i++){
    if(c.siblings[i].asleep)continue;
    press('bathPet'+i,i?'tub':'bath');
    for(const step of ['bath','soap','rinse','dry']){
     if(step!=='bath')press(step);
     if(step==='soap'){press('duck');assert.ok(c.duckJump>0)}
     // Pause on each step. Toilet, sibling and out-of-order taps cannot interrupt.
     for(const key of ['wc0','bathPet'+(1-i),step==='bath'?'dry':'bath'])c.press(key);
     for(let n=0;n<1500;n++)c.advance();
     assert.equal(c.duckJump,0);
     assert.equal(c.action,step);
     assert.equal(c.who,i)
    }
    press('finishBath');
    assert.equal(c.room,'bano')
   }
   press('bath','soap','leaveBath','wc0','flush','wash','wc1','flush','wash');
   press('tub','soap','rinse','casa');
   assert.equal(c.room,'map');
   press('bano');
   assert.ok(c.controls().includes('bath'));
   assert.equal(JSON.stringify(c.snapshot()),before)
  }
  if(c.room==='cocina'){
   press('food0','food1','food2');
   assert.equal(c.siblings[c.who].meal,2);
   if(mask)assert.equal(c.siblings[1-c.who].meal,-1)
  }
  if(c.room==='ropa'){
   for(let i=0;i<2;i++){
    press('select'+i);
    for(let s=0;s<5;s++)for(let f=0;f<5;f++)for(let h=0;h<5;h++){
     press('style'+s,'fabric'+f,'fur'+h);
     const v=c.siblings[i];assert.deepEqual([v.style,v.fabric,v.fur],[s,f,h]);combinations++
    }
   }
  }
  for(let n=0;n<1500;n++)c.advance();
  assert.equal(asleep(),mask);
  const again=createCare(JSON.parse(JSON.stringify(c.snapshot())));
  if(mask)assert.equal(again.room,'dormitorio');
  assert.deepEqual(again.snapshot(),c.snapshot())
 }
 for(let i=0;i<2;i++)if(mask&(1<<i))press('bed'+i);
 assert.equal(asleep(),0);
 press('toy0','toy1','casa','jardin');
 assert.equal(c.inside,false);
 assert.equal(c.anySleeping(),false)
}
console.log('Cuatro estados de sueño, baño por turnos, '+combinations+' cambios de conjunto y zonas de la casa comprobados.');
