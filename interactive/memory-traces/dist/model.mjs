// Each fork tests one additional action at the end of the event stream.
// Only the hypothetical consequence rule can see announced dependencies.
export const examples = [
  {
    id:'trail', name:'Forest trail', theme:'forest', capacity:3,
    events:[
      ['Trail map','map',2], ['Thunderstorm','storm',9], ['Brass key','key',3],
      ['Red fox','fox',8], ['Wildflowers','flower',4], ['Meteor','meteor',10]
    ],
    forks:[
      ['Take shortcut',[0]], ['Unlock cabin',[2]], ['Track fox',[3]]
    ]
  },
  {
    id:'writer', name:'Writing assistant', theme:'city', capacity:2,
    events:[
      ['UK spelling','book',3], ['New ending','star',9], ['Word limit','note',2],
      ['Odd typo','pen',8], ['Blue cover','palette',4]
    ],
    forks:[
      ['Localise text',[0]], ['Fit the brief',[0,2]], ['Fix last scene',[1]]
    ]
  },
  {
    id:'detour', name:'Unexpected detour', theme:'sunset', capacity:1,
    events:[
      ['Train times','clock',3], ['Road closed','sign',10], ['Rain','storm',5],
      ['Coin found','coin',7], ['Postcard','note',2]
    ],
    forks:[
      ['Catch train',[0]], ['Avoid road',[1],true], ['Warn driver',[1],true]
    ]
  },
  {
    id:'pair', name:'Missing a piece', theme:'forest', capacity:2,
    events:[
      ['Hidden door','door',8], ['Small key','key',2], ['Hut location','map',3],
      ['Rare bird','bird',9], ['Birdsong','music',6]
    ],
    forks:[
      ['Enter hut',[0,1,2]], ['Find bird',[3]], ['Study lock',[0,1,2]]
    ]
  }
]

// Interest is a separate judgement supplied by the person designing a story.
// Use a neutral default for events from older browser saves.
const pulls = {
  trail:[6,2,3,9,10,5], writer:[4,9,1,2,10],
  detour:[2,4,6,5,9], pair:[4,2,3,10,9]
}
export const interestOf=e=>Number.isFinite(e.interest)?e.interest:5
export function example(index){
  const base=examples[index]
  const events=base.events.map(([name,icon,score],i)=>({id:'e'+i,name,icon,score,interest:pulls[base.id][i]}))
  const forks=base.forks.map(([name,positions,hidden=false],i)=>({
    id:'f'+i,name,needs:positions.map(j=>events[j].id),hidden
  }))
  return {...base,events,forks}
}

export function addInterestDefaults(scene){
  const i=examples.findIndex(base=>base.id===scene.id)
  const template=i<0?[]:example(i).events
  for(const e of scene.events){
    const original=template.find(item=>item.id===e.id&&item.name===e.name&&item.icon===e.icon)
    if(!Number.isFinite(e.interest)) e.interest=original?.interest??5
  }
  return scene
}

export function simulate(scene,step=scene.events.length){
  const {events,forks,capacity}=scene
  const weights=Object.fromEntries(events.map(e=>[e.id,0]))
  for(const f of forks) if(!f.hidden) for(const id of f.needs) weights[id]++
  function run(policy){
    const priority=e=>policy==='curiosity'?[interestOf(e),0]:[policy==='consequence'?weights[e.id]:0,e.score]
    function compare(a,b){
      const x=priority(a), y=priority(b)
      return y[0]-x[0] || y[1]-x[1] || events.indexOf(a)-events.indexOf(b)
    }
    const slots=[],seen=new Set(), losses=new Map()
    let out=null, arrival=null
    for(const e of events.slice(0, step)){
      seen.add(e.id)
      arrival=e
      out=null
      if(slots.length<capacity) slots.push(e)
      else {
        const weakest=[...slots,e].sort(compare).pop()
        if(weakest!==e) slots[slots.indexOf(weakest)]=e
        out=weakest
        losses.set(out.id,{step:seen.size,arrival:e})
      }
    }
    const retained=new Set(slots.map(e=>e.id))
    const paths=forks.map(f=>{
      const lost=f.needs.filter(id=>seen.has(id)&&!retained.has(id))
      const waiting=f.needs.filter(id=>!seen.has(id))
      return {...f,lost,waiting,status:lost.length?'closed':waiting.length?'pending':'open'}
    })
    return {slots,arrival,out,losses,retained,paths,open:paths.filter(p=>p.status==='open').length}
  }
  return {weights,surprise:run('surprise'),consequence:run('consequence'),curiosity:run('curiosity')}
}
