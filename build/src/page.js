(() => {
  const html = document.documentElement;
  const LANG = html.lang === 'da' ? 'da' : 'en';
  const MSG = {
    en: { invalid: 'Please enter a valid email address.', preview: 'Preview only. Sign-ups are collected once the site is live.', thanks: 'Thank you. You are on the list.', hostThanks: 'Thank you. We will be in touch.', error: 'Something went wrong. Please try again.' },
    da: { invalid: 'Skriv en gyldig e-mailadresse.', preview: 'Kun forhåndsvisning. Tilmeldinger gemmes, når siden er live.', thanks: 'Tak. Du er skrevet op.', hostThanks: 'Tak. Vi kontakter dig.', error: 'Noget gik galt. Prøv igen.' }
  }[LANG];

  // language: a chosen language is remembered (the redirect itself runs in the head of the home pages)
  const store = (k, v) => { try { v === undefined ? 0 : localStorage.setItem(k, v); return localStorage.getItem(k); } catch (e) { return null; } };
  document.querySelectorAll('[data-lang-link]').forEach(a => a.addEventListener('click', () => {
    store('ts-lang', a.dataset.langLink);
    try { sessionStorage.setItem('ts-quick', '1'); } catch (e) {}
  }));

  // forms: Netlify Forms when live, an honest message in a preview
  document.querySelectorAll('form[data-netlify]').forEach(form => {
    const msg = form.parentElement.querySelector('.signup-msg');
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const email = form.email.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = MSG.invalid; form.email.focus(); return; }
      if (window.self !== window.top || !/thesound\.dk$|netlify\.app$/.test(location.hostname)) { msg.textContent = MSG.preview; return; }
      try {
        const r = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() });
        if (!r.ok) throw new Error(r.status);
        form.reset();
        const host = form.getAttribute('name') === 'hosts';
        msg.textContent = host ? MSG.hostThanks : MSG.thanks;
        (window.dataLayer = window.dataLayer || []).push({ event: host ? 'host_signup' : 'waitlist_signup', form_lang: LANG, form_page: location.pathname });
      } catch (err) { msg.textContent = MSG.error; }
    });
  });

  // quiet reveals on the guide pages
  const rv = document.querySelectorAll('.rv');
  if (rv.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));
})();
