# -*- coding: utf-8 -*-
"""Builds the booking template dashboards: admin, client portal, demo hub."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "الاثنين ٧ ديسمبر ٢٠٢٦"

BOOKINGS = [
    ("١٠:٠٠ ص", "ياسمين عبد الرحمن", "قص وتصفيف", "نور الشاذلي", "تم", "tag--ok"),
    ("١٠:٤٥ ص", "دعاء مصطفى", "صبغة كاملة", "سلمى فؤاد", "تم", "tag--ok"),
    ("١١:٣٠ ص", "منة حسني", "مانيكير وبديكير", "مي عبد الرحمن", "وصلت", "tag--info"),
    ("١٢:١٥ م", "هالة سمير", "بروتين ومعالجة", "سلمى فؤاد", "متأخرة ١٠ د", "tag--warn"),
    ("١:٠٠ م", "سارة عبد الله", "تنظيف بشرة عميق", "مي عبد الرحمن", "مؤكد", "tag--info"),
    ("٢:٠٠ م", "نادية فتحي", "مكياج سهرة", "هبة رمضان", "مؤكد", "tag--info"),
    ("٣:٠٠ م", "ريم خالد", "قص وتصفيف", "نور الشاذلي", "مؤكد", "tag--info"),
    ("٤:٣٠ م", "أميرة سعيد", "صبغة كاملة", "سلمى فؤاد", "ملغي", "tag--bad"),
    ("٦:٠٠ م", "لبنى عادل", "قص وتصفيف", "نور الشاذلي", "مؤكد", "tag--info"),
    ("٧:٣٠ م", "شيرين مجدي", "مانيكير وبديكير", "مي عبد الرحمن", "مؤكد", "tag--info"),
]
HISTORY = [
    ("٤ نوفمبر ٢٠٢٦", "قص وتصفيف", "نور الشاذلي", "٤٥٠ ج.م"),
    ("٢١ أكتوبر ٢٠٢٦", "مانيكير وبديكير", "مي عبد الرحمن", "٤٠٠ ج.م"),
    ("٩ سبتمبر ٢٠٢٦", "تنظيف بشرة عميق", "مي عبد الرحمن", "٧٥٠ ج.م"),
    ("١٨ أغسطس ٢٠٢٦", "قص وتصفيف", "نور الشاذلي", "٤٥٠ ج.م"),
]
LOAD = [("نور الشاذلي", 9, 88), ("سلمى فؤاد", 8, 76), ("مي عبد الرحمن", 7, 64), ("هبة رمضان", 6, 52)]


def shell(kind, title, nav, body, heading, sub):
    navhtml = "".join('<a href="#%s" data-view="%s"%s>%s</a>' % (
        k, k, ' class="is-on"' if i == 0 else "", t) for i, (k, t) in enumerate(nav))
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>%s — صالون لوميير</title>
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/dash.css">
</head>
<body data-app="%s">
<div class="demo-bar">نسخة تجريبية — البيانات وهمية وتُحفظ في المتصفح فقط. <a href="../index.html">العودة لموقع الصالون</a></div>
<header class="top">
  <div class="top__in">
    <a class="top__brand" href="../index.html"><span class="top__mark">ل</span><span><b>صالون لوميير</b><small>LUMIÈRE</small></span></a>
    <nav class="top__nav">%s</nav>
    <div class="top__user">
      <span class="av" data-user-initial>—</span>
      <span><b data-user-name>—</b><small data-user-role>—</small></span>
      <a class="top__out" href="#" data-logout>خروج</a>
    </div>
    <button class="burger" data-burger aria-label="القائمة"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
  </div>
</header>
<main class="main">
  <div class="page-head">
    <div><h1>%s</h1><p>%s</p></div>
    <div class="tools">%s</div>
  </div>
%s
</main>
<script src="../assets/js/dash.js"></script>
</body>
</html>
""" % (title, kind, navhtml, heading, sub, TOOLS.get(kind, ""), body)


TOOLS = {
    "admin": """<button class="btn btn--ghost btn--sm" type="button">تصدير الجدول</button>
      <button class="btn btn--primary btn--sm" type="button" data-open-modal="modal-booking">+ موعد جديد</button>""",
    "client": """<a class="btn btn--primary btn--sm" href="../booking.html">احجزي موعدًا جديدًا</a>""",
}

AGENDA = "".join("""<div class="slot-row"><div class="h">%s</div>
  <div class="appt%s"><div><b>%s</b><small>%s — %s</small></div><span class="tag %s">%s</span></div></div>""" % (
    t, " is-done" if st == "تم" else " is-warn" if "متأخرة" in st else " is-off" if st == "ملغي" else "",
    n, sv, w, c, st) for t, n, sv, w, st, c in BOOKINGS)

