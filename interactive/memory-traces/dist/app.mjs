import {icon,drawing,artNames,landscape} from './art.mjs'
import {examples,example,simulate,interestOf,addInterestDefaults} from './model.mjs'
import {mountWalk,walkGuide} from './walk.mjs'

const $=selector=>document.querySelector(selector)
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const quoted=name=>'“'+esc(name)+'”'
const fresh=()=>({scenes:examples.map((_,i)=>example(i)),chosen:0})
const key='memory-traces-1'
let library=fresh()
try{
  const stored=JSON.parse(localStorage.getItem(key))
  if(stored?.scenes?.[stored.chosen]){stored.scenes.forEach(addInterestDefaults);library=stored}
}catch{}
let scene=library.scenes[library.chosen]
let step=scene.events.length, timer=null, result
const id=()=>crypto.randomUUID?.()??Array.from(crypto.getRandomValues(new Uint32Array(4))).join('-')
const eventById=id=>scene.events.find(e=>e.id===id)
const dialog=$('#dialog')
const plural=(n,s)=>n+' '+s+(n===1?'':'s')
const names=ids=>ids.map(i=>esc(eventById(i).name)).join(' + ')
const tag=(tag,text)=>'<'+tag+'>'+text+'</'+tag+'>'
const bold=name=>tag('strong',esc(name))
document.querySelectorAll('i[data-i]').forEach(i=>i.innerHTML=icon(i.dataset.i))
function persist(){
  try{localStorage.setItem(key,JSON.stringify(library))}
  catch{$('#storage-warning').hidden=false}
}
function updateScene(where=scene.events.length){
  stop()
  step=where
  $('#scenario').innerHTML=library.scenes.map((s,i)=>`<option value="${i}">${esc(s.name)}</option>`).join('')+'<option value="new">＋ New scenario…</option>'
  $('#scenario').value=library.chosen
  $('#theme').innerHTML=icon(({forest:'tree',city:'city',sunset:'hills'})[scene.theme]||'path')
  $('#capacity').textContent=plural(scene.capacity,'slot')
  $('#less').disabled=scene.capacity<=1
  $('#more').disabled=scene.capacity>=6
  $('#add-fork').disabled=!scene.events.length
  $('#add-fork').title=scene.events.length?'Create a later decision':'Add an event first'
  result=simulate(scene,step)
  drawTimeline()
  refresh()
  persist()
}
function drawTimeline(){
  const events=scene.events,n=events.length
  const track=$('#track')
  track.style.width=n?'max(100%, calc('+n+' * var(--space)))':'100%'
  const positions=events.map((_,i)=>({x:(i+.5)*1200/n,y:73.5+(n>1?[5,-7,6,-6,7,-4][i%6]:0)}))
  const line=positions.map((p,i)=>{
    if(!i) return 'M'+p.x+' '+p.y
    const a=positions[i-1],cx=(p.x+a.x)/2
    return 'C'+cx+' '+a.y+' '+cx+' '+p.y+' '+p.x+' '+p.y
  }).join(' ')
  const stops=events.map((e,i)=>`<button class="stop" data-action="event" data-at="${i}" title="Edit ${esc(e.name)}" aria-label="Edit event ${i+1}, ${esc(e.name)}, surprise ${e.score} out of 10, ${plural(result.weights[e.id],'known fork')}, interest ${interestOf(e)} out of 10">
    <span class="picture" style="--dy:${positions[i].y-73.5}px"><span class="medal">${drawing(e.icon)}<span class="pencil">${icon('edit',13)}</span></span></span>
    <span class="event-name">${esc(e.name)}</span>
    <span class="metrics"><span title="Surprise out of 10">${icon('zap',16,'orange')}${e.score}</span><span title="Known decisions using this memory">${icon('branch',16,'green branch-icon')}${result.weights[e.id]}</span><span title="Personal interest out of 10">${icon('heart',16,'purple')}${interestOf(e)}</span></span>
   </button>`).join('')
  track.innerHTML=landscape(scene.theme)+(n?`
   <svg class="route" aria-hidden="true" viewBox="0 0 1200 147" preserveAspectRatio="none">
    <path d="${line}" stroke="#fff" stroke-width="5" opacity=".76" fill="none" vector-effect="non-scaling-stroke"/>
    <path d="${line}" stroke="#315753" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="5 7" fill="none" vector-effect="non-scaling-stroke"/>
   </svg>${stops}`:'<div class="empty"><p>Your trail is empty</p><button class="btn primary" data-action="event">Add first event</button></div>')
}
function renderPaths(run){
  if(!run.paths.length) return '<div class="empty"><p>Choose a later action and the memories it needs.</p><button data-action="fork" class="btn" '+(!scene.events.length?'disabled':'')+'>'+icon('plus')+'Add fork</button></div>'
  let html=`<div class="path-stat"><span><strong>${run.open} of ${run.paths.length}</strong> ${run.paths.length===1?'path':'paths'} open</span></div>`
  for(let i=0;i<run.paths.length;i+=3){
    const group=run.paths.slice(i,i+3)
    const strokes=group.map((f,j)=>{
      const end=300*(j+.5)/group.length
      return `<path d="M150 3C150 17 ${end} 9 ${end} 30" stroke="${f.status==='open'?'currentColor':'#abbab8'}" stroke-width="${f.status==='open'?1.9:1.6}" stroke-dasharray="${f.status==='open'?'none':'4 4'}" vector-effect="non-scaling-stroke"/>`
    }).join('')
    html+=`<div class="branch-row" style="--count:${group.length}"><svg class="links" aria-hidden="true" viewBox="0 0 300 30" preserveAspectRatio="none" fill="none">${strokes}<path d="M150 3v1" stroke="currentColor" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>`
    html+=group.map((f,j)=>{
      const state=f.status==='open'?'Open':f.status==='closed'?'Closed':'Waiting'
      const text=f.lost.length?'Lost '+names(f.lost):f.waiting.length?'Awaiting '+names(f.waiting):'Kept '+names(f.needs)
      const symbol=({open:'check',closed:'close',pending:'clock'})[f.status]
      return `<button class="choice ${f.status}" data-action="fork" data-at="${i+j}" aria-label="${state}. ${esc(f.name)}. ${text}. ${f.hidden?'Unannounced. ':''}Edit fork" title="Edit fork · ${state} · Needs ${names(f.needs)}">
       <span class="choice-label">${icon(symbol,16)}<span>${esc(f.name)}</span></span>
       <small>${text}</small>${f.hidden?'<small class="flex">'+icon('eyeOff',14)+' Unannounced</small>':''}
      </button>`
    }).join('')+'</div>'
  }
  return html
}
function renderRule(name){
  const run=result[name]
  const [title,sub,symbol]={
    surprise:['Surprise','Keeps the biggest surprises.','zap'],
    consequence:['Consequence','Keeps clues for the most known forks.','branch'],
    curiosity:['Curiosity','Keeps what draws her interest.','heart']
  }[name]
  const slots=Array.from({length:scene.capacity},(_,i)=>{
    const e=run.slots[i]
    return !e?`<div class="slot free">Empty slot</div>`:`<button class="slot" data-action="event" data-at="${scene.events.indexOf(e)}" title="${esc(e.name)} · Surprise ${e.score}/10 · ${plural(result.weights[e.id],'known fork')} · Interest ${interestOf(e)}/10" aria-label="Slot ${i+1}. Edit ${esc(e.name)}">${drawing(e.icon)}<span>${esc(e.name)}</span></button>`
  }).join('')
  return `<article class="panel rule ${name}" aria-label="${title} retention">
    <div class="rule-head"><div class="rule-icon">${icon(symbol)}</div>
      <div><h2>${title}</h2><p>${sub}</p></div>
    </div>
    <div class="slot-row" aria-label="Memory slots" style="--cols:${scene.capacity===4?2:Math.min(3,scene.capacity)}">${slots}</div>
    ${renderPaths(run)}
  </article>`
}
function explain(){
  const {surprise:s,consequence:c,curiosity:q}=result,n=scene.events.length
  const hidden=scene.forks.filter(f=>f.hidden)
  const moment=$('#moment')
  const view=at=>'<button class="btn" data-action="jump" data-at="'+(at-1)+'">'+(at===n?'See final result':'See step '+at)+'</button>'
  moment.innerHTML=step<n?view(n):''
  function turningPoint(fork,run){
    return fork.lost.map(id=>({...run.losses.get(id),event:eventById(id)})).sort((a,b)=>a.step-b.step)[0]
  }
  const only=(a,b)=>a.paths.filter((p,i)=>p.status==='open'&&b.paths[i].status!=='open')
  const sWins=only(s,c),cWins=only(c,s)
  const dropped=(rule,run)=>{
    const e=run.arrival
    if(run.out===e) return rule+' skips '+bold(e.name)+'.'
    return rule+' swaps out '+bold(run.out.name)+' for '+bold(e.name)+'.'
  }
  let text=''
  if(!n) text='Add an event, then give it a future use by adding a fork. The coloured slots show which memories survive.'
  else if(!step) text='All three memories start empty. Press Play to watch events arrive. A path opens when all its clues are in memory.'
  else if(!scene.forks.length) text='There are no later decisions yet. With no known forks, Consequence uses surprise to break ties. Add a fork to give a quiet event a future use.'
  else if(step<n){
    if(!s.out) text='All three have room for '+bold(s.arrival.name)+'. '+(step===scene.capacity?'The next event will have to compete for a slot.':'The grey clock marks a clue that hasn’t arrived yet.')
    else if(s.out===c.out) text=s.out===s.arrival?'Surprise and Consequence pass over '+bold(s.out.name)+'. Their slots stay the same.':'Surprise and Consequence make room for '+bold(s.arrival.name)+' by dropping '+bold(s.out.name)+'.'
    else text=dropped('Surprise',s)+' '+dropped('Consequence',c)
    const justLost=scene.forks.find(f=>f.needs.includes(s.out?.id)&&!f.needs.includes(c.out?.id))
    if(justLost) text+=' Surprise can no longer use '+quoted(justLost.name)+'.'
  }else if(cWins.length&&sWins.length){
    const list=paths=>paths.slice(0,2).map(p=>quoted(p.name)).join(' and ')+(paths.length>2?' and '+(paths.length-2)+' more':'')
    text='Surprise keeps '+list(sWins)+' open. Consequence keeps '+list(cWins)+' open.'
    const point=turningPoint(c.paths.find(f=>f.id===sWins[0].id),c)
    if(point.step<n) moment.innerHTML=view(point.step)
  }else if(cWins.length||sWins.length){
    const winner=cWins.length?'Consequence':'Surprise'
    const loser=cWins.length?'Surprise':'Consequence'
    const run=cWins.length?s:c
    const path=(cWins[0]||sWins[0])
    const point=turningPoint(run.paths.find(f=>f.id===path.id),run)
    const name=bold(point.event.name)
    const action=point.event.id===point.arrival.id?'passes over '+name:'drops '+name+' to make room for '+bold(point.arrival.name)
    text='At step '+point.step+', '+loser+' '+action+'. That closes '+tag('strong',quoted(path.name))+'. '+winner+' holds onto '+name+', so the choice stays open.'
    if(point.step<n) moment.innerHTML=view(point.step)
  }else if(step<=scene.capacity) text='Every event fits. All three rules keep every path open. '+(step===1?'Try adding a second event.':'Shrink the memory below '+step+' slots to make events compete.')
  else if(s.slots.some(e=>!c.retained.has(e.id))) text='Surprise and Consequence keep different clues, yet the same paths stay open. A different memory only changes the result if it completes a set of clues for a fork.'
  else text='Surprise and Consequence keep the same events. Try giving a quieter event a new fork to see whether it earns a slot.'
  if(step===n&&n&&scene.forks.length){
    const joint=c.paths.find(f=>f.needs.length>scene.capacity)
    if(joint) text+=' '+quoted(joint.name)+' needs '+joint.needs.length+' memories'+' together, more than any walker can hold.'
    else if(hidden.length) text+=' Unannounced forks count in the result, but Consequence couldn’t see them when choosing what to keep.'
    else if(cWins.length&&!sWins.length) text+=' It knows the forks in advance.'
  }
  let why=''
  if(step>scene.capacity){
    const favourite=q.slots.reduce((a,b)=>interestOf(a)>=interestOf(b)?a:b)
    if(step<n) why=dropped('Curiosity',q)
    else {
      const link=q.paths.find(f=>f.status==='open'&&f.needs.includes(favourite.id))
      why='Curiosity keeps '+bold(favourite.name)+(link?' and can use it for '+quoted(link.name)+'.':'.')
      if(!link&&!scene.forks.some(f=>f.needs.includes(favourite.id))) why+=' No fork calls for it, but she cares about it.'
      why+=' <a href="#curiosity">Let her choose the route</a>'
    }
  }
  return tag('p',text)+(why?'<p class="why">'+why+'</p>':'')
}
function refresh(follow=false){
  const n=scene.events.length
  result=simulate(scene,step)
  const stops=document.querySelectorAll('.stop')
  stops.forEach((el,i)=>{
    el.classList.toggle('current',i===step-1)
    el.classList.toggle('future',i>=step)
  })
  if(follow&&n){
    const item=stops[Math.max(0,step-1)],pane=$('#scroller')
    pane.scrollLeft=item.offsetLeft-(pane.clientWidth-item.clientWidth)/2
  }
  $('#play').disabled=!n
  $('#play').innerHTML=timer?icon('pause')+'Pause':icon('play')+'Play'
  $('#play').title=timer?'Pause playback':step===n?'Play from the beginning':'Play remaining events'
  $('#rewind').disabled=$('#prev').disabled=step===0
  $('#next').disabled=step>=n
  $('#step').textContent='Step '+step+' of '+n
  const slider=$('#progress')
  slider.max=n||1
  slider.value=step
  slider.disabled=!n
  slider.style.setProperty('--amount',100*step/(n||1)+'%')
  $('#comparison').innerHTML=['surprise','consequence','curiosity'].map(renderRule).join('')
  $('#insight').innerHTML=explain()
  $('#status').textContent='Step '+step+' of '+n+'. '+plural(result.surprise.open,'path')+' open by surprise. '+result.consequence.open+' by consequence. '+result.curiosity.open+' by curiosity.'
}
function stop(){
  if(!timer) return
  clearInterval(timer)
  timer=null
  $('#play').innerHTML=icon('play')+'Play'
  $('#play').title='Play remaining events'
}
function play(){
  if(timer){stop();return}
  if(step>=scene.events.length) step=0
  timer=setInterval(()=>{
    step++
    if(step===scene.events.length) stop()
    refresh(true)
  },1750)
  refresh(true)
}
function jump(to){
  stop()
  step=Math.max(0,Math.min(scene.events.length,to))
  refresh(true)
}
$('#progress').addEventListener('input',e=>jump(+e.target.value))
$('#scenario').addEventListener('change',e=>{
  stop()
  if(e.target.value==='new'){
    e.target.value=library.chosen
    newScene()
  }else choose(+e.target.value)
})
function choose(i){
  library.chosen=i
  scene=library.scenes[i]
  updateScene()
  $('#scroller').scrollLeft=0
}

