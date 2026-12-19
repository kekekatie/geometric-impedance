// Curiosity walk. Each pair contains the discoveries on the flower and wildlife trails.
function find(name,icon,topic,time){return {name,icon,topic,time}}
export const clearing=[find('Wildflowers','flower',0,0),find('Red fox','fox',1,1)]
export const forks=[
  [['Sunflowers','sunflower'],['Blue bird','bird']],
  [['Bluebells','bell'],['Hare','hare']],
  [['Poppies','poppy'],['Butterfly','butterfly']],
  [['Water lily','lily'],['Owl','owl']]
].map((pair,i)=>pair.map(([name,picture],t)=>find(name,picture,t,i+2)))
export const defaults=()=>({capacity:1,likes:[0,1],guided:true,swap:false,sign:0})
export const trailMarker=(i,sign)=>(i+sign)%2

// Interest comes into play only when retaining an observation.
function pack(items,capacity,like){
  const priority=item=>Number(item.topic===like)
  return [...items].sort((a,b)=>priority(b)-priority(a)||b.time-a.time).slice(0,capacity)
}
export function decide(pocket,index,guided,sign=0){
  const balance=pocket.reduce((a,item)=>a+(item.topic===0?1:-1),0)
  const marked=!guided||balance===0
  return {topic:marked?trailMarker(index,sign):balance>0?0:1,marked}
}
export function walkForest(settings=defaults(),steps=forks.length){
  const {capacity,likes,guided,swap}=settings
  const initial=likes.map(like=>pack(clearing,capacity,like))
  const people=likes.map((like,i)=>{
    const start=initial[swap?1-i:i]
    const visits=[]
    let pocket=start
    for(let n=0;n<steps;n++){
      const {topic,marked}=decide(pocket,n,guided,settings.sign)
      const found=forks[n][topic]
      const before=pocket
      pocket=pack([...pocket,found],capacity,like)
      visits.push({topic,marked,before,found,after:pocket})
    }
    return {start,visits,pocket}
  })
  const different=people[0].visits.filter((v,j)=>v.topic!==people[1].visits[j].topic)
  return {people,apart:different.length,first:people[0].visits.indexOf(different[0])+1}
}
