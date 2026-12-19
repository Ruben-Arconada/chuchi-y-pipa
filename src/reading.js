// Each card pairs one concrete noun with its syllables and one short sentence.
// Start with regular open syllables. One-syllable words can be explored letter by letter.
const lessons=[
 ['lu-na','Sale la luna.'],
 ['ca-sa','Es mi casa.'],
 ['pa-to','El pato nada.'],
 ['me-sa','Veo una mesa.'],
 ['ga-to','El gato salta.'],
 ['so-pa','La sopa está rica.'],
 ['ma-no','Dame la mano.'],
 ['ra-na','La rana salta.'],
 ['nu-be','Veo una nube.'],
 ['fo-ca','La foca nada.'],
 ['pe-ra','Pipa come una pera.'],
 ['ma-pa','Chuchi mira el mapa.'],
 ['sol','Sale el sol.'],
 ['pan','Pipa come pan.'],
 ['pez','El pez nada.'],
 ['pe-lo-ta','La pelota bota.'],
 ['to-ma-te','El tomate es rojo.'],
 ['za-pa-to','Me ato el zapato.']
].map(([parts,sentence])=>({word:parts.replaceAll('-',''),parts:parts.split('-'),sentence}));

const readingControls=[
 ['case',[416,2,62,50]],
 ['left',[52,94,174,114]],['right',[254,94,174,114]],
 ['back',[6,216,54,50]],['split',[66,216,130,50]],
 ['listen',[202,216,110,50]],['next',[318,216,156,50]]
];
function createReader(prefs={},random=Math.random){
 let index=Math.max(0,lessons.findIndex(item=>item.word===prefs?.word));
 let upper=prefs?.upper===true,split=prefs?.split===true;
 let choices,solved,retry;
 function deal(){
  solved=retry=false;
  const other=(index+1+Math.floor(random()*(lessons.length-1)))%lessons.length;
  choices=[lessons[index].word,lessons[other].word];
  if(random()<.5)choices.reverse()
 }
 deal();
 function view(){
  const {word,parts,sentence}=lessons[index];
  const format=text=>upper?text.toUpperCase():text;
  const chunks=split?(parts.length===1?[...word]:parts):[word];
  const prompt=solved?sentence:retry?'Prueba otra vez':'Toca el dibujo';
  return {word,sentence,index,upper,split,choices,solved,retry,
    chunks:chunks.map(format),prompt:format(prompt),
    toggle:split?'Juntar':parts.length===1?'Letras':'Sílabas'}
 }
 function press(key){
  if(key==='next'||key==='back'){
   index=(index+(key==='next'?1:-1)+lessons.length)%lessons.length;
   deal()
  }else if(key==='split')split=!split;
  else if(key==='case')upper=!upper;
  else if(!solved&&(key==='left'||key==='right')){
   solved=choices[key==='left'?0:1]===lessons[index].word;
   retry=!solved;
   return solved?'win':undefined
  }
  return 'ding'
 }
 return {view,press}
}
