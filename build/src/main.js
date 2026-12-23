(() => {
  // places are shown as pictures only: no names, no towns
  const CLOUD = [
    // img, left %, top %, width vw, speed, far
    ['p01', 6, 4, 15, 1.25, 0], ['p07', 70, 2, 11, 0.6, 1], ['p03', 38, 9, 9, 0.5, 1], ['p11', 82, 12, 16, 1.4, 0],
    ['p05', 2, 24, 9, 0.55, 1], ['p13', 26, 30, 14, 1.15, 0], ['p09', 58, 27, 10, 0.7, 1], ['p02', 76, 38, 13, 1.3, 0],
    ['p06', 12, 47, 12, 1.2, 0], ['p14', 44, 52, 9, 0.5, 1], ['p10', 64, 56, 15, 1.35, 0], ['p04', 88, 60, 9, 0.6, 1],
    ['p12', 4, 70, 10, 0.65, 1], ['p15', 30, 74, 14, 1.25, 0], ['p08', 56, 82, 10, 0.6, 1], ['s01', 74, 80, 13, 1.2, 0]
  ];
  const LANG = document.documentElement.lang === 'da' ? 'da' : 'en';
  const BASE = document.documentElement.dataset.base || '';
  const M = { en: { inBook: 'In the book', joinCur: 'Join' }, da: { inBook: 'I bogen', joinCur: 'Skriv op' } }[LANG];
  let QUICK = false;
  try { QUICK = sessionStorage.getItem('ts-quick') === '1'; sessionStorage.removeItem('ts-quick'); } catch (e) {}

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // render: the words are in the HTML; the script only adds the moving parts
  $('.cloud-imgs').innerHTML = CLOUD.map(([img, x, y, w, sp, far]) =>
    `<figure class="${far ? 'far' : ''}" data-speed="${sp}" style="left:${x}%;top:${y}%;width:${w}vw;aspect-ratio:${far ? '4/5' : '3/4'}"><img src="${BASE}img/${img}.jpg" alt="" loading="lazy"></figure>`).join('');
  const IDS = $$('.vision-list li').map(li => [li.querySelector('h3').textContent, li.querySelector('p').textContent]);
  const about = $('[data-words]');
  about.innerHTML = about.textContent.trim().split(/\s+/).map(w => `<span class="w">${w}</span>`).join(' ');
  $$('[data-split]').forEach(el => {
    el.setAttribute('aria-label', el.textContent);
    el.innerHTML = el.textContent.split(' ').map(w =>
      `<span style="display:inline-block;white-space:nowrap" aria-hidden="true" translate="no">${[...w].map(c => `<span class="char">${c}</span>`).join('')}</span>`).join(' ');
  });

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';
  const loader = $('.loader');

  // cursor
  const cur = $('.cursor');
  if (hasGsap && matchMedia('(pointer:fine)').matches) {
    const xTo = gsap.quickTo(cur, 'x', { duration: .45, ease: 'power3' });
    const yTo = gsap.quickTo(cur, 'y', { duration: .45, ease: 'power3' });
    addEventListener('mousemove', e => { cur.classList.add('on'); xTo(e.clientX); yTo(e.clientY); });
    $$('[data-cursor]').forEach(el => {
      el.addEventListener('mouseenter', () => { $('.cursor-label').textContent = el.dataset.cursor === 'Join' ? M.joinCur : M.inBook; cur.classList.add('big'); });
      el.addEventListener('mouseleave', () => cur.classList.remove('big'));
    });
  }

  if (!hasGsap || reduce) {
    loader.remove(); document.body.classList.remove('is-loading'); document.body.classList.add('static');
    if (!hasGsap) return;
  }
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  let lenis = null;
  if (!reduce && typeof Lenis !== 'undefined') {
    lenis = new Lenis({ lerp: 0.085, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    lenis.stop();
    $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); lenis.scrollTo(a.getAttribute('href'), { duration: 2 }); }));
  }

  // floating pill names the section you are in
  const pillCur = $('.pill-cur');
  $$('[data-name]').forEach(sec => ScrollTrigger.create({
    trigger: sec, start: 'top 55%', end: 'bottom 55%',
    onToggle: self => {
      if (!self.isActive || pillCur.textContent === sec.dataset.name) return;
      gsap.to(pillCur, { yPercent: -110, duration: .25, ease: 'power2.in', onComplete: () => { pillCur.textContent = sec.dataset.name; gsap.fromTo(pillCur, { yPercent: 110 }, { yPercent: 0, duration: .35, ease: 'power3.out' }); } });
    }
  }));
  ScrollTrigger.create({ trigger: '#list', start: 'top 70%', onToggle: self => gsap.to('.pill', { autoAlpha: self.isActive ? 0 : 1, duration: .4 }) });

  // loader with real progress
  let introDone = false;
  const intro = () => {
    if (introDone) return; introDone = true;
    gsap.timeline()
      .to('.loader-mark', { opacity: 0, duration: .4 })
      .to(loader, { yPercent: -100, duration: 1, ease: 'expo.inOut' }, '-=.1')
      .add(() => { loader.remove(); document.body.classList.remove('is-loading'); if (lenis) lenis.start(); }, '-=.3')
      .fromTo('.hm-line', { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 2.4, ease: 'power2.inOut' }, '-=.5')
      .fromTo('.hm-c', { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 2.2, stagger: .06, ease: 'power2.inOut' }, '<.3')
      .from('.hero-title .char', { yPercent: 120, opacity: 0, filter: 'blur(8px)', duration: 1.6, stagger: .06, ease: 'expo.out' }, '<')
      .from('.hero-title', { letterSpacing: '0.05em', duration: 2.4, ease: 'expo.out' }, '<')
      .from('.hero-tags span, .hero-line, .hero-sub', { opacity: 0, y: 16, stagger: .12, duration: 1.2 }, '<.6')
      .from('.hero-foot, .nav, .pill', { opacity: 0, duration: 1.2 }, '<')
      .add(() => ScrollTrigger.refresh());
  };
  if (!reduce) {
    if (QUICK) { intro(); } else {
    const assets = ['book-rock.jpg', 's02.jpg', 'p01.jpg', 'p11.jpg'].map(f => BASE + 'img/' + f);
    let done = 0; const total = assets.length + 1; const shown = { v: 0 };
    const bar = $('.loader-line span'), count = $('.loader-count');
    const tick = () => gsap.to(shown, { v: (done / total) * 100, duration: .6, ease: 'power2.out', onUpdate: () => { bar.style.width = shown.v + '%'; count.textContent = Math.round(shown.v); }, onComplete: () => { if (done >= total) intro(); } });
    const step = () => { done++; tick(); };
    document.fonts.ready.then(step);
    assets.forEach(src => { const i = new Image(); i.onload = i.onerror = step; i.src = src; });
    setTimeout(() => { if (done < total) { done = total; tick(); } }, 2500);
    }
  }
  if (reduce) return;

  // hero
  const rx = gsap.quickTo('.rings', 'x', { duration: 1.6, ease: 'power3' }), ry = gsap.quickTo('.rings', 'y', { duration: 1.6, ease: 'power3' });
  addEventListener('mousemove', e => { rx((e.clientX / innerWidth - .5) * -40); ry((e.clientY / innerHeight - .5) * -40); });
  gsap.to('.hero-map', { scale: 1.12, opacity: .35, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
  gsap.to('.hero-tags, .hero-title, .hero-line, .hero-sub', { yPercent: -60, opacity: 0, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });

  // statement lights up word by word
  gsap.to('.about-text .w', { opacity: 1, stagger: .5, ease: 'none', scrollTrigger: { trigger: '.about', start: 'top 70%', end: 'bottom 60%', scrub: 1 } });

  // 01 the book: brackets close in on the name, the book rises into its frame
  gsap.fromTo('.brackets', { '--gap': '30vw' }, { '--gap': '3vw', ease: 'none', scrollTrigger: { trigger: '.brackets', start: 'top 95%', end: 'top 30%', scrub: 1 } });
  gsap.fromTo('.book-frame', { clipPath: 'inset(30% 30% 30% 30%)' }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', scrollTrigger: { trigger: '.book-frame', start: 'top 95%', end: 'center 55%', scrub: 1 } });
  gsap.fromTo('.book-frame img', { scale: 1.35 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: '.book-frame', start: 'top bottom', end: 'bottom 40%', scrub: 1 } });
  gsap.from('.book-meta, .book-copy', { opacity: 0, y: 30, stagger: .15, duration: 1.3, ease: 'expo.out', scrollTrigger: { trigger: '.book-meta', start: 'top 90%' } });

  // 02 places: pictures drift past at different depths behind a still title
  $$('.cloud-imgs figure').forEach(f => {
    const sp = +f.dataset.speed;
    gsap.fromTo(f, { y: () => innerHeight * sp * 0.9 }, { y: () => -innerHeight * sp * 0.9, ease: 'none', scrollTrigger: { trigger: '.cloud', start: 'top bottom', end: 'bottom top', scrub: true, invalidateOnRefresh: true } });
  });
  gsap.from('.cloud-title, .cloud-sub', { opacity: 0, y: 40, stagger: .15, duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: '.cloud', start: 'top 60%' } });

  // 03 the idea: the frame opens to full screen, then the ideas slide past one by one
  const words = $$('.vision-words span'), copy = $('.vision-copy');
  let active = 0;
  const setIdea = i => {
    if (i === active) return; active = i;
    words.forEach((w, j) => w.classList.toggle('on', j === i));
    gsap.to(copy, { opacity: 0, y: 10, duration: .2, onComplete: () => { copy.textContent = IDS[i][1]; gsap.to(copy, { opacity: 1, y: 0, duration: .4 }); } });
  };
  const vt = gsap.timeline({ scrollTrigger: { trigger: '.vision', start: 'top top', end: '+=320%', scrub: 1, pin: true,
    onUpdate: self => { const p = (self.progress - .25) / .75; setIdea(Math.max(0, Math.min(IDS.length - 1, Math.floor(p * IDS.length)))); } } });
  vt.to('.vision-bg', { clipPath: 'inset(0% 0% 0% 0%)', ease: 'power2.inOut', duration: 1 }, 0)
    .to('.vision-bg img', { scale: 1, ease: 'none', duration: 1 }, 0)
    .to('.vision-shade', { opacity: 1, duration: .6 }, .4)
    .from('.vision-line i', { scaleX: 0, duration: .6 }, .6)
    .from('.vision-line span, .vision-copy', { opacity: 0, duration: .4 }, .7)
    .from('.vision-words', { opacity: 0, duration: .4 }, .7)
    .to('.vision-words', { x: () => { const s = $$('.vision-words span'); return -(s[s.length - 1].offsetLeft - s[0].offsetLeft); }, ease: 'none', duration: 3 }, 1);

  // 04 archive: the drawing is drawn in
  const desk = matchMedia('(min-width: 761px)').matches;
  gsap.timeline({ scrollTrigger: desk
    ? { trigger: '.archive', start: 'top top', end: '+=130%', scrub: 1, pin: true }
    : { trigger: '.drawing-wrap', start: 'top 85%', end: 'bottom 40%', scrub: 1 } })
    .to('.drawing', { clipPath: 'inset(0 0% 0 0)', ease: 'none', duration: 1 })
    .from('.archive-meta', { opacity: 0, y: 12, duration: .2 }, .85);
  gsap.from('.archive h2, .archive .label', { opacity: 0, y: 40, stagger: .1, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.archive', start: 'top 70%' } });

  // chapters: endless line that speeds up and leans with the scroll
  const inner = $('.marquee-inner');
  const loop = gsap.to(inner, { xPercent: -50, repeat: -1, duration: 70, ease: 'none' });
  const mskew = gsap.quickTo(inner, 'skewX', { duration: .6, ease: 'power3' });
  ScrollTrigger.create({ trigger: '.chapters', start: 'top bottom', end: 'bottom top', onUpdate: self => {
    const v = self.getVelocity();
    gsap.to(loop, { timeScale: (v < 0 ? -1 : 1) * (1 + Math.min(8, Math.abs(v) / 250)), duration: .2, overwrite: true });
    gsap.to(loop, { timeScale: v < 0 ? -1 : 1, duration: 1.4, delay: .2, ease: 'power2.out' });
    mskew(gsap.utils.clamp(-8, 8, v / -300));
  } });

  // 06 the coast: town names rise one after another
  gsap.from('.coast-row', { opacity: 0, y: 50, stagger: .12, duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: '.coast-list', start: 'top 85%' } });
  gsap.from('.coast-head > *, .faq-head > *', { opacity: 0, y: 30, stagger: .1, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.coast', start: 'top 70%' } });

  // 08 coming soon
  gsap.timeline({ scrollTrigger: { trigger: '.coming-img', start: 'top 90%', end: 'center 45%', scrub: 1 } })
    .to('.coming-img', { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none' }, 0)
    .to('.coming-img img', { scale: 1, ease: 'none' }, 0);
  gsap.from('.coming h2 .char', { yPercent: 110, opacity: 0, stagger: .025, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.coming h2', start: 'top 85%' } });
  gsap.from('.coming .label, .coming-copy, .signup', { opacity: 0, y: 30, stagger: .1, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.coming-text', start: 'top 80%' } });
  gsap.from('.foot-mark', { yPercent: 40, opacity: 0, duration: 1.8, ease: 'expo.out', scrollTrigger: { trigger: '.foot', start: 'top 95%' } });

  addEventListener('load', () => ScrollTrigger.refresh());
})();
