// Deterministic, renderer-independent Reptilian lifecycle + possession slice.
// Costs/times are FND-002 candidate values, not final balance. A security host yields a level-1 Drone.
export const LIFE=Object.freeze({hatchCost:15,hatchSeconds:5,incubationSeconds:4,cocoonSeconds:6,droneCost:50,populationCap:100});
export const ENTITY_FIELDS=Object.freeze(['id','owner','kind','x','z','angle','hp','maxHp','selected','route','target','walking','until','hostId','credit','sackId','lastAttack','lastHarvest']);
export function makeUnit(id,kind,x,z,extra={}){
 const health={queen:2000,runner:100,drone:140,warrior:240,egg:20,hatching:20,hatchling:35,incubating:35,emerged:35,cocoon:50};
 if(!Object.hasOwn(health,kind))throw Error('Unsupported unit kind');
 return {id,owner:'player',kind,x,z,angle:0,hp:health[kind],maxHp:health[kind],selected:false,route:[],target:null,walking:false,until:0,hostId:null,credit:0,sackId:null,lastAttack:-100,lastHarvest:-100,...extra};
}
export function livingOwned(state){return [state,...state.allies].filter(u=>u.owner==='player'&&u.hp>0)}
export function mobile(u){return u.hp>0&&['queen','runner','drone','warrior','hatchling','emerged'].includes(u.kind)}
export function population(state){return livingOwned(state).filter(u=>u.kind!=='egg').length}
export function possess(state,id){
 if(state.id===id)return state.owner==='player'&&state.hp>0;
 const i=state.allies.findIndex(u=>u.id===id&&u.owner==='player'&&u.hp>0);if(i<0)return false;
 const old=Object.fromEntries(ENTITY_FIELDS.map(k=>[k,state[k]]));
 const next=state.allies[i];for(const k of ENTITY_FIELDS)state[k]=next[k];state.allies[i]=old;
 return true;
}
export function lifeAction(state,u){
 if(u.owner!=='player'||u.hp<=0||state.outcome!=='ongoing')return 'rejected';
 if(u.kind==='egg'){
  if(population(state)>=LIFE.populationCap||state.bio<LIFE.hatchCost)return 'hatch_blocked';
  state.bio-=LIFE.hatchCost;u.credit=LIFE.hatchCost;u.kind='hatching';u.until=state.seconds+LIFE.hatchSeconds;u.route=[];u.target=null;return 'hatch_started';
 }
 if(u.kind==='hatchling'){
  const host=state.enemy;
  if(!host||host.hp<=0||host.infectedBy||Math.hypot(u.x-host.x,u.z-host.z)>2.5)return 'host_required';
  host.infectedBy=u.id;u.kind='incubating';u.hostId=host.id;u.x=host.x;u.z=host.z;u.until=state.seconds+LIFE.incubationSeconds;u.route=[];u.target=null;return 'host_attached';
 }
 if(u.kind==='emerged'){
  const cost=LIFE.droneCost-u.credit;
  if(state.bio<cost)return 'biomass_required';
  state.bio-=cost;u.credit+=cost;u.kind='cocoon';u.hp=u.maxHp=50;u.until=state.seconds+LIFE.cocoonSeconds;u.route=[];u.target=null;return 'burrow_started';
 }
 if(['hatching','incubating','cocoon'].includes(u.kind))return 'in_progress';
 return 'not_lifecycle';
}
export function advanceLife(state,emit=()=>{}){
 for(const u of livingOwned(state)){
  if(u.kind==='incubating'&&(state.enemy?.hp<=0||state.enemy?.infectedBy!==u.id)){
   u.hp=0;if(state.enemy?.infectedBy===u.id)state.enemy.infectedBy=null;emit(u.id,'host_lost');continue;
  }
  if(u.until>state.seconds)continue;
  if(u.kind==='hatching'){u.kind='hatchling';u.hp=u.maxHp=35;u.until=0;emit(u.id,'hatched')}
  else if(u.kind==='incubating'){state.enemy.hp=0;state.enemy.infectedBy=null;u.kind='emerged';u.until=0;u.hostId=null;emit(u.id,'host_exit')}
  else if(u.kind==='cocoon'){u.kind='drone';u.hp=u.maxHp=140;u.until=0;state.hiveNodes.push({id:'node-'+u.id,x:u.x,z:u.z});emit(u.id,'drone_emerged')}
 }
 if(state.enemy?.infectedBy&&!livingOwned(state).some(u=>u.id===state.enemy.infectedBy))state.enemy.infectedBy=null;
}
