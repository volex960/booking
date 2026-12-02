/* ==========================================================================
   صالون لوميير — منطق اللوحات (جلسة، تنقل، إضافة موعد، بحث)
   JavaScript خالص، بدون أي مكتبة خارجية.
   ========================================================================== */
(function () {
  'use strict';

  var KEY = 'lumiere-demo-session';
  var DEMO_USERS = {
    admin:  { email: 'admin@demo.com',  name: 'نور الشاذلي', role: 'مديرة الصالون', kind: 'admin' },
    client: { email: 'client@demo.com', name: 'ياسمين عبد الرحمن', role: 'عميلة — عضوية ١٠٤٢', kind: 'client' }
  };

  function getSession() {
    try { return JSON.parse(sessionStorage.getItem(KEY) || 'null'); } catch (e) { return null; }
  }
  function setSession(u) { sessionStorage.setItem(KEY, JSON.stringify(u)); }

  /* ---------- زر الدخول في صفحة الديمو ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-login]'), function (btn) {
    btn.addEventListener('click', function () {
      var who = btn.getAttribute('data-login');
      var u = DEMO_USERS[who];
      if (!u) return;
      setSession({ email: u.email, name: u.name, role: u.role, kind: u.kind, at: Date.now() });
      window.location.href = (who === 'admin' ? '../admin/index.html' : '../portal/index.html') + '?anim=off';
    });
  });

  var root = document.querySelector('[data-app]');
  if (!root) return;

  /* ---------- حماية الصفحة ---------- */
  var want = root.getAttribute('data-app');
  var session = getSession();
  if (!session || session.kind !== want) {
    window.location.replace('../demo/index.html');
    return;
  }

  /* ---------- تعبئة بيانات المستخدم ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-user-name]'), function (el) {
    el.textContent = session.name;
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-user-role]'), function (el) {
    el.textContent = session.role;
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-user-initial]'), function (el) {
    el.textContent = session.name.trim().charAt(0);
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-user-email]'), function (el) {
    el.textContent = session.email;
  });

  /* ---------- خروج ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-logout]'), function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      sessionStorage.removeItem(KEY);
      window.location.href = '../demo/index.html';
    });
  });

  /* ---------- قائمة الموبايل ---------- */
  var burger = document.querySelector('[data-burger]');
  if (burger) {
    burger.addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  }

  /* ---------- تبديل الأقسام ---------- */
  var links = document.querySelectorAll('[data-view]');
  var panels = document.querySelectorAll('[data-panel]');
  function show(name) {
    Array.prototype.forEach.call(panels, function (p) { p.hidden = p.getAttribute('data-panel') !== name; });
    Array.prototype.forEach.call(links, function (a) {
      a.classList.toggle('is-on', a.getAttribute('data-view') === name);
    });
    document.body.classList.remove('nav-open');
    window.scrollTo({ top: 0, behavior: 'auto' });
  }
  Array.prototype.forEach.call(links, function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var name = a.getAttribute('data-view');
      if (name) { show(name); if (history.replaceState) history.replaceState(null, '', '#' + name); }
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-goto]'), function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      show(a.getAttribute('data-goto'));
    });
  });
  var hash = (window.location.hash || '').replace('#', '');
  if (hash) show(hash);

  /* ---------- نافذة إضافة موعد ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-open-modal]'), function (btn) {
    btn.addEventListener('click', function () {
      var m = document.getElementById(btn.getAttribute('data-open-modal'));
      if (m) m.classList.add('is-open');
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-close-modal]'), function (btn) {
    btn.addEventListener('click', function () {
      var m = btn.closest('.modal');
      if (m) m.classList.remove('is-open');
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('.modal'), function (m) {
    m.addEventListener('click', function (e) { if (e.target === m) m.classList.remove('is-open'); });
  });

  /* ---------- إضافة موعد إلى الجدول ---------- */
  var addForm = document.querySelector('[data-add-booking]');
  if (addForm) {
    addForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!addForm.checkValidity()) { addForm.reportValidity(); return; }
      var f = addForm.elements;
      var name = f['client'].value.trim();
      var service = f['service'].value;
      var time = f['time'].value;
      var withWho = f['with'].value;
      var tbody = document.querySelector('#bookings-table tbody');
      if (tbody) {
        var tr = document.createElement('tr');
        tr.innerHTML = '<td><b>' + name + '</b></td><td>' + service + '</td><td>' + withWho + '</td><td>' +
          time + '</td><td><span class="tag tag--info">مؤكد</span></td><td>هاتف</td>';
        tbody.insertBefore(tr, tbody.firstChild);
      }
      var list = document.querySelector('[data-agenda]');
      if (list) {
        var row = document.createElement('div');
        row.className = 'slot-row';
        row.innerHTML = '<div class="h">' + time + '</div><div class="appt"><div><b>' + name + '</b><small>' +
          service + ' — ' + withWho + '</small></div><span class="tag tag--info">مؤكد</span></div>';
        list.insertBefore(row, list.children[1] || null);
      }
      var m = addForm.closest('.modal');
      if (m) m.classList.remove('is-open');
      addForm.reset();
    });
  }

  /* ---------- بحث في الجدول ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-filter]'), function (input) {
    input.addEventListener('input', function () {
      var q = input.value.trim();
      var table = document.querySelector(input.getAttribute('data-filter'));
      if (!table) return;
      Array.prototype.forEach.call(table.querySelectorAll('tbody tr'), function (tr) {
        tr.hidden = q !== '' && tr.textContent.indexOf(q) === -1;
      });
    });
  });
})();
