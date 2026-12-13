'use strict';
(() => {
 const get=(k,fallback)=>{try{return JSON.parse(localStorage.getItem('riley:'+k))??fallback}catch{return fallback}};
 const set=(k,v)=>{try{localStorage.setItem('riley:'+k,JSON.stringify(v))}catch{}};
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
 const story=body.dataset.story, mode=body.dataset.mode;
 const format=document.getElementById('format');
 if(format){format.value=mode;format.addEventListener('change',()=>{const dest=story+'-'+format.value+'.html';window.location.assign(dest)})}
 const save=()=>{if(!story)return;const range=document.documentElement.scrollHeight-window.innerHeight;const progress=range>0?Math.max(0,Math.min(1,window.scrollY/range)):0;set('position:'+story+':'+mode,progress);set('last',{story,mode,title:document.querySelector('h1').textContent})};
 if(story){const position=get('position:'+story+':'+mode,0);if(position>0&&position<.98)requestAnimationFrame(()=>window.scrollTo({top:position*(document.documentElement.scrollHeight-window.innerHeight),behavior:'instant'}));let timer;window.addEventListener('scroll',()=>{clearTimeout(timer);timer=setTimeout(save,200)},{passive:true});window.addEventListener('pagehide',save)}
 const resume=document.getElementById('resume'),last=get('last',null);
 if(resume&&last&&/^[a-z0-9-]+$/.test(last.story)&&['narrator','voices'].includes(last.mode)){const a=document.createElement('a');a.className='resume';a.href=last.story+'-'+last.mode+'.html';a.textContent='Continue reading: '+last.title;resume.append(a)}
})();
