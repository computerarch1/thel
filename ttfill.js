(async()=>{const CO=window.__CO,ST=window.__ST,SL=window.__SL;
const msg=`Hi, I run TickTrack (ticktrack.org), a free site that shows people which ticks and tick-borne diseases are reported where they live. We just launched a directory of well-reviewed tick control companies by state, and ${CO} is listed on our ${ST} page: https://ticktrack.org/tick-control/${SL}/\n\nIf anything in your listing should be updated, just email hello@ticktrack.org and I'll fix it.\n\nWe also put together a guide that rates 27 tick prevention methods by the research behind them: https://ticktrack.org/prevention/ It has a ready-made graphic if you'd like to share it with your customers.\n\nI'd also like to add a short quote from you to the ${ST} page. In two or three sentences, what do you tell homeowners about keeping ticks down around their yard?\n\nThanks,\nJonathan\nTickTrack\nhello@ticktrack.org`;
await new Promise(r=>setTimeout(r,2500));
if(document.querySelector('.g-recaptcha:not([data-size=invisible]),iframe[src*="recaptcha/api2/anchor"],.h-captcha,.cf-turnstile'))return 'SKIP captcha';
const docs=[document,...[...document.querySelectorAll('iframe')].map(f=>{try{return f.contentDocument}catch(e){return null}}).filter(Boolean)];const forms=docs.flatMap(d=>[...d.querySelectorAll('form')]).filter(f=>f.querySelector('textarea')&&f.querySelector('input[type=email],input[name*=mail i]'));
if(!forms.length){const ifr=[...document.querySelectorAll('iframe')].map(f=>{try{return new URL(f.src).hostname}catch(e){return ''}}).filter(h=>h&&!/google|youtube|facebook/.test(h));return 'SKIP noform iframes:'+ifr.join(',')}
const f=forms[0];const set=(e,v)=>{const W=e.ownerDocument.defaultView;const p=e.tagName==='TEXTAREA'?W.HTMLTextAreaElement.prototype:W.HTMLInputElement.prototype;Object.getOwnPropertyDescriptor(p,'value').set.call(e,v);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));e.dispatchEvent(new Event('blur',{bubbles:true}))};
const lab=e=>((e.name||'')+' '+(e.id||'')+' '+(e.placeholder||'')+' '+(e.getAttribute('aria-label')||'')+' '+((e.labels&&e.labels[0]&&e.labels[0].textContent)||'')).toLowerCase();
const bad=[];
for(const e of f.querySelectorAll('input,textarea,select')){if(e.type==='hidden'||e.type==='submit'||e.getClientRects().length===0&&e.type!=='checkbox')continue;const l=lab(e);
if(e.tagName==='TEXTAREA'){set(e,msg);continue}
if(e.type==='email'||/e-?mail/.test(l)){set(e,'hello@ticktrack.org');continue}
if(/last|lname|surname/.test(l)){set(e,'TickTrack');continue}
if(/first|fname|full.?name|your.?name|^name| name/.test(l)){set(e,/first|fname/.test(l)?'Jonathan':'Jonathan (TickTrack)');continue}
if(/company|business|organization/.test(l)){set(e,'TickTrack');continue}
if(/subject|topic/.test(l)&&e.tagName!=='SELECT'){set(e,`${CO} is in the TickTrack tick control directory`);continue}
if(e.tagName==='SELECT'){if(e.required){const o=[...e.options].find(o=>/other|general|question|inquir/i.test(o.text))||[...e.options].find(o=>o.value);if(o){e.value=o.value;e.dispatchEvent(new Event('change',{bubbles:true}))}else bad.push('select')}continue}
if(e.type==='checkbox'){if(e.required){e.checked=true;e.dispatchEvent(new Event('change',{bubbles:true}));bad.push('checked:'+l.trim().slice(0,30))}continue}
if(e.type==='radio')continue;
if(e.required&&!e.value)bad.push('REQ:'+l.trim().slice(0,25)+'/'+e.type)}
const hard=bad.filter(b=>b.startsWith('REQ')||b==='select');if(hard.length)return 'SKIP required '+hard.join(';');
const before=location.href;const btn=f.querySelector('button[type=submit],input[type=submit],button:not([type])');
if(btn)btn.click();else f.requestSubmit();
await new Promise(r=>setTimeout(r,6000));
const t=docs.map(d=>d.body?d.body.innerText:'').join(' ');const m=t.match(/(thank[^\n]{0,80}|message (has been )?(sent|received)[^\n]{0,40}|we('|’)ll be in touch[^\n]{0,40}|error[^\n]{0,60}|required[^\n]{0,40})/i);
return 'SUBMITTED '+(location.href!==before?'nav ':'')+(m?m[0].slice(0,90):'no-confirm-text')+' | notes:'+bad.join(';')})()
