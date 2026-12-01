// HiveFall incremental planning prototype. This does not generate or certify runtime artifacts.
export function planAssembly(manifest,previous={}){
 if(manifest?.schema!==1||!manifest.sources||!Array.isArray(manifest.nodes))throw Error("Invalid manifest");
 const map=new Map(), active=new Set(), seen=new Set(), order=[], changed=new Set(), snapshot={};
 const validId=x=>typeof x==="string"&&/^[a-zA-Z0-9_.-]+$/.test(x)&&!["__proto__","constructor","prototype"].includes(x);
 for(const n of manifest.nodes){
  if(!validId(n.id)||map.has(n.id)||!Array.isArray(n.deps)||!Array.isArray(n.inputs)||typeof n.recipe!=="string")throw Error("Invalid or duplicate node "+n.id);
  if(new Set(n.deps).size!==n.deps.length||new Set(n.inputs).size!==n.inputs.length)throw Error("Duplicate dependency/input "+n.id);
  map.set(n.id,n);
 }
 function visit(id){
  if(active.has(id))throw Error("Dependency cycle: "+id);
  if(seen.has(id))return;
  const n=map.get(id);if(!n)throw Error("Missing dependency: "+id);
  active.add(id);const deps=[...n.deps].sort();for(const d of deps)visit(d);
  const inputs=[...n.inputs].sort().map(k=>{if(!Object.hasOwn(manifest.sources,k))throw Error("Missing input: "+k);const s=manifest.sources[k];if(!s||typeof s.path!=="string"||typeof s.ref!=="string"||!/^[a-f0-9]{40}$/.test(s.blob))throw Error("Invalid source "+k);return [k,s.path,s.ref,s.blob];});
  const signature=JSON.stringify([n.recipe,n.state,deps,inputs]);snapshot[id]=signature;
  if(!Object.hasOwn(previous,id)||previous[id]!==signature||deps.some(d=>changed.has(d)))changed.add(id);
  active.delete(id);seen.add(id);order.push(id);
 }
 for(const id of [...map.keys()].sort())visit(id);
 return {order,changed:order.filter(id=>changed.has(id)),removed:Object.keys(previous).filter(id=>!map.has(id)).sort(),snapshot};
}
