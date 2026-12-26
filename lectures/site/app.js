// Public Lectures live loader. Reads Localist calendar APIs in the browser and renders upcoming public talks.
(function(){
const KEEP=/\b(lecture|lectures|lecture series|talk|talks|book talk|author|authors|reading|readings|panel|conversation|conversations|speaker|speakers|symposium|forum|keynote|colloquium|seminar|fireside|in dialogue|q&a)\b/i;
const DROP=/\b(defen[cs]e|dissertation|thesis|grand rounds|office hours|training|deadline|registration|orientation|class|classes|course|exam|practice|game|vs\.?|basketball|football|baseball|softball|volleyball|soccer|tennis|swim|workshop|info session|information session|webinar|career|recruit|meeting|worship|mass|yoga|fitness|tour|exhibition|exhibit|cancel+ed|postponed|fair|camp|family program|kids|children|storytime|story time|executive|certificate|bootcamp|hackathon|iap)\b/i;
const ACAD=/\b(seminar|colloquium|journal club|brown bag|lab meeting|department seminar|thesis)\b/i;
const TOPIC=[["Science & tech",/\b(science|scientific|engineering|ai|artificial intelligence|data|physics|biology|chemistry|climate|health|medicine|medical|computing|computer|space|astronom|neuro|brain|genetic|ecology|energy|math)\w*/i],
 ["Arts & culture",/\b(art|arts|music|film|cinema|poet|poetry|literature|literary|novel|museum|theater|theatre|dance|author|book|writer|writing|design|architecture)\w*/i],
 ["History & society",/\b(history|historical|politic|policy|law|legal|democra|justice|race|racial|economic|society|social|war|global|international|election|civil rights|immigration|public)\w*/i],
 ["Ideas & faith",/\b(philosoph|religio|faith|ethic|spiritual|theolog|god|jewish|christian|islam|buddhis)\w*/i]];
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const topic=t=>{for(const[n,r]of TOPIC)if(r.test(t))return n;return 'Talks'};
const pd=s=>{const m=String(s).match(/(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2}))?/);return m?new Date(+m[1],+m[2]-1,+m[3],+(m[4]||0),+(m[5]||0)):new Date(s)};
async function fromLocalist(src){let ev=[];for(let p=1;p<=3;p++){try{const r=await fetch(`https://${src.h}/api/2/events?days=90&pp=100&page=${p}`);const j=await r.json();ev=ev.concat((j.events||[]).map(x=>x.event));if(!j.page||p>=j.page.total)break}catch(e){break}}
 const out=[];for(const e of ev){const types=(e.filters&&e.filters.event_types||[]).map(x=>x.name).join(' ');const hay=e.title+' '+types;
  if(!KEEP.test(hay)||DROP.test(e.title)||DROP.test(types)||e.private||e.status==='canceled'||e.experience==='virtual')continue;
  const inst=(e.event_instances||[]).map(i=>i.event_instance).filter(i=>i&&i.start);
  for(const i of inst.slice(0,3)){out.push({s:src.s,c:src.c,d:i.start,t:e.title,l:[e.location_name,e.room_number].filter(Boolean).join(', '),o:(e.groups&&e.groups[0]&&e.groups[0].name)||'',u:e.localist_url||e.url,p:!ACAD.test(e.title),k:topic(e.title+' '+(e.description_text||'').slice(0,300))})}}
 return out}
window.PL={init:async function(cfg){
 const st={s:'All',k:'All',q:'',p:true};const now=new Date();now.setHours(0,0,0,0);
 const list=document.getElementById('list');list.innerHTML='<p class="empty">Loading upcoming talks from each university calendar...</p>';
 let E=(cfg.snapshot||[]).map(e=>Object.assign({},e,{d:e.d.replace(' ','T')}));
 const res=await Promise.all(cfg.sources.map(fromLocalist));res.forEach(r=>E=E.concat(r));
 const dropT=(cfg.drop||[]).map(x=>x.toLowerCase());E=E.filter(e=>!dropT.some(x=>e.t.toLowerCase().startsWith(x)));const seen=new Set();E=E.filter(e=>{const key=e.t+'|'+e.d.slice(0,16);if(seen.has(key))return false;seen.add(key);return pd(e.d)>=now}).sort((a,b)=>pd(a.d)-pd(b.d));
 const schools=[...new Set(cfg.sources.map(x=>x.s).concat((cfg.snapshot||[]).map(x=>x.s)))];
 const chips=(id,vals,key,allLabel)=>{const el=document.getElementById(id);if(!el)return;el.innerHTML=['All',...vals].map(v=>`<button class="c" data-k="${key}" data-v="${esc(v)}" aria-pressed="${st[key]===v}">${v==='All'?allLabel:esc(v)}</button>`).join('')};
 if(schools.length>1)chips('schools',schools,'s','All schools');
 chips('topics',['Arts & culture','History & society','Science & tech','Ideas & faith','Talks'],'k','All topics');
 const fmtT=d=>d.toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'});const wkOf=d=>{const x=new Date(d);x.setDate(x.getDate()-((x.getDay()+6)%7));return x};
 function draw(){const q=st.q.toLowerCase();const L=E.filter(e=>(st.s==='All'||e.s===st.s)&&(st.k==='All'||e.k===st.k)&&(!st.p||e.p)&&(!q||(e.t+' '+e.l+' '+e.o).toLowerCase().includes(q)));
  const nA=document.getElementById('nAll');if(nA)nA.textContent=L.length;const nW=document.getElementById('nWeek');if(nW){const span=L.length?Math.max(1,(pd(L[L.length-1].d)-pd(L[0].d))/6048e5):1;nW.textContent=L.length?Math.max(1,Math.round(L.length/span)):0}
  let out='',last='';for(const e of L){const d=pd(e.d);const w=wkOf(d).toLocaleDateString('en-US',{month:'long',day:'numeric'});if(w!==last){out+=`<div class="wk">Week of ${w}</div>`;last=w}
   const allday=/T00:00/.test(e.d);out+=`<article class="ev"><div class="dt"><span>${d.toLocaleDateString('en-US',{weekday:'short',month:'short'})}</span><b>${d.getDate()}</b><span>${allday?'':fmtT(d)}</span></div><div><h3><a href="${esc(e.u)}" target="_blank" rel="noopener">${esc(e.t)}</a></h3><div class="meta"><span class="tag">${esc(e.s)}</span>${esc(e.l||e.c)}${e.o?' · '+esc(e.o):''}${e.p?'':'<span class="acad">Academic seminar</span>'}</div></div></article>`}
  list.innerHTML=out||'<p class="empty">No upcoming talks match right now. Many schools post their next term\'s events a few weeks ahead, so check back soon, or clear a filter.</p>';
  document.querySelectorAll('button.c').forEach(b=>b.setAttribute('aria-pressed',st[b.dataset.k]===b.dataset.v))}
 document.addEventListener('click',e=>{const b=e.target.closest('button.c');if(!b)return;st[b.dataset.k]=b.dataset.v;draw()});
 const qi=document.getElementById('q');if(qi)qi.addEventListener('input',e=>{st.q=e.target.value;draw()});
 const pb=document.getElementById('pub');if(pb)pb.addEventListener('change',e=>{st.p=e.target.checked;draw()});
 draw();if(window.gtag)gtag('event','talks_loaded',{city:cfg.city,count:E.length})
}};
})();
