(function(){
const API='https://data.cdc.gov/resource/atcp-73re.json';
const ORDER=['Influenza A virus','SARS-CoV-2','RSV'];
const LONG={'Influenza A virus':'Flu (influenza A)','SARS-CoV-2':'COVID-19','RSV':'RSV'};
const SHORT={'Influenza A virus':'Flu','SARS-CoV-2':'COVID-19','RSV':'RSV'};
const CATS=['Very Low','Low','Moderate','High','Very High'];
const STATES=["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"];
const $=id=>document.getElementById(id);
const box=$('tool');if(!box)return;
const P=new URLSearchParams(location.search);
if(P.get('embed')==='1')document.body.classList.add('embed');
const esc=s=>String(s).replace(/'/g,"''");
const h=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const unitName=(st,co)=>st==='District of Columbia'?'Washington, DC':co+(st==='Louisiana'?' Parish':' County');
const cache={};
const q=async sql=>{const r=await fetch(API+'?$query='+encodeURIComponent(sql));if(!r.ok)throw new Error('data');return r.json()};
async function load(st){
  if(cache[st])return cache[st];
  const d=new Date();d.setDate(d.getDate()-42);const since=d.toISOString().slice(0,10);
  const rows=await q(`SELECT counties_served,site,population_served,pathogen_target,site_wval_category,week_end WHERE state_territory='${esc(st)}' AND week_end>='${since}' LIMIT 10000`);
  return cache[st]=rows;
}
const inC=co=>r=>(r.counties_served||'').split(',').map(x=>x.trim()).includes(co);
function counties(rows){const s=new Set();rows.forEach(r=>(r.counties_served||'').split(',').map(x=>x.trim()).filter(Boolean).forEach(c=>s.add(c)));return [...s].sort()}
function level(rows){let a=0,t=0;rows.forEach(r=>{const i=CATS.indexOf(r.site_wval_category);if(i<0)return;const p=+r.population_served||1;a+=i*p;t+=p});return t?Math.round(a/t):null}
function render(st,co,rows){
  const mine=rows.filter(inC(co));
  const w=mine.map(r=>r.week_end.slice(0,10)).sort().pop();
  const where=unitName(st,co);
  if(!w){$('summary').textContent=`No recent wastewater data for ${where}.`;$('sub').textContent='Try a nearby county.';$('cards').innerHTML='';return}
  const d=new Date(w+'T12:00');d.setDate(d.getDate()-7);const pw=d.toISOString().slice(0,10);
  const cur=mine.filter(r=>r.week_end.slice(0,10)===w),prv=mine.filter(r=>r.week_end.slice(0,10)===pw);
  const seen=new Set();let pop=0;cur.forEach(r=>{if(!seen.has(r.site)){seen.add(r.site);pop+=+r.population_served||0}});
  const hi=[];
  $('cards').innerHTML=ORDER.map(p=>{
    const L=level(cur.filter(r=>r.pathogen_target===p)),Lp=level(prv.filter(r=>r.pathogen_target===p));
    if(L===null)return `<div class="card"><h3>${LONG[p]}</h3><div class="level" style="color:#999">No data</div><div class="trend">Not reported this week.</div></div>`;
    if(L>=3)hi.push(SHORT[p]);
    const t=Lp===null?'No comparison with last week':L>Lp?'&uarr; Rising since last week':L<Lp?'&darr; Falling since last week':'&rarr; About the same as last week';
    const bar=CATS.map((c,i)=>`<span class="${i<=L?'b'+L:''}"></span>`).join('');
    return `<div class="card"><h3>${LONG[p]}</h3><div class="level lv${L}">${CATS[L]}</div><div class="bar">${bar}</div><div class="trend">${t}</div></div>`;
  }).join('');
  const age=(Date.now()-new Date(w+'T12:00').getTime())/864e5,stale=age>10,when=stale?'in the latest samples':'this week';
  $('summary').textContent=hi.length?`${hi.join(' and ')} ${hi.length>1?'are':'is'} high in ${where} ${when}.`:`Virus levels are low to moderate in ${where} ${when}.`;
  const wk=new Date(w+'T12:00').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
  const page=PAGES[st+'|'+co];
  const link=page&&page!==location.pathname?` · <a href="${page}" target="_top">${h(where)} page</a>`:'';
  $('sub').innerHTML=`${h(where)}, ${h(st)} · ${seen.size} treatment plant${seen.size>1?'s':''} serving about ${pop.toLocaleString()} people · Samples through ${wk}${stale?' · Older data: newest samples available':''}${link}`;
}
let curSt=box.dataset.state,curCo=box.dataset.county;
function shareUrl(){const page=PAGES[curSt+'|'+curCo];return page?location.origin+page:location.origin+'/?state='+encodeURIComponent(curSt)+'&county='+encodeURIComponent(curCo)}
async function pick(st,want){
  curSt=st;
  try{
    const rows=await load(st);const cs=counties(rows);
    $('co').innerHTML=cs.map(c=>`<option>${h(c)}</option>`).join('')||'<option>No monitored counties</option>';
    const co=cs.includes(want)?want:cs[0];if(!co){$('summary').textContent=`No recent wastewater data for ${st}.`;$('cards').innerHTML='';return}
    curCo=co;$('co').value=co;render(st,co,rows);
  }catch(e){if(!$('cards').innerHTML)$('summary').textContent='Couldn\u2019t load the latest CDC data. Try again in a minute.'}
}
$('st').innerHTML=STATES.map(s=>`<option>${s}</option>`).join('');
const st0=P.get('state')||curSt,co0=P.get('county')||curCo;
$('st').value=st0;
$('st').onchange=()=>pick($('st').value);
$('co').onchange=async()=>{curCo=$('co').value;try{render(curSt,curCo,await load(curSt))}catch(e){}};
pick(st0,co0);
const flash=(b,t)=>{const o=b.textContent;b.textContent=t;setTimeout(()=>b.textContent=o,1800)};
$('copyBtn').onclick=async()=>{try{await navigator.clipboard.writeText(shareUrl());flash($('copyBtn'),'Copied')}catch(e){prompt('Copy this link',shareUrl())}};
$('shareBtn').onclick=async()=>{if(window.gtag)gtag('event','share',{method:'button',content_type:'county',item_id:curSt+'|'+curCo});const u=shareUrl(),t=$('summary').textContent;if(navigator.share){try{await navigator.share({title:"What's going around",text:t,url:u})}catch(e){}}else{try{await navigator.clipboard.writeText(t+' '+u);flash($('shareBtn'),'Link copied')}catch(e){}}};
$('embedBtn').onclick=()=>{if(window.gtag)gtag('event','embed_click',{item_id:curSt+'|'+curCo});const pre=$('embedcode');const u=shareUrl();pre.textContent=`<iframe src="${u}${u.includes('?')?'&':'?'}embed=1" width="100%" height="430" style="border:0" loading="lazy" title="What's going around: local virus levels"></iframe>`;pre.hidden=!pre.hidden};
})();
