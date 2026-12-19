// Device-space rectangles shared by input, artwork and the future DWIN layout.
const shortcuts=[
  ['game','Chuchi y Pipa',[32,62,196,178]],
  ['calc','Calculadora',[252,62,196,178]]
];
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
