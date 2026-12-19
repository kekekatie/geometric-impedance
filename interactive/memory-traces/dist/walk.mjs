import {icon,landscape} from './art.mjs'
import {sketch} from './walk-art.mjs'
import {clearing,forks,walkForest,defaults} from './forest.mjs'

const walkerNames=['Fern','Pip'], interests=['Flowers','Wildlife']
const styles=['fern','pip']
const mark=i=>'<span class="monogram '+styles[i]+'">'+walkerNames[i][0]+'</span>'
const last=forks.length
const plainButton=(action,ico,label)=>`<button class="tool" title="${label}" aria-label="${label}" data-run="${action}">${icon(ico)}</button>`

export const walkGuide=`<div class="guide">
  <p>Fern and Pip are two versions of Curiosity. Both start in the same clearing with wildflowers and a red fox. They have equally small pockets. Change which sights each loves.</p>
  <h3>Remember, choose, encounter</h3>
  <p>Each keeps favourite sights first, then the newest within each group. At each fork both paths are available. More flower memories send a walker up the flower trail. More wildlife memories send them down the wildlife trail. Ties follow the trail signs.</p>
  <p>The signs alternate between flowers and wildlife, starting with your choice of first sign. Each fork brings one new sight. A walker chooses a path from the memories in their pockets and the signs. They cannot see the next discovery in advance.</p>
  <h3>Try a small change</h3>
  <p>With one slot and opposite interests, swap the first memories. Their interests stay put. Which trail does each now take?</p>
  <p>Choose <strong>Same route</strong> to make them both follow the signs. Their experiences match, even if they keep different memories. Give them the same interests to remove the initial difference too.</p>
  <p>Select a column to revisit a fork. F and P mark the walkers. A striped trail means they walked together. Settings replay the walk up to the current fork.</p>
  <p class="notice">This is a separate, fixed forest. Here the walkers choose what to encounter. In Compare rules, every walker sees the same editable story. These invented rules do not measure actual curiosity.</p>
</div>`

