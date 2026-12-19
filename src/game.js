// Integer, one-contact state machine. Only advance() changes timed phases.
const pets=['Chuchi','Pipa'], activities=['Merienda','Pelota','Mimos'], items=['fruit','ball','love'];
const flowers=['Rosa','Sol','Lila'];
function fresh(day=1,mask=0,roles=0){
  return {day,mask,roles,phase:mask===7?'garden':'home',act:-1,first:0,turn:0,step:0,seq:[],age:0,wrong:0,pet:-1,buddy:-1,glow:0,again:false};
}
function count(s){return (s.mask&1)+((s.mask>>1)&1)+((s.mask>>2)&1)}
function phase(s,p){s.phase=p;s.age=0;s.wrong=0;s.glow=0;s.pet=-1;s.buddy=-1}
function cheer(s,i){s.pet=i;s.glow=5}
function tune(s){
  // The sibling sings a three-note call, then the player repeats it.
  s.seq=[1-s.first,s.first,(s.day%2)^s.first];
  s.step=0;phase(s,'listen');
}
function finish(s){
  s.roles=(s.roles&~(1<<s.act))|(s.first<<s.act);
  s.again=!!(s.mask&(1<<s.act));s.mask|=1<<s.act;phase(s,'win')
}
function tap(s,key){
  const i=key-2; // keys 0,1=pet; 2,3,4=bottom row; 5=plant
  if(!enabled(s,key))return;
  if(s.phase==='memory'){
    if(i===0)phase(s,'garden');
    else if(i===2){s.act=(s.act+1)%3;s.age=0}
    return 'ding'
  }
  if(s.phase==='home'||s.phase==='garden'){
    if(key<2){
      if(s.buddy===1-key){phase(s,'hug');return 'win'}
      s.wrong=0;s.buddy=key;cheer(s,key);return key
    }
    s.buddy=-1;s.pet=-1;s.glow=0;s.wrong=0;
    if(key===5){s.wrong=18;return 'ding'}
    if(s.phase==='garden'){
      if(i===2)Object.assign(s,fresh(s.day%99+1));
      else if(i===0){s.act=0;phase(s,'memory')}
      else s.glow=10
      return 'ding'
    }
    s.act=i; s.step=0;phase(s,'pick');return 'ding';
  }
  if(i===0){phase(s,'home');return 'ding'}

  if(i>=0){
    if(i===2&&s.phase==='echo'){tune(s);return 'ding'}
    return
  }
  if(s.phase==='pick'){
    s.first=key;s.turn=1-key;
    if(s.act===2){tune(s);return 'ding'}
    phase(s,s.act===1?'flight':'share');cheer(s,key);return key
  }
  if(s.phase==='echo'){
    if(key!==s.seq[s.step]){s.step=0;s.wrong=12;return 'hint'}
    s.wrong=0;cheer(s,key);if(++s.step===3)phase(s,'duet');
    return key
  }

  if(key!==s.turn){s.wrong=12;return 'hint'}
  if(s.phase==='share'){phase(s,'pass');return key}
  if(s.phase==='catch'){
    ++s.step;s.turn=1-key;phase(s,'flight');cheer(s,key);return key
  }
}
function advance(s){
  ++s.age;if(s.wrong)s.wrong--;if(s.glow)s.glow--;
  if(s.phase==='flight'&&s.age>=6){
    if(s.step===3){finish(s);return 'win'}
    phase(s,'catch');return 'ding'
  }
  if(s.phase==='listen'||s.phase==='duet'){
    if(s.age===21){
      if(s.phase==='duet'){finish(s);return 'win'}
      phase(s,'echo');return 'ding'
    }
    if(s.age%6===3){
      const k=s.seq[Math.floor(s.age/6)];cheer(s,k);return k
    }
  }
  if(s.phase==='pass'&&s.age===9){finish(s);return 'win'}
  if((s.phase==='win'&&s.age===19)||(s.phase==='hug'&&s.age===24))phase(s,s.mask===7?'garden':'home')
}
function role(s,act){return (s.roles>>act)&1}
function promptText(s){
  const name=pets[s.turn];
  switch(s.phase){
    case 'garden':
    case 'home':
      if(s.wrong)return s.phase==='garden'?'¡Tres juegos, una flor!':['¡Consigue tres corazones!','¡Faltan dos corazones!','¡Solo falta un corazón!'][count(s)];
      if(s.buddy>=0){
        if(!s.glow)return 'Toca a '+pets[1-s.buddy]+' para un abrazo';
        if((s.mask&1)&&s.pet!==role(s,0))return '¡Gracias por la fresa, '+pets[1-s.pet]+'!';
        if((s.mask&4)&&s.pet===role(s,2))return '¡Me cantó '+pets[1-s.pet]+'!';
        return pets[s.pet]+' te saluda';
      }
      return s.phase==='garden'?'¡Ha florecido '+flowers[(s.day-1)%3]+'!':'¿Qué hacemos juntos?';
    case 'hug':return '¡Abrazo de hermanos!';
    case 'memory':
      return [pets[role(s,0)]+' repartió las fresas',pets[role(s,1)]+' lanzó primero',pets[1-role(s,2)]+' cantó para '+pets[role(s,2)]][s.act];
    case 'pick':return ['¿Quién reparte la fruta?','¿Quién lanza primero?','¿Quién necesita mimos?'][s.act];
    case 'share':return s.wrong?'¡También quiere '+name+'!':'Dale la otra a '+name;
    case 'pass':return '¡Una para cada uno!';
    case 'catch':return s.wrong?'La tiene '+name:'¡Toca a '+name+'!';
    case 'flight':return '¡Va para '+name+'!';
    case 'listen':return pets[1-s.first]+' te enseña la canción';
    case 'echo':return s.wrong?'Otra vez, sin prisa':'Repite la canción';
    case 'duet':return '¡Los dos cantan juntos!';
    case 'win':return ['¡Qué rico compartir!','¡Tres pases seguidos!','¡Qué bien suena!'][s.act]
  }
}
function row(s){
  if(s.phase==='home')return activities;
  if(s.phase==='memory')return ['Volver',(s.act+1)+' de 3','Siguiente'];
  if(s.phase==='garden')return ['Recuerdos','Celebrar','Otro día'];
  if(s.phase==='hug')return ['','¡Qué achuchón!',''];
  if(s.phase==='win')return ['',s.again?'¡Otra vez!':'+1 corazón',''];
  if(s.phase==='pick')return ['Volver','Toca a uno',''];
  if(s.phase==='share'||s.phase==='pass')return ['Volver','Una para cada uno',''];
  if(s.phase==='listen')return ['Volver','Escucha…',''];
  if(s.phase==='duet')return ['Volver','¡A dúo!',''];
  if(s.phase==='echo')return ['Volver',s.step+' de 3','Repetir'];
  return ['Volver','Pases: '+s.step+' de 3','']
}
const zones=[[52,58,140,152],[288,58,140,152],[6,216,152,50],[164,216,152,50],[322,216,152,50],[202,108,76,100]];
function zone(x,y){return zones.findIndex(([a,b,w,h])=>x>=a&&y>=b&&x<a+w&&y<b+h)}
function enabled(s,k){
  if(k<0||k>5)return false;
  if(['home','garden'].includes(s.phase))return true;
  if(s.phase==='memory')return k===2||k===4;
  if(['win','hug','flight','pass','duet'].includes(s.phase))return false;
  return k===2||(k<2&&s.phase!=='listen')||(s.phase==='echo'&&k===4)
}
