/* Lund site interactions. Every block checks that its elements exist, so one file serves all pages. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobile = matchMedia('(max-width: 760px)').matches;

  // ---- nav state ----
  const nav = $('#nav');
  const onScroll = () => nav && nav.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, {passive: true}); onScroll();

  // ---- dropdowns (click + keyboard; hover handled in CSS) ----
  $$('.dd').forEach(dd => {
    const b = $('.ddbtn', dd);
    b.addEventListener('click', e => {
      e.stopPropagation();
      const open = !dd.classList.contains('open');
      $$('.dd.open').forEach(x => { x.classList.remove('open'); $('.ddbtn', x).setAttribute('aria-expanded', 'false'); });
      dd.classList.toggle('open', open); b.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', () => $$('.dd.open').forEach(x => x.classList.remove('open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { $$('.dd.open').forEach(x => x.classList.remove('open')); closeMM(); } });

  // ---- mobile menu ----
  const mm = $('#mm');
  const closeMM = () => { if (mm) { mm.classList.remove('open'); mm.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; } };
  $('#burger') && $('#burger').addEventListener('click', () => { mm.classList.add('open'); mm.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; });
  $('#mmClose') && $('#mmClose').addEventListener('click', closeMM);
  mm && $$('a', mm).forEach(a => a.addEventListener('click', closeMM));

  // ---- filter chips (home) ----
  $$('.chip').forEach(c => c.addEventListener('click', () => {
    $$('.chip').forEach(x => x.classList.remove('active'));
    c.classList.add('active');
    const f = c.dataset.f;
    $$('#helpGrid .card').forEach(card => card.classList.toggle('hide', f !== 'all' && card.dataset.c !== f));
    window.ScrollTrigger && ScrollTrigger.refresh();
  }));

  // ---- forms ----
  const nl = $('#newsletter');
  nl && nl.addEventListener('submit', e => {
    // Static hosting: replace this with your email provider's form action (Mailchimp, Constant Contact, etc.).
    if (nl.getAttribute('action')) return;
    e.preventDefault();
    if ($('.hp', nl).value) return;
    $('button', nl).innerHTML = 'Thank you ✓';
  });
  const cf = $('#contactForm');
  cf && cf.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(cf);
    const subject = encodeURIComponent(`Website inquiry: ${d.get('topic')}`);
    const body = encodeURIComponent(`${d.get('message')}\n\n${d.get('name')}\n${d.get('email')}`);
    location.href = `mailto:info@lundvt.org?subject=${subject}&body=${body}`;
  });

  // ---- reveal on view ----
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), {rootMargin: '0px 0px -4% 0px'});
  $$('.rv').forEach(el => io.observe(el));

  const hasGsap = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';
  if (reduce || !hasGsap) { $$('.beat').forEach(b => b.classList.add('on')); return; }
  gsap.registerPlugin(ScrollTrigger);

  // ---- Lenis smooth scroll bridged to ScrollTrigger ----
  let lenis = null;
  if (typeof Lenis !== 'undefined') {
    lenis = new Lenis({lerp: 0.085, wheelMultiplier: 0.95, smoothWheel: true});
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  const scrubVal = lenis ? true : 0.35;
  $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const id = a.getAttribute('href'); if (id.length < 2) return;
    const el = document.querySelector(id); if (!el) return;
    e.preventDefault();
    lenis ? lenis.scrollTo(el, {offset: -72}) : el.scrollIntoView({behavior: 'smooth'});
  }));
  if (location.hash && lenis) { const el = document.querySelector(location.hash); el && setTimeout(() => lenis.scrollTo(el, {offset: -72, immediate: true}), 60); }

  // ---- home hero ----
  if ($('.hero')) {
    gsap.from('.hero h1 .line > span', {yPercent: 110, duration: 1.2, ease: 'power4.out', stagger: .09, delay: .1, force3D: true});
    gsap.from('.hero .pill, .hero .sub, .hero .ctas, .hero .proof', {y: 22, opacity: 0, duration: 1.0, ease: 'power3.out', stagger: .07, delay: .4, force3D: true});
    gsap.to('.hero-media', {yPercent: 16, scale: 1.04, ease: 'none', force3D: true, scrollTrigger: {trigger: '.hero', start: 'top top', end: 'bottom top', scrub: scrubVal}});
    gsap.to('.hero-inner', {opacity: 0, y: -50, ease: 'none', force3D: true, scrollTrigger: {trigger: '.hero', start: '20% top', end: '80% top', scrub: scrubVal}});
  }

  // ---- inner page hero ----
  if ($('.phero')) {
    gsap.from('.phero .crumbs, .phero .eyebrow, .phero h1, .phero .sub, .phero .ctas', {y: 26, opacity: 0, duration: 1.0, ease: 'power3.out', stagger: .07, delay: .08, force3D: true});
    gsap.to('.phero-media', {yPercent: 12, ease: 'none', force3D: true, scrollTrigger: {trigger: '.phero', start: 'top top', end: 'bottom top', scrub: scrubVal}});
  }

  // ---- hero video pause offscreen ----
  const hv = $('#heroVideo');
  if (hv && 'IntersectionObserver' in window) {
    new IntersectionObserver(es => {
      if (es[0].isIntersecting) hv.play().catch(() => {});
      else hv.pause();
    }, {threshold: 0.05}).observe(hv);
  }

  // ---- story: lazy-loaded scroll-scrubbed video with throttled seeks (home) ----
  const sv = $('#storyVideo');
  const storyEl = $('.story');
  if (sv && storyEl) {
    const beats = $$('.beat'), bars = $$('.progress b');
    let target = 0, smooth = 0, lastSeek = 0, storyActive = false, storyLoaded = false;
    const setBeat = p => {
      const idx = p < .34 ? 0 : p < .68 ? 1 : 2;
      beats.forEach((b, i) => b.classList.toggle('on', i === idx && p > .02));
      bars.forEach((b, i) => gsap.set(b, {scaleY: Math.min(1, Math.max(0, (p - i / 3) * 3))}));
    };
    const loadStoryVideo = () => {
      if (storyLoaded) return;
      storyLoaded = true;
      const conn = navigator.connection;
      if (conn && conn.saveData) return;
      const src = mobile ? sv.dataset.srcM : sv.dataset.src;
      if (!src) return;
      sv.src = src;
      sv.addEventListener('loadedmetadata', () => { try { sv.pause(); } catch (e) {} }, {once: true});
      sv.addEventListener('error', () => {
        if (sv.dataset.cdn && sv.src.indexOf(sv.dataset.cdn) < 0) { sv.src = sv.dataset.cdn; sv.load(); }
      }, {once: true});
      sv.load();
    };
    if ('IntersectionObserver' in window) {
      const svLoader = new IntersectionObserver(es => {
        if (es[0].isIntersecting) { loadStoryVideo(); svLoader.disconnect(); }
      }, {rootMargin: '900px 0px'});
      svLoader.observe(storyEl);
      new IntersectionObserver(es => { storyActive = es[0].isIntersecting; }, {rootMargin: '250px 0px'}).observe(storyEl);
    } else {
      loadStoryVideo();
      storyActive = true;
    }
    ScrollTrigger.create({trigger: '.story', start: 'top top', end: 'bottom bottom', onUpdate: s => { target = s.progress; setBeat(s.progress); }});
    sv.style.opacity = 0; sv.style.transition = 'opacity .6s';
    sv.addEventListener('loadeddata', () => sv.style.opacity = 1);
    gsap.ticker.add(() => {
      if (!storyActive) return;
      try {
        const dt = Math.min(2.5, gsap.ticker.deltaRatio(60));
        smooth += (target - smooth) * (1 - Math.pow(0.88, dt));
        const now = performance.now();
        if (sv.readyState >= 2 && sv.duration && !sv.seeking && now - lastSeek > 18) {
          const t = smooth * (sv.duration - 0.05);
          if (Math.abs(t - sv.currentTime) > 0.025) { sv.currentTime = t; lastSeek = now; }
        }
      } catch (e) {}
    });
  }

  // ---- image parallax ----
  $$('.px').forEach(img => gsap.fromTo(img, {yPercent: -8}, {yPercent: 8, ease: 'none', force3D: true, scrollTrigger: {trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: scrubVal}}));

  // ---- stat counters ----
  $$('.stat b[data-to]').forEach(el => {
    const to = +el.dataset.to, sup = el.querySelector('sup') ? '<sup>+</sup>' : '';
    const fmt = n => (to === 1890 ? String(Math.round(n)) : Math.round(n).toLocaleString('en-US')) + sup;
    const o = {v: to === 1890 ? 1800 : 0};
    ScrollTrigger.create({trigger: el, start: 'top 85%', once: true, onEnter: () => gsap.to(o, {v: to, duration: 2, ease: 'power3.out', onUpdate: () => el.innerHTML = fmt(o.v)})});
  });

  // ---- horizontal history timeline ----
  const track = $('#tlTrack');
  if (track && !mobile) {
    const dist = () => Math.max(0, track.scrollWidth - innerWidth + 48);
    gsap.to(track, {x: () => -dist(), ease: 'none', scrollTrigger: {trigger: '.timeline', start: 'top top', end: 'bottom bottom', scrub: true, invalidateOnRefresh: true}});
    gsap.to('#tlBar', {scaleX: 1, ease: 'none', scrollTrigger: {trigger: '.timeline', start: 'top top', end: 'bottom bottom', scrub: true}});
  }

  addEventListener('load', () => ScrollTrigger.refresh());
})();