ROWS = "".join("""<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td><span class="tag %s">%s</span></td><td>هاتف</td></tr>""" % (
    n, sv, w, t, c, st) for t, n, sv, w, st, c in BOOKINGS)

LOADHTML = "".join("""<div class="load__row"><div class="load__top"><b>%s</b><span>%d مواعيد · %d%%</span></div>
  <div class="load__bar"><i style="width:%d%%"></i></div></div>""" % (n, c, p, p) for n, c, p in LOAD)

ADMIN = """
<section data-panel="overview">
  <div class="daybar">
    <b>%s</b>
    <span class="tag tag--ok">مفتوح الآن</span>
    <div class="seg"><button class="is-on" type="button">اليوم</button><button type="button">الأسبوع</button><button type="button">الشهر</button></div>
  </div>
  <div class="chips">
    <div class="chip"><span class="chip__dot"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><div><b>٣٤</b><small>موعد اليوم</small></div></div>
    <div class="chip"><span class="chip__dot"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12a9 9 0 1 1-9-9"/><path d="M12 3v9h9"/></svg></span><div><b>٨٦٪</b><small>نسبة الإشغال</small></div></div>
    <div class="chip"><span class="chip__dot"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/></svg></span><div><b>١٨٬٤٠٠</b><small>إيراد متوقع اليوم (ج.م)</small></div></div>
    <div class="chip"><span class="chip__dot"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg></span><div><b>٣</b><small>إلغاءات هذا الأسبوع</small></div></div>
  </div>
  <div class="grid">
    <div class="panel">
      <div class="panel__head"><div><h3>جدول اليوم</h3><p>١٠ مواعيد معروضة من ٣٤ — الأجندة الكاملة في قسم الحجوزات</p></div>
        <a class="btn btn--ghost btn--sm" href="#bookings" data-view="bookings">عرض الكل</a></div>
      <div class="panel__body"><div class="agenda" data-agenda>%s</div></div>
    </div>
    <div class="grid" style="grid-template-columns:1fr;gap:16px">
      <div class="panel">
        <div class="panel__head"><div><h3>حمل الأخصائيات</h3><p>عدد المواعيد اليوم ونسبة الجدول الممتلئ</p></div></div>
        <div class="panel__body"><div class="load">%s</div></div>
      </div>
      <div class="panel">
        <div class="panel__head"><div><h3>يحتاج انتباهك</h3></div></div>
        <div class="panel__body">
          <div class="list">
            <div class="item"><div><b>هالة سمير — ١٢:١٥ م</b><small>متأخرة ١٠ دقائق، بروتين يحتاج ٣ ساعات</small></div><span class="tag tag--warn">تأخير</span></div>
            <div class="item"><div><b>أميرة سعيد — ٤:٣٠ م</b><small>ألغت قبل ٦ ساعات، الموعد فاضي</small></div><span class="tag tag--bad">ملغي</span></div>
            <div class="item"><div><b>مخزون الصبغة ٧٫١</b><small>يكفي ٣ جلسات فقط</small></div><span class="tag tag--mute">مخزون</span></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
<section data-panel="bookings" hidden>
  <div class="panel">
    <div class="panel__head"><div><h3>كل الحجوزات</h3><p>١٠ حجوزات معروضة من ٦٤ هذا الأسبوع</p></div>
      <input type="search" placeholder="ابحث باسم أو خدمة…" data-filter="#bookings-table" style="padding:9px 13px;border:1.5px solid var(--line);border-radius:10px;font-family:inherit;font-size:14px;min-width:220px">
    </div>
    <div class="panel__body" style="padding:0">
      <div class="table-wrap">
        <table id="bookings-table">
          <thead><tr><th>العميلة</th><th>الخدمة</th><th>الأخصائية</th><th>الوقت</th><th>الحالة</th><th>المصدر</th></tr></thead>
          <tbody>%s</tbody>
        </table>
      </div>
    </div>
  </div>
</section>
<section data-panel="team" hidden>
  <div class="grid">
    <div class="panel">
      <div class="panel__head"><div><h3>الأخصائيات</h3><p>التخصص والمواعيد والحمولة</p></div></div>
      <div class="panel__body">
        <div class="list">
          <div class="item"><div><b>نور الشاذلي</b><small>قص وتصفيف — السبت إلى الأربعاء</small></div><span class="tag tag--ok">٩ مواعيد</span></div>
          <div class="item"><div><b>سلمى فؤاد</b><small>صبغات وبالياج — السبت إلى الخميس</small></div><span class="tag tag--ok">٨ مواعيد</span></div>
          <div class="item"><div><b>مي عبد الرحمن</b><small>بشرة ومانيكير — الأحد إلى الخميس</small></div><span class="tag tag--info">٧ مواعيد</span></div>
          <div class="item"><div><b>هبة رمضان</b><small>مكياج سهرة — الخميس والجمعة</small></div><span class="tag tag--warn">٦ مواعيد</span></div>
        </div>
      </div>
    </div>
    <div class="panel">
      <div class="panel__head"><div><h3>إجازات وغياب</h3></div></div>
      <div class="panel__body">
        <div class="list">
          <div class="item"><div><b>مي عبد الرحمن</b><small>إجازة ١٢ – ١٤ ديسمبر</small></div><span class="tag tag--mute">مجدولة</span></div>
          <div class="item"><div><b>هبة رمضان</b><small>دورة تدريب ٢٠ ديسمبر</small></div><span class="tag tag--mute">مجدولة</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
<div class="modal" id="modal-booking">
  <div class="modal__box">
    <h3>موعد جديد</h3>
    <p style="color:var(--muted);font-size:13.5px">يُضاف الموعد إلى جدول اليوم مباشرة في هذه النسخة التجريبية.</p>
    <form data-add-booking>
      <div class="fields">
        <label class="field"><span>اسم العميلة</span><input name="client" required placeholder="الاسم"></label>
        <label class="field"><span>الموبايل</span><input name="phone" required placeholder="01xxxxxxxxx"></label>
        <label class="field"><span>الخدمة</span><select name="service"><option>قص وتصفيف</option><option>صبغة كاملة</option><option>بروتين ومعالجة</option><option>مكياج سهرة</option><option>مانيكير وبديكير</option><option>تنظيف بشرة عميق</option></select></label>
        <label class="field"><span>الأخصائية</span><select name="with"><option>نور الشاذلي</option><option>سلمى فؤاد</option><option>مي عبد الرحمن</option><option>هبة رمضان</option></select></label>
        <label class="field"><span>الوقت</span><input name="time" required placeholder="٢:٣٠ م"></label>
        <label class="field"><span>ملاحظات</span><input name="note" placeholder="اختياري"></label>
      </div>
      <div class="modal__acts">
        <button class="btn btn--primary btn--sm" type="submit">إضافة الموعد</button>
        <button class="btn btn--ghost btn--sm" type="button" data-close-modal>إلغاء</button>
      </div>
    </form>
  </div>
</div>
""" % (TODAY, AGENDA, LOADHTML, ROWS)

