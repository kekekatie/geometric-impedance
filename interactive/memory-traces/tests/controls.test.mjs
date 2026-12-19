// In-memory wiring test for the two views. This is deliberately not a browser or a layout test.
import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {example} from '../dist/model.mjs'

function controls(){
  const elements=new Map()
  function create(attrs=''){
    let html=''
    const element={
      dataset:{},attrs:{},listeners:{},disabled:false,value:'',textContent:'',hidden:false,
      set innerHTML(value){html=value;register(html)},
      get innerHTML(){return html},
      classList:{toggle(){}},style:{setProperty(k,v){this[k]=v}},
      setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]},
      contains(){return false},showModal(){this.open=true},close(){this.open=false},
      scrollTo(){},focus(){},addEventListener(k,cb){this.listeners[k]=cb},
      querySelector(q){
        if(q==='span')return this.label??=create()
        assert.ok(elements.has(q),'missing control '+q)
        return elements.get(q)
      },
      querySelectorAll(q){
        if(q==='[data-like]') return [0,1].map(i=>elements.get('[data-like="'+i+'"]'))
        if(q==='i[data-i]')return []
        if(q==='.stop')return [...html.matchAll(/class="stop"/g)].map(()=>create())
        throw Error('unknown query '+q)
      }
    }
    for(const [_,k,v] of attrs.matchAll(/(id|data-[a-z]+)="([^"]*)"/g)){
      if(k==='id') elements.set('#'+v,element)
      if(k.startsWith('data-')){
        element.dataset[k.slice(5)]=v
        elements.set('['+k+'="'+v+'"]',element)
      }
    }
    return element
  }
  function register(src){
    for(const [,attrs] of src.matchAll(/<[\w-]+\s+([^<>]*?(?:\bid|\bdata-[a-z]+)="[^"]*"[^<>]*)>/g))create(attrs)
  }
  const doc=create()
  doc.innerHTML=readFileSync(new URL('../dist/index.html',import.meta.url),'utf8')
  return doc
}
test('comparison, event editor, walk controls, rewind, sign reversal and return',async()=>{
  const doc=controls(), win=controls()
  const one=s=>doc.querySelector(s)
  const walk=one('#walking-view')
  const old=example(0)
  old.events.forEach(e=>delete e.interest)
  let saved=JSON.stringify({scenes:[old],chosen:0})
  Object.assign(globalThis,{document:doc,window:win,location:{hash:''},
    localStorage:{getItem(){return saved},setItem(k,v){saved=v}}})
  const click=(name,i)=>doc.listeners.click({target:{closest:()=>({dataset:{action:name,at:i}})}})
  const run=cmd=>walk.listeners.click({target:{closest:key=>key==='[data-run]'?{dataset:{run:cmd}}:null}})
  if(process.env.SINGLE_ENTRY){
    const text=readFileSync(process.env.SINGLE_ENTRY,'utf8')
    const js=text.split('<script type="module">')[1].split('</script>')[0]
    await import('data:text/javascript;base64,'+Buffer.from(js).toString('base64'))
  }else await import('../dist/app.mjs')
  assert.equal(JSON.parse(saved).scenes[0].events[4].interest,10)
  assert.match(one('#comparison').innerHTML,/Curiosity retention/)
  assert.match(one('#insight').innerHTML,/Wildflowers/)
  click('event','0')
  assert.match(one('#dialog').innerHTML,/Personal interest/)
  one('#interest').value='7'
  one('#interest').oninput({target:one('#interest')})
  assert.equal(one('#interest-value').textContent,'7 / 10')
  click('close')
  location.hash='#curiosity'
  win.listeners.hashchange()
  assert.equal(walk.hidden,false)
  assert.equal(one('#fixed-view').hidden,true)
  assert.match(one('#walk-summary').textContent,/4 of 4/)
  assert.match(one('#pocket0').innerHTML,/Water lily/)
  run('swap')
  assert.match(one('#pocket0').innerHTML,/Owl/)
  run('more')
  assert.match(one('#walk-summary').textContent,/3 of 4/)
  run('more')
  assert.match(one('#walk-summary').textContent,/together/)
  one('#sign').onchange({target:{value:'1'}})
  assert.match(one('#pocket0').innerHTML,/Owl/)
  run('start')
  assert.equal(one('#fork-number').textContent,'Clearing')
  run('next')
  assert.equal(one('#fork-number').textContent,'Fork 1 of 4')
  one('#guide').onchange({target:{value:'no'}})
  assert.match(one('#walk-text').textContent,/followed the signs/)
  run('reset')
  const pip=one('[data-like="1"]')
  pip.value='0'
  pip.onchange()
  assert.match(one('#walk-text').textContent,/same interests/)
  click('help')
  assert.match(one('#dialog').innerHTML,/How the walk works/)
  click('close')
  location.hash='#compare'
  win.listeners.hashchange()
  assert.equal(walk.hidden,true)
  assert.equal(one('#fixed-view').hidden,false)
})
