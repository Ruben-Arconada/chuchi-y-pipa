// Pocket calculator. Keep extra precision between operations, round only for display.
function createCalculator(){
  const width=10;
  let text='0', history='', error='', left=0, op='', waiting=false;

  function clear(){
    text='0'; history=''; error=''; left=0; op=''; waiting=false;
  }
  function complete(){
    const right=Number(text.replace(',','.'));
    history+=' '+text.replace(/,$/,'')+' =';
    if(op==='÷' && right===0){
      error='No se divide por cero';
      return;
    }
    let result;
    switch(op){
      case '+': result=left+right; break;
      case '−': result=left-right; break;
      case '×': result=left*right; break;
      case '÷': result=left/right; break;
    }
    // Cancel round-off when subtracting equal values after a chain such as 0,1 + 0,2 − 0,3.
    const tolerance=4*Number.EPSILON*Math.max(Math.abs(left),Math.abs(right));
    left=(op==='+' || op==='−') && Math.abs(result)<=tolerance ? 0 : result;
    const whole=String(Math.trunc(Math.abs(left))).length+(left<0 ? 1 : 0);
    const rounded=left.toFixed(Math.max(0,width-whole-1));
    const [integer,fraction='']=rounded.split('.');
    const decimals=fraction.replace(/0+$/,'');
    text=integer.replace('-','−')+(decimals ? ','+decimals : '');
    if(left!==0 && Number(rounded)===0)error='Número muy pequeño';
    else if(text.length>width)error='Número muy grande';
    op=''; waiting=true;
  }
  function press(key){
    if(typeof key!=='string' || key.length!==1)return;
    if(key==='C')return clear();
    if(/^[0-9,]$/.test(key)){
      if(error || (waiting && !op))clear();
      if(waiting){text='0'; waiting=false}
      if(text.length>=width || (key===',' && text.includes(',')))return;
      text=text==='0' && key!==',' ? key : text+key;
      return;
    }
    if(key==='⌫'){
      if(error || (waiting && !op))return clear();
      if(waiting){op=''; history=''; return}
      text=text.slice(0,-1)||'0';
      return;
    }
    if(error)return;
    if(key==='='){
      if(op && !waiting)complete();
      return;
    }
    if(!'+−×÷'.includes(key))return;
    if(!waiting){
      if(op)complete();
      else left=Number(text.replace(',','.'));
    }
    if(error)return;
    text=text.replace(/,$/,'');
    op=key; history=text+' '+key; waiting=true;
  }
  return {press, display:()=>error||text, expression:()=>history};
}
