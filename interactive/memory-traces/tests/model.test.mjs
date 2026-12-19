import {test} from 'node:test'
import assert from 'node:assert/strict'
import {example,examples,simulate} from '../dist/model.mjs'

test('the four starting stories cover a range of outcomes',()=>{
  const expected=[[1,3],[1,2],[2,1],[1,0]]
  for(const i of examples.keys()){
    const {surprise:s,consequence:c}=simulate(example(i))
    assert.deepEqual([s.open,c.open],expected[i])
  }
})
test('the fox displaces different events at step four',()=>{
  const trail=example(0)
  const {surprise:s,consequence:c}=simulate(trail,4)
  assert.equal(s.out.name,'Trail map')
  assert.equal(c.out.name,'Thunderstorm')
  assert.equal(c.open,3)
  assert.equal(s.paths[0].status,'closed')
  assert.equal(s.paths[1].status,'open')
  assert.equal(s.paths[2].status,'open')
  assert.equal(simulate(trail,3).surprise.paths[2].status,'pending')
  assert.equal(simulate(trail).surprise.losses.get('e0').step,4)
})
test('unannounced dependencies count only at evaluation',()=>{
  const scene=example(2)
  const result=simulate(scene)
  assert.equal(result.weights.e1,0)
  assert.equal(result.surprise.open,2)
  assert.equal(result.consequence.open,1)
  scene.forks.forEach(f=>{f.hidden=false})
  const next=simulate(scene)
  assert.equal(next.weights.e1,2)
  assert.equal(next.consequence.open,2)
  assert.deepEqual(next.surprise.slots,result.surprise.slots)
})
test('a fork needs every one of its clues at once',()=>{
  const scene=example(3)
  assert.equal(simulate(scene).consequence.paths[0].status,'closed')
  scene.capacity=3
  assert.equal(simulate(scene).consequence.paths[0].status,'open')
  assert.equal(simulate(scene,2).consequence.paths[0].status,'pending')
})
test('ties favour earlier arrivals, with surprise breaking equal fork counts',()=>{
  const scene=example(0)
  scene.capacity=1
  assert.equal(simulate(scene).consequence.slots[0].name,'Red fox')
  scene.events.forEach(e=>e.score=3)
  const r=simulate(scene)
  assert.equal(r.surprise.slots[0].name,'Trail map')
  assert.equal(r.consequence.slots[0].name,'Trail map')
  scene.forks=[]
  scene.events[4].score=10
  const x=simulate(scene)
  assert.equal(x.surprise.slots[0].name,'Wildflowers')
  assert.deepEqual(x.surprise.slots,x.consequence.slots)
})
test('streaming slots agree with independent full prefix ranking at every step and capacity',()=>{
  let checks=0
  for(const i of examples.keys()){
    const scene=example(i)
    for(let k=1;k<=6;k++){
      scene.capacity=k
      let previous
      for(let step=0;step<=scene.events.length;step++){
        const r=simulate(scene,step)
        for(const policy of ['surprise','consequence']){
          const run=r[policy]
          const count=e=>policy==='surprise'?0:scene.forks.filter(f=>f.needs.includes(e.id)&&!f.hidden).length
          const best=scene.events.slice(0,step).sort((a,b)=>count(b)-count(a)||b.score-a.score).slice(0,k)
          assert.deepEqual(run.retained,new Set(best.map(e=>e.id)))
          for(const e of run.slots){
            assert.ok(e===scene.events[step-1]||previous[policy].retained.has(e.id))
          }
          assert.equal(run.paths.filter(f=>f.needs.every(id=>run.retained.has(id))).length,run.open)
          for(const f of run.paths) for(const lost of f.lost) assert.ok(run.losses.get(lost).step<=step)
          checks++
        }
        previous=r
      }
    }
  }
  assert.equal(checks,300)
})
test('blank scenarios accept zero events and no paths',()=>{
  const r=simulate({events:[],forks:[],capacity:1})
  assert.equal(r.surprise.open+r.consequence.open,0)
  assert.deepEqual(r.surprise.slots,[])
})
