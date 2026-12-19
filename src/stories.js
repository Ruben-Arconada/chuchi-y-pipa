// The bars mark natural breaks for new readers. Each page has one storyteller.
const books=[
 {id:'barco',title:'El barco',cover:'barco',pages:[
  ['charco',0,'Soy Chuchi. Al salir|de casa vi el cielo|en un charco.'],
  ['barco',0,'Hice un barco|de papel. Me daba|miedo soltarlo.|¿Y si se hundía?'],
  ['charco',0,'Mi hermana Pipa|se quitó los zapatos|y cruzó el charco.|—Aquí lo espero.'],
  ['barco',0,'Abrí la mano.|Mi barco cruzó|el cielo sin chocar|con una sola nube.'],
  ['barco',0,'Pipa lo atrapó.|—¿Otra vez?|—Sí. Ahora te espero|yo en la otra orilla.']
 ]},
 {id:'cohete',title:'Mi cohete',cover:'cohete',pages:[
  ['luna',1,'Soy Pipa. Anoche,|la Luna me siguió|hasta casa.'],
  ['caja',1,'Mi hermano Chuchi|me dio una caja.|Hice un cohete con|una ventana redonda.'],
  ['cohete',1,'—¿Adónde vamos?|—¡A la Luna! Hoy|me toca a mí|seguirla a ella.'],
  ['luna',1,'Por la ventana vimos|una luz que venía|hacia nosotros.|—¿Otra nave?'],
  ['pera',1,'Era mamá con su|linterna y dos peras.|—¿Hay sitio para mí?|Nos apretamos un poco.']
 ]},
 {id:'tesoro',title:'El tesoro',cover:'cofre',pages:[
  ['mapa',1,'Soy Pipa. Esta mañana|encontré medio mapa|dentro de mi zapato.'],
  ['rana',0,'Soy Chuchi. En el mío|había una rana|de papel. La desdoblé.'],
  ['mapa',1,'¡Era la otra mitad!|Juntamos los trozos.|«Da tres saltos|como una rana».'],
  ['rana',0,'Salté con mi hermana.|¡Uno, dos y tres!|Al caer oí un ruido|bajo una hoja. ¡Clin!'],
  ['llave',1,'¡Una llave dorada!|¿Juntas las sílabas|que lleva en la cinta?|me · sa'],
  ['mesa',0,'—¡Mesa! —grité.|Buscamos bajo la mesa|de la cocina.|Ni una miga.'],
  ['caja',1,'—Chuchi, ¿y la mesa|de nuestra nave?|Le dimos la vuelta|a la caja del cohete.'],
  ['cofre',0,'¡Allí estaba el cofre!|Giré la llave y Pipa|levantó la tapa.'],
  ['foto',1,'¡Somos nosotros|cuando éramos bebés!|—Mira, Chuchi.|Me agarras la mano.'],
  ['foto',0,'Mamá había escrito|«Mis dos tesoros».|Volví a darle la mano|a mi hermana.'],
  ['tesoro',1,'Papá nos hizo|otra foto así.|Guardamos las dos|en el cofre.'],
  ['mapa',0,'Esta vez le dejamos|a mamá medio mapa|en cada zapato.']
 ]},
 {id:'pipas',title:'Dos pipas',cover:'girasol',pages:[
  ['pipas',1,'El abuelo me dio|dos pipas de girasol.|Una para mí y otra|para Chuchi.'],
  ['brote',0,'Las plantamos en|dos macetas.|En la mía asomaron|dos hojas verdes.'],
  ['maceta',1,'En la mía solo había|tierra. Cada mañana|me asomaba a mirar.'],
  ['brote',0,'Quise darle mi planta.|—Gracias, Chuchi.|¿Te sientas conmigo|a esperar?'],
  ['brote',1,'Contamos hormigas.|Aprendimos a silbar.|Y una mañana…|¡Dos hojas!'],
  ['girasol',0,'Al final del verano,|Pipa y yo recogimos|un puñado de pipas.|¿Quieres una?']
 ]},
 {id:'faro',title:'El faro',cover:'faro',pages:[
  ['faro',0,'Desde mi cama veía|el faro. Cada noche|le decía adiós con|mi linterna.'],
  ['niebla',1,'Yo dormía al lado.|Una noche la niebla|se tragó su luz.'],
  ['niebla',0,'—Pipa, ¿y si el faro|se ha perdido?|Mi voz sonó|muy pequeña.'],
  ['linterna',1,'Saqué mi linterna.|—Podemos enseñarle|el camino de vuelta.'],
  ['linterna',0,'Una luz corta y dos|largas. Era nuestra|forma de decir|«Estamos aquí».'],
  ['faro',1,'Al amanecer volvió|a brillar el faro.|—¿Nos habrá visto?'],
  ['faro',0,'Una luz corta.|Dos largas.|Pipa y yo nos miramos|y sonreímos.']
 ]},
 {id:'mancha',title:'La mancha',cover:'ballena',pages:[
  ['mar',1,'Pinté el mar para|la abuela. Me llevó|toda la tarde.'],
  ['mancha',0,'Al pasar, derramé|la pintura negra|sobre el dibujo|de mi hermana.'],
  ['mancha',1,'—¡Lo has estropeado!|Me ardían las orejas.|No quería mirarlo.'],
  ['mancha',0,'—Lo siento, Pipa.|¿Quieres otra hoja?|—Ahora quiero|estar sola.'],
  ['mancha',1,'Al rato vi algo|en la mancha.|—Chuchi, ¿me traes|la pintura blanca?'],
  ['ballena',0,'Pipa pintó un ojo|y una sonrisa.|—¿Le haces tú|el chorro de agua?'],
  ['ballena',1,'La abuela colgó|nuestra ballena|en la cocina.|La llamamos Mancha.']
 ]}
].map(book=>({...book,pages:book.pages.map(([picture,pet,print])=>({
 picture,pet,lines:print.split('|'),text:print.replaceAll('|',' ')
}))}));

const covers=books.map(({title},i)=>[title,[8+(i%3)*158,57,148,204]]);
function createLibrary(saved){
 const marks={};
 for(const {id,pages} of books){
  const n=saved?.[id];
  marks[id]=Number.isInteger(n)&&n>=0&&n<pages.length?n:0
 }
 let book=null,shelf=0;
 const shelves=Math.ceil(books.length/3);
 function turn(delta){
  if(!book)shelf=((shelf+delta)%shelves+shelves)%shelves
 }
 function open(i){
  if(!books[i])return;
  shelf=Math.floor(i/3);
  book=books[i]
 }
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
 return {marks,view,move,open,get shelf(){return shelf},turn,close:()=>{book=null}}
}
