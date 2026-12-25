// Run in Chrome on any https://virusgoingaround.org/ page (prefix with await). Stores result in window.__vga
// (idx|MM-DD|LCR;...). Read it in chunks: window.__vga.slice(0,950), .slice(950,1900), ...
(async()=>{
const RAW=await (await fetch('/rows.json',{cache:'no-store'})).json();
const CATS=['Very Low','Low','Moderate','High','Very High'],O=['Influenza A virus','SARS-CoV-2','RSV'];
const q=async s=>(await fetch('https://data.cdc.gov/resource/atcp-73re.json?$query='+encodeURIComponent(s))).json();
const lvl=rs=>{let a=0,t=0;rs.forEach(r=>{const i=CATS.indexOf(r.site_wval_category);if(i<0)return;const p=+r.population_served||1;a+=i*p;t+=p});return t?Math.round(a/t):'x'};
const d=new Date();d.setDate(d.getDate()-35);const since=d.toISOString().slice(0,10);
const by={};for(const st of [...new Set(RAW.map(r=>r[0]))])by[st]=await q(`SELECT counties_served,population_served,pathogen_target,site_wval_category,week_end WHERE state_territory='${st.replace(/'/g,"''")}' AND week_end>='${since}' LIMIT 10000`);
window.__vga=RAW.map(([st,co],i)=>{const rows=by[st].filter(r=>(r.counties_served||'').split(',').map(x=>x.trim().toLowerCase()).includes(co.toLowerCase()));const w=rows.map(r=>r.week_end.slice(0,10)).sort().pop();if(!w)return i+'|-';const cur=rows.filter(r=>r.week_end.slice(0,10)===w);return i+'|'+w.slice(5)+'|'+O.map(p=>lvl(cur.filter(r=>r.pathogen_target===p))).join('')}).join(';');return 'len '+window.__vga.length;
})()
