/* 贵州医科大学入学指南 · 全局交互 */
(function () {
  'use strict';

  /* 移动端菜单 */
  var navToggle = document.getElementById('navToggle');
  var navLinks = document.getElementById('navLinks');
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', function () {
      navLinks.classList.toggle('open');
    });
    navLinks.addEventListener('click', function (e) {
      if (e.target.closest('a')) navLinks.classList.remove('open');
    });
  }

  /* 回到顶部 */
  var toTop = document.getElementById('toTop');
  if (toTop) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 480) toTop.classList.add('show');
      else toTop.classList.remove('show');
    }, { passive: true });
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* 滚动显现动画 */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('show');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('show'); });
  }

  /* 标签页切换 */
  document.querySelectorAll('[data-tab-group]').forEach(function (group) {
    var btns = group.querySelectorAll('.tab-btn');
    btns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var name = btn.getAttribute('data-tab');
        btns.forEach(function (b) { b.classList.remove('active'); });
        btn.classList.add('active');
        var panels = document.querySelectorAll('[data-tab-panel="' + name + '"]');
        panels.forEach(function (p) {
          var g = p.getAttribute('data-tab-group');
          if (g === group.getAttribute('data-tab-group')) p.classList.remove('active');
        });
        panels.forEach(function (p) {
          if (p.getAttribute('data-tab-group') === group.getAttribute('data-tab-group')) p.classList.add('active');
        });
      });
    });
  });


  /* 根据URL锚点自动切换对应标签页（如 prepare.html#docs） */
  function activateTabFromHash() {
    var hash = window.location.hash;
    if (!hash) return;
    var panel = document.querySelector('[data-tab-panel="' + hash.slice(1) + '"]');
    if (!panel) return;
    var group = panel.getAttribute('data-tab-group');
    var name = panel.getAttribute('data-tab-panel');
    document.querySelectorAll('[data-tab-group="' + group + '"] .tab-btn').forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-tab') === name);
    });
    document.querySelectorAll('[data-tab-group="' + group + '"] .tab-panel').forEach(function (p) {
      p.classList.toggle('active', p === panel);
    });
  }
  window.addEventListener('hashchange', activateTabFromHash);
  activateTabFromHash();

  /* FAQ 渲染与检索（依赖 faq-data.js 中的 FAQ_DATA） */
  function initFaq() {
    var wrap = document.getElementById('faqWrap');
    if (!wrap || typeof FAQ_DATA === 'undefined') return;

    var cats = ['全部'];
    FAQ_DATA.forEach(function (item) {
      if (cats.indexOf(item.cat) === -1) cats.push(item.cat);
    });

    var catBar = document.getElementById('faqCats');
    cats.forEach(function (c, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'faq-cat' + (i === 0 ? ' active' : '');
      b.textContent = c;
      b.setAttribute('data-cat', c);
      catBar.appendChild(b);
    });

    var countEl = document.getElementById('faqCount');
    var emptyEl = document.getElementById('faqEmpty');
    var searchInput = document.getElementById('faqSearch');
    var state = { cat: '全部', kw: '' };

    function render() {
      var list = FAQ_DATA.filter(function (item) {
        var okCat = state.cat === '全部' || item.cat === state.cat;
        var kw = state.kw.trim().toLowerCase();
        var okKw = !kw || (item.q + item.a).toLowerCase().indexOf(kw) !== -1;
        return okCat && okKw;
      });
      wrap.innerHTML = '';
      if (countEl) countEl.innerHTML = '共找到 <b>' + list.length + '</b> 条问答';
      if (!list.length) {
        if (emptyEl) emptyEl.classList.add('show');
        return;
      }
      if (emptyEl) emptyEl.classList.remove('show');
      list.forEach(function (item, i) {
        var el = document.createElement('div');
        el.className = 'faq-item';
        el.innerHTML =
          '<button type="button" class="faq-q" aria-expanded="false">' +
          '<span class="q-mark">问</span>' +
          '<span class="q-text"></span>' +
          '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>' +
          '</button>' +
          '<div class="faq-a"><div class="inner"></div></div>';
        el.querySelector('.q-text').textContent = item.q;
        el.querySelector('.inner').textContent = item.a;
        var qBtn = el.querySelector('.faq-q');
        var ans = el.querySelector('.faq-a');
        qBtn.addEventListener('click', function () {
          var isOpen = el.classList.contains('open');
          wrap.querySelectorAll('.faq-item.open').forEach(function (o) {
            o.classList.remove('open');
            o.querySelector('.faq-a').style.maxHeight = null;
            o.querySelector('.faq-q').setAttribute('aria-expanded', 'false');
          });
          if (!isOpen) {
            el.classList.add('open');
            ans.style.maxHeight = ans.scrollHeight + 'px';
            qBtn.setAttribute('aria-expanded', 'true');
          }
        });
        wrap.appendChild(el);
      });
    }

    catBar.addEventListener('click', function (e) {
      var b = e.target.closest('.faq-cat');
      if (!b) return;
      catBar.querySelectorAll('.faq-cat').forEach(function (x) { x.classList.remove('active'); });
      b.classList.add('active');
      state.cat = b.getAttribute('data-cat');
      render();
    });

    if (searchInput) {
      var timer = null;
      searchInput.addEventListener('input', function () {
        clearTimeout(timer);
        timer = setTimeout(function () {
          state.kw = searchInput.value;
          render();
        }, 160);
      });
    }
    render();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initFaq);
  } else {
    initFaq();
  }
})();
