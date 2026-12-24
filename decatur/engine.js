// Playable History engine, Decatur edition.
// Loads ?story=stories/x.json (default stories/decatur.json).
// Analytics: events fire only if window.gtag exists. This edition does not load a measurement ID.
(function(){
const app=document.getElementById('app');
const url=new URLSearchParams(location.search).get('story')||'stories/decatur.json';
let S,cur,steps=0,path=[];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function art(id){const a=(S.images||{})[id];if(!a)return'';
 const inner=a.svg?a.svg:`<img src="${esc(a.src)}" alt="">`;
 return `<figure class="art" role="img" aria-label="${esc(a.alt)}">${inner}</figure>`;}
function src(ids){return (ids||[]).map(i=>{const s=S.sources.find(x=>x.id===i);return s?`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`:''}).join(' · ');}
const stop=n=>{const r=(S.route||[]).find(x=>x.stop===n);return r?r:null};
const gm=r=>'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(r.maps);
function stopLine(n){const r=stop(n);if(!r)return'';return `<p class="stop"><span class="tag">Tour stop ${r.stop}</span> ${esc(r.name)} · ${esc(r.address)} · <a href="${esc(gm(r))}" target="_blank" rel="noopener">Open in Google Maps</a></p>`;}
function mapBtn(){return (S.route||[]).length?`<button id="map">🗺 Walking Tour: all ${S.route.length} stops</button>`:''}
function photo(r){const p=r.photo;if(!p||!p.src)return'';
 const bits=[];
 if(p.caption)bits.push(esc(p.caption));
 if(p.credit)bits.push(`<span class="meta">Photo: ${esc(p.credit)}</span>`);
 if(p.licenseUrl)bits.push(`<a href="${esc(p.licenseUrl)}" target="_blank" rel="noopener">${esc(p.license||'License')}</a>`);
 if(p.sourceUrl)bits.push(`<a href="${esc(p.sourceUrl)}" target="_blank" rel="noopener">Wikimedia Commons</a>`);
 const cap=bits.length?`<figcaption>${bits.join(' ')}</figcaption>`:'';
 return `<figure class="photo"><img src="${esc(p.src)}" alt="${esc(p.alt||r.name)}" loading="lazy" onerror="this.parentNode.remove()">${cap}</figure>`;}
function photoFor(n){const r=n&&stop(+n);return r?photo(r):'';}
function sceneFor(n){return CH()[n]&&CH()[n].depotScene;}
let back=null,chap=null;
const MK='ph-decatur-memories';const mem=()=>{try{return JSON.parse(localStorage.getItem(MK)||'[]')}catch(e){return[]}};
function save(n){const m=new Set(mem());m.add(n);try{localStorage.setItem(MK,JSON.stringify([...m]))}catch(e){}}
const CH=()=>S.chapters||{};
const nCh=()=>Object.keys(CH()).length;
function memLine(){const t=nCh();if(!t)return'';const m=mem().filter(x=>CH()[x]).length;return `<p class="meta" id="memcount">📖 Memory book: ${m} of ${t} stops</p>`;}
function playChapter(n){ga('chapter_start',{chapter_number:n,chapter_title:String((stop(+n)||{}).name||'').slice(0,90)});pv('Chapter '+n,'chapter/'+n);back=null;chap=n;steps=0;path=[];show(CH()[n].start);}
function map(){ga('map_view');pv('Tour map','map');const R=S.route||[],gap=44,h=60+R.length*gap;
 if(back===null)back=cur;
 const dots=R.map((r,i)=>`<g class="dot" data-s="${r.stop}" style="cursor:pointer"><circle cx="30" cy="${30+i*gap}" r="15" fill="${sceneFor(r.stop)?'#1f5f8c':'#1f4d5a'}"/><text x="30" y="${35+i*gap}" font-size="13" text-anchor="middle" fill="#fff" font-family="Georgia">${r.stop}</text><text x="56" y="${35+i*gap}" font-size="14" fill="#2b2420" font-family="Georgia">${esc(r.name.length>36?r.name.slice(0,35)+'…':r.name)}</text></g>`).join('');
 app.innerHTML=`<div class="top"><button id="back">← ${back?'Back to the story':'Back to start'}</button></div><h2 tabindex="-1">Walking Tour</h2>
 <p class="meta">All ${R.length} stops in and around Decatur, from the river landing to the wildlife refuge. Stops 13 and 14 are a drive from downtown. Tap a stop to read about it and answer a quick question. Every stop has its own short story. Blue stops are also part of the main story. The line is a simple guide, not to scale.</p>
 <button class="primary" id="tourgo">Start the tour at stop ${R[0].stop}</button>
 <svg viewBox="0 0 340 ${h-20}" role="img" aria-label="Tour stops 1 to ${R.length}" style="width:100%;background:#fffaf2;border-radius:10px"><line x1="30" y1="30" x2="30" y2="${30+(R.length-1)*gap}" stroke="#5a6a62" stroke-width="4" stroke-dasharray="8 6"/>${dots}</svg>
 <ol class="route">${R.map(r=>`<li value="${r.stop}"><strong>${esc(r.name)}</strong><br>${esc(r.address)}<br><a href="${esc(gm(r))}" target="_blank" rel="noopener">Open in Google Maps</a> · <a href="#" class="open" data-s="${r.stop}">Read &amp; play</a></li>`).join('')}</ol>${foot()}`;
 document.getElementById('back').onclick=()=>{const c=back;back=null;c?show(c):start();};
 document.getElementById('tourgo').onclick=()=>tourStop(0);
 app.querySelectorAll('[data-s]').forEach(e=>e.onclick=ev=>{ev.preventDefault();tourStop(R.findIndex(r=>r.stop===+e.dataset.s));});
 app.querySelector('h2').focus();scrollTo(0,0);}
function tourStop(i){const R=S.route,r=R[i];ga('stop_view',{stop_id:r.stop,stop_name:String(r.name).slice(0,90)});pv('Stop '+r.stop+': '+r.name,'stop/'+r.stop);const q=r.quiz,c=CH()[r.stop],sc=c&&c.depotScene;
 app.innerHTML=`<div class="top"><button id="tl">☰ All stops</button><span class="meta" style="flex:1;text-align:right">Stop ${r.stop} of ${R.length}</span></div>
 ${photo(r)}<span class="tag">Tour stop ${r.stop}</span><h2 tabindex="-1">${esc(r.name)}</h2>
 <p class="stop">${esc(r.address)} · <a href="${esc(gm(r))}" target="_blank" rel="noopener">Open in Google Maps</a></p>
 <div class="fact"><strong>True history:</strong> ${esc(r.blurb)}<div class="meta">${src(r.sources)}</div></div>
 ${q?`<div class="quiz"><p><strong>${esc(q.q)}</strong></p>${q.options.map((o,k)=>`<button data-q="${k}">${esc(o)}</button>`).join('')}<p class="meta" id="qr" aria-live="polite"></p></div>`:''}
 ${c?`<button id="play" class="primary">▶ Play this stop's story${mem().includes(String(r.stop))?' ✓':''}</button>`:''}${sc?`<button id="depot">Continue the main story: ${esc((S.scenes[sc]||{}).title||'from here')}</button>`:''}${memLine()}
 <div class="top">${i>0?`<button id="prev">← Stop ${R[i-1].stop}</button>`:''}<span style="flex:1"></span>${i<R.length-1?`<button id="next" class="primary">Walk on to stop ${R[i+1].stop} →</button>`:`<button id="tl2" class="primary">Tour complete ✓</button>`}</div>${foot()}`;
 const g=id=>document.getElementById(id);
 g('tl').onclick=map;if(g('tl2'))g('tl2').onclick=map;if(g('prev'))g('prev').onclick=()=>tourStop(i-1);if(g('next'))g('next').onclick=()=>tourStop(i+1);
 if(g('play'))g('play').onclick=()=>playChapter(String(r.stop));if(g('depot'))g('depot').onclick=()=>{back=null;chap=null;steps=0;path=[];show(sc);};
 app.querySelectorAll('button[data-q]').forEach(b=>b.onclick=()=>{const k=+b.dataset.q,ok=k===q.answer;
  app.querySelectorAll('button[data-q]').forEach(x=>{x.disabled=true;if(+x.dataset.q===q.answer)x.classList.add('right');});if(!ok)b.classList.add('wrong');
  g('qr').textContent=ok?'Correct!':'Not quite. The answer is: '+q.options[q.answer]+'.';});
 app.querySelector('h2').focus();scrollTo(0,0);}
function bindMap(){const m=document.getElementById('map');if(m)m.onclick=()=>{back=cur;map();};}
function top(){const pct=Math.min(100,Math.round(steps/((chap&&CH()[chap].steps)||S.meta.expectedSteps||5)*100));
 return `<div class="top"><div class="bar" role="progressbar" aria-label="Story progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pct}"><div style="width:${pct}%"></div></div><button id="rs" aria-label="Restart story">↺ Restart</button></div>`;}
function bind(){const r=document.getElementById('rs');if(r)r.onclick=start;bindMap();}
function start(){pv('Start','start');steps=0;path=[];cur=null;chap=null;const m=S.meta;
 app.innerHTML=`${art(m.coverImage)}<span class="tag">${esc(m.museum)}</span><h1>${esc(m.title)}</h1><p>${esc(m.intro)}</p>
 <p class="meta">${esc(m.characterNote)}</p><button class="primary" id="go">Begin the river story</button>${mapBtn()}${memLine()}${S.finale&&mem().filter(x=>CH()[x]).length>=nCh()&&nCh()?'<button id="fin">📖 Open your full memory book</button>':''}${foot()}`;bindMap();
 document.getElementById('go').onclick=()=>{ga('game_start');show(S.start);};const f=document.getElementById('fin');if(f)f.onclick=finale;app.querySelector('h1').focus?.();}
function show(id){cur=id;const n=S.scenes[id]||S.endings[id];if(!n){app.innerHTML='<p>Story error: missing "'+esc(id)+'"</p>';return;}
 if(S.endings[id])return end(n);
 app.innerHTML=`${top()}${art(n.image)}${photoFor(n.stop||chap)}<p class="meta">${esc(n.when||'')}</p><h2 tabindex="-1">${esc(n.title)}</h2>${stopLine(n.stop)}${n.text.map(p=>`<p>${esc(p)}</p>`).join('')}
 ${n.fact?`<div class="fact"><strong>True history:</strong> ${esc(n.fact)}<div class="meta">${src(n.sources)}</div></div>`:''}
 <p><strong>${esc(n.prompt||'What do you do?')}</strong></p>${n.choices.map((c,i)=>`<button data-i="${i}">${esc(c.label)}</button>`).join('')}${mapBtn()}`;
 bind();app.querySelectorAll('button[data-i]').forEach(b=>b.onclick=()=>{const c=n.choices[+b.dataset.i];ga('choice_made',{chapter_number:chap||'main',scene_id:String(id),choice_index:+b.dataset.i});steps++;path.push(c.label);show(c.next);});
 app.querySelector('h2').focus();scrollTo(0,0);}
function ga(n,p){try{if(window.gtag)gtag('event',n,p||{})}catch(_){}}
function pv(t,path){ga('page_view',{page_title:t,page_location:location.origin+location.pathname+'#/'+path,page_path:'/'+path});}
function prog(){try{const tot=nCh(),d=mem().filter(x=>CH()[x]).length,pc=tot?Math.floor(d*100/tot):0,k='ph-decatur-milestones';const done=JSON.parse(localStorage.getItem(k)||'[]');[25,50,75,100].forEach(m=>{if(pc>=m&&!done.includes(m)){done.push(m);ga('progress_milestone',{percent:m,chapters_done:d});}});localStorage.setItem(k,JSON.stringify(done));}catch(_){}}
function chapEnd(n){ga('chapter_complete',{chapter_number:n.chapter,chapter_title:String(n.title||'').slice(0,90)});pv('Chapter '+n.chapter+' complete','chapter/'+n.chapter+'/complete');setTimeout(prog,0);const R=S.route,i=R.findIndex(r=>r.stop===n.chapter),nx=R[i+1];save(String(n.chapter));chap=null;
 const m=mem().filter(x=>CH()[x]).length,all=m>=nCh();
 app.innerHTML=`${art(n.image)}${photoFor(n.chapter)}<span class="tag">Stop ${n.chapter} story complete</span><h2 tabindex="-1">${esc(n.title)}</h2>${n.text.map(p=>`<p>${esc(p)}</p>`).join('')}
 <div class="fact"><strong>True history:</strong>${n.history.map(p=>`<p>${esc(p)}</p>`).join('')}<div class="meta">${src(n.sources)}</div></div>${memLine()}
 ${all&&S.finale?`<button id="fin" class="primary">📖 All ${nCh()} memories saved. Open your memory book</button>`:''}
 ${nx?`<button id="walk" class="${all?'':'primary'}">Walk on to stop ${nx.stop}: ${esc(nx.name)} →</button>`:''}
 <button id="replay">Play this stop again</button><button id="stopinfo">Back to stop ${n.chapter}</button><button id="tl">☰ All stops</button>${foot()}`;
 const g=id=>document.getElementById(id);
 if(g('walk'))g('walk').onclick=()=>tourStop(i+1);g('replay').onclick=()=>playChapter(String(n.chapter));g('stopinfo').onclick=()=>tourStop(i);g('tl').onclick=()=>{back=null;cur=null;map();};if(g('fin'))g('fin').onclick=finale;
 app.querySelector('h2').focus();scrollTo(0,0);}
function finale(){ga('game_finish');ga('memory_book_open');pv('Memory book','memory-book');const f=S.finale;cur=null;
 app.innerHTML=`${art(f.image)}<span class="tag">Final ending</span><h2 tabindex="-1">${esc(f.title)}</h2>${f.text.map(p=>`<p>${esc(p)}</p>`).join('')}
 <ol class="route">${S.route.map(r=>`<li value="${r.stop}"><strong>${esc(r.name)}</strong>: ${esc((CH()[r.stop]||{}).keepsake||'')}</li>`).join('')}</ol>
 <a class="btn primary" href="${esc(f.cta.url)}" target="_blank" rel="noopener">${esc(f.cta.label)}</a><button id="home">Back to start</button>${foot()}`;
 document.getElementById('home').onclick=start;app.querySelector('h2').focus();scrollTo(0,0);}
function end(n){if(n.chapter)return chapEnd(n);ga('ending_reached',{ending_id:String(cur),ending_title:String(n.title||'').slice(0,90)});pv('Ending: '+n.title,'ending/'+cur);steps=S.meta.expectedSteps||5;const m=S.meta;
 app.innerHTML=`${top()}${art(n.image)}<span class="tag">Ending</span><h2 tabindex="-1">${esc(n.title)}</h2>${n.text.map(p=>`<p>${esc(p)}</p>`).join('')}
 <div class="fact"><strong>What really happened</strong>${n.history.map(p=>`<p>${esc(p)}</p>`).join('')}<div class="meta">${src(n.sources)}</div></div>
 <a class="btn primary" href="${esc(m.cta.url)}" target="_blank" rel="noopener">${esc(m.cta.label)}</a>
 <button id="again">Play again and choose differently</button>${mapBtn()}${foot()}`;
 bind();document.getElementById('again').onclick=start;app.querySelector('h2').focus();scrollTo(0,0);}
function foot(){return `<footer><details><summary>Sources &amp; credits</summary><ul>${S.sources.map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join('')}</ul><p>${esc(S.meta.credits)}</p><p>Photo credits for Creative Commons images are on the photograph. Resized copies of share-alike photos stay under the same license. See IMAGE-CREDITS.md in this folder.</p></details></footer>`;}
fetch(url).then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.json()}).then(j=>{S=j;document.title=j.meta.title;start();}).catch(e=>app.innerHTML='<p>Could not load story: '+esc(e.message)+'</p>');
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js',{scope:'./'}).catch(()=>{});
})();
