'use strict';
(() => {
 const get=(k,fallback)=>{try{return JSON.parse(localStorage.getItem('riley:'+k))??fallback}catch{return fallback}};
 const set=(k,v)=>{try{localStorage.setItem('riley:'+k,JSON.stringify(v))}catch{}};
 const validLength=v=>[5,10,15].includes(Number(v))?Number(v):10;
 const pageVersion=document.documentElement.dataset.version;
 const urlFor=(story,mode,length)=>story+'-'+mode+(length===10?'':'-'+length)+'.html'+(pageVersion?'?v='+encodeURIComponent(pageVersion):'');
 const body=document.body;
 let dark=get('dark',window.matchMedia('(prefers-color-scheme: dark)').matches);
 let size=Math.max(17,Math.min(30,Number(get('size',21))||21));
 let showCues=get('cues',true);
 const theme=document.getElementById('theme');
 const apply=()=>{body.classList.toggle('dark',dark);body.classList.toggle('hide-cues',!showCues);document.documentElement.style.setProperty('--reader-size',size+'px');if(theme)theme.textContent=dark?'Light mode':'Dark mode';const c=document.getElementById('cues');if(c)c.setAttribute('aria-pressed',String(showCues))};
 apply();
 theme?.addEventListener('click',()=>{dark=!dark;set('dark',dark);apply()});
 document.getElementById('smaller')?.addEventListener('click',()=>{size=Math.max(17,size-1);set('size',size);apply()});
 document.getElementById('larger')?.addEventListener('click',()=>{size=Math.min(30,size+1);set('size',size);apply()});
 document.getElementById('cues')?.addEventListener('click',()=>{showCues=!showCues;set('cues',showCues);apply()});
 const story=body.dataset.story,mode=body.dataset.mode,length=validLength(body.dataset.length);
 const format=document.getElementById('format'),lengthControl=document.getElementById('length');
 if(format){format.value=mode;format.addEventListener('change',()=>{save();window.location.assign(urlFor(story,format.value,length))})}
 if(lengthControl){lengthControl.value=String(length);lengthControl.addEventListener('change',()=>{save();const next=validLength(lengthControl.value);set('length',next);window.location.assign(urlFor(story,mode,next))})}
 const save=()=>{if(!story)return;const range=document.documentElement.scrollHeight-window.innerHeight;const progress=range>0?Math.max(0,Math.min(1,window.scrollY/range)):0;set('position:'+story+':'+mode+':'+length,progress);set('last',{story,mode,length,title:document.querySelector('h1').textContent})};
 if(story){set('length',length);const legacy=length===10?get('position:'+story+':'+mode,0):0;const raw=get('position:'+story+':'+mode+':'+length,legacy);const position=Number(raw)||0;if(position>0&&position<.98)requestAnimationFrame(()=>window.scrollTo({top:position*(document.documentElement.scrollHeight-window.innerHeight),behavior:'instant'}));let timer;window.addEventListener('scroll',()=>{clearTimeout(timer);timer=setTimeout(save,200)},{passive:true});window.addEventListener('pagehide',save)}
 const shelfLength=document.getElementById('shelf-length');
 if(shelfLength){shelfLength.value=String(validLength(get('length',10)));const updateLinks=()=>{const chosen=validLength(shelfLength.value);set('length',chosen);document.querySelectorAll('[data-story-link]').forEach(link=>{link.href=urlFor(link.dataset.storyLink,'narrator',chosen);link.querySelector('.card-length').textContent=String(chosen)})};updateLinks();shelfLength.addEventListener('change',updateLinks)}
 const resume=document.getElementById('resume'),last=get('last',null);
 if(resume&&last&&typeof last.story==='string'&&/^[a-z0-9-]+$/.test(last.story)&&['narrator','voices'].includes(last.mode)){const a=document.createElement('a');const lastLength=validLength(last.length);a.className='resume';a.href=urlFor(last.story,last.mode,lastLength);a.textContent='Continue reading: '+last.title+' · '+lastLength+' min';resume.append(a)}
})();
