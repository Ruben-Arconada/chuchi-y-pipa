// Each row gives the operation, quantities, picture, and left and right answers.
// Keep both positions fixed on retries. The correct side varies across each set.
const mathTasks=[
 ['count',1,0,'sol',1,2],
 ['count',2,0,'gato',3,2],
 ['count',3,0,'pato',2,3],
 ['count',5,0,'pelota',5,4],
 ['count',7,0,'rana',8,7],
 ['count',10,0,'pera',10,9],

 ['+',1,1,'luna',3,2],
 ['+',2,1,'pez',3,4],
 ['+',2,3,'tomate',5,4],
 ['+',4,2,'nube',5,6],
 ['+',3,5,'pelota',8,9],
 ['+',6,4,'gato',9,10],

 ['−',2,1,'pera',1,2],
 ['−',4,2,'pato',1,2],
 ['−',5,2,'rana',3,4],
 ['−',6,6,'tomate',1,0],
 ['−',8,3,'pez',6,5],
 ['−',10,4,'pelota',6,5]
].map(([op,a,b,picture,left,right])=>({
 op,a,b,picture,choices:[left,right],answer:op==='count'?a:op==='+'?a+b:a-b
}));

function createCounting(savedIndex){
 const length=mathTasks.length;
 let index=Number.isInteger(savedIndex)&&savedIndex>=0&&savedIndex<length?savedIndex:0;
 let solved=false,retry=false;
 function view(){
  const task=mathTasks[index];
  return {...task,choices:[...task.choices],index,solved,retry}
 }
 function press(key){
  if(key==='next'||key==='back'){
   index=(index+(key==='next'?1:-1)+length)%length;
   solved=retry=false;
   return 'ding'
  }
  if(solved||(key!=='left'&&key!=='right'))return;
  const task=mathTasks[index];
  solved=task.choices[key==='left'?0:1]===task.answer;
  retry=!solved;
  return solved?'win':'hint'
 }
 return {view,press}
}
