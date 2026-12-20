const {min,max}=Math;
function pose(t){
 const keys=[[0,0,-6.1,0,0],[2.4,-.6,-5.22,-.13,.012],[4.5,-1.16,-3.66,-.27,.05],[6.5,-.59,-2.89,.41,.04],[8.6,0,-1.72,.06,.019],[11,0,2,0,.018],[13.6,0,5.7,.38,.03],[15.3,0,5.55,.91,.03],[17.5,0,3,.09,.018],[20,0,-2.8,0,0],[22,0,-6.1,0,0]]
 let i=1;t=max(0,min(22,t));while(t>keys[i][0])i++
 let a=keys[i-1],b=keys[i],p=(t-a[0])/(b[0]-a[0]),q=p*p*(3-2*p),r=keys[max(0,i-2)],s=keys[min(keys.length-1,i+1)]
 return a.map((v,j)=>j===0?t:v+(b[j]-v)*q+(i>1?(b[j]-r[j])/(b[0]-r[0])*p*(1-p)**2:0)*(b[0]-a[0])-(i<keys.length-1?(s[j]-v)/(s[0]-a[0])*p*p*(1-p):0)*(b[0]-a[0]))
}

// The same pose function runs in the offline viewer and this export.
if(typeof module !== 'undefined' && typeof require !== 'undefined' && require.main===module){
  for(let i=0;i<=2200;i++)console.log(pose(i/100).join(' '))
}
