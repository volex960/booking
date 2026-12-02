/* ==========================================================================
   صالون لوميير — سكربت الموقع
   JavaScript خالص، بدون أي مكتبة خارجية.
   ========================================================================== */
(function () {
  'use strict';

  var noAnim = /(?:\?|&)anim=off/.test(window.location.search);
  if (!noAnim) document.documentElement.classList.add('reveal-armed');

  /* ---------- 1. ظهور العناصر عند التمرير ---------- */
  var items = document.querySelectorAll('[data-reveal]');
  if (noAnim || !('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(items, function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px 0px' });
    Array.prototype.forEach.call(items, function (el) { io.observe(el); });
  }

  /* ---------- 2. الهيدر ---------- */
  var hdr = document.querySelector('[data-hdr]');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('is-solid', window.scrollY > 24); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- 3. قائمة الموبايل ---------- */
  var burger = document.querySelector('[data-burger]');
  if (burger) {
    burger.addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
    Array.prototype.forEach.call(document.querySelectorAll('.nav a'), function (a) {
      a.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
    });
  }

  /* ---------- 4. تاريخ اليوم في شريط الحجز ---------- */
  function iso(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }
  var today = new Date();
  var dateInput = document.querySelector('[data-bookbar] input[name=date]');
  if (dateInput) { dateInput.min = iso(today); dateInput.value = iso(today); }

  /* ---------- 5. شريط الحجز ينقل إلى صفحة الحجز ---------- */
  var bar = document.querySelector('[data-bookbar]');
  if (bar) {
    bar.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = new URLSearchParams();
      q.set('service', bar.querySelector('[name=service]').value);
      q.set('date', bar.querySelector('[name=date]').value);
      q.set('time', bar.querySelector('[name=time]').value);
      q.set('with', bar.querySelector('[name=with]').value);
      window.location.href = 'booking.html?' + q.toString();
    });
  }

  /* ---------- 6. صفحة الحجز: الاختيار والملخص ---------- */
  var svcSel = document.querySelector('[data-svc]');
  var withSel = document.querySelector('[data-with]');
  var slotsWrap = document.querySelector('[data-slots]');
  var daysWrap = document.querySelector('[data-days]');
  var sumSvc = document.querySelector('[data-sum-svc]');
  var sumWith = document.querySelector('[data-sum-with]');
  var sumDay = document.querySelector('[data-sum-day]');
  var sumTime = document.querySelector('[data-sum-time]');
  var sumDur = document.querySelector('[data-sum-dur]');
  var sumPrice = document.querySelector('[data-sum-price]');

  function currentSlot() {
    var on = slotsWrap && slotsWrap.querySelector('.slot.is-on');
    return on ? on.textContent.trim() : '—';
  }
  function currentDay() {
    var on = daysWrap && daysWrap.querySelector('.day.is-on');
    if (!on) return '—';
    var parts = on.querySelectorAll('small');
    return parts[0].textContent.trim() + ' ' + on.querySelector('b').textContent.trim() + ' ' + parts[1].textContent.trim();
  }
  function refresh() {
    if (!svcSel) return;
    var opt = svcSel.options[svcSel.selectedIndex];
    if (sumSvc) sumSvc.textContent = opt.textContent.split('—')[0].trim();
    if (sumDur) sumDur.textContent = (opt.getAttribute('data-dur') || '') + ' دقيقة';
    if (sumPrice) sumPrice.textContent = (opt.getAttribute('data-price') || '') + ' ج.م';
    if (sumWith) sumWith.textContent = withSel ? withSel.value : '—';
    if (sumDay) sumDay.textContent = currentDay();
    if (sumTime) sumTime.textContent = currentSlot();
  }

  if (svcSel) svcSel.addEventListener('change', refresh);
  if (withSel) withSel.addEventListener('change', refresh);

  if (slotsWrap) {
    slotsWrap.addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('.slot') : null;
      if (!btn || btn.disabled) return;
      Array.prototype.forEach.call(slotsWrap.querySelectorAll('.slot'), function (s) { s.classList.remove('is-on'); });
      btn.classList.add('is-on');
      refresh();
    });
  }
  if (daysWrap) {
    daysWrap.addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('.day') : null;
      if (!btn) return;
      Array.prototype.forEach.call(daysWrap.querySelectorAll('.day'), function (d) { d.classList.remove('is-on'); });
      btn.classList.add('is-on');
      refresh();
    });
  }

  /* ---------- 7. تعبئة الحجز من الرابط ---------- */
  var params = new URLSearchParams(window.location.search);
  if (params.get('service') && svcSel) {
    Array.prototype.forEach.call(svcSel.options, function (o) {
      if (o.textContent.indexOf(params.get('service')) === 0) svcSel.value = o.value;
    });
  }
  if (params.get('with') && withSel) {
    Array.prototype.forEach.call(withSel.options, function (o) {
      if (o.textContent === params.get('with')) withSel.value = o.value;
    });
  }
  if (params.get('time') && slotsWrap) {
    Array.prototype.forEach.call(slotsWrap.querySelectorAll('.slot'), function (s) {
      if (s.textContent.trim() === params.get('time') && !s.disabled) {
        Array.prototype.forEach.call(slotsWrap.querySelectorAll('.slot'), function (x) { x.classList.remove('is-on'); });
        s.classList.add('is-on');
      }
    });
  }
  refresh();

  /* ---------- 8. النماذج ---------- */
  var bookForm = document.querySelector('[data-book-form]');
  if (bookForm) {
    bookForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!bookForm.checkValidity()) { bookForm.reportValidity(); return; }
      var note = document.querySelector('[data-book-note]');
      if (note) { note.classList.add('is-on'); note.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
      bookForm.reset();
    });
  }
  var contactForm = document.querySelector('[data-contact-form]');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!contactForm.checkValidity()) { contactForm.reportValidity(); return; }
      var note = document.querySelector('[data-contact-note]');
      if (note) note.classList.add('is-on');
      contactForm.reset();
    });
  }
})();
