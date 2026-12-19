// The bars mark natural pauses for the printed lines, not pauses in the audio.
const books=[
 {id:'barco',title:'El barco',cover:'barco',pages:[
  ['charco',0,'Soy Chuchi.|Mi hermana Pipa y yo|vemos un charco.'],
  ['barco',0,'Hago un barco de papel.|Pipa sopla fuerte|y el barco se va.'],
  ['pato',0,'¡Cuac! Un patito|sube a bordo.|¡Ya tenemos capitán!']
 ]},
 {id:'cohete',title:'Mi cohete',cover:'cohete',pages:[
  ['caja',1,'Soy Pipa.|Mi hermano Chuchi|me trae una caja.'],
  ['cohete',1,'Le pinto una ventana|y dos estrellas.|¡Ya tengo un cohete!'],
  ['luna',1,'¡Tres, dos, uno!|¡A la Luna!|Toc, toc… ¿Quién llama|a la puerta?'],
  ['pera',1,'¡Es Chuchi!|Trae dos peras.|¡Vamos a merendar|en la Luna!']
 ]},
 {id:'tesoro',title:'El tesoro',cover:'cofre',pages:[
  ['mapa',1,'Una mañana, Pipa vio|un mapa en el jardín.|Corrió a enseñárselo|a su hermano.'],
  ['rana',0,'Chuchi leyó en voz alta.|«Da tres saltos|como una rana».'],
  ['rana',2,'—¡Uno, dos y tres!|Al caer, Pipa oyó|un ruido. ¡Clin!'],
  ['llave',1,'Entre las hojas|brillaba una llave.|¿Qué podría abrir?'],
  ['mapa',0,'Detrás del mapa,|Chuchi vio dos sílabas.|¿Las juntas?|me · sa'],
  ['mesa',2,'—¡Mesa! —dijo Pipa.|Los dos corrieron|a la cocina.'],
  ['cofre',1,'Pipa levantó el mantel.|¡Había un cofre|bajo la mesa!'],
  ['cofre',2,'Pipa giró la llave.|Chuchi abrió la tapa|muy despacio…'],
  ['tesoro',2,'Dentro había una foto|de los dos de bebés|y una nota de mamá.'],
  ['foto',2,'«Chuchi y Pipa,|mis dos tesoros.|Con amor, mamá».'],
  ['mapa',2,'Los dos dibujaron|otro mapa esa tarde.|¡Esta vez le tocaba|a mamá!']
 ]}
].map(book=>({...book,pages:book.pages.map(([picture,pet,print])=>({
 picture,pet,lines:print.split('|'),text:print.replaceAll('|',' ')
}))}));

const covers=books.map(({title},i)=>[title,[8+i*158,57,148,204]]);
function createLibrary(saved){
 const marks={};
 for(const {id,pages} of books){
  const n=saved?.[id];
  marks[id]=Number.isInteger(n)&&n>=0&&n<pages.length?n:0
 }
 let book=null;
 function view(){
  if(!book)return null;
  const number=marks[book.id];
  return {book,number,page:book.pages[number],last:number===book.pages.length-1}
 }
 function move(step){
  if(!book)return;
  const n=marks[book.id]+step;
  if(n<0||n>=book.pages.length){marks[book.id]=0;book=null}
  else marks[book.id]=n
 }
 return {marks,view,move,open:i=>{book=books[i]},close:()=>{book=null}}
}
