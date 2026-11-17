(() => {
  // Texte, die das Skript selbst schreibt – je nach Sprache der Seite (<html lang="…">)
  const T = {
    de: {
      videoPlay: 'Hintergrundvideo abspielen',
      videoPause: 'Hintergrundvideo anhalten',
      cellTitle: (name, region) => `Erweckungszelle ${name}, Region ${region}`,
      cellCta: (name) => `Besuch in ${name} anfragen`,
      cellSubject: (name) => `Besuch der Erweckungszelle ${name}`,
      ibanCopy: 'IBAN kopieren',
      ibanCopied: 'IBAN kopiert',
      ibanSelected: 'IBAN markiert – jetzt kopieren',
      formPreview: 'Vorschau: Beim Einbau wird hier euer WordPress-Formular angebunden.',
    },
    fr: {
      videoPlay: 'Lire la vidéo de fond',
      videoPause: 'Mettre la vidéo de fond en pause',
      cellTitle: (name, region) => `Cellule de réveil de ${name}, région ${region}`,
      cellCta: (name) => `Demander une visite à ${name}`,
      cellSubject: (name) => `Visite de la cellule de réveil de ${name}`,
      ibanCopy: 'Copier l’IBAN',
      ibanCopied: 'IBAN copié',
      ibanSelected: 'IBAN sélectionné – copiez-le maintenant',
      formPreview: 'Aperçu : lors de l’intégration, ce formulaire sera relié à WordPress.',
    },
    en: {
      videoPlay: 'Play background video',
      videoPause: 'Pause background video',
      cellTitle: (name, region) => `Revival cell ${name}, ${region} region`,
      cellCta: (name) => `Ask to visit in ${name}`,
      cellSubject: (name) => `Visiting the revival cell in ${name}`,
      ibanCopy: 'Copy IBAN',
      ibanCopied: 'IBAN copied',
      ibanSelected: 'IBAN selected – copy it now',
      formPreview: 'Preview: when the site is built, this form will be connected to WordPress.',
    },
  };
  const t = T[document.documentElement.lang] || T.de;
  const storage = {
    get(key) { try { return window.localStorage.getItem(key); } catch { return null; } },
    set(key, value) { try { window.localStorage.setItem(key, value); } catch { /* privater Modus */ } },
  };

  // Header: wird beim Scrollen dunkel
  const header = document.querySelector('[data-header]');
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Hintergrundvideo im Hero: Pause-Knopf, "weniger Bewegung", Hochformat-Standbild
  const heroVideo = document.querySelector('[data-hero-video]');
  const mediaBtn = document.querySelector('[data-media-toggle]');
  if (heroVideo && mediaBtn) {
    if (window.matchMedia('(orientation: portrait)').matches) heroVideo.poster = heroVideo.getAttribute('poster').replace('hero-poster.jpg', 'hero-poster-hoch.jpg');
    let userPaused = false;
    const setPaused = (paused) => {
      mediaBtn.classList.toggle('is-paused', paused);
      mediaBtn.setAttribute('aria-label', paused ? t.videoPlay : t.videoPause);
    };
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      heroVideo.removeAttribute('autoplay');
      heroVideo.pause();
      userPaused = true;
      setPaused(true);
    }
    mediaBtn.addEventListener('click', () => {
      if (heroVideo.paused) { heroVideo.play().catch(() => {}); userPaused = false; setPaused(false); }
      else { heroVideo.pause(); userPaused = true; setPaused(true); }
    });
    // Außerhalb des Bildschirms anhalten, spart Akku
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([entry]) => {
        if (userPaused) return;
        if (entry.isIntersecting) heroVideo.play().catch(() => {});
        else heroVideo.pause();
      }).observe(heroVideo);
    }
  }

  // Mobile Navigation
  const toggle = document.querySelector('[data-nav-toggle]');
  const nav = document.querySelector('[data-nav]');
  const setNav = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
    header.classList.toggle('is-open', open);
  };
  toggle.addEventListener('click', () => setNav(toggle.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) setNav(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setNav(false); });

  // Erweckungszellen: Stadt auswählen (Liste + Karte)
  const cityChips = [...document.querySelectorAll('.chip[data-city]')];
  const points = [...document.querySelectorAll('.map__city[data-city]')];
  const empty = document.querySelector('[data-cell-empty]');
  const body = document.querySelector('[data-cell-body]');
  const title = document.querySelector('[data-cell-title]');
  const cta = document.querySelector('[data-cell-cta]');
  const subject = document.querySelector('[data-subject]');

  const selectCity = (key) => {
    const chip = cityChips.find((c) => c.dataset.city === key);
    if (!chip) return;
    const name = chip.textContent.trim();
    cityChips.forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
    points.forEach((p) => p.classList.toggle('is-active', p.dataset.city === key));
    title.textContent = t.cellTitle(name, chip.dataset.region);
    cta.textContent = t.cellCta(name);
    cta.dataset.city = name;
    empty.hidden = true;
    body.hidden = false;
  };
  cityChips.forEach((c) => c.addEventListener('click', () => selectCity(c.dataset.city)));
  points.forEach((p) => p.addEventListener('click', () => selectCity(p.dataset.city)));
  cta?.addEventListener('click', () => {
    if (subject) subject.value = t.cellSubject(cta.dataset.city);
  });

  // Video-Player: YouTube / Instagram werden erst nach Zustimmung geladen
  const providers = {
    youtube: {
      name: 'YouTube',
      embed: (id) => `https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&rel=0`,
      page: (id) => `https://www.youtube.com/watch?v=${encodeURIComponent(id)}`,
      vertical: false,
    },
    instagram: {
      name: 'Instagram',
      embed: (id) => `https://www.instagram.com/p/${encodeURIComponent(id)}/embed/`,
      page: (id) => `https://www.instagram.com/p/${encodeURIComponent(id)}/`,
      vertical: true,
    },
  };
  const player = document.querySelector('[data-player]');
  if (player && typeof player.showModal === 'function') {
    const stage = player.querySelector('[data-player-stage]');
    const consent = player.querySelector('[data-player-consent]');
    const titleEl = player.querySelector('[data-player-title]');
    const hostEls = player.querySelectorAll('[data-player-host]');
    const remember = player.querySelector('[data-player-remember]');
    const loadBtn = player.querySelector('[data-player-load]');
    const external = player.querySelector('[data-player-external]');
    let current = null;
    let opener = null;

    const embed = () => {
      const p = providers[current.provider];
      const frame = document.createElement('iframe');
      frame.src = p.embed(current.id);
      frame.title = current.title;
      frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      frame.allowFullscreen = true;
      consent.hidden = true;
      stage.append(frame);
    };

    const open = (trigger) => {
      const [provider, id] = trigger.dataset.video.split(':');
      const p = providers[provider];
      if (!p) return;
      current = { provider, id, title: trigger.dataset.title || '' };
      opener = trigger;
      titleEl.textContent = current.title;
      hostEls.forEach((el) => { el.textContent = p.name; });
      external.href = p.page(id);
      remember.checked = false;
      player.classList.toggle('player--vertical', p.vertical);
      stage.querySelector('iframe')?.remove();
      consent.hidden = false;
      player.showModal();
      if (storage.get(`wa-video-consent-${provider}`) === '1') embed();
      else loadBtn.focus();
    };

    const close = () => {
      stage.querySelector('iframe')?.remove();
      player.close();
    };
    player.addEventListener('close', () => {
      stage.querySelector('iframe')?.remove();
      opener?.focus();
    });

    loadBtn.addEventListener('click', () => {
      if (remember.checked) storage.set(`wa-video-consent-${current.provider}`, '1');
      embed();
    });
    player.querySelector('[data-player-close]').addEventListener('click', close);
    player.addEventListener('click', (e) => { if (e.target === player) close(); });
    document.querySelectorAll('[data-video]').forEach((el) => el.addEventListener('click', () => open(el)));
  } else {
    // Sehr alte Browser ohne <dialog>: Video direkt beim Anbieter öffnen
    document.querySelectorAll('[data-video]').forEach((el) => el.addEventListener('click', () => {
      const [provider, id] = el.dataset.video.split(':');
      if (providers[provider]) window.open(providers[provider].page(id), '_blank', 'noopener');
    }));
  }

  // Mediathek: Themen-Filter
  const filters = [...document.querySelectorAll('[data-filter]')];
  const groups = [...document.querySelectorAll('[data-group]')];
  filters.forEach((btn) => btn.addEventListener('click', () => {
    filters.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
    groups.forEach((g) => { g.hidden = g.dataset.group !== btn.dataset.filter; });
  }));

  // Zeitleiste: Pfeile zum Blättern
  const list = document.querySelector('[data-tl-list]');
  const prev = document.querySelector('[data-tl-prev]');
  const next = document.querySelector('[data-tl-next]');
  if (list && prev && next) {
    const step = () => (list.querySelector('.tl')?.offsetWidth || 260) + 24;
    const update = () => {
      prev.disabled = list.scrollLeft <= 4;
      next.disabled = list.scrollLeft + list.clientWidth >= list.scrollWidth - 4;
    };
    prev.addEventListener('click', () => list.scrollBy({ left: -step(), behavior: 'smooth' }));
    next.addEventListener('click', () => list.scrollBy({ left: step(), behavior: 'smooth' }));
    list.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  // IBAN kopieren
  const copyBtn = document.querySelector('[data-copy-iban]');
  const iban = document.querySelector('[data-iban]');
  copyBtn?.addEventListener('click', async () => {
    const value = iban.textContent.replace(/\s+/g, '');
    try {
      await navigator.clipboard.writeText(value);
      copyBtn.textContent = t.ibanCopied;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(iban);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      copyBtn.textContent = t.ibanSelected;
    }
    setTimeout(() => { copyBtn.textContent = t.ibanCopy; }, 2500);
  });

  // Formulare: in dieser Vorschau wird nichts verschickt
  document.querySelectorAll('[data-preview-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = form.querySelector('[data-form-status]');
      if (status) status.textContent = t.formPreview;
    });
  });

  const year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();
})();
