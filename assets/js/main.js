(()=>{'use strict';
const $=(s,p=document)=>p.querySelector(s),$$=(s,p=document)=>Array.from(p.querySelectorAll(s));
const header=$('#site-header'),menu=$('.menu-toggle'),nav=$('#primary-nav');
function closeMenu(){menu?.setAttribute('aria-expanded','false');menu?.setAttribute('aria-label','Open Navigation');nav?.classList.remove('open');document.body.classList.remove('menu-open')}
if(menu&&nav){menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Close Navigation':'Open Navigation');nav.classList.toggle('open',open);document.body.classList.toggle('menu-open',open)});$$('a',nav).forEach(x=>x.addEventListener('click',closeMenu));document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});window.addEventListener('resize',()=>{if(innerWidth>1110)closeMenu()})}
// Keep the services disclosure independent from the existing navigation.
const serviceDisclosure=$('.service-nav-disclosure');
if(serviceDisclosure){
 const toggle=serviceDisclosure.querySelector('summary');
 document.addEventListener('pointerdown',e=>{if(serviceDisclosure.open&&!serviceDisclosure.contains(e.target))serviceDisclosure.open=false});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&serviceDisclosure.open){serviceDisclosure.open=false;toggle?.focus()}});
 nav?.addEventListener('click',e=>{if(e.target.closest('a'))serviceDisclosure.open=false});
 menu?.addEventListener('click',()=>{if(!nav.classList.contains('open'))serviceDisclosure.open=false});
}
function scrolled(){header?.classList.toggle('scrolled',window.scrollY>10)}scrolled();window.addEventListener('scroll',scrolled,{passive:true});
$$('[data-year]').forEach(x=>x.textContent=String(new Date().getFullYear()));
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target)}}),{threshold:.07,rootMargin:'0px 0px -10px 0px'});$$('.reveal').forEach(x=>io.observe(x))}else $$('.reveal').forEach(x=>x.classList.add('visible'));
// Native self-hosted video: no third-party player or timed iframe reloads.
const hobartVideo=$('[data-hobart-video]');
if(hobartVideo){
 const video=$('video',hobartVideo);
 if(video){
  video.defaultMuted=true;video.muted=true;video.loop=true;video.controls=false;
  let inView=false;
  const showVideo=()=>video.classList.add('is-playing');
  const showPoster=()=>video.classList.remove('is-playing');
  const startNative=()=>{
   if(!inView||document.hidden||video.error)return;
   video.play()?.catch(()=>{if(video.paused&&video.readyState<2)showPoster()});
  };
  video.addEventListener('playing',showVideo);
  video.addEventListener('error',showPoster);
  video.querySelector('source')?.addEventListener('error',showPoster);
  if(!video.paused&&video.readyState>=2)showVideo();
  const updateView=visible=>{
   inView=visible;
   if(visible)startNative();else video.pause();
  };
  if('IntersectionObserver' in window){
   const observer=new IntersectionObserver(entries=>updateView(entries[0].isIntersecting),{rootMargin:'150px 0px',threshold:0});
   observer.observe(hobartVideo);
  }else updateView(true);
  document.addEventListener('visibilitychange',()=>{if(document.hidden)video.pause();else startNative()});
 }
}
// Editorial category filters.
const filters=$$('[data-filter]');if(filters.length){filters.forEach(btn=>btn.addEventListener('click',()=>{const wanted=btn.dataset.filter;filters.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));let visible=0;$$('.insights-grid [data-category]').forEach(card=>{const yes=wanted==='all'||card.dataset.category===wanted;card.hidden=!yes;if(yes)visible++});const empty=$('#insights-empty');if(empty)empty.style.display=visible?'none':'block'}))}
// Accessible FAQs, one open at a time.
$$('.faq-item button').forEach(btn=>btn.addEventListener('click',()=>{const open=btn.getAttribute('aria-expanded')==='true';$$('.faq-item button').forEach(b=>b.setAttribute('aria-expanded','false'));btn.setAttribute('aria-expanded',String(!open))}));
const form=$('#enquiry-form');if(form){let params=new URLSearchParams(location.search),id=params.get('service');if(id!==null&&/^\d+$/.test(id)){let sel=$('#service');if(sel){let opt=sel.options[Number(id)+1];if(opt)sel.value=opt.value}}
function check(field){const valid=field.checkValidity()&&String(field.value).trim()!=='';field.closest('.field')?.classList.toggle('invalid',!valid);return valid}
$$('input,select,textarea',form).forEach(x=>x.addEventListener('input',()=>x.closest('.field')?.classList.remove('invalid')));
form.addEventListener('submit',e=>{e.preventDefault();const needed=$$('[required]',form),valid=needed.every(check);const status=$('#form-status');if(!valid){if(status){status.textContent='Please complete the required fields and consent checkbox.';status.classList.add('error')}needed.find(x=>!x.checkValidity()||!String(x.value).trim())?.focus();return}
const v=new FormData(form),subject='Website Enquiry — '+String(v.get('service')).slice(0,100),body=`Hello Trendy Tax Solutions,\n\nName: ${v.get('name')}\nEmail: ${v.get('email')}\nPhone: ${v.get('phone')||'Not supplied'}\nService: ${v.get('service')}\n\nMessage:\n${v.get('message')}\n\nI consent to my details being used to respond to this enquiry.`;const href='mailto:info@trendytaxsolutions.com.au?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);if(status){status.classList.remove('error');status.textContent='Your email draft is opening. Please press Send in your email application to complete the enquiry.'}location.href=href;})}
const newsletter=$('#newsletter-form');if(newsletter){newsletter.addEventListener('submit',e=>{e.preventDefault();const em=$('#newsletter-email'),feedback=$('#newsletter-feedback');if(!em?.checkValidity()){em?.reportValidity();return}if(feedback)feedback.textContent='Your email draft is opening. Please send it to request a newsletter subscription.';location.href='mailto:info@trendytaxsolutions.com.au?subject='+encodeURIComponent('Newsletter Subscription Request')+'&body='+encodeURIComponent('Hello Trendy Tax Solutions,\n\nPlease add '+em.value.trim()+' to your newsletter list.\n\nThank you.')})}
})();
