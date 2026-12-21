(()=>{document.documentElement.classList.add('js');
const $=(q,c=document)=>c.querySelector(q),$$=(q,c=document)=>[...c.querySelectorAll(q)];
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* menu */
const b=$('.burger'),n=$('#nav');
if(b)b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);document.body.classList.toggle('menu-open',o)});
if(n)n.addEventListener('click',e=>{if(e.target.closest('a')&&b){b.setAttribute('aria-expanded',false);document.body.classList.remove('menu-open')}});
/* podział nagłówków na słowa */
$$('.sec h2, .meet h2, .hero--sub h1').forEach(h=>{let i=0;const walk=node=>{[...node.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const s=document.createElement('span');s.className='w';s.style.setProperty('--i',i++);s.textContent=t;f.append(s)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};walk(h);h.classList.add('split')});
$$('.areas li').forEach((li,i)=>li.style.setProperty('--i',i));
$$('.num').forEach((el,i)=>el.style.setProperty('--i',i%4));
/* pojawianie się */
const targets=$$('.rv, .split, .nums');
if(rm||!('IntersectionObserver' in window)){targets.forEach(e=>e.classList.add('on'))}else{
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{rootMargin:'0px 0px -10% 0px'});
  targets.forEach(e=>io.observe(e));
  const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,end=+el.dataset.count,dec=+(el.dataset.dec||0),t0=performance.now();
    const f=t=>{const k=Math.min(1,(t-t0)/1600),v=end*(1-Math.pow(1-k,3));el.textContent=v.toFixed(dec).replace('.',',');if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}),{threshold:.6});
  $$('[data-count]').forEach(e=>co.observe(e));
}
/* hero: paralaksa i poświata */
const hero=$('.hero'),city=hero&&$('.hero__city',hero),fig=hero&&$('.hero__fig',hero);
if(hero&&!rm){let tick=false;
  addEventListener('scroll',()=>{if(tick)return;tick=true;requestAnimationFrame(()=>{const y=Math.min(scrollY,innerHeight);if(city)city.style.transform=`translateY(${y*.25}px) scale(1.08)`;if(fig)fig.style.translate=`0 ${y*.08}px`;tick=false})},{passive:true});
  hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();hero.style.setProperty('--mx',(e.clientX-r.left)+'px');hero.style.setProperty('--my',(e.clientY-r.top)+'px')});
  if(city)city.style.transform='scale(1.08)';
}
/* galeria */
const lb=$('.lb');if(!lb)return;
const img=$('.lb__img',lb),cap=$('.lb__cap',lb),cnt=$('.lb__count',lb);let list=[],idx=0;
const big=im=>{const ss=im.getAttribute('srcset');return ss?ss.split(',').pop().trim().split(' ')[0]:im.src};
const show=i=>{idx=(i+list.length)%list.length;const im=list[idx];img.src=big(im);img.alt=im.alt;cap.textContent=im.alt;cnt.textContent=`${idx+1} / ${list.length}`};
const swap=i=>{if(!rm&&document.startViewTransition)document.startViewTransition(()=>show(i));else show(i)};
$$('.strips').forEach(st=>{const cells=$$(':scope>div',st);cells.forEach((c,i)=>{c.tabIndex=0;c.setAttribute('role','button');const im=$('img',c);c.setAttribute('aria-label','Powiększ zdjęcie: '+im.alt);
  const open=()=>{list=cells.map(x=>$('img',x));if(!rm&&document.startViewTransition){im.style.viewTransitionName='lb-img';document.startViewTransition(()=>{im.style.viewTransitionName='';show(i);lb.showModal()})}else{show(i);lb.showModal()}};
  c.addEventListener('click',open);c.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}})})});
$('.lb__prev',lb).addEventListener('click',()=>swap(idx-1));$('.lb__next',lb).addEventListener('click',()=>swap(idx+1));
$('.lb__close',lb).addEventListener('click',()=>lb.close());
lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});
lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')swap(idx-1);if(e.key==='ArrowRight')swap(idx+1)});
let sx=0;lb.addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});lb.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>50)swap(idx+(d<0?1:-1))});
})();
