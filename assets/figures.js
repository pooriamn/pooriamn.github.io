/* Figures of the site. Each one works from data/figures.json or from an equation written beside it, and each has its numbers in a table on the page. */
(()=>{const NS='http://www.w3.org/2000/svg',$=i=>document.getElementById(i);
const add=(g,t,a,x)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(x!==undefined)e.textContent=x;g.append(e);return e};
const small=()=>matchMedia('(max-width:520px)').matches;
function frame(id,o){const s=$(id);if(!s)return null;s.querySelectorAll(':scope>:not(title)').forEach(e=>e.remove());const W=small()?420:600,H=small()?330:340,L=small()?48:52,R=12,T=30,B=small()?56:46;s.setAttribute('viewBox',`0 0 ${W} ${H}`);
  const x=v=>L+(v-o.x[0])/(o.x[1]-o.x[0])*(W-L-R),y=v=>H-B-(v-o.y[0])/(o.y[1]-o.y[0])*(H-B-T);
  for(const v of o.yt){add(s,'line',{x1:L,x2:W-R,y1:y(v),y2:y(v),class:'gr'});add(s,'text',{x:L-9,y:y(v)+5,'text-anchor':'end'},o.yf?o.yf(v):v)}
  for(const [v,t] of o.xt)add(s,'text',{x:x(v),y:H-B+(small()?22:20),'text-anchor':'middle'},t);
  add(s,'text',{x:W-R,y:H-4,'text-anchor':'end'},o.xl);add(s,'text',{x:L,y:small()?15:13},o.yl);return {s,x,y,L,R,T,B,W,H}}
const path=(f,P)=>P.map((p,i)=>(i?'L':'M')+f.x(p[0]).toFixed(1)+' '+f.y(p[1]).toFixed(1)).join('');

/* home: local slope of Tafel kinetics with a resistance in series, dE/dlog j = b + ln(10) j R */
function hero(){if(!$('slope'))return;const b=118.3,lo=-1,hi=1.7,top=300,f=frame('slope',{x:[lo,hi],y:[80,top],yt:[100,150,200,250,300],xt:[[-1,'0.1'],[0,'1'],[1,'10'],[hi,'50']],xl:'Current density, mA cm⁻²',yl:'Local slope, mV per decade'});
  const at=(l,r)=>b+Math.LN10*10**l*r,r=+$('ru').value,P=[];for(let i=0;i<=160;i++){const l=lo+(hi-lo)*i/160;if(at(l,r)>top)break;P.push([l,at(l,r)])}
  add(f.s,'path',{d:path(f,[[lo,b],[hi,b]]),stroke:'var(--teal)','stroke-width':3,fill:'none'});add(f.s,'text',{class:'t',x:f.L+6,y:f.y(b)+(small()?22:20)},'Corrected');
  if(r>0)add(f.s,'path',{d:path(f,P),stroke:'var(--amber)','stroke-width':3,fill:'none','stroke-linecap':'round'});if(r>.25){const e=P[P.length-1];add(f.s,'text',{class:'t',x:f.x(e[0])-10,y:Math.max(f.y(e[1])+6,f.T+12),'text-anchor':'end'},'As measured')}
  $('ruo').textContent=r.toFixed(1)+' Ω cm²';$('slc').textContent=r?`At 10 mA cm⁻² the measured slope reads ${Math.round(at(1,r))} instead of 118 mV per decade. Calculated from Tafel kinetics with a resistance in series, not measured.`:'With no resistance left the slope is flat and can be read as kinetics. Calculated, not measured.'}

/* Tafel page: a straight line through any window of the simulated sweep, least squares of overpotential on log current */
function tafel(D){if(!$('tafel'))return;const S=D.sweep.filter(p=>p[1]>.005),lo=+$('t0').value,w=+$('t1').value,a=10**lo,z=10**(lo+w),f=frame('tafel',{x:[-2.3,2],y:[0,700],yt:[0,200,400,600],xt:[[-2,'0.01'],[-1,'0.1'],[0,'1'],[1,'10'],[2,'100']],xl:'Current density, mA cm⁻²',yl:'Overpotential, mV'});
  add(f.s,'rect',{x:f.x(lo),y:f.T,width:f.x(Math.min(2,lo+w))-f.x(lo),height:f.H-f.B-f.T,fill:'var(--wash)'});
  add(f.s,'path',{d:path(f,S.map(p=>[Math.log10(p[1]),p[0]])),stroke:'var(--amber)','stroke-width':2.5,fill:'none'});const j0=.005,t=v=>D.true_slope*(v-Math.log10(j0));add(f.s,'path',{d:path(f,[[-2.3,t(-2.3)],[2,t(2)]]),stroke:'var(--teal)','stroke-width':2,fill:'none','stroke-dasharray':'2 5','stroke-linecap':'round'});
  add(f.s,'text',{class:'t',x:f.x(1.95),y:f.y(t(1.95))+(small()?30:26),'text-anchor':'end'},'True line');add(f.s,'text',{class:'t',x:f.x(1.18),y:f.y(610),'text-anchor':'end'},'Simulated sweep');
  const Q=S.filter(p=>p[1]>=a&&p[1]<=z).map(p=>[Math.log10(p[1]),p[0]]),n=Q.length,out=$('tout');$('t0o').textContent=num(a)+' mA cm⁻²';$('t1o').textContent=w.toFixed(1)+(w===1?' decade':' decades');
  if(n<8){out.textContent='Too few points in this window for a line.';return}const mx=Q.reduce((s,p)=>s+p[0],0)/n,my=Q.reduce((s,p)=>s+p[1],0)/n;let xx=0,xy=0,yy=0;for(const [u,v] of Q){xx+=(u-mx)**2;xy+=(u-mx)*(v-my);yy+=(v-my)**2}
  const m=xy/xx,r2=xy*xy/xx/yy;add(f.s,'path',{d:path(f,[[lo-.15,my+m*(lo-.15-mx)],[Math.min(2,lo+w+.15),my+m*(Math.min(2,lo+w+.15)-mx)]]),stroke:'var(--ink)','stroke-width':2,fill:'none'});
  out.replaceChildren(strong(Math.round(m)+' mV per decade'),`, ${Math.abs(100*(m/D.true_slope-1)).toFixed(0)} percent ${m>D.true_slope?'above':'below'} the true ${D.true_slope}. R² = ${r2.toFixed(r2>.999?4:3)} from ${n} points between ${num(a)} and ${num(Math.min(z,Q.length?10**Q[n-1][0]:z))} mA cm⁻².`)}
const strong=t=>{const e=document.createElement('strong');e.textContent=t;return e},num=v=>v>=10?v.toFixed(0):v>=1?v.toFixed(1):v.toFixed(v>=.1?2:3);

/* corrosion page: every method divided by the truth, on a scale where half and double are equally far from 1 */
function corrosion(D){if(!$('corr'))return;const M=['mixed-potential fit','LPR, B from Tafel fit','Tafel extrapolation','LPR, B = 26 mV'],N=['Fit of the whole curve','Resistance, B measured','Tafel extrapolation','Resistance, B = 26 mV'],C=[['A','var(--blue)','circle'],['B','var(--teal)','square'],['C','var(--amber)','diamond']],s=small(),W=s?420:600,H=s?360:300,L=s?14:190,R=20,T=s?20:14,B=s?66:50,x=v=>L+(Math.log2(v)+1.2)/2.2*(W-L-R),y=i=>T+(i+.5)*(H-T-B)/4,g=$('corr');
  g.querySelectorAll(':scope>:not(title)').forEach(e=>e.remove());g.setAttribute('viewBox',`0 0 ${W} ${H}`);
  for(const v of [.5,.71,1,1.41])add(g,'line',{x1:x(v),x2:x(v),y1:T,y2:H-B,class:'gr',...(v===1?{style:'stroke:var(--teal);stroke-width:2.5'}:{})}),add(g,'text',{x:x(v),y:H-B+(s?22:20),'text-anchor':'middle'},v);
  add(g,'text',{x:W-R,y:H-4,'text-anchor':'end'},'Estimate divided by the true rate');
  M.forEach((m,i)=>{add(g,'text',{class:'t',x:s?L:L-14,y:y(i)+(s?-16:5),'text-anchor':s?'start':'end'},N[i]);C.forEach(([k,c,sh],n)=>{const v=D.ratio[k][m],X=x(v),Y=y(i)+(n-1)*(s?9:8)+(s?6:0);sh==='circle'?add(g,'circle',{cx:X,cy:Y,r:s?8:6,fill:c}):sh==='square'?add(g,'rect',{x:X-(s?7:5.5),y:Y-(s?7:5.5),width:s?14:11,height:s?14:11,fill:c}):add(g,'path',{d:`M${X} ${Y-(s?10:8)}l${s?10:8} ${s?10:8}l-${s?10:8} ${s?10:8}l-${s?10:8} -${s?10:8}z`,fill:c})})})}

/* flow battery page: what each measure says about the best flow */
function flow(D){if(!$('flow'))return;const S=D.sweep,X=v=>Math.log10(v),f=frame('flow',{x:[1.4,2.95],y:[3.4,4.6],yt:[3.4,3.8,4.2,4.6],yf:v=>v.toFixed(1),xt:[[X(30),'30'],[2,'100'],[X(300),'300'],[X(800),'800']],xl:'Flow in each half-cell, mL per minute',yl:'Net energy per cycle, Wh'}),i=+$('fq').value,p=S[i],In=S.filter(q=>q[2]>=3.4);
  add(f.s,'path',{d:path(f,In.map(q=>[X(q[0]),q[2]])),stroke:'var(--teal)','stroke-width':3,fill:'none'});add(f.s,'line',{x1:f.x(X(D.best)),x2:f.x(X(D.best)),y1:f.T,y2:f.H-f.B,stroke:'var(--ink)','stroke-dasharray':'2 5'});add(f.s,'text',{class:'t',x:f.x(X(D.best))+9,y:f.y(3.47)},'Best: about 115');
  if(p[2]>=3.4)add(f.s,'circle',{cx:f.x(X(p[0])),cy:f.y(p[2]),r:small()?11:8,fill:'var(--amber)'});$('fqo').textContent=Math.round(p[0])+' mL/min';const best=Math.max(...S.map(q=>q[2]));
  $('fout').replaceChildren(strong(p[2].toFixed(2)+' Wh'),` left after pumping, ${(100*(1-p[2]/best)).toFixed(0)} percent less than the best point calculated. The efficiency of the cell alone says ${p[1].toFixed(1)} percent${p[2]<3.4?'. This point lies below the plot':''}.`)}

/* publications: filter by subject, kept in the address so that it can be shared */
function pubs(){const box=document.querySelector('.pubs')&&document.querySelector('.filter');if(!box)return;const show=t=>{for(const b of box.children)b.setAttribute('aria-pressed',String(b.dataset.t===t));let n=0;for(const l of document.querySelectorAll('.pubs li')){l.hidden=!!t&&l.dataset.t!==t;n+=!l.hidden}for(const h of document.querySelectorAll('.pubs section'))h.hidden=![...h.querySelectorAll('li')].some(l=>!l.hidden);$('count').textContent=n+(n===1?' paper':' papers')+(t?' on '+t.toLowerCase():'')};
  box.hidden=false;box.addEventListener('click',e=>{const b=e.target.closest('button');if(b){show(b.dataset.t);history.replaceState(null,'',b.dataset.t?'#'+encodeURIComponent(b.dataset.t):location.pathname)}});const t=decodeURIComponent(location.hash.slice(1));show([...box.children].some(b=>b.dataset.t===t)?t:'')}

pubs();hero();$('ru')?.addEventListener('input',hero);
const src=document.querySelector('script[data-figures]')?.dataset.figures;
if(src&&($('tafel')||$('corr')||$('flow')))fetch(src).then(r=>{if(!r.ok)throw 0;return r.json()}).then(D=>{const draw=()=>{tafel(D.tafel);corrosion(D.corrosion);flow(D.flow)};draw();for(const i of ['t0','t1','fq'])$(i)?.addEventListener('input',draw);
  document.querySelectorAll('[data-set]').forEach(b=>b.addEventListener('click',()=>{const [a,w]=b.dataset.set.split(',');$('t0').value=a;$('t1').value=w;draw()}));matchMedia('(max-width:520px)').addEventListener('change',draw)}).catch(()=>document.querySelectorAll('.needs').forEach(e=>e.textContent='The figure could not be loaded. The table below has the numbers.'));
matchMedia('(max-width:520px)').addEventListener('change',hero)})();
