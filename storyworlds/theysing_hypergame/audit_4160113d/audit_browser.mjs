// Replay the actual pinned browser engine, with no DOM and no network.
// node audit_browser.mjs from any directory; world/engine must match audited commit.
import fs from 'node:fs';
import { SweepWeaveEngine } from '../../top20_visual_suite/sweepweave_engine.mjs';
const w=JSON.parse(fs.readFileSync(new URL('../storyworld.json',import.meta.url),'utf8'));
const declared=new Set(),read=new Set(),write=new Set(),unknownReads=new Set(),unknownWrites=new Set();
const key=(c,k)=>c+'|'+k.join('::');
for(const c of w.characters)for(const k of Object.keys(c.bnumber_properties))declared.add(key(c.id,k.split('::')));
function walk(x){
  if(!x||typeof x!=='object')return;
  if(x.pointer_type==='Bounded Number Pointer'){
    const k=key(x.character,x.keyring||[]);read.add(k);
    if(!declared.has(k))unknownReads.add(k);
  }
  for(const v of Object.values(x))walk(v);
}
let options=0,reactions=0,effects=0;
for(const e of w.encounters){
  walk(e.acceptability_script);walk(e.desirability_script);
  for(const o of e.options||[]){
    options++;walk(o.visibility_script);walk(o.performability_script);
    for(const rx of o.reactions||[]){
      reactions++;walk(rx.desirability_script);
      for(const ef of rx.after_effects||[]){
        effects++;
        if(ef.effect_type==='Bounded Number Effect'){
          const k=key(ef.Set.character,ef.Set.keyring||[]);write.add(k);
          if(!declared.has(k))unknownWrites.add(k);
        }
        walk(ef.to);
      }
    }
  }
}
const e=new SweepWeaveEngine().load(w);
const runtimeSlots=Object.values(e.state.characters).reduce((n,c)=>n+Object.keys(c.properties).length,0);
let coverage=new Set(),visited=new Set(),ends={},dead=0,timeouts=0,backward=0,min=Infinity,max=0,turnMismatch=0,agentTurns=0,allAgents=0;
const codes=w.turns.map(x=>x.slice(5));
for(let s=0;s<500;s++){
  e.reset();let seed=s+1;
  const next=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  let lastEp=0,agents=new Set(),terminal=false;
  for(let t=0;t<305;t++){
    const enc=e.getCurrentEncounter();
    if(!enc){dead++;break;}
    visited.add(enc.id);
    const m=enc.id.match(/^page_e(\d+)_p\d+_(.+)$/);
    if(m){
      const ep=Number(m[1]);if(lastEp&&ep<lastEp)backward++;lastEp=ep;
      agents.add(m[2]);agentTurns++;
      if(m[2]!==codes[(e.state.turn-1)%7])turnMismatch++;
    }
    if(e.isEnding(enc)){
      ends[enc.id]=(ends[enc.id]||0)+1;terminal=true;
      min=Math.min(min,e.state.turn);max=Math.max(max,e.state.turn);
      if(agents.size===7)allAgents++;
      break;
    }
    const opts=e.getVisibleOptions(enc);
    if(!opts.length){dead++;break;}
    const out=e.chooseOption(opts[Math.floor(next()*opts.length)].id);
    if(!out?.nextEncounter||out.nextEncounter.id===enc.id){dead++;break;}
    for(const d of e.state.lastDeltas)coverage.add(d.characterId+'|'+d.key);
  }
  if(!terminal)timeouts++;
}
e.reset();
const enc=e.getCurrentEncounter(),gated=enc.options[3];
e.setBNumber('char_hegemon',['Tech_Logic'],-1);
e.setBNumber('char_hegemon',['Coherence'],-1);
const allowed=e.getVisibleOptions(enc).some(o=>o.id===gated.id);
const out=e.chooseOption(gated.id);
console.log(JSON.stringify({
  encounters:w.encounters.length,characters:w.characters.length,spools:w.spools.length,
  declared:declared.size,declared_reads:[...declared].filter(k=>read.has(k)).length,
  declared_writes:[...declared].filter(k=>write.has(k)).length,
  unknown_reads:[...unknownReads],unknown_writes:[...unknownWrites],
  options,reactions,effects,runtimeSlots,runs:500,rng:'LCG32 seeds 1..500',ends,
  unique_visited:visited.size,observed_nonzero_write_slots:coverage.size,
  dead,timeouts,min,max,backward,agentTurns,turnMismatch,allAgents,
  gatedOption:gated.id,allowed,engineAccepted:!!out,advanced:e.state.turn===2
},null,2));
