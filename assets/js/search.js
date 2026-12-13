/* Client-side search for 오늘의 인사이트.
   - header box: live suggestions from the search index (title, category, description, body)
   - home list: filters the latest list by the ?q= keyword
*/
(function () {
  'use strict';

  var meta = document.querySelector('meta[name="search-url"]');
  var searchUrl = meta ? meta.getAttribute('content') : '/search.json';

  var cache = null;
  var loading = false;

  function normalize(s) {
    return (s || '').toLowerCase().replace(/\s+/g, ' ').trim();
  }

  function load(cb) {
    if (cache) { cb(cache); return; }
    if (loading) { return; }
    loading = true;
    fetch(searchUrl)
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (data) { cache = data || []; loading = false; cb(cache); })
      .catch(function () { cache = []; loading = false; cb(cache); });
  }

  function score(post, q) {
    var title = normalize(post.title);
    var cat = normalize(post.category);
    var desc = normalize(post.description);
    var body = normalize(post.body);
    var s = 0;
    if (title.indexOf(q) > -1) s += 6;
    if (cat.indexOf(q) > -1) s += 3;
    if (desc.indexOf(q) > -1) s += 2;
    if (body.indexOf(q) > -1) s += 1;
    return s;
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c];
    });
  }

  var form = document.querySelector('form.search');
  var input = document.getElementById('site-search');
  var box = document.getElementById('search-results');

  function render(results, q) {
    if (!box) return;
    if (!results.length) {
      box.innerHTML = '<p class="sr-empty">‘' + esc(q) + '’에 맞는 글이 없습니다.</p>';
      box.hidden = false;
      return;
    }
    box.innerHTML = results.slice(0, 8).map(function (p) {
      return '<a href="' + esc(p.url) + '"><span class="sr-cat">' + esc(p.category) + '</span>' + esc(p.title) + '</a>';
    }).join('');
    box.hidden = false;
  }

  if (form && input) {
    input.addEventListener('input', function () {
      var q = normalize(input.value);
      if (q.length < 1) { if (box) box.hidden = true; return; }
      load(function (data) {
        var hits = data.filter(function (p) { return score(p, q) > 0; })
          .sort(function (a, b) { return score(b, q) - score(a, q); });
        render(hits, input.value.trim());
      });
    });

    input.addEventListener('focus', function () {
      if (box && input.value.trim()) box.hidden = false;
    });

    document.addEventListener('click', function (e) {
      if (box && !form.contains(e.target)) box.hidden = true;
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && box) box.hidden = true;
    });
  }

  /* ---- Home list filtering from ?q= ---- */
  var list = document.getElementById('post-list');
  if (list) {
    var params = new URLSearchParams(location.search);
    var raw = params.get('q');
    var q = normalize(raw);
    var status = document.getElementById('search-status');
    var empty = document.getElementById('empty-state');
    var countEl = document.getElementById('post-count');
    var rows = Array.prototype.slice.call(list.querySelectorAll('.post-row'));

    if (q) {
      if (input) input.value = raw;
      var shown = 0;
      rows.forEach(function (row) {
        var haystack = normalize(
          row.getAttribute('data-title') + ' ' + row.getAttribute('data-desc') + ' ' + row.getAttribute('data-category')
        );
        var ok = haystack.indexOf(q) > -1;
        if (ok) { row.removeAttribute('hidden'); shown++; } else { row.setAttribute('hidden', ''); }
      });
      if (countEl) countEl.textContent = shown;
      if (empty) empty.hidden = shown !== 0;
      if (status) { status.textContent = '‘' + raw + '’ 검색 결과 ' + shown + '편'; status.hidden = false; }
    }
  }
})();
