(function () {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = window.matchMedia('(hover: hover) and (min-width: 900px)').matches;

  // Hero slideshow: crossfades the covers every 5 seconds.
  const slides = document.querySelectorAll('.slide');
  if (slides.length > 1 && !reduce) {
    let s = 0;
    setInterval(function () {
      slides[s].classList.remove('is-active');
      s = (s + 1) % slides.length;
      slides[s].classList.add('is-active');
    }, 5000);
  }

  // Work index: the project cover follows the cursor.
  const preview = document.querySelector('.preview');
  if (preview && fine && !reduce) {
    const pimg = preview.querySelector('img');
    let x = 0, y = 0, cx = 0, cy = 0, raf = null, leftAt = 0, loaded = false;
    function loop() {
      cx += (x - cx) * 0.14; cy += (y - cy) * 0.14;
      preview.style.transform = 'translate3d(' + (cx - preview.offsetWidth / 2) + 'px,' + (cy - preview.offsetHeight / 2) + 'px,0)';
      // Stops once the cover has faded out, so nothing runs in the background.
      const visible = preview.classList.contains('is-on') || performance.now() - leftAt < 400;
      raf = visible ? requestAnimationFrame(loop) : null;
    }
    const rows = document.querySelectorAll('.index-row a');
    rows.forEach(function (a) {
      a.addEventListener('mouseenter', function (ev) {
        if (!loaded) { loaded = true; rows.forEach(function (r) { new Image().src = r.dataset.preview; }); }
        pimg.src = a.dataset.preview;
        if (!preview.classList.contains('is-on')) { cx = x = ev.clientX; cy = y = ev.clientY; }
        preview.classList.add('is-on');
        if (!raf) loop();
      });
      a.addEventListener('mouseleave', function () { preview.classList.remove('is-on'); leftAt = performance.now(); });
    });
    window.addEventListener('mousemove', function (ev) { x = ev.clientX; y = ev.clientY; }, { passive: true });
  }

  // Frames: vertical scroll moves the strip sideways on large screens.
  const frames = document.querySelector('.frames');
  if (frames && fine && !reduce) {
    const track = frames.querySelector('.frames-track');
    frames.classList.add('is-pinned');
    track.removeAttribute('tabindex');   // it no longer scrolls by itself
    function size() {
      const dist = track.scrollWidth - document.documentElement.clientWidth;
      frames.style.height = (window.innerHeight + Math.max(dist, 0)) + 'px';
      return dist;
    }
    let dist = size();
    window.addEventListener('resize', function () { dist = size(); });
    window.addEventListener('load', function () { dist = size(); });
    function onScroll() {
      const r = frames.getBoundingClientRect();
      const p = Math.min(Math.max(-r.top / (frames.offsetHeight - window.innerHeight), 0), 1);
      track.style.transform = 'translate3d(' + (-p * dist) + 'px,0,0)';
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Statement: words light up as the reader scrolls through it.
  const st = document.querySelector('.statement-text');
  if (st && !reduce) {
    // Screen readers get the sentence once, from a hidden copy; the animated words are decorative.
    const text = st.textContent.trim();
    const sr = document.createElement('span');
    sr.className = 'visually-hidden';
    sr.textContent = text;
    st.textContent = '';
    st.appendChild(sr);
    text.split(/\s+/).forEach(function (w, i) {
      if (i) st.appendChild(document.createTextNode(' '));
      const s = document.createElement('span');
      s.className = 'w'; s.setAttribute('aria-hidden', 'true'); s.textContent = w;
      st.appendChild(s);
    });
    const spans = st.querySelectorAll('.w');
    function light() {
      const r = st.getBoundingClientRect();
      const p = Math.min(Math.max((window.innerHeight * 0.85 - r.top) / (r.height + window.innerHeight * 0.35), 0), 1);
      const n = Math.round(p * spans.length);
      spans.forEach(function (sp, i) { sp.style.opacity = i < n ? 1 : 0.42; });
    }
    window.addEventListener('scroll', light, { passive: true });
    light();
  }

  // Contact: magnetic WhatsApp button (desktop). The fill grows from where the cursor enters.
  const magnet = document.querySelector('.btn-magnet');
  if (magnet && fine && !reduce) {
    const label = magnet.querySelector('.btn-label');
    magnet.addEventListener('mousemove', function (ev) {
      const r = magnet.getBoundingClientRect();
      const dx = ev.clientX - (r.left + r.width / 2), dy = ev.clientY - (r.top + r.height / 2);
      magnet.style.transform = 'translate(' + dx * 0.25 + 'px,' + dy * 0.25 + 'px)';
      label.style.transform = 'translate(' + dx * 0.12 + 'px,' + dy * 0.12 + 'px)';
    });
    magnet.addEventListener('mouseenter', function (ev) {
      const r = magnet.getBoundingClientRect();
      magnet.style.setProperty('--mx', (ev.clientX - r.left) + 'px');
      magnet.style.setProperty('--my', (ev.clientY - r.top) + 'px');
    });
    magnet.addEventListener('mouseleave', function () { magnet.style.transform = ''; label.style.transform = ''; });
  }

  // Contact: copy the email address, with visible and spoken confirmation.
  const copyBtn = document.querySelector('.js-copy');
  const copyLabel = copyBtn && copyBtn.querySelector('.btn-copy-label');
  if (copyLabel) {
    const status = document.querySelector('.copy-status');
    let timer = null;
    const copyText = copyLabel.textContent;
    copyBtn.addEventListener('click', function () {
      const value = copyBtn.dataset.copy;
      function done(ok) {
        copyLabel.textContent = ok ? copyBtn.dataset.done : value;
        status.textContent = ok ? copyBtn.dataset.status : '';
        copyBtn.classList.toggle('is-done', ok);
        clearTimeout(timer);
        timer = setTimeout(function () { copyLabel.textContent = copyText; copyBtn.classList.remove('is-done'); status.textContent = ''; }, 2200);
      }
      function fallback() {
        const ta = document.createElement('textarea');
        ta.value = value; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        let ok = false;
        try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
        ta.remove(); copyBtn.focus(); done(ok);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(value).then(function () { done(true); }, fallback);
      } else { fallback(); }
    });
  }

  // Floating WhatsApp button: hidden while another WhatsApp button or the footer is on screen.
  const float = document.querySelector('.wa-float');
  if (float && 'IntersectionObserver' in window) {
    const seen = new Set();
    const io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) seen.add(en.target); else seen.delete(en.target); });
      float.classList.toggle('is-off', seen.size > 0);
    });
    document.querySelectorAll('.btn-wa, .contact-inner, .site-footer').forEach(function (el) { io.observe(el); });
  }

  // Contact: a trail of photographs follows the cursor across the section (desktop only).
  const contact = document.querySelector('.contact[data-trail]');
  if (contact && fine && !reduce) {
    const layer = contact.querySelector('.trail');
    const srcs = contact.dataset.trail.split('|');
    let pool = null, k = 0, lx = null, ly = null;
    contact.addEventListener('mousemove', function (ev) {
      if (ev.target.closest('a, button')) return;
      if (!pool) pool = srcs.map(function (s) { const im = new Image(); im.src = s; im.alt = ''; return im; });
      const r = contact.getBoundingClientRect();
      const x = ev.clientX - r.left, y = ev.clientY - r.top;
      if (lx !== null && Math.hypot(x - lx, y - ly) < 110) return;
      lx = x; ly = y;
      const im = pool[k++ % pool.length].cloneNode();
      im.style.left = x + 'px'; im.style.top = y + 'px';
      im.style.setProperty('--r', (Math.random() * 12 - 6).toFixed(1) + 'deg');
      im.addEventListener('animationend', function () { im.remove(); });
      layer.appendChild(im);
      while (layer.children.length > 8) layer.firstChild.remove();
    });
  }

  // Lightbox for project galleries. Without JavaScript, each photo link opens the large image.
  const box = document.querySelector('.lightbox');
  const shots = Array.from(document.querySelectorAll('.shot[href]'));
  if (box && shots.length && typeof box.showModal === 'function') {
    const img = box.querySelector('img');
    const cap = box.querySelector('figcaption');
    const count = box.querySelector('.lb-count');
    let index = 0, opener = null;
    function show(i) {
      index = (i + shots.length) % shots.length;
      const link = shots[index];
      const thumb = link.querySelector('img'), alt = thumb.alt, shown = index, big = new Image();
      // The gallery photo shows at once; the large one replaces it when it has loaded.
      img.src = thumb.currentSrc || thumb.src; img.alt = alt;
      big.onload = function () { if (box.open && index === shown) img.src = big.src; };
      big.src = link.href;
      cap.textContent = alt;
      count.textContent = (index + 1) + ' / ' + shots.length;
      new Image().src = shots[(index + 1) % shots.length].href;
    }
    shots.forEach(function (link, i) {
      link.addEventListener('click', function (ev) { ev.preventDefault(); opener = link; box.showModal(); show(i); });
    });
    box.querySelector('.lb-prev').addEventListener('click', function () { show(index - 1); });
    box.querySelector('.lb-next').addEventListener('click', function () { show(index + 1); });
    box.querySelector('.lb-close').addEventListener('click', function () { box.close(); });
    box.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowRight') show(index + 1);
      if (ev.key === 'ArrowLeft') show(index - 1);
    });
    box.addEventListener('click', function (ev) { if (ev.target === box || ev.target.tagName === 'FIGURE') box.close(); });
    let sx = null;
    box.addEventListener('touchstart', function (ev) { sx = ev.touches.length === 1 ? ev.touches[0].clientX : null; }, { passive: true });
    box.addEventListener('touchend', function (ev) {
      if (sx === null) return;
      const dx = ev.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
      sx = null;
    });
    box.addEventListener('close', function () { if (box.open) return; img.removeAttribute('src'); if (opener) opener.focus(); });
  }
})();
