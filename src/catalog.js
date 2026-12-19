const prompts=new Set(),labels=new Set()
for(const phase of ['home','garden','memory','pick','share','pass','flight','catch','listen','echo','duet','win']){
 for(let act=0;act<3;act++)for(let turn=0;turn<2;turn++)for(let wrong=0;wrong<2;wrong++)for(let step=0;step<4;step++)for(let roleBits of [0,7])for(let flags of [0,1,3,4,6,7])for(let glow=0;glow<2;glow++){
  const s={phase,act,mask:phase==='home'?flags%7:7,roles:roleBits,day:act+1,first:turn,pet:turn,buddy:glow?turn:-1,turn,step,wrong,again:turn,glow}
  prompts.add(promptText(s));row(s).forEach(label=>label&&labels.add(label))
 }
}
// Append the hug resources to keep the previous prompt and caption ordering.
for(const buddy of [0,1])prompts.add(promptText({...fresh(),buddy}))
const hug={...fresh(),phase:'hug'}
prompts.add(promptText(hug));labels.add(row(hug)[1])
console.log(JSON.stringify({prompts:[...prompts],labels:[...labels],zones,homeZone,shortcuts,appsPerPage,menuArrows,keypad,readingControls,lessons,covers,books,greetings,countControls,mathTasks,rooms,careZones,shelfArrows,outfits,fabrics,furs,meals,toys}))
