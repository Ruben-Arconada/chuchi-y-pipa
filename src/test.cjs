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
function hit(k){assert(enabled(s,k),s.phase+' key '+k);tap(s,k);check()}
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
let cases=0;
for(const day of [1,2,3,99])for(const order of ['012','021','102','120','201','210'])for(let roles=0;roles<8;roles++){
 s=fresh(day);check();
 for(let a=2;a<=4;a++){hit(a);hit(2);assert.equal(s.phase,'home')}
 for(let n=0;n<3;n++){
   hit(0);hit(1);hit(5);
   const a=+order[n],first=(roles>>a)&1;
   if(n===0){complete(a,1-first);assert.equal(count(s),1)}
   complete(a,first);assert.equal(count(s),n+1)
 }
 assert.equal(s.roles,roles);hit(2);hit(4);hit(4);hit(4);hit(2);hit(4);
 assert.equal(s.day,day%99+1);assert.equal(s.mask,0);cases++;
}
console.log(cases+' rondas, '+checks+' estados comprobados')
