import {readFileSync} from 'node:fs';
import {planAssembly} from '../tools/game-transformer.mjs';
function testPlanner(plan,manifest){
 const check=(ok,label)=>{if(!ok)throw Error("FAIL "+label);results.push(label)};
 const reject=(fn)=>{try{fn();return false}catch{return true}};
 const results=[],clone=x=>JSON.parse(JSON.stringify(x));
 const first=plan(manifest);
 check(first.changed.length===manifest.nodes.length,"initial plan covers every node");
 check(manifest.nodes.every(n=>n.deps.every(d=>first.order.indexOf(d)<first.order.indexOf(n.id))),"dependency order");
 check(plan(manifest,first.snapshot).changed.length===0,"unchanged input is no-op plan");
 let x=clone(manifest);x.nodes.find(n=>n.id==="sfx").recipe="v2";
 check(JSON.stringify(plan(x,first.snapshot).changed)===JSON.stringify(["sfx","runtime","verify"]),"sound change invalidates only sound and downstream assembly");
 x=clone(manifest);x.nodes.find(n=>n.id==="rig").recipe="v2";
 check(JSON.stringify(plan(x,first.snapshot).changed)===JSON.stringify(["rig","clips","runtime","verify"]),"rig change reaches clips not gameplay");
 x=clone(manifest);x.nodes.push({...x.nodes[0]});check(reject(()=>plan(x)),"duplicate ID rejected");
 x=clone(manifest);x.nodes[0].deps.push("absent");check(reject(()=>plan(x)),"missing dependency rejected");
 x=clone(manifest);x.nodes[0].deps.push("runtime");check(reject(()=>plan(x)),"cycle rejected");
 x=clone(manifest);x.nodes[0].inputs.push("absent");check(reject(()=>plan(x)),"missing source rejected");
 x=clone(manifest);x.sources.game.blob="invalid";check(reject(()=>plan(x)),"bad source fingerprint rejected");
 x=clone(manifest);x.nodes.reverse();check(JSON.stringify(plan(x).order)===JSON.stringify(first.order),"deterministic ordering");
 check(plan(manifest,{...first.snapshot,retired:"old"}).removed[0]==="retired","retired node reported without deletion");
 return results;
}
const manifest=JSON.parse(readFileSync(new URL('../transformer/manifest.json',import.meta.url),'utf8'));
const results=testPlanner(planAssembly,manifest);console.log(JSON.stringify({passed:results.length,results},null,2));
