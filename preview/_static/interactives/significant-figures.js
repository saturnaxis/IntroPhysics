'use strict';
// Preserve the written digits: converting to Number would discard trailing zeros.
function classify(s){
 const first=s.search(/[1-9]/), last=Math.max(...Array.from(s,(c,i)=>/[1-9]/.test(c)?i:-1));
 if(first<0) throw new Error('Use a nonzero measurement');
 const marks=Array.from(s,(c,i)=>c==='.'?'point':i<first?'placeholder':!s.includes('.')&&i>last?'ambiguous':'significant');
 const min=marks.filter(x=>x==='significant').length;
 return {marks,min,max:min+marks.filter(x=>x==='ambiguous').length};
}
const examples=[['1267','m',0],['0.052','g',0],['10.053','',0],['2.500','',0],['1300','',0],['1.3','',3],['1.30','',3],['1.300','',3]];
if(typeof module!=='undefined')module.exports={classify,examples};
if(typeof document!=='undefined'){
 const $=id=>document.getElementById(id);
 function update(){const [s,unit,exp]=examples[Number($('example').value)],r=classify(s);$('digits').replaceChildren();
 Array.from(s).forEach((c,i)=>{const span=document.createElement('span');span.className=r.marks[i];span.textContent=c;$('digits').append(span);});
 $('suffix').replaceChildren();if(exp){$('suffix').append(' × 10');const sup=document.createElement('sup');sup.textContent=exp;$('suffix').append(sup);}if(unit)$('suffix').append(' '+unit);
 $('result').textContent=r.min===r.max?`${r.min} significant figures.`:`${r.min}–${r.max} significant figures: the trailing zeros are ambiguous.`;
 $('detail').textContent=r.min!==r.max?'Choose a scientific notation version of 1300 to specify the intended precision.':exp?'The coefficient specifies the significant digits; the power of ten does not change their count.':'Leading zeros locate the decimal point. Interior zeros and trailing decimal zeros count.';
 $('reading').textContent=Array.from(s,(c,i)=>c==='.'?'decimal point':`${c}: ${r.marks[i]}`).join('; ')+(exp?'; times ten cubed':'')+(unit?'; '+unit:'');
 }
 $('example').addEventListener('change',update);$('reset').addEventListener('click',()=>{$('example').value='4';update();});update();
}
