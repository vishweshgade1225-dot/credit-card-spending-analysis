const fs=require('fs'),vm=require('vm'),assert=require('assert');
const parts={},buttons=[{},{}],document={querySelector:s=>parts[s]??={value:'55'},querySelectorAll:()=>buttons},ctx=vm.createContext({document,location:{hash:''}});
vm.runInContext(fs.readFileSync('Dashboard.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
let data=vm.runInContext('d',ctx);
for(let j=4;j<data.length;j++){
 parts.select.value=j;parts.select.onchange();
 for(let [m,b] of buttons.entries()){
 b.onclick();assert(!/NaN|undefined|Infinity/.test(JSON.stringify(parts)));
 assert(parts.section.innerHTML.includes((data[j].volume/100).toLocaleString('en-US',{minimumFractionDigits:2})));
 assert.equal(parts['#trend'].innerHTML.match(/<rect /g).length,m?3:Math.min(12,j+1))
 }}
console.log('Passed',2*(data.length-4),'views')