HIST = "".join("""<div class="item"><div><b>%s</b><small>%s — %s</small></div><span class="tag tag--mute">%s</span></div>""" % (
    s, sv, w, p) for s, sv, w, p in HISTORY)

CLIENT = """
<section data-panel="overview">
  <div class="grid">
    <div class="next">
      <h3>موعدك القادم</h3>
      <div class="big">الاثنين ٧ ديسمبر — ٢:٠٠ م</div>
      <small>قص وتصفيف مع نور الشاذلي · ٤٥ دقيقة · ٤٥٠ ج.م</small>
      <small>٢٧ شارع البرازيل، الزمالك — الدور الأول</small>
      <div class="row">
        <a class="btn btn--ghost btn--sm" href="../booking.html">تغيير الموعد</a>
        <a class="btn btn--ghost btn--sm" href="../contact.html">الاتجاهات</a>
      </div>
    </div>
    <div class="grid" style="grid-template-columns:1fr;gap:16px">
      <div class="panel">
        <div class="panel__head"><div><h3>نقاطك</h3></div></div>
        <div class="panel__body">
          <div class="points"><b>١٢٠</b><div><small>نقطة من ٥ زيارات هذا العام</small><small style="margin-top:4px">كل ١٠٠ نقطة = خصم ٢٠٠ ج.م على الخدمة القادمة</small></div></div>
        </div>
      </div>
      <div class="panel">
        <div class="panel__head"><div><h3>تفضيلاتك</h3></div></div>
        <div class="panel__body">
          <div class="list">
            <div class="item"><div><b>الأخصائية المفضلة</b><small>نور الشاذلي</small></div></div>
            <div class="item"><div><b>تنبيه الموعد</b><small>واتساب قبل ٢٤ ساعة</small></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
<section data-panel="history" hidden>
  <div class="panel">
    <div class="panel__head"><div><h3>سجل المواعيد</h3><p>٤ زيارات سابقة — آخرها ٤ نوفمبر</p></div></div>
    <div class="panel__body"><div class="list">%s</div></div>
  </div>
</section>
<section data-panel="services" hidden>
  <div class="panel">
    <div class="panel__head"><div><h3>أعيدي الحجز</h3><p>الخدمات التي حجزتها من قبل</p></div></div>
    <div class="panel__body">
      <div class="list">
        <div class="item"><div><b>قص وتصفيف</b><small>٤٥ دقيقة · ٤٥٠ ج.م</small></div><a class="btn btn--ghost btn--sm" href="../booking.html">احجزي</a></div>
        <div class="item"><div><b>مانيكير وبديكير</b><small>٦٠ دقيقة · ٤٠٠ ج.م</small></div><a class="btn btn--ghost btn--sm" href="../booking.html">احجزي</a></div>
        <div class="item"><div><b>تنظيف بشرة عميق</b><small>٥٠ دقيقة · ٧٥٠ ج.م</small></div><a class="btn btn--ghost btn--sm" href="../booking.html">احجزي</a></div>
      </div>
    </div>
  </div>
</section>
""" % HIST

