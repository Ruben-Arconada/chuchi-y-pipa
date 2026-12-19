const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const context={};
vm.runInNewContext(fs.readFileSync(__dirname+'/calc.js','utf8'),context);

function enter(calc,keys){
  for(const key of keys){
    calc.press(key);
    const value=calc.display();
    assert.ok(value.length<=22,value);
    if(/\d/.test(value)){
      assert.match(value,/^−?\d+(,\d*)?$/);
      assert.ok(value.length<=10,value);
    }
  }
}
const calc=context.createCalculator();
function check(keys,display,expression){
  enter(calc,keys);
  assert.equal(calc.display(),display,keys);
  if(expression!==undefined)assert.equal(calc.expression(),expression,keys);
}
check('','0','');
check('2+3','3','2 +');
check('=','5','2 + 3 =');
check('=','5','2 + 3 =');
check('×4=','20','5 × 4 =');
check('7','7','');
check('−9=','−2','7 − 9 =');
check('÷4=','−0,5','−2 ÷ 4 =');
check('C','0','');
check('000,1,+,2=','0,3','0,1 + 0,2 =');
check('−0,3=','0');
check('2+3×4=','20','5 × 4 =');
check('12⌫+−×4=','4','1 × 4 =');
check('9÷3⌫2=','4,5','9 ÷ 2 =');
check('1÷3=','0,33333333');
check('×3=','1');
check('−1=','0');
check('100÷3×3−100=','0');
check('1÷100000000=','0,00000001');
check('1÷9999999999=','Número muy pequeño');
check('9÷0=','No se divide por cero','9 ÷ 0 =');
check('⌫','0','');
check('12345678901','1234567890');
check('×10=','Número muy grande');
check('C8÷0+','No se divide por cero');
check('4+4=','8','4 + 4 =');
check('C5+⌫','5','');
check('−6÷3=','−0,3333333');
check('C0,0001×0,0001=','0,00000001');
check('C5,⌫2⌫⌫⌫','0','');
check('3+=','3','3 +');
check('C2+3C','0','');
calc.press('2+2');calc.press('alert(0)');calc.press(null);
check('','0','');
const other=context.createCalculator();
enter(other,'7×8=');
assert.equal(other.display(),'56');
check('','0','');
console.log('Calculadora verificada');
