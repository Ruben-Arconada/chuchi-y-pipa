// Device-space rectangles shared by input, artwork and the future DWIN layout.
const appsPerPage=2;
const applications=[['game','Chuchi y Pipa'],['house','Mi casa'],['read','A leer'],['stories','Cuentos'],['count','A contar'],['calc','Calculadora']];
const countControls=[
 ['back',[6,203,60,62]],['left',[76,203,158,62]],['right',[246,203,158,62]],['next',[414,203,60,62]]
];
const menuPages=Math.ceil(applications.length/appsPerPage);
const shortcuts=applications.map(([id,label],i)=>{
 const slot=i%appsPerPage;
 const single=slot===0&&i===applications.length-1;
 return [id,label,[single?154:58+192*slot,60,172,174]]
});
const menuArrows=[['Aplicaciones anteriores',[2,109,52,76]],['Más aplicaciones',[426,109,52,76]]];
const keyboard=[
  ['7','8','9','÷','C'],
  ['4','5','6','×','⌫'],
  ['1','2','3','−','='],
  ['0',null,',','+',null]
];
const keypad=keyboard.flatMap((row,r)=>row.flatMap((key,c)=>
 key?[[key,[8+c*94,68+r*50,key==='0'?182:88,key==='='?96:46]]]:[]));
const homeZone=[2,2,48,50];
const keyNames={'+':'Sumar','−':'Restar','×':'Multiplicar','÷':'Dividir',',':'Coma','=':'Igual','C':'Borrar todo','⌫':'Borrar una cifra'};
