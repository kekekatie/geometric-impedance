import {test} from 'node:test'
import assert from 'node:assert/strict'
import {defaults,clearing,forks,walkForest} from '../dist/forest.mjs'
import {example,examples,simulate,addInterestDefaults} from '../dist/model.mjs'
const route=w=>w.visits.map(v=>v.topic)
const routes=r=>r.people.map(route)

test('curiosity scores are independent of surprise and the fork list',()=>{
  const s=example(0)
  const x=simulate(s)
  assert.deepEqual([x.surprise.open,x.consequence.open,x.curiosity.open],[1,3,2])
  s.events.forEach(e=>e.interest=0)
  s.events[1].interest=10
  const y=simulate(s)
  assert.deepEqual(x.surprise,y.surprise)
  assert.deepEqual(x.consequence,y.consequence)
  assert.notDeepEqual(x.curiosity.retained,y.curiosity.retained)
  s.events.forEach(e=>e.score=10-e.score)
  s.forks=[]
  assert.deepEqual(simulate(s).curiosity.retained,y.curiosity.retained)
  assert.deepEqual([...y.curiosity.retained],['e0','e1','e2'])
})
test('old browser saves gain interest values without overwriting edits',()=>{
  const scene=example(0)
  const previous=structuredClone(scene)
  previous.events.forEach(e=>delete e.interest)
  previous.events.reverse()
  previous.events[1].score=0
  previous.events[0].name='New name'
  previous.events[2].interest=0
  const restored=addInterestDefaults(previous)
  assert.deepEqual(restored.events.map(e=>e.interest),[5,10,0,3,2,6])
  assert.equal(restored.events[1].score,0)
  assert.equal(restored.events[0].name,'New name')
})
test('every story and memory size keeps the most interesting events seen so far',()=>{
  for(const i of examples.keys()) for(let capacity=1;capacity<=6;capacity++){
    const s={...example(i),capacity}
    for(let step=0;step<=s.events.length;step++){
      const r=simulate(s,step).curiosity
      const best=s.events.slice(0,step).sort((a,b)=>b.interest-a.interest).slice(0,capacity)
      assert.deepEqual(r.retained,new Set(best.map(e=>e.id)))
      assert.equal(r.open,s.forks.filter(f=>f.needs.every(id=>r.retained.has(id))).length)
    }
  }
})
test('one slot separates the walks, exchanging the first clues exchanges the routes',()=>{
  const options=defaults()
  assert.deepEqual(routes(walkForest(options)),[[0,0,0,0],[1,1,1,1]])
  assert.deepEqual(routes(walkForest({...options,swap:true})),[[1,1,1,1],[0,0,0,0]])
  assert.deepEqual(options.likes,[0,1])
})
test('the effect of the first sign at three slots reverses under counterbalancing',()=>{
  for(const sign of [0,1]){
    const runs=[1,2,3,4].map(capacity=>walkForest({...defaults(),capacity,sign}))
    assert.deepEqual(runs.map(x=>x.apart),[4,3,0,0])
    assert.deepEqual(runs.map(x=>x.first),[1,2,0,0])
    for(const r of runs.slice(2)) assert.deepEqual(routes(r),[Array(4).fill(sign),Array(4).fill(sign)])
  }
})
test('same route removes exposure differences and can leave different pockets',()=>{
  for(const sign of [0,1]){
    const r=walkForest({...defaults(),guided:false,sign})
    assert.deepEqual(route(r.people[0]),[sign,1-sign,sign,1-sign])
    assert.equal(r.apart,0)
    assert.notDeepEqual(r.people[0].pocket,r.people[1].pocket)
  }
})
test('walk prefixes, capacity, access, pocket updates and matched interests',()=>{
  for(const capacity of [1,2,3,4]) for(const sign of [0,1]) for(const guided of [true,false])
  for(const likes of [[0,0],[0,1],[1,0],[1,1]]) for(const swap of [false,true]){
    const opts={capacity,likes,sign,guided,swap}
    const r=walkForest(opts)
    if(!guided||likes[0]===likes[1]) assert.equal(r.apart,0)
    for(let step=0;step<=forks.length;step++){
      const partial=walkForest(opts,step)
      partial.people.forEach((w,k)=>{
        assert.deepEqual(w.visits,r.people[k].visits.slice(0,step))
        assert.equal(w.pocket.length,Math.min(capacity,step+2))
        const allowed=new Set([...clearing,...w.visits.map(v=>v.found)])
        assert.ok(w.pocket.every(e=>allowed.has(e)))
        for(const v of w.visits){
          const incoming=[...v.before,v.found]
          assert.ok(v.after.every(e=>incoming.includes(e)))
          const vote=v.before.reduce((n,e)=>n+(e.topic===0?1:-1),0)
          if(guided&&vote) assert.equal(v.topic,vote>0?0:1)
        }
      })
    }
  }
})