DEMO = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ديمو تفاعلي — صالون لوميير</title>
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/dash.css">
<style>
.demo-wrap{min-height:100vh;background:linear-gradient(160deg,#2a1a2f,#3d2742);padding:40px 20px;display:grid;place-items:center}
.demo-card{background:var(--surface);border-radius:22px;padding:30px;width:min(100%,720px);box-shadow:var(--shadow)}
.demo-card h1{font-family:var(--display);font-size:26px}
.demo-card>p{color:var(--muted);font-size:14px;margin-top:6px}
.hcard{display:flex;gap:14px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:16px;margin-top:14px;flex-wrap:wrap}
.hcard__ico{width:40px;height:40px;border-radius:50%;background:var(--rose-soft);color:var(--rose-2);display:grid;place-items:center;font-weight:800;flex:none}
.hcard b{display:block;font-size:15.5px}
.hcard small{display:block;color:var(--muted);font-size:12.5px}
.hcard code{display:inline-block;margin-top:6px;background:var(--bg);border-radius:8px;padding:4px 9px;font-size:12.5px;direction:ltr}
.hcard .btn{margin-inline-start:auto}
</style>
</head>
<body>
<div class="demo-wrap"><div class="demo-card">
  <h1>قالب موقع حجز — صالون لوميير</h1>
  <p>جرّب اللوحة كما تراها مديرة الصالون، ثم بوابة العميلة. كل البيانات وهمية وتُحفظ في هذا المتصفح فقط.</p>
  <div class="hcard">
    <span class="hcard__ico">١</span>
    <div><b>لوحة المواعيد</b><small>جدول اليوم، الحجوزات، الأخصائيات</small><code>admin@demo.com / demo1234</code></div>
    <button class="btn btn--primary btn--sm" type="button" data-login="admin">دخول</button>
  </div>
  <div class="hcard">
    <span class="hcard__ico">٢</span>
    <div><b>بوابة العميلة</b><small>موعدك القادم، سجلك، نقاطك</small><code>client@demo.com / demo1234</code></div>
    <button class="btn btn--primary btn--sm" type="button" data-login="client">دخول</button>
  </div>
  <div class="hcard">
    <span class="hcard__ico">٣</span>
    <div><b>موقع الصالون</b><small>الرئيسية، الخدمات، الفريق، الحجز</small></div>
    <a class="btn btn--ghost btn--sm" href="../index.html">معاينة</a>
  </div>
  <p style="color:var(--muted);font-size:12.5px;text-align:center;margin-top:16px">بيانات الدخول ثابتة في نسخة الديمو فقط. الدخول بدون جلسة يعيدك إلى هذه الصفحة.</p>
</div></div>
<script src="../assets/js/dash.js"></script>
</body>
</html>
"""

os.makedirs(os.path.join(ROOT, "admin"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "portal"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "demo"), exist_ok=True)

open(os.path.join(ROOT, "admin/index.html"), "w", encoding="utf-8").write(shell(
    "admin", "لوحة المواعيد",
    [("overview", "لوحة اليوم"), ("bookings", "الحجوزات"), ("team", "الأخصائيات")],
    ADMIN, "لوحة المواعيد", "كل مواعيد اليوم في مكان واحد — إضافة، تأكيد، ومتابعة التأخير"))
open(os.path.join(ROOT, "portal/index.html"), "w", encoding="utf-8").write(shell(
    "client", "بوابة العميلة",
    [("overview", "موعدي"), ("history", "سجل المواعيد"), ("services", "أعيدي الحجز")],
    CLIENT, "أهلًا، <span data-user-name>—</span>", "موعدك القادم وسجلك ونقاطك"))
open(os.path.join(ROOT, "demo/index.html"), "w", encoding="utf-8").write(DEMO)
print("built: admin, portal, demo")
