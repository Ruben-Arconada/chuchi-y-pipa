const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=name=>fs.readFileSync(__dirname+'/'+name+'.js','utf8');
const {mathTasks,createCounting,lessons}=vm.runInNewContext(
 source('reading')+'\n'+source('count')+'\n({mathTasks,createCounting,lessons})'
);
const pictures=new Set(lessons.map(l=>l.word));
const keys=['left','right'];
assert.equal(mathTasks.length,18);
for(const [n,op] of ['count','+','−'].entries()){
 const group=mathTasks.slice(n*6,n*6+6);
 assert.ok(group.every(t=>t.op===op));
 assert.equal(group.filter(t=>t.answer===t.choices[0]).length,3);
 assert.equal(new Set(group.map(t=>t.a+op+t.b)).size,6);
}
assert.ok(mathTasks.some(t=>t.op==='−'&&t.answer===0));
for(const invalid of [-1,18,1.2,'4',NaN,null,undefined]){
 assert.equal(createCounting(invalid).view().index,0)
}

const game=createCounting();
for(const [index,task] of mathTasks.entries()){
 const {a,b,op,choices,answer,picture}=task;
 assert.ok(pictures.has(picture));
 assert.ok(Number.isInteger(a)&&a>=1&&a<=10);
 assert.ok(Number.isInteger(b)&&(op==='count'?b===0:b>0&&b<=10));
 assert.equal(answer,op==='count'?a:op==='+'?a+b:a-b);
 assert.equal(choices.length,2);
 assert.ok(choices.every(n=>Number.isInteger(n)&&n>=0&&n<=10));
 assert.ok(choices.includes(answer));
 assert.equal(Math.abs(choices[0]-choices[1]),1);
 const initial=game.view();
 assert.equal(initial.index,index);
 assert.equal(initial.picture,picture);
 assert.ok(!initial.solved&&!initial.retry);
 const correct=choices.indexOf(answer);
 const wrong=keys[1-correct];
 for(let attempt=0;attempt<2;attempt++){
  assert.equal(game.press(wrong),'hint');
  assert.deepEqual({...game.view()},{...initial,retry:true});
 }
 const resumed=createCounting(index);
 assert.deepEqual(resumed.view(),initial);
 assert.equal(resumed.press('back'),'ding');
 assert.equal(resumed.view().index,(index+17)%18);
 assert.equal(resumed.press('next'),'ding');
 assert.deepEqual(resumed.view(),initial);
 assert.equal(game.press(keys[correct]),'win');
 const result=game.view();
 assert.deepEqual({...result},{...initial,solved:true});
 for(const key of keys)assert.equal(game.press(key),undefined);
 assert.deepEqual(game.view(),result);
 assert.equal(game.press('next'),'ding');
}
assert.deepEqual(game.view(),createCounting().view());
game.press('right');
assert.equal(game.view().retry,true);
game.press('back');
assert.equal(game.view().retry,false);
assert.equal(game.view().index,17);
console.log('18 ejercicios comprobados, con ambos lados, reintentos, vuelta y navegación libre.');
