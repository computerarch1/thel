window.WDX=async function(T,S,CO){
const NC=/Durham|Raleigh|Research Triangle|RTP|Morrisville|Cary|Chapel Hill|Holly Springs|Apex|Wake Forest|Clayton|Sanford|Pittsboro|Hillsborough|Garner|Fuquay|Zebulon|North Carolina|\bNC\b/i;
const TRI=/Durham|Raleigh|Research Triangle|RTP|Morrisville|Cary|Chapel Hill|Holly Springs|Apex|Wake Forest|Clayton|Sanford|Pittsboro|Hillsborough|Garner|Fuquay|Zebulon/i;
const base=`/wday/cxs/${T}/${S}`;const post=b=>fetch(base+'/jobs',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(b)}).then(r=>r.json());
const f=await post({appliedFacets:{},limit:1,offset:0,searchText:''});const app={};const flat=(fs,param)=>{(fs||[]).forEach(x=>{if(x.values)flat(x.values,x.facetParameter||param);else if(x.id&&NC.test(x.descriptor||'')){(app[param]=app[param]||[]).push(x.id);}})};
(f.facets||[]).forEach(x=>flat(x.values,x.facetParameter));
const seen=new Map();const keys=Object.keys(app);let mode='facet';
if(keys.length){const k=keys.includes('locations')?'locations':keys[0];const af={};af[k]=app[k];for(let off=0;off<600;off+=20){const j=await post({appliedFacets:af,limit:20,offset:off,searchText:''});const ps=j.jobPostings||[];ps.forEach(p=>seen.set(p.externalPath,p));if(ps.length<20)break;}}
else{mode='search';for(const q of ['Durham','Raleigh','Morrisville','Research Triangle','Holly Springs','Clayton','North Carolina']){for(let off=0;off<200;off+=20){const j=await post({appliedFacets:{},limit:20,offset:off,searchText:q});const ps=j.jobPostings||[];ps.forEach(p=>seen.set(p.externalPath,p));if(ps.length<20)break;}}}
const CHEM=/chemi|analytical|formulation|synthes|spectroscop|chromatograph|HPLC|mass spec|process development|medicinal|polymer|materials sci|quality control|\bQC\b|laborator|\blab\b|scientist|purification|bioprocess|assay|stability|research associate|R&D|technolog/i;
const L=[];for(const p of seen.values()){if(!CHEM.test(p.title))continue;const d=await (await fetch(base+p.externalPath,{headers:{Accept:'application/json'}})).json();const i=d.jobPostingInfo||{};
const locs=[i.location||p.locationsText].concat(i.additionalLocations||[]);const tri=locs.filter(x=>TRI.test(x||'')&&!/London|United Kingdom|Ireland|India|Switzerland|Spain|Germany|China|Japan/i.test(x||''));if(!tri.length)continue;
const txt=(i.jobDescription||'').replace(/<[^>]+>/g,' ').replace(/&nbsp;|&#160;/g,' ').replace(/&amp;/g,'&').replace(/&#43;/g,'+').replace(/\s+/g,' ');
const chem=(txt.match(/chemi/gi)||[]).length;
const deg=[];if(/Ph\.?\s?D|doctor(al|ate)/i.test(txt))deg.push('PhD');if(/master|M\.S\.|\bMS\b|M\.Sc|MSc/.test(txt))deg.push('MS');if(/bachelor|B\.S\.|\bBS\b|B\.Sc|BSc|B\.A\./i.test(txt))deg.push('BS');if(/associate'?s degree|\bAAS\b|\bA\.S\./i.test(txt))deg.push('AS');
const sal=(txt.match(/\$\s?\d{2,3}(,\d{3})+(\.\d+)?\s*(-|–|to)\s*\$?\s?\d{2,3}(,\d{3})+(\.\d+)?/)||[''])[0].replace(/\.00/g,'').replace(/\s+/g,'');
L.push([CO,i.title||p.title,tri[0],i.startDate||'',deg.join('/'),sal,chem,i.externalUrl].join('|'));}
window.OUT=L.join('\n');window.C=L.filter(l=>+l.split('|')[6]>0).map(l=>{const a=l.split('|');return [a[1],a[2].replace(/, NC|North Carolina|United States|USA|US-NC-|[-,] *$/g,'').trim(),a[3],a[4],a[5],a[6],a[7].replace(/^https:\/\/[^/]+/,'')].join('|')}).join('\n');return mode+' seen '+seen.size+' kept '+L.length+' chem '+window.C.split('\n').filter(Boolean).length+' len '+window.C.length+'\n'+window.C.slice(0,800);};