function walkerCard(i){
  return `<article class="panel walker ${styles[i]}">
   <div class="row"><h2>${mark(i)}${walkerNames[i]}</h2>
    <label class="fond">Loves <select aria-label="${walkerNames[i]}’s interest" data-like="${i}">
    ${interests.map((s,j)=>'<option value="'+j+'">'+s+'</option>').join('')}</select></label></div>
    <div class="keeps" id="pocket${i}" role="group" aria-label="${walkerNames[i]}’s memories"></div>
    <p id="story${i}"></p>
  </article>`
}
function layout(){
  return `<div class="intro">
    <div class="heading"><div class="title-row"><h1>Curiosity walk</h1><span class="toy">Illustrative toy model</span></div>
     <p>Can what you remember change what you get to see next?</p>
    </div>
    <div class="settings">
      <label class="setting"><span>Route</span><select id="guide">
        <option value="yes">Follow memory</option><option value="no">Same route</option>
      </select></label>
      <label class="setting"><span>First sign</span><select id="sign"><option value="0">Flowers</option><option value="1">Wildlife</option></select></label>
      <div class="setting"><span>Memory capacity</span><div class="stepper">
       ${plainButton('fewer','minus','Decrease walk capacity')}<output id="walk-cap"></output>${plainButton('more','plus','Increase walk capacity')}
      </div></div>
    </div>
  </div>
  <section class="panel timeline" aria-label="Forest map">
   <div class="timeline-head"><h2>One forest, two walkers</h2>
    <div class="walk-keys"><span>${mark(0)}Fern</span><span>${mark(1)}Pip</span><span><i class="shared"></i>Together</span></div>
   </div>
   <div id="walk-pan" tabindex="0" role="region" aria-label="Trail through four forks">
    <div class="forest">
     ${landscape('forest').replaceAll('pine','walk-pine').replaceAll('cloud','walk-cloud').replaceAll('air','walk-air').replaceAll('ground','walk-ground')}
     <svg viewBox="0 0 1000 272" id="tracks" preserveAspectRatio="none" aria-hidden="true"></svg>
     <div id="places"></div>
    </div>
   </div>
   <div class="controls">
    <div class="transport"><button class="btn primary" data-run="play" id="play-walk"></button>
     ${plainButton('start','reset','Rewind walk')}${plainButton('back','prev','Previous fork')}${plainButton('next','next','Next fork')}
    </div>
    <label id="fork-number" for="walk-progress"></label>
    <input id="walk-progress" type="range" min="0" max="${last}" step="1" aria-label="Fork number">
    <button class="btn" data-run="swap" aria-pressed="false">${icon('exchange')}<span>Swap first memories</span></button>
   </div>
  </section>
  <section id="walkers" aria-label="Walkers and their pockets">${walkerCard(0)}${walkerCard(1)}</section>
  <section class="panel verdict">
   <div class="bulb">${icon('bulb',21)}</div><div class="reading" aria-live="polite"><h2 id="walk-summary"></h2><p id="walk-text"></p></div>
   <button class="btn" data-run="reset">${icon('reset')}Reset walk</button>
  </section>`
}
function trails(people,step){
  let paths='',colour=''
  const path=(d,stroke,w,pattern='')=>`<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-dasharray="${pattern||'none'}" vector-effect="non-scaling-stroke"/>`
  for(let n=0;n<last;n++){
    for(const from of (n?[0,1]:[0])){
      for(const to of [0,1]){
        const x=100+200*n,y=n?68+136*from:136,end=68+136*to
        const d='M'+x+' '+y+' C'+(x+105)+' '+y+' '+(x+95)+' '+end+' '+(x+200)+' '+end
        paths+=path(d,'#657e7857',2,'5 5')
        const on=people.map(w=>n<step&&(!n||w.visits[n-1].topic===from)&&w.visits[n].topic===to)
        if(on[0]||on[1]){
          colour+=path(d,'#ffffffeb',10)+path(d,on[0]?'#7850b8':'#c75b2b',5.5)
          if(on[0]&&on[1]) colour+=path(d,'#cf6032',5.5,'9 9')
        }
      }
    }
  }
  return paths+colour
}
function places(people,step){
  function pins(n,t){
    const list=people.map((w,i)=>n===0||w.visits[n-1]?.topic===t?mark(i):'').join('')
    return list?'<span class="pins">'+list+'</span>':''
  }
  return [clearing,...forks].map((pair,n)=>{
    const tile=(item,t)=>{
      const p=pins(n,t)
      return `<span class="find ${p?'visited':''}"><span class="medal">${sketch(item.icon)}${p}</span>
        <span class="find-name">${item.name}</span></span>`
    }
    const label=n?'Fork '+n:'Clearing'
    const summary=n<=step?(n?people.map((w,i)=>walkerNames[i]+' found '+w.visits[n-1].found.name).join(', '):'Both see wildflowers and a red fox'):'Future fork'
    const start=`<span class="find first"><span class="medal">${pair.map(item=>sketch(item.icon)).join('')}${pins(0)}</span><span class="find-name">Shared clearing</span></span>`
    return `<button data-stop="${n}" aria-current="${n===step?'step':'false'}" aria-label="${label}. ${summary}. View this step" class="waypoint ${n>step?'ahead':''}">
      ${n?pair.map(tile).join(''):start}</button>`
  }).join('')
}
const memoryList=items=>items.map(x=>x.name.toLowerCase()).join(' and ')
function describe(w,i,step,opts){
  if(!step){
    return opts.swap?'After the swap, '+walkerNames[i]+' starts with '+memoryList(w.start)+'.':'In the clearing, '+walkerNames[i]+' keeps '+memoryList(w.start)+'.'
  }
  const v=w.visits[step-1]
  const why=!opts.guided?'The marked route':v.marked?'A tie settled by the sign':v.topic?'Wildlife memories':'Flower memories'
  const kept=w.pocket.includes(v.found)
  return why+' led '+walkerNames[i]+' to the '+v.found.name.toLowerCase()+'. '+
    (kept?'It earns a slot.':'It passes by without taking a slot.')
}
function summary(r,opts,step){
  const {people,apart,first}=r
  if(!step) return ['The same first glimpse','Both see wildflowers and a red fox. '+(opts.swap?'They trade what they kept before the first turn.':'Their interests decide what fits in their pockets.')+' Press Play to follow them.']
  const count=apart+' of '+step+(step===1?' fork':' forks')
  const title=apart?'Different choices at '+count:'The two walkers stayed together'
  if(!opts.guided){
    const same=people[0].pocket.every(e=>people[1].pocket.includes(e))
    return [title,'Both followed the signs and saw the same things. '+(same?'Their pockets also match at this point.':'Their pockets still differ because they care about different things.')+' Switch to Follow memory to let those pockets steer.']
  }
  if(opts.likes[0]===opts.likes[1]) return [title,'Give both walkers the same interests and the same starting clues, and these rules give them identical walks. Try changing just one interest.']
  if(opts.swap) return [title,'Fern still loves '+interests[opts.likes[0]].toLowerCase()+'. Pip still loves '+interests[opts.likes[1]].toLowerCase()+'. Trading the first memories reversed their first turns. Each new encounter can now reinforce the borrowed direction.']
  if(apart) return [title,'They first split at fork '+first+'. Each turn brought them something different to keep. '+(opts.capacity===1?'Try swapping the first memories while leaving their interests alone.':'Try Same route to separate what they see from what they keep.')]
  return [title,'They kept both opening clues. The first sign broke the tie in favour of '+interests[opts.sign].toLowerCase()+'. '+(step<last?'Will they stay together?':'Try reversing the first sign. Will their whole walk change?')]
}

