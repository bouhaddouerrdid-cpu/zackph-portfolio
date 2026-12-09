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
    let x = 0, y = 0, cx = 0, cy = 0, raf = null;
    function loop() {
      cx += (x - cx) * 0.14; cy += (y - cy) * 0.14;
      preview.style.transform = 'translate3d(' + (cx - preview.offsetWidth / 2) + 'px,' + (cy - preview.offsetHeight / 2) + 'px,0)';
      raf = requestAnimationFrame(loop);
    }
    document.querySelectorAll('.index-row a').forEach(function (a) {
      const im = new Image(); im.src = a.dataset.preview;
      a.addEventListener('mouseenter', function (ev) {
        pimg.src = a.dataset.preview;
        if (!preview.classList.contains('is-on')) { cx = x = ev.clientX; cy = y = ev.clientY; }
        preview.classList.add('is-on');
        if (!raf) loop();
      });
      a.addEventListener('mouseleave', function () { preview.classList.remove('is-on'); });
    });
    window.addEventListener('mousemove', function (ev) { x = ev.clientX; y = ev.clientY; }, { passive: true });
  }

  // Frames: vertical scroll moves the strip sideways on large screens.
  const frames = document.querySelector('.frames');
  if (frames && fine && !reduce) {
    const track = frames.querySelector('.frames-track');
    frames.classList.add('is-pinned');
    function size() {
      const dist = track.scrollWidth - window.innerWidth;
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
      spans.forEach(function (sp, i) { sp.style.opacity = i < n ? 1 : 0.18; });
    }
    window.addEventListener('scroll', light, { passive: true });
    light();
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
      const alt = link.querySelector('img').alt;
      img.src = link.href; img.alt = alt; cap.textContent = alt;
      count.textContent = (index + 1) + ' / ' + shots.length;
      new Image().src = shots[(index + 1) % shots.length].href;
    }
    shots.forEach(function (link, i) {
      link.addEventListener('click', function (ev) { ev.preventDefault(); opener = link; show(i); box.showModal(); });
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
    box.addEventListener('touchstart', function (ev) { sx = ev.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (ev) {
      if (sx === null) return;
      const dx = ev.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
      sx = null;
    });
    box.addEventListener('close', function () { img.removeAttribute('src'); if (opener) opener.focus(); });
  }
})();
