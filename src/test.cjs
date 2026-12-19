const assert=require('node:assert/strict'),fs=require('fs');
process.chdir(__dirname+'/..');
const {fresh,advance,tap,count,role,enabled,zone,zones,row,promptText}=new Function(fs.readFileSync('src/game.js','utf8')+';return {fresh,advance,tap,count,role,enabled,zone,zones,row,promptText}')();
const assets=new Set(JSON.parse(fs.readFileSync('dwin-src/mapa.json')).recursos.map(a=>a.id));
let s,checks=0;
function check(){
 assert(assets.has('p'+promptText(s)),promptText(s));
 assert(assets.has('day'+s.day));
 row(s).forEach((l,i)=>{if(l)assert(assets.has((i===1&&!['home','garden'].includes(s.phase)?'c':'b')+l),l)});
 checks++
}
function until(p){
 for(let i=0;s.phase!==p&&i<50;i++){advance(s);check()}
 assert.equal(s.phase,p)
}
function hit(k){assert(enabled(s,k),s.phase+' key '+k);const sound=tap(s,k);check();return sound}
for(const [k,[x,y,w,h]] of zones.entries()){
 assert(w>=48&&h>=48&&x>=0&&y>=0&&x+w<=480&&y+h<=272);
 for(let i=x;i<x+w;i++)for(let j=y;j<y+h;j++)assert.equal(zone(i,j),k)
}
function complete(a,first){
 hit(2+a);hit(first);
 if(a===0){hit(first);assert.equal(s.phase,'share');hit(1-first)}
 if(a===1)for(let i=0;i<3;i++){until('catch');hit(1-s.turn);assert.equal(s.phase,'catch');hit(s.turn)}
 if(a===2){
  until('echo');hit(1-s.seq[0]);assert.equal(s.step,0);hit(4);until('echo');s.seq.forEach(hit);
 }
 until('win');assert.equal(role(s,a),first);
 until(count(s)===3?'garden':'home')
}
function hug(first,wait){
 const {day,mask,roles,phase}=s;
 assert.equal(hit(first),first);
 assert.equal(s.buddy,first);
 if(wait){
   const greeting=promptText(s);
   const hint=first?'Toca a Chuchi para un abrazo':'Toca a Pipa para un abrazo';
   for(let j=1;j<=200;j++){
     advance(s);check();
     assert.equal(promptText(s),j<5?greeting:hint)
   }
   assert.equal(hit(first),first);
   assert.equal(promptText(s),greeting);
   for(let j=0;j<5;j++)advance(s);
   assert.equal(promptText(s),hint)
 }
 assert.equal(hit(1-first),'win');
 assert.equal(promptText(s),'¡Abrazo de hermanos!');
 assert.deepEqual(row(s),['','¡Qué achuchón!','']);
 for(let age=0;age<24;age++){
   assert.equal(s.phase,'hug');assert.equal(s.age,age);
   for(let key=0;key<zones.length;key++){
     assert(!enabled(s,key));assert.equal(tap(s,key),undefined)
   }
   assert.equal(advance(s),undefined);check()
 }
 assert.deepEqual([s.day,s.mask,s.roles,s.phase,s.buddy,s.glow],[day,mask,roles,phase,-1,0])
}
for(const mask of [0,1,4,7])for(const first of [0,1]){
 s=fresh(2,mask,first?0:7);
 hit(5);hit(first);
 const name=first?'Pipa':'Chuchi',other=first?'Chuchi':'Pipa';
 assert.equal(promptText(s),mask&1?'¡Gracias por la fresa, '+other+'!':name+' te saluda');
 hug(first,true);
 s=fresh(2,mask,first?7:0);
 hit(first);
 assert.equal(promptText(s),mask&4?'¡Me cantó '+other+'!':name+' te saluda');
 hug(first,false);
 for(let key=2;key<=5;key++){
   s=fresh(2,mask);hit(first);hit(key);assert.equal(s.buddy,-1);
   if(s.phase==='pick'||s.phase==='memory')hit(2);
   hit(1-first);assert.notEqual(s.phase,'hug')
 }
}
let cases=0;
for(const day of [1,2,3,99])for(const order of ['012','021','102','120','201','210'])for(let roles=0;roles<8;roles++){
 s=fresh(day);check();
 for(let a=2;a<=4;a++){hit(a);hit(2);assert.equal(s.phase,'home')}
 for(let n=0;n<3;n++){
   hug(n%2,false);hit(5);
   const a=+order[n],first=(roles>>a)&1;
   if(n===0){complete(a,1-first);assert.equal(count(s),1)}
   complete(a,first);assert.equal(count(s),n+1)
 }
 assert.equal(s.roles,roles);hug(roles&1,false);hit(2);
 for(let a=0;a<3;a++){
   assert.equal(s.phase,'memory');assert.equal(s.act,a);assert.equal(role(s,a),(roles>>a)&1);hit(4)
 }
 assert.equal(s.act,0);hit(2);hit(4);
 assert.equal(s.day,day%99+1);assert.equal(s.mask,0);cases++;
}
console.log(cases+' rondas, '+checks+' estados comprobados')