export function mountWalk(root){
  root.innerHTML=layout()
  const find=s=>root.querySelector(s)
  const action=name=>find('[data-run="'+name+'"]')
  let opts=defaults(),step=last,timer=null
  function draw(follow=false){
    const r=walkForest(opts,step)
    find('#guide').value=opts.guided?'yes':'no'
    find('#sign').value=opts.sign
    find('#walk-cap').textContent=opts.capacity+(opts.capacity===1?' slot':' slots')
    action('fewer').disabled=opts.capacity===1
    action('more').disabled=opts.capacity===4
    action('start').disabled=action('back').disabled=step===0
    action('next').disabled=step===last
    const swap=action('swap')
    swap.disabled=opts.capacity>1||opts.likes[0]===opts.likes[1]
    swap.title=swap.disabled?'Choose one slot and different interests to start with different memories.':'Trade only the memories from the clearing'
    swap.setAttribute('aria-pressed',String(opts.swap))
    swap.querySelector('span').textContent=opts.swap?'Undo memory swap':'Swap first memories'
    action('play').innerHTML=timer?icon('pause')+'Pause':icon('play')+'Play'
    find('#walk-progress').value=step
    find('#walk-progress').style.setProperty('--amount',(100*step/last)+'%')
    find('#fork-number').textContent=step?'Fork '+step+' of '+last:'Clearing'
    find('#tracks').innerHTML=trails(r.people,step)
    const focus=find('#places').contains(document.activeElement)?document.activeElement.dataset.stop:null
    find('#places').innerHTML=places(r.people,step)
    if(focus!=null) find('[data-stop="'+focus+'"]').focus({preventScroll:true})
    const pan=find('#walk-pan')
    if(follow&&pan.scrollWidth>pan.clientWidth){
      const col=find('[data-stop="'+step+'"]')
      pan.scrollLeft=col.offsetLeft+(col.offsetWidth-pan.clientWidth)/2
    }
    r.people.forEach((w,i)=>{
      find('[data-like="'+i+'"]').value=opts.likes[i]
      const pocket=find('#pocket'+i)
      pocket.style.setProperty('--pockets',opts.capacity)
      pocket.innerHTML=Array.from({length:opts.capacity},(_,j)=>{
        const e=w.pocket[j]
        return e?`<div class="slot">${sketch(e.icon)}<span>${e.name}</span></div>`:'<div class="slot free">Empty slot</div>'
      }).join('')
      find('#story'+i).textContent=describe(w,i,step,opts)
    })
    const [title,desc]=summary(r,opts,step)
    find('#walk-summary').textContent=title
    find('#walk-text').textContent=desc
  }
  function stop(){
    clearInterval(timer)
    timer=null
    action('play').innerHTML=icon('play')+'Play'
  }
  function move(to){stop();step=to;draw(true)}
  root.addEventListener('click',e=>{
    const col=e.target.closest('[data-stop]')
    if(col){move(+col.dataset.stop);return}
    const command=e.target.closest('[data-run]')?.dataset.run
    if(!command) return
    if(command==='play'){
      if(timer){stop();return}
      if(step===last) step=0
      timer=setInterval(()=>{step++;if(step>=last) stop();draw(true)},2250)
      draw(true)
      return
    }
    stop()
    if(command==='swap') opts.swap=!opts.swap
    if(command==='fewer'||command==='more'){
      opts.capacity=Math.max(1,Math.min(4,opts.capacity+(command==='more'?1:-1)))
      opts.swap=false
    }
    if(command==='reset'){opts=defaults();step=last}
    if(command==='next') step=Math.min(last,step+1)
    if(command==='back') step=Math.max(0,step-1)
    if(command==='start') step=0
    draw(true)
  })
  find('#walk-progress').oninput=e=>move(+e.target.value)
  find('#sign').onchange=e=>{opts.sign=+e.target.value;move(step)}
  find('#guide').onchange=e=>{opts.guided=e.target.value==='yes';move(step)}
  root.querySelectorAll('[data-like]').forEach(picker=>{
    picker.onchange=()=>{
      opts.likes[+picker.dataset.like]=+picker.value
      opts.swap=false
      move(step)
    }
  })
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()})
  return {render:draw,stop}
}
