const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=file=>fs.readFileSync(__dirname+'/'+file+'.js','utf8');
const {lessons,createReader,readingControls,homeZone,shortcuts,menuArrows,appsPerPage,menuPages,countControls,
       books,covers,createLibrary}=vm.runInNewContext(['desktop','reading','stories'].map(source).join('\n')+
 '\n({lessons,createReader,readingControls,homeZone,shortcuts,menuArrows,appsPerPage,menuPages,countControls,books,covers,createLibrary})');
const words=new Set(lessons.map(l=>l.word));
assert.equal(words.size,lessons.length);
assert.equal(createReader(null).view().word,'luna');
assert.equal(createReader({word:'desconocida',upper:1}).view().word,'luna');

for(const side of [0,1]){
 const r=createReader({},()=>side===0 ? .999 : 0);
 for(const {word,parts,sentence} of lessons){
  const card=r.view();
  assert.equal(card.word,word);
  assert.equal(card.choices[side],word);
  assert.ok(words.has(card.choices[1-side]));
  assert.notEqual(card.choices[1-side],word);
  assert.ok(sentence.toLowerCase().split(/[. ]/).includes(word));
  assert.equal(card.solved,false);
  assert.equal(card.retry,false);
  const buttons=['left','right'];
  r.press(buttons[1-side]);
  assert.equal(r.view().retry,true);
  assert.deepEqual(r.view().choices,card.choices);
  assert.equal(r.view().toggle,parts.length===1?'Letras':'Sílabas');
  r.press('split');
  assert.equal(r.view().chunks.join(''),word);
  assert.ok(r.view().chunks.length>1);
  assert.equal(r.view().toggle,'Juntar');
  r.press('case');
  assert.equal(r.view().chunks.join(''),word.toUpperCase());
  const restored=createReader(r.view()).view();
  assert.deepEqual(restored.chunks,r.view().chunks);
  assert.equal(r.press(buttons[side]),'win');
  assert.equal(r.view().prompt,sentence.toUpperCase());
  r.press('case');r.press('split');
  assert.equal(r.view().prompt,sentence);
  assert.equal(r.view().solved,true);
  r.press('next')
 }
 assert.equal(r.view().word,'luna');
 r.press('back');assert.equal(r.view().word,lessons.at(-1).word)
}
function checkZones(rects){
 rects.forEach(([x,y,w,h],i)=>{
  assert.ok(x>=0&&y>=0&&w>0&&h>0&&x+w<=480&&y+h<=272);
  for(const [a,b,c,d] of rects.slice(i+1))assert.ok(x+w<=a||a+c<=x||y+h<=b||b+d<=y);
 });
}
checkZones([homeZone,...readingControls.map(c=>c[1])]);
for(let n=0;n<menuPages;n++){
 const icons=shortcuts.slice(n*appsPerPage,(n+1)*appsPerPage);
 assert.ok(icons.length);
 checkZones([...menuArrows.map(a=>a[1]),...icons.map(i=>i[2])]);
}
checkZones([homeZone,...covers.map(c=>c[1])]);
checkZones([homeZone,...countControls.map(c=>c[1])]);
const lib=createLibrary({barco:-1,cohete:5,tesoro:'a'});
for(const [i,book] of books.entries()){
 lib.open(i);
 assert.equal(lib.view().number,0);
 lib.move(-1);
 assert.equal(lib.view(),null);
 lib.open(i);
 for(const [n,page] of book.pages.entries()){
  if(book.id==='tesoro')assert.equal(page.pet,n%2===0?1:0,'Pipa y Chuchi alternan cada página');
  assert.ok(page.lines.length<=4&&page.lines.every(line=>line.length&&line.length<=24));
  assert.equal(lib.view().number,n);
  assert.equal(lib.view().last,n===book.pages.length-1);
  const resume=createLibrary(lib.marks);resume.open(i);
  assert.equal(resume.view().page,page);
  lib.move(1)
 }
 assert.equal(lib.view(),null);
 assert.equal(lib.marks[book.id],0)
}
console.log(lessons.length+' palabras, '+books.length+' cuentos y '+menuPages+' páginas de aplicaciones verificadas');
