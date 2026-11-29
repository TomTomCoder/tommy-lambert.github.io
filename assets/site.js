(function () {
  var root = document.documentElement;
  root.classList.add('js');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  // Language: first visit follows the browser language, then the visitor's choice wins.
  var here = root.lang.slice(0, 2);
  var saved = store.get('lang');
  if (!saved && (navigator.language || '').slice(0, 2) === 'fr' && here === 'en') {
    store.set('lang', 'fr');
    location.replace(root.dataset.frUrl);
    return;
  }
  document.querySelectorAll('.lang a').forEach(function (a) {
    a.addEventListener('click', function () { store.set('lang', a.getAttribute('hreflang').slice(0, 2)); });
  });

  // Theme toggle (light / dark), same pattern as the reference site.
  var t = store.get('theme');
  if (t === 'light' || t === 'dark') root.dataset.theme = t;
  var btn = document.querySelector('.theme');
  if (btn) btn.addEventListener('click', function () {
    var dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
    store.set('theme', root.dataset.theme);
  });

  // Reveal on scroll + count-up numbers.
  function count(el) {
    var to = parseFloat(el.dataset.count), pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
    if (reduce) { el.textContent = pre + to + suf; return; }
    var t0 = performance.now(), d = 1400;
    (function step(now) {
      var k = Math.min(1, (now - t0) / d), e = 1 - Math.pow(1 - k, 4);
      el.textContent = pre + Math.round(to * e) + suf;
      if (k < 1) requestAnimationFrame(step);
    })(t0);
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('in');
      en.target.querySelectorAll('[data-count]').forEach(count);
      io.unobserve(en.target);
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });

  // Scripted tour: tabs auto-advance, can be paused or picked manually.
  var tour = document.querySelector('[data-tour]');
  if (tour) {
    var tabs = [].slice.call(tour.querySelectorAll('[data-tab]'));
    var scenes = [].slice.call(tour.querySelectorAll('.scene'));
    var texts = [].slice.call(tour.querySelectorAll('[data-text]'));
    var bar = tour.querySelector('.progress i');
    var pause = tour.querySelector('[data-pause]');
    var n = tour.querySelector('.n');
    var DUR = 6500, idx = 0, timer = 0, playing = !reduce, visible = false;
    var show = function (i) {
      idx = (i + tabs.length) % tabs.length;
      tabs.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === idx)); });
      scenes.forEach(function (s, j) { s.classList.toggle('on', j === idx); });
      texts.forEach(function (x, j) { x.hidden = j !== idx; });
      if (n) n.textContent = (idx + 1) + ' / ' + tabs.length;
      bar.classList.remove('run'); void bar.offsetWidth;
      if (playing && visible) { bar.style.setProperty('--dur', DUR + 'ms'); bar.classList.add('run'); }
      clearTimeout(timer);
      if (playing && visible) timer = setTimeout(function () { show(idx + 1); }, DUR);
    };
    tabs.forEach(function (b, j) { b.addEventListener('click', function () { show(j); }); });
    if (pause) pause.addEventListener('click', function () {
      playing = !playing;
      pause.textContent = playing ? pause.dataset.on : pause.dataset.off;
      pause.setAttribute('aria-pressed', String(!playing));
      show(idx);
    });
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; show(idx); }, { threshold: 0.35 }).observe(tour);
    show(0);
  }

  // 3D tilt + glow on project tiles.
  if (!reduce && matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.tile').forEach(function (el) {
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        el.style.transform = 'rotateY(' + ((x - .5) * 12) + 'deg) rotateX(' + ((.5 - y) * 12) + 'deg) translateZ(8px)';
        el.style.setProperty('--mx', (x * 100) + '%'); el.style.setProperty('--my', (y * 100) + '%');
      });
      el.addEventListener('pointerleave', function () { el.style.transform = ''; });
    });
  }
})();
