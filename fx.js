/* fx.js — interactions for gpu-rank-10-6-1215
 * 1 page transitions  2 shared-element detail overlay  3 pinned scroll storytelling (#s2)
 * 4 pinned horizontal scroll for #scmp cards (desktop) 5 magnetic CTA
 * 6 desktop custom cursor  7 3D tilt + sheen price cards  8 confetti on completing all 10 GPUs
 */
(function () {
  'use strict';
  const doc = document;
  const root = doc.documentElement;
  const reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const fine = (navigator.maxTouchPoints === 0) && window.innerWidth >= 901;
  const LANG = window.LANG || root.lang || 'ko';

  const LABELS = {
    ko: { close: '닫기', detail: 'GPU 상세', visited: '10개 중 {n}개 확인', done: '모두 확인했습니다!', hint: '카드를 눌러 상세 보기' },
    en: { close: 'Close', detail: 'GPU detail', visited: '{n} of 10 viewed', done: 'All ten viewed!', hint: 'Click a card for detail' },
    zh: { close: '关闭', detail: 'GPU 详情', visited: '已查看 {n}/10', done: '已看完十款！', hint: '点击卡片查看详情' },
    ja: { close: '閉じる', detail: 'GPU 詳細', visited: '{n}/10 を閲覧', done: '10 製品すべて確認！', hint: 'カードをクリックで詳細' }
  };
  const T = LABELS[LANG] || LABELS.en;

  /* ---------------- 1. page transitions ---------------- */
  function initPageTransition() {
    const body = doc.body;
    if (!body) return;
    if (!reduce) {
      body.classList.add('fx-entering');
      body.addEventListener('animationend', () => body.classList.remove('fx-entering'), { once: true });
    }
    doc.addEventListener('click', (e) => {
      if (reduce) return;
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      if (a.target === '_blank' || a.hasAttribute('download')) return;
      const href = a.getAttribute('href');
      if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin) return;
      if (url.pathname === location.pathname && url.search === location.search) return;
      e.preventDefault();
      root.classList.add('fx-leaving');
      setTimeout(() => { location.href = a.href; }, 300);
    });
  }

  /* ---------------- 2. shared-element detail overlay ---------------- */
  let visited = null;
  let detailEl = null;
  let detailState = null;

  function isComplete() {
    return visited && visited.size >= 10;
  }

  function buildDetail() {
    detailEl = doc.createElement('div');
    detailEl.id = 'fx-detail';
    detailEl.className = 'fx-detail';
    detailEl.setAttribute('aria-hidden', 'true');
    detailEl.innerHTML =
      '<div class="fx-detail-bg" data-close></div>' +
      '<div class="fx-detail-panel" role="dialog" aria-modal="true">' +
        '<button class="fx-detail-close" type="button" data-close aria-label="' + T.close + '">×</button>' +
        '<div class="fx-detail-media"><img alt=""></div>' +
        '<div class="fx-detail-info">' +
          '<span class="fx-detail-kicker">' + T.detail + '</span>' +
          '<h3 class="fx-detail-name"></h3>' +
          '<dl class="fx-detail-specs"></dl>' +
          '<p class="fx-detail-count"></p>' +
        '</div>' +
      '</div>';
    doc.body.appendChild(detailEl);
    detailEl.addEventListener('click', (e) => {
      if (e.target.closest('[data-close]')) closeDetail();
    });
    doc.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && detailState) closeDetail();
    });
    window.addEventListener('popstate', () => { if (detailState) closeDetail(true); });
  }

  function getScmpData() {
    const sec = doc.getElementById('scmp');
    if (!sec) return null;
    const table = sec.querySelector('table');
    if (!table) return null;
    const heads = [...table.querySelectorAll('thead th')].map(th => th.textContent.trim());
    const rows = [...table.querySelectorAll('tbody tr')];
    return { heads, rows };
  }

  function openDetail(fig) {
    if (!detailEl) buildDetail();
    const img = fig.querySelector('img');
    if (!img) return;
    const idx = [...fig.parentElement.children].indexOf(fig);
    const data = getScmpData();
    if (!data || !data.rows[idx]) return;
    const cells = [...data.rows[idx].querySelectorAll('td')].map(td => td.textContent.trim());
    const rank = cells[0] || String(idx + 1);
    const name = cells[1] || '';

    detailEl.querySelector('.fx-detail-media img').src = img.currentSrc || img.src;
    detailEl.querySelector('.fx-detail-media img').alt = img.alt || name;
    detailEl.querySelector('.fx-detail-name').textContent = '#' + rank + ' · ' + name;
    const dl = detailEl.querySelector('.fx-detail-specs');
    dl.innerHTML = '';
    for (let i = 2; i < Math.min(cells.length, data.heads.length); i++) {
      const dt = doc.createElement('dt'); dt.textContent = data.heads[i];
      const dd = doc.createElement('dd'); dd.textContent = cells[i];
      dl.appendChild(dt); dl.appendChild(dd);
    }
    visited.add(rank);
    try { sessionStorage.setItem('fx-gpu-visited', JSON.stringify([...visited])); } catch (e) {}
    detailEl.querySelector('.fx-detail-count').textContent = T.visited.replace('{n}', visited.size);

    const panel = detailEl.querySelector('.fx-detail-panel');
    const targetImg = detailEl.querySelector('.fx-detail-media img');
    const from = img.getBoundingClientRect();

    detailEl.classList.add('open');
    detailEl.setAttribute('aria-hidden', 'false');
    doc.body.classList.add('fx-detail-open');
    detailEl.scrollTop = 0;

    const clone = doc.createElement('img');
    clone.src = targetImg.currentSrc || targetImg.src;
    clone.alt = '';
    clone.className = 'fx-flip-clone';
    const r0 = from;
    clone.style.cssText = `position:fixed;left:${r0.left}px;top:${r0.top}px;width:${r0.width}px;height:${r0.height}px;object-fit:cover;z-index:10001;border-radius:10px;pointer-events:none;transform-origin:0 0;`;

    targetImg.style.visibility = 'hidden';
    panel.classList.add('fx-panel-anim');
    doc.body.appendChild(clone);

    requestAnimationFrame(() => {
      const r1 = targetImg.getBoundingClientRect();
      clone.animate(
        [
          { left: r0.left + 'px', top: r0.top + 'px', width: r0.width + 'px', height: r0.height + 'px', borderRadius: '10px' },
          { left: r1.left + 'px', top: r1.top + 'px', width: r1.width + 'px', height: r1.height + 'px', borderRadius: '4px' }
        ],
        { duration: reduce ? 1 : 520, easing: 'cubic-bezier(.2,.85,.25,1)', fill: 'forwards' }
      ).onfinish = () => {
        clone.remove();
        targetImg.style.visibility = 'visible';
        panel.classList.remove('fx-panel-anim');
      };
      if (reduce) { clone.remove(); targetImg.style.visibility = 'visible'; panel.classList.remove('fx-panel-anim'); }
    });

    detailState = { fig, img, targetImg, rank };
    try { history.pushState({ fxDetail: rank }, '', '#gpu-' + rank); } catch (e) {}

    if (visited.size >= 10) {
      let fired = false;
      try { fired = sessionStorage.getItem('fx-confetti-done') === '1'; } catch (e) {}
      if (!fired) {
        try { sessionStorage.setItem('fx-confetti-done', '1'); } catch (e) {}
        setTimeout(fireConfetti, 420);
      }
    }
  }

  function closeDetail(fromHistory) {
    if (!detailState || !detailEl) return;
    const { img, targetImg } = detailState;
    detailState = null;
    const r0 = targetImg.getBoundingClientRect();
    const r1 = img.getBoundingClientRect();
    const clone = doc.createElement('img');
    clone.src = targetImg.currentSrc || targetImg.src;
    clone.alt = '';
    clone.className = 'fx-flip-clone';
    clone.style.cssText = `position:fixed;left:${r0.left}px;top:${r0.top}px;width:${r0.width}px;height:${r0.height}px;object-fit:cover;z-index:10001;border-radius:4px;pointer-events:none;`;
    targetImg.style.visibility = 'hidden';
    detailEl.querySelector('.fx-detail-panel').classList.add('fx-panel-anim');
    doc.body.appendChild(clone);
    const finish = () => {
      clone.remove();
      detailEl.classList.remove('open');
      detailEl.setAttribute('aria-hidden', 'true');
      doc.body.classList.remove('fx-detail-open');
      targetImg.style.visibility = '';
      detailEl.querySelector('.fx-detail-panel').classList.remove('fx-panel-anim');
    };
    if (reduce) { finish(); }
    else {
      clone.animate(
        [
          { left: r0.left + 'px', top: r0.top + 'px', width: r0.width + 'px', height: r0.height + 'px' },
          { left: r1.left + 'px', top: r1.top + 'px', width: r1.width + 'px', height: r1.height + 'px' }
        ],
        { duration: 380, easing: 'cubic-bezier(.2,.85,.25,1)', fill: 'forwards' }
      ).onfinish = finish;
    }
    if (!fromHistory) {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    }
  }

  function initSharedElement() {
    visited = new Set();
    try { const v = JSON.parse(sessionStorage.getItem('fx-gpu-visited') || '[]'); if (Array.isArray(v)) visited = new Set(v); } catch (e) {}
    const figs = [...doc.querySelectorAll('#scmp .cmpgrid figure')];
    figs.forEach((fig) => {
      fig.setAttribute('tabindex', '0');
      fig.setAttribute('role', 'button');
      fig.setAttribute('aria-label', T.hint);
      fig.addEventListener('click', () => openDetail(fig));
      fig.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openDetail(fig); } });
    });
    const sec = doc.getElementById('scmp');
    if (sec && !sec.querySelector('.fx-cmp-hint')) {
      const hint = doc.createElement('p');
      hint.className = 'small fx-cmp-hint';
      hint.textContent = T.hint;
      const grid = sec.querySelector('.cmpgrid');
      if (grid) grid.parentElement.insertBefore(hint, grid);
    }
    // deep link #gpu-N
    const m = location.hash.match(/^#gpu-(\d+)$/);
    if (m) {
      const fig = figs.find(f => {
        const b = f.querySelector('figcaption b');
        return b && b.textContent.trim().replace('#', '') === m[1];
      });
      if (fig) setTimeout(() => openDetail(fig), 300);
    }
  }

  /* ---------------- 3. pinned scroll storytelling (#s2 criteria) ---------------- */
  function initStory() {
    const sec = doc.getElementById('s2');
    if (!sec) return;
    const ul = sec.querySelector('ul');
    if (!ul) return;
    const items = [...ul.querySelectorAll('li')].map(li => {
      const txt = li.textContent.trim();
      const parts = txt.split(/\s+—\s+/);
      const head = parts.shift() || '';
      const m = head.match(/^(\d+)\s*(.*)$/);
      return { num: m ? m[1] : '', title: m ? m[2] : head, desc: parts.join(' — ') };
    });
    if (items.length < 2) return;

    let built = false, story = null, panes = [], dots = [], numEl = null, onScroll = null, onResize = null;

    function build() {
      if (built) return;
      built = true;
      sec.classList.add('fx-story-active');
      story = doc.createElement('div');
      story.className = 'fx-story';
      const sticky = doc.createElement('div');
      sticky.className = 'fx-story-sticky';
      numEl = doc.createElement('div');
      numEl.className = 'fx-story-count';
      const wrapP = doc.createElement('div');
      wrapP.className = 'fx-story-panes';
      items.forEach((it, i) => {
        const p = doc.createElement('article');
        p.className = 'fx-pane' + (i === 0 ? ' on' : '');
        p.innerHTML = '<span class="fx-pane-num">' + (it.num || ('0' + (i + 1))) + '</span>' +
          '<h3>' + escapeHtml(it.title) + '</h3><p>' + escapeHtml(it.desc) + '</p>';
        wrapP.appendChild(p);
        panes.push(p);
      });
      const dotWrap = doc.createElement('div');
      dotWrap.className = 'fx-story-dots';
      items.forEach((it, i) => {
        const b = doc.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', 'step ' + (i + 1));
        if (i === 0) b.classList.add('on');
        dotWrap.appendChild(b);
        dots.push(b);
      });
      sticky.appendChild(numEl);
      sticky.appendChild(wrapP);
      sticky.appendChild(dotWrap);
      story.appendChild(sticky);
      ul.parentElement.insertBefore(story, ul.nextSibling);
      ul.style.display = 'none';
      let active = -1;
      const setActive = (i) => {
        if (i === active) return;
        active = i;
        panes.forEach((p, k) => p.classList.toggle('on', k === i));
        dots.forEach((d, k) => d.classList.toggle('on', k === i));
        numEl.textContent = (items[i].num || String(i + 1).padStart(2, '0')) + ' / ' + String(items.length).padStart(2, '0');
      };
      setActive(0);
      story._setActive = setActive;
      const applySize = () => {
        const vh = window.innerHeight;
        story.style.height = (vh * (items.length + 0.6)) + 'px';
      };
      applySize();
      onScroll = () => {
        if (!story || !story.isConnected || getComputedStyle(story).display === 'none') return;
        const r = story.getBoundingClientRect();
        const total = story.offsetHeight - window.innerHeight;
        if (total <= 0) return;
        const p = Math.min(1, Math.max(0, -r.top / total));
        const idx = Math.min(items.length - 1, Math.floor(p * items.length * 0.999));
        story._setActive(idx);
      };
      onResize = () => { applySize(); onScroll && onScroll(); };
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', onResize);
      onScroll();
    }

    function destroy() {
      if (!built) return;
      built = false;
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onResize);
      if (story) story.remove();
      story = null; panes = []; dots = []; numEl = null;
      sec.classList.remove('fx-story-active');
      ul.style.display = '';
    }

    const mq = window.matchMedia('(min-width: 768px)');
    const sync = () => {
      if (reduce) return;
      if (mq.matches) build(); else destroy();
    };
    sync();
    if (mq.addEventListener) mq.addEventListener('change', sync);
  }

  function escapeHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  /* ---------------- 4. pinned horizontal scroll (#scmp cards, desktop) ---------------- */
  function initHorizontal() {
    const sec = doc.getElementById('scmp');
    if (!sec) return;
    const grid = sec.querySelector('.cmpgrid');
    if (!grid || reduce) return;
    const figs = [...grid.querySelectorAll('figure')];
    if (!figs.length) return;

    let pin = null, sticky = null, track = null, onScroll = null, onResize = null, active = false, io = null;

    function build() {
      if (active) return;
      active = true;
      pin = doc.createElement('div');
      pin.className = 'fx-hpin';
      sticky = doc.createElement('div');
      sticky.className = 'fx-hsticky';
      track = doc.createElement('div');
      track.className = 'fx-htrack';
      figs.forEach(f => track.appendChild(f));
      sticky.appendChild(track);
      pin.appendChild(sticky);
      grid.parentElement.insertBefore(pin, grid);
      grid.style.display = 'none';
      // heading hint
      let lbl = sec.querySelector('.fx-hscroll-label');
      if (!lbl) {
        lbl = doc.createElement('div');
        lbl.className = 'fx-hscroll-label';
        lbl.setAttribute('aria-hidden', 'true');
        lbl.textContent = '← ' + (LANG === 'ko' ? '스크롤하면 옆으로' : LANG === 'zh' ? '滚动查看' : LANG === 'ja' ? 'スクロールで横へ' : 'scroll to pan') + ' →';
        pin.insertBefore(lbl, sticky);
      }
      io = new IntersectionObserver((es) => {
        es.forEach(en => pin.classList.toggle('fx-inview', en.isIntersecting));
      }, { threshold: 0.02 });
      io.observe(pin);
      const measure = () => {
        const maxX = Math.max(0, track.scrollWidth - window.innerWidth);
        pin.style.height = (window.innerHeight + maxX) + 'px';
        return maxX;
      };
      measure();
      onScroll = () => {
        if (!pin || !pin.isConnected) return;
        const maxX = Math.max(0, track.scrollWidth - window.innerWidth);
        const r = pin.getBoundingClientRect();
        const total = pin.offsetHeight - window.innerHeight;
        const p = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 0;
        track.style.transform = 'translate3d(' + (-p * maxX) + 'px,0,0)';
      };
      onResize = () => { measure(); onScroll(); };
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', onResize);
      onScroll();
    }

    function destroy() {
      if (!active) return;
      active = false;
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onResize);
      if (io) { io.disconnect(); io = null; }
      if (pin) {
        const parent = pin.parentElement;
        figs.forEach(f => grid.appendChild(f));
        grid.style.display = '';
        pin.remove();
        if (parent) { /* noop */ }
      }
      pin = sticky = track = null;
    }

    const mq = window.matchMedia('(min-width: 901px)');
    const sync = () => { if (mq.matches) build(); else destroy(); };
    sync();
    if (mq.addEventListener) mq.addEventListener('change', sync);
  }

  /* ---------------- 5. magnetic CTA (max 10px) ---------------- */
  function initMagnetic() {
    if (!fine || reduce) return;
    const ctas = [...doc.querySelectorAll('.fx-cta')];
    if (!ctas.length) return;
    const R = 150;
    window.addEventListener('mousemove', (e) => {
      ctas.forEach((cta) => {
        const r = cta.getBoundingClientRect();
        const mx = r.left + r.width / 2, my = r.top + r.height / 2;
        const dx = e.clientX - mx, dy = e.clientY - my;
        const dist = Math.hypot(dx, dy);
        const reach = R + Math.max(r.width, r.height) / 2;
        if (dist < reach && dist > 0.01) {
          const pull = Math.min(1, Math.max(0, 1 - dist / reach));
          const k = (pull * 10) / dist;
          cta.style.transform = `translate(${(dx * k).toFixed(2)}px, ${(dy * k).toFixed(2)}px)`;
        } else if (cta.style.transform) {
          cta.style.transform = '';
        }
      });
    }, { passive: true });
  }

  /* ---------------- 6. custom desktop cursor ---------------- */
  function initCursor() {
    if (!fine || reduce || window.innerWidth < 901) return;
    if (doc.getElementById('fx-cursor')) return;
    const dot = doc.createElement('div');
    dot.id = 'fx-cursor';
    dot.innerHTML = '<span></span>';
    dot.style.transform = 'translate3d(-100px,-100px,0) translate(-50%,-50%)';
    doc.body.appendChild(dot);
    root.classList.add('fx-has-cursor');
    window.addEventListener('mousemove', (e) => {
      dot.style.transform = `translate3d(${e.clientX}px, ${e.clientY}px, 0) translate(-50%, -50%)`;
    }, { passive: true });
    const interactive = 'a, button, .fx-cta, .fx-price-card, .cmpgrid figure, .fx-detail-close';
    document.addEventListener('mouseover', (e) => {
      if (e.target.closest && e.target.closest(interactive)) dot.classList.add('big');
    });
    document.addEventListener('mouseout', (e) => {
      if (e.target.closest && e.target.closest(interactive) && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest(interactive))) dot.classList.remove('big');
    });
    document.addEventListener('mousedown', () => dot.classList.add('down'));
    document.addEventListener('mouseup', () => dot.classList.remove('down'));
  }

  /* ---------------- 7. 3D tilt + sheen on price cards ---------------- */
  function initTilt() {
    if (!fine || reduce) return;
    const cards = [...doc.querySelectorAll('.fx-price-card')];
    cards.forEach((card) => {
      const inner = card.querySelector('.fx-tilt');
      if (!inner) return;
      let raf = null;
      function move(e) {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width;
        const py = (e.clientY - r.top) / r.height;
        const rx = (0.5 - py) * 20; // ±10deg
        const ry = (px - 0.5) * 20;
        inner.style.setProperty('--rx', rx.toFixed(2) + 'deg');
        inner.style.setProperty('--ry', ry.toFixed(2) + 'deg');
        inner.style.setProperty('--mx', (px * 100).toFixed(1) + '%');
        inner.style.setProperty('--my', (py * 100).toFixed(1) + '%');
        card.classList.add('tilting');
      }
      card.addEventListener('mousemove', move);
      card.addEventListener('mouseleave', () => {
        inner.style.setProperty('--rx', '0deg');
        inner.style.setProperty('--ry', '0deg');
        card.classList.remove('tilting');
      });
    });
  }

  /* ---------------- 8. confetti (2s from top) ---------------- */
  function fireConfetti() {
    if (reduce) return;
    const existing = doc.getElementById('fx-confetti');
    if (existing) existing.remove();
    const cv = doc.createElement('canvas');
    cv.id = 'fx-confetti';
    cv.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:10002;';
    doc.body.appendChild(cv);
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    const W = window.innerWidth, H = window.innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    const ctx = cv.getContext('2d');
    ctx.scale(dpr, dpr);
    const colors = ['#e8b25c', '#f7d89b', '#a897f3', '#ffffff', '#ff7aa8', '#5fe0c8'];
    const parts = [];
    const N = 160;
    for (let i = 0; i < N; i++) {
      parts.push({
        x: Math.random() * W,
        y: -20 - Math.random() * 120,
        vx: (Math.random() - 0.5) * 2.6,
        vy: 1.5 + Math.random() * 4.2,
        w: 6 + Math.random() * 7,
        h: 3 + Math.random() * 5,
        rot: Math.random() * Math.PI,
        vr: (Math.random() - 0.5) * 0.22,
        sway: 0.6 + Math.random() * 1.6,
        phase: Math.random() * 6.28,
        color: colors[i % colors.length],
        shape: Math.random() < 0.25 ? 'circle' : 'rect'
      });
    }
    const start = performance.now();
    const DUR = 2000;
    function frame(now) {
      const t = now - start;
      ctx.clearRect(0, 0, W, H);
      if (t > DUR) { cv.remove(); return; }
      ctx.globalAlpha = t > DUR - 400 ? Math.max(0, (DUR - t) / 400) : 1;
      for (const p of parts) {
        p.vy += 0.075; p.vx *= 0.995;
        p.x += p.vx + Math.sin(p.phase + t * 0.004) * p.sway * 0.6;
        p.y += p.vy;
        p.rot += p.vr;
        if (p.y > H + 30) continue;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        if (p.shape === 'circle') { ctx.beginPath(); ctx.arc(0, 0, p.w / 2, 0, 6.283); ctx.fill(); }
        else { ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); }
        ctx.restore();
      }
      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
    window.fxConfetti = fireConfetti;
  }

  /* ---------------- read progress ---------------- */
  function initProgress() {
    const bar = doc.createElement('div');
    bar.className = 'read-progress';
    bar.setAttribute('aria-hidden', 'true');
    doc.body.appendChild(bar);
    const update = () => {
      const h = doc.documentElement.scrollHeight - window.innerHeight;
      const p = h > 0 ? Math.min(1, Math.max(0, window.scrollY / h)) : 0;
      bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    };
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------------- boot ---------------- */
  function boot() {
    initPageTransition();
    initSharedElement();
    initStory();
    initHorizontal();
    initMagnetic();
    initCursor();
    initTilt();
    initProgress();
    window.fxConfetti = fireConfetti;
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