const button=(action,label,kind='',symbol='',at)=>`<button type="button" class="btn ${kind}" data-action="${action}" ${at==null?'':'data-at="'+at+'"'}>${symbol?icon(symbol):''}${label}</button>`
const removeButton=(action,i)=>button(action,'Delete','danger plain','trash',i)
const actions=(label,first='')=>`<div class="form-actions">${first}<span class="spacer"></span>${button('close','Cancel','plain')}<button type="submit" class="btn primary">${label}</button></div>`
function show(title,content,submit){
  stop()
  const open=dialog.open
  dialog.innerHTML=`<div class="modal-head"><h2 id="dialog-title">${title}</h2><button class="tool" aria-label="Close" data-action="close">${icon('close',21)}</button></div>
  <form id="editor">${content}<p id="error" role="alert"></p></form>`
  const form=$('#editor')
  form.addEventListener('keydown',e=>{
    if(e.key==='Enter' && e.target.matches('input[type=text]')){
      e.preventDefault()
      form.querySelector('.form-actions [type=submit]')?.click()
    }
  })
  form.onsubmit=e=>{
    e.preventDefault()
    const data=Object.fromEntries(new FormData(form))
    if('name' in data){
      data.name=data.name.trim()
      if(!data.name){$('#error').textContent='Enter a name to continue.';form.elements.namedItem('name').focus();return}
    }
    if(submit) submit(data,form,e.submitter)
  }
  if(!open) dialog.showModal()
  dialog.scrollTop=0
  if(open) $('.modal-head button').focus()
}
const field=(name,label,value,limit,placeholder='')=>`<label class="field">${label}<input type="text" name="${name}" maxlength="${limit}" value="${esc(value)}" placeholder="${placeholder}" required autocomplete="off"></label>`
const taken=(items,name,except)=>items.some((e,j)=>j!==except&&e.name.toLowerCase()===name.toLowerCase())
function duplicate(){
  $('#error').textContent='That name is already in use. Choose a different one.'
}
function save(close=true,position=scene.events.length){
  if(close) dialog.close()
  updateScene(position)
}
function newScene(){
  show('New scenario',field('name','Scenario name','',36,'e.g. At the crossroads')+
    '<p>Start with empty slots. Add a few events, then decide which ones a later choice will need.</p>'+actions('Create scenario'),data=>{
     if(taken(library.scenes,data.name)) return duplicate()
     library.scenes.push({name:data.name,theme:'forest',id:id(),capacity:3,events:[],forks:[]})
     dialog.close()
     choose(library.scenes.length-1)
  })
}
function manage(){
  const preset=examples.some(s=>s.id===scene.id)
  const entries=scene.events.map((e,j)=>`<button type="button" class="item row" data-action="event" data-at="${j}">${drawing(e.icon)}<span>${esc(e.name)}</span><span class="small">${icon('zap',15,'orange')}${e.score}</span>${icon('edit',15)}</button>`).join('')
  const forks=scene.forks.map((f,j)=>`<button type="button" class="item row" data-action="fork" data-at="${j}">${icon('branch',19,'green')}<span>${esc(f.name)}<small>Needs ${names(f.needs)}${f.hidden?' · Unannounced':''}</small></span>${icon('edit',15)}</button>`).join('')
  show('Edit scenario',field('name','Scenario name',scene.name,36)+
    `<div class="row"><h3>Events</h3>${button('event','Add event','plain','plus')}</div><div class="items">${entries||'<p>No events yet.</p>'}</div>
    <div class="row"><h3>Later decisions</h3>${scene.events.length?button('fork','Add fork','plain','plus'):''}</div>
    <div class="items">${forks||'<p>No forks yet.</p>'}</div>
    <p class="tiny">Select a row to edit its details. Each edit replays the scenario. Your changes stay in this browser.</p>`+
    actions('Save name',preset?button('restore','Restore example','danger plain','reset'):removeButton('deleteScene')),data=>{
      if(taken(library.scenes,data.name,library.chosen)) return duplicate()
      scene.name=data.name
      save(true,step)
  })
}
function editEvent(at){
  const exists=at!=null
  const e=exists?scene.events[at]:{id:id(),name:'',icon:'star',score:5}
  const options=Array.from({length:scene.events.length+(exists?0:1)},(_,i)=>`<option value="${i}" ${i===(exists?at:scene.events.length)?'selected':''}>${i+1}${i===0?' · First':i===scene.events.length-(exists?1:0)?' · Last':''}</option>`).join('')
  const pics=Object.entries(artNames).map(([key,label])=>`<label class="pick" title="${label}"><input type="radio" name="icon" value="${key}" aria-label="${label}" ${key===e.icon?'checked':''}>${drawing(key)}</label>`).join('')
  show(exists?'Edit event':'Add event',
    `<div class="event-fields">${field('name','Event name',e.name,32,'e.g. Quiet clue')}<label class="field">Step<select name="at">${options}</select></label></div>
    <div class="field"><div class="row"><label for="score">Surprise</label><output id="score-value" for="score">${e.score} / 10</output></div>
     <input id="score" type="range" min="0" max="10" value="${e.score}" name="score" style="--amount:${e.score*10}%">
     <div class="row tiny"><span>Expected</span><span>Startling</span></div>
    </div>
    <div class="field"><div class="row"><label for="interest">Personal interest</label><output id="interest-value" for="interest">${interestOf(e)} / 10</output></div>
     <input id="interest" type="range" min="0" max="10" name="interest" value="${interestOf(e)}" style="--amount:${interestOf(e)*10}%">
     <div class="row tiny"><span>Easy to pass by</span><span>Irresistible</span></div>
    </div>
    <fieldset><legend>Illustration</legend><div class="picker">${pics}</div></fieldset>
    ${exists?`<div class="linked"><div class="row"><h3>Used at these forks</h3>${'<button class="btn plain" type="submit" value="link">'+icon('plus')+'Add fork</button>'}</div>${scene.forks.filter(f=>f.needs.includes(e.id)).map(f=>'<p>'+esc(f.name)+(f.hidden?' · Unannounced':'')+'</p>').join('')||'<p>No future decision needs this event yet.</p>'}</div>`:''}
    ${actions(exists?'Save event':'Add event',exists?removeButton('deleteEvent',at):'')}
    ${exists?'<button type="button" class="btn wide" data-action="jump" data-at="'+at+'">View memory at step '+(at+1)+'</button>':''}`,(data,form,submitter)=>{
    if(taken(scene.events,data.name,at)) return duplicate()
    if(exists) scene.events.splice(at,1)
    scene.events.splice(+data.at,0,{id:e.id,name:data.name,score:+data.score,interest:+data.interest,icon:data.icon})
    const link=submitter?.value==='link'
    save(!link)
    if(link) editFork(undefined,+data.at)
    const el=document.querySelectorAll('.stop')[+data.at]
    $('#scroller').scrollLeft=el.offsetLeft-($('#scroller').clientWidth-el.clientWidth)/2
  })
  $('#editor').addEventListener('input',()=>{
    const add=$('#editor [value=link]')
    if(add) add.textContent='Save & add fork'
    const jump=$('#editor [data-action=jump]')
    if(jump) jump.hidden=true
  })
  for(const key of ['score','interest']) $('#'+key).oninput=e=>{
    const s=e.target.value
    $('#'+key+'-value').textContent=s+' / 10'
    e.target.style.setProperty('--amount',s*10+'%')
  }
}
function editFork(at,linked){
  if(!scene.events.length){editEvent();return}
  const exists=at!=null
  const f=exists?scene.forks[at]:{id:id(),name:'',needs:linked==null?[]:[scene.events[linked].id],hidden:false}
  const checks=scene.events.map((e,j)=>`<label class="check"><input type="checkbox" name="need" value="${j}" ${f.needs.includes(e.id)?'checked':''}>${drawing(e.icon)}<span>${esc(e.name)}</span></label>`).join('')
  show(exists?'Edit fork':'Add fork',
    '<p>After the last event, what extra choice could a memory keep open?</p>'+
    field('name','Choice',f.name,38,'e.g. Take the shortcut')+
    `<fieldset><legend>Required memories</legend><p class="tiny">The path opens only if every selected event is still in a slot.</p><div class="checks">${checks}</div></fieldset>
    <label class="known"><input type="checkbox" name="visible" ${!f.hidden?'checked':''}><span>Known in advance<small>Let Consequence see this fork while choosing what to keep. Untick to surprise it with a new need at the end.</small></span></label>
    ${actions(exists?'Save fork':'Add fork',exists?removeButton('deleteFork',at):'')}`,(data,form)=>{
      if(taken(scene.forks,data.name,at)) return duplicate()
      const needs=new FormData(form).getAll('need').map(v=>scene.events[Number(v)].id)
      if(!needs.length){$('#error').textContent='Select at least one required memory.';return}
      scene.forks.splice(exists?at:scene.forks.length,exists?1:0,{id:f.id,name:data.name,needs,hidden:!data.visible})
      save()
  })
}
function confirmChange(text,confirm,onConfirm){
  show(confirm+'?',tag('p',text)+actions(confirm),onConfirm)
}
function deleteEvent(at){
  const e=scene.events[at],links=scene.forks.filter(f=>f.needs.includes(e.id))
  confirmChange('Remove '+quoted(e.name)+' from the timeline?'+(links.length?' This will also delete every fork that needs it, including '+links.map(f=>quoted(f.name)).join(', ')+'.':''),'Delete event',()=>{
    scene.events.splice(at,1)
    scene.forks=scene.forks.filter(f=>!links.includes(f))
    save()
  })
}
function restore(){
  const i=examples.findIndex(s=>s.id===scene.id)
  if(i<0) return
  confirmChange('Replace your edits to this scenario with the original events, forks and capacity?','Restore example',()=>{
    // A custom scenario might have taken the original name.
    const original=example(i)
    let suffix=1
    while(taken(library.scenes,original.name,library.chosen)) original.name=examples[i].name+' '+(++suffix)
    library.scenes[library.chosen]=original
    dialog.close()
    choose(library.chosen)
  })
}
function help(){
  if(location.hash==='#curiosity'){
    walk.stop()
    show('How the walk works',walkGuide+button('close','Got it','primary wide'))
    return
  }
  show('How it works',`
    <div class="guide">
    <p>Imagine three walkers with equally small pockets. They see the same things on a trail. Each can carry only a few memories to the next crossroads.</p>
    <div class="tip surprise"><h3 class="tip-head">${icon('zap',20)} Surprise</h3><p>One walker remembers what stood out. A meteor can push a quiet map out of the last pocket.</p></div>
    <div class="tip consequence"><h3 class="tip-head">${icon('branch',20)} Consequence</h3><p>The second gets a list of future choices. If taking a shortcut needs the map, the map has a reason to stay.</p></div>
    <div class="tip curiosity"><h3 class="tip-head">${icon('heart',20)} Curiosity</h3><p>The third keeps whatever catches her interest. She may love the wildflowers even if nothing later depends on them. You can change her interest by selecting a picture.</p></div>
    <p>Here, all three see the same story. In the Curiosity walk, two versions of the third walker can also choose which trail to take.</p>
    <h3>Follow the branches</h3>
    <p>A solid line with a tick means the extra choice is open. A dashed line with a cross means a clue was lost. A clock means a clue has yet to arrive. You can always stay on the ordinary route.</p>
    <p>All forks are separate choices after the last event. During playback the lines show what the current slots could support. Select a branch to change its clues or hide the fork from the second walker.</p>
    <h3>Try it yourself</h3>
    <p>Press Play or drag the slider. Select any illustrated event to change its surprise, position or name. A saved edit reruns the story. Pick “Unexpected detour” to see a case where advance knowledge falls short.</p>
    <details><summary>Scoring and tie-breaks</summary>
     <p>Each event gets a surprise score from 0 to 10. Its consequence score is the number of known forks that list it as required. The purple heart shows interest, a separate score from 0 to 10.</p>
     <p>Each arrival competes with the occupied slots. Surprise keeps the highest surprise scores. Consequence keeps the highest fork counts, breaking ties by higher surprise. Curiosity ranks by interest alone. All three favour earlier events in remaining ties. An evicted event stays out for the rest of a run.</p>
     <p>Each open path counts once, including unannounced ones. Every required clue must survive together. Counting links one by one can waste space on an incomplete set. The rule never searches for the best combination.</p>
     <p>Changing capacity replays the same events up to the current step. This lets you compare different pocket sizes.</p>
    </details>
    <p class="notice"><strong>Illustrative toy model.</strong> You supply the surprise scores and future dependencies. No AI is trained or measured here. This is not empirical validation of an AI architecture.</p>
    <p class="tiny">Edits are saved only in this browser. Use Edit scenario to restore an example or remove your own scenario.</p>
    </div>${button('close','Got it','primary wide')}`)
}
function about(){
  walk.stop()
  show('Where the idea came from',`<div class="guide">
  <p><strong>Simulator author and creator</strong> · Astra (ChatGPT, OpenAI). Katie brought the research question and the idea that caring about a detail might lead us to seek it out again.</p>
  <p>The first experiment asks which memories leave a choice open. The walk asks a second question. Can what we remember change what we get to see next?</p>
  <h3>Where can the next line go?</h3>
  <p>In a separate graph model, two histories can have the same visible shape. Older connections let one close a triangle while the other makes a Y.</p>
  <a class="pair-link" href="./pair.svg" target="_blank" rel="noopener"><img src="./pair.svg" alt="Two contact moves form a triangle or a Y. Both histories approach one active bond after erasure.">Open the larger drawing</a>
  <p class="tiny">Pair 22 and 25 from <em>When the Past Matters, II</em>. The picture follows one possible sequence of moves for each history. The walkers illustrate a different model.</p>
  <p class="tiny">The illustrated experiments are designed examples. They make no claims about the performance of a trained AI or the biology of memory.</p></div>`+button('close','Close notes','primary wide'))
}
const commands={
  help,about,manage,event:editEvent,fork:editFork,
  close:()=>dialog.close(),play,back:()=>jump(step-1),next:()=>jump(step+1),start:()=>jump(0),
  jump:i=>{dialog.close();jump(i+1)},
  less:()=>{if(scene.capacity>1){scene.capacity--;updateScene(step)}},
  more:()=>{if(scene.capacity<6){scene.capacity++;updateScene(step)}},
  deleteEvent,restore,
  deleteFork:i=>confirmChange('Remove '+quoted(scene.forks[i].name)+' from both diagrams?','Delete fork',()=>{scene.forks.splice(i,1);save()}),
  deleteScene:()=>confirmChange('Delete '+quoted(scene.name)+' and all its events and forks from this browser?','Delete scenario',()=>{
    library.scenes.splice(library.chosen,1)
    dialog.close()
    choose(0)
  })
}
document.addEventListener('click',event=>{
  const el=event.target.closest('button[data-action]')
  if(!el||el.disabled) return
  const i=el.dataset.at
  commands[el.dataset.action]?.(i==null?undefined:+i)
})
dialog.addEventListener('click',e=>{
  if(e.target!==dialog) return
  const r=dialog.getBoundingClientRect()
  if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) dialog.close()
})
document.addEventListener('visibilitychange',()=>{if(document.hidden) stop()})
updateScene()
const walk=mountWalk($('#walking-view'))
function setView(){
  stop()
  walk.stop()
  if(dialog.open) dialog.close()
  const on=location.hash==='#curiosity'
  $('#fixed-view').hidden=on
  $('#walking-view').hidden=!on
  for(const [id,active] of [['walk',on],['compare',!on]]){
    const link=$('#'+id+'-link')
    if(active) link.setAttribute('aria-current','page')
    else link.removeAttribute('aria-current')
  }
  if(on) walk.render()
  window.scrollTo(0,0)
}
window.addEventListener('hashchange',setView)
setView()
