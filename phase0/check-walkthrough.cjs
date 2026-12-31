// Exercise the embedded script with minimal controls. No browser layout simulation.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const html = fs.readFileSync(__dirname + '/walkthrough.html', 'utf8');
const controls = {};
let change, download;
class Option {
  constructor(label, value) { Object.assign(this, {label, value}); }
}
const document = {
  getElementById(id) {
    assert.ok(html.includes('id="' + id + '"'));
    return controls[id] ??= {id, style:{}, value:'', checked:false,
      replaceChildren(...items) { this.options = items; this.value = items[0].value; }};
  },
  querySelector() { return {replaceChildren(){}, insertRow(){return {insertCell(){return {};}};}}; },
  addEventListener(name, handler) { change = handler; },
  createElement() { return {click() { download = fetch(this.href).then(r=>r.text()); }}; }
};
const script = html.split('<script>')[1].split('</script>')[0];
const current = new Function('document','Option',script+'\nreturn ()=>summary;')(document,Option);
function check(rate) { assert.equal(controls.rate.textContent, rate); }
function edit(id, value) {
  const target = controls[id];
  target[id === 'city' ? 'value' : 'checked'] = value;
  change({target});
}
check('80%');
edit('remove',true);
check('75%');
assert.equal(current().split('\r\n')[1],'All,5,1,3,4,75%,true,false');
controls.export.onclick();
const expected = current();
edit('city','LAGOS');
check('No answers');
edit('merge',true);
check('75%');
edit('city','Ibadan');
check('50%');
edit('city','Lagos');
check('100%');
controls.reset.onclick();
check('80%');
download.then(data=>{assert.equal(data,expected); console.log('Walkthrough checks passed');});
