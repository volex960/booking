# -*- coding: utf-8 -*-
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "لوميير"
PHONE = "+20 2 2735 4410"
WA = "+20 100 884 2210"
MAIL = "hello@lumiere.eg"
ADDR = "٢٧ شارع البرازيل، الزمالك، القاهرة"
NAV = [("index.html", "الرئيسية"), ("services.html", "الخدمات والأسعار"), ("team.html", "الفريق"),
       ("booking.html", "احجزي موعدًا"), ("contact.html", "تواصل")]
SERVICES = [
    ("قص وتصفيف", "قصّة مدروسة على شكل الوجه مع تصفيف نهائي وسيشوار، وتشمل استشارة قصيرة قبل البدء.", "٤٥٠", "٤٥ د"),
    ("صبغة كاملة", "صبغة أحادية أو بالياس مع معالجة لون وحماية للأطراف، بمنتجات خالية من الأمونيا.", "١٬٢٠٠", "١٢٠ د"),
    ("بروتين ومعالجة", "جلسة بروتين لتنعيم الشعر المجعّد وتقليل التشابك، تدوم من ٨ إلى ١٢ أسبوعًا.", "٢٬٥٠٠", "١٨٠ د"),
    ("مكياج سهرة", "مكياج كامل للوجه مع رموش، يثبت من ٨ إلى ١٠ ساعات، ويشمل تجربة لون قبل البدء.", "٩٠٠", "٧٥ د"),
    ("مانيكير وبديكير", "تنظيف وتشكيل الأظافر مع طلاء جِل أو عادي، وأدوات معقّمة لكل عميلة.", "٤٠٠", "٦٠ د"),
    ("تنظيف بشرة عميق", "تنظيف وتقشير وترطيب مع مساج للوجه، مناسب للبشرة الدهنية والمختلطة.", "٧٥٠", "٥٠ د"),
]
TEAM = [
    ("نور الشاذلي", "مديرة الصالون ومصففة رئيسية", "قص وتصفيف — ١٢ سنة خبرة", "ن"),
    ("سلمى فؤاد", "أخصائية صبغات", "صبغات وبالياج — ٩ سنوات", "س"),
    ("مي عبد الرحمن", "أخصائية بشرة", "تنظيف ومعالجة — ٧ سنوات", "م"),
    ("هبة رمضان", "فنانة مكياج", "مكياج سهرة وعرائس — ١١ سنة", "ه"),
]
TITLES = {"index.html": "الرئيسية", "services.html": "الخدمات", "team.html": "الفريق",
          "booking.html": "الحجز", "contact.html": "تواصل"}


def head(title, desc, active):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (h, ' class="is-on"' if h == active else "", t) for h, t in NAV)
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — صالون %s</title>
<meta name="description" content="%s">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<header class="hdr" data-hdr>
  <div class="wrap hdr__in">
    <a class="brand" href="index.html">
      <span class="brand__mark">ل</span>
      <span><span class="brand__name">صالون %s</span><span class="brand__sub">LUMIÈRE · CAIRO</span></span>
    </a>
    <nav class="nav">%s</nav>
    <div class="hdr__cta">
      <a class="btn btn--primary btn--sm" href="booking.html">احجزي موعدًا</a>
      <button class="burger" data-burger aria-label="القائمة"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
    </div>
  </div>
</header>
""" % (title, BRAND, desc, BRAND, nav)


def footer():
    links = "".join('<a href="%s">%s</a>' % (h, t) for h, t in NAV)
    return """
<footer class="ftr">
  <div class="wrap">
    <div class="ftr__grid">
      <div class="ftr__brand">
        <a class="brand" href="index.html"><span class="brand__mark">ل</span><span><span class="brand__name">صالون %s</span><span class="brand__sub">LUMIÈRE · CAIRO</span></span></a>
        <p style="margin-top:14px">صالون نسائي في الزمالك، يعمل بموعد مسبق فقط. أربع أخصائيات، ومواعيد من العاشرة صباحًا حتى الثامنة مساءً.</p>
      </div>
      <div><h4>الصفحات</h4>%s</div>
      <div><h4>الخدمات</h4><a href="services.html">قص وتصفيف</a><a href="services.html">صبغات</a><a href="services.html">بروتين</a><a href="services.html">مكياج</a><a href="services.html">عناية بالبشرة</a></div>
      <div><h4>المواعيد والتواصل</h4>
        <p style="margin-bottom:10px">السبت – الأربعاء: ١٠ ص – ٨ م<br>الخميس: ١٠ ص – ١٠ م<br>الجمعة: ١٢ م – ٦ م</p>
        <a href="tel:%s">%s</a>
        <a href="mailto:%s">%s</a>
        <a href="contact.html">%s</a>
      </div>
    </div>
    <div class="ftr__bottom">
      <span>© ٢٠٢٦ صالون %s — جميع الحقوق محفوظة.</span>
      <span>قالب من VIZORA · ترخيص VIZORA التجاري ١٫٠</span>
    </div>
  </div>
</footer>
<script src="assets/js/main.js"></script>
</body>
</html>
""" % (BRAND, links, PHONE.replace(" ", ""), PHONE, MAIL, MAIL, ADDR, BRAND)


ICO = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">'
       '<path d="M12 3v18M3 12h18"/></svg>')


def svc_cards(items):
    return "".join("""<article class="svc__card" data-reveal>
      <span class="svc__ico">%s</span>
      <h3>%s</h3><p>%s</p>
      <div class="svc__row"><span class="svc__price">%s ج.م</span><span class="svc__time">%s</span></div>
    </article>""" % (ICO, n, d, p, t) for n, d, p, t in items)


def team_cards():
    return "".join(
        '<article class="team__card" data-reveal><span class="team__av">%s</span><b>%s</b><small>%s</small><span class="tagline">%s</span></article>'
        % (a, n, r, sp) for n, r, sp, a in TEAM)


BOOKBAR = """
<div class="bookbar"><div class="wrap"><form class="bookbar__in" data-bookbar>
  <div><label for="svc">الخدمة</label><select id="svc" name="service">
    <option>قص وتصفيف</option><option>صبغة كاملة</option><option>بروتين ومعالجة</option><option>مكياج سهرة</option><option>مانيكير وبديكير</option><option>تنظيف بشرة عميق</option></select></div>
  <div><label for="d">التاريخ</label><input id="d" name="date" type="date"></div>
  <div><label for="t">الوقت</label><select id="t" name="time">
    <option>١٠:٠٠ ص</option><option>١١:٣٠ ص</option><option>١:٠٠ م</option><option>٢:٣٠ م</option><option>٤:٠٠ م</option><option>٥:٣٠ م</option><option>٧:٠٠ م</option></select></div>
  <div><label for="w">الأخصائية</label><select id="w" name="with">
    <option>بدون تفضيل</option><option>نور الشاذلي</option><option>سلمى فؤاد</option><option>مي عبد الرحمن</option><option>هبة رمضان</option></select></div>
  <button class="btn btn--dark" type="submit">اعرضي المواعيد</button>
</form></div></div>"""

INDEX = """
<main id="main">
<section class="hero"><div class="wrap">
  <div class="hero__grid">
    <div>
      <span class="hero__kicker" data-reveal">● مواعيد مفتوحة هذا الأسبوع في الزمالك</span>
      <h1 data-reveal>ساعة لنفسك،<br><em>تُحسب لك</em> من أول دقيقة.</h1>
      <p class="hero__lead" data-reveal>صالون نسائي يعمل بموعد مسبق فقط: أربع أخصائيات، غرفة خاصة لكل خدمة، وأسعار مكتوبة قبل أن تجلسي على الكرسي. لا انتظار، ولا مفاجآت في الحساب.</p>
      <div class="hero__acts" data-reveal>
        <a class="btn btn--primary" href="booking.html">احجزي موعدك الآن</a>
        <a class="btn btn--ghost" href="services.html">الخدمات والأسعار</a>
      </div>
      <div class="hero__facts" data-reveal>
        <div><b>٤٫٩</b><span>من ٥ — ٣١٢ تقييمًا</span></div>
        <div><b>٤</b><span>أخصائيات معتمدة</span></div>
        <div><b>٦</b><span>خدمات بأسعار ثابتة</span></div>
      </div>
    </div>
    <div class="hero__media" data-reveal>
      <img src="assets/img/hero.jpg" alt="داخل صالون لوميير — كراسي مخملية ومرايا نحاسية">
      <div class="hero__tag"><b>الزمالك</b><small>٢٧ شارع البرازيل</small></div>
    </div>
  </div>
</div></section>
__BOOKBAR__
<section class="sec"><div class="wrap">
  <div class="sec__head sec__head--split">
    <div><span class="eyebrow">الخدمات</span><h2>ست خدمات، سعر واحد معلن لكل واحدة</h2>
    <p>كل سعر يشمل الاستشارة والمنتجات والتصفيف النهائي. لا تُضاف أي مبالغ في الحساب بعد الجلسة.</p></div>
    <a class="btn btn--ghost btn--sm" href="services.html">كل الأسعار والتفاصيل</a>
  </div>
  <div class="svc">__SVCCARDS__</div>
</div></section>
<section class="sec sec--tight" style="background:var(--plum-soft)"><div class="wrap">
  <div class="sec__head sec__head--split">
    <div><span class="eyebrow">الفريق</span><h2>من ستجلس معك</h2><p>أربع أخصائيات، كل واحدة تخصص واحد تعمل فيه كل يوم.</p></div>
    <a class="btn btn--ghost btn--sm" href="team.html">تعرّفي عليهن</a>
  </div>
  <div class="team">__TEAMCARDS__</div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="split">
    <div class="panel" data-reveal>
      <h3>مواعيد العمل</h3>
      <p class="hint">الحجز المسبق إجباري — لا نستقبل بدون موعد.</p>
      <ul class="hours">
        <li><span>السبت – الأربعاء</span><span>١٠:٠٠ ص – ٨:٠٠ م</span></li>
        <li><span>الخميس</span><span>١٠:٠٠ ص – ١٠:٠٠ م</span></li>
        <li><span>الجمعة</span><span>١٢:٠٠ م – ٦:٠٠ م</span></li>
        <li><span>آخر موعد</span><span>قبل الإغلاق بساعة</span></li>
      </ul>
      <div class="quote"><p>«أول مرة أحجز أونلاين وأوصل ألاقي الموعد محجوز باسمي فعلًا. قصّتي كانت زي ما طلبتها بالظبط.»</p><cite>ياسمين ع. — تقييم على جوجل</cite></div>
    </div>
    <div class="panel" data-reveal>
      <h3>قبل أن تحجزي</h3>
      <p class="hint">أربعة أشياء تساعدك تختاري الموعد الصح.</p>
      <ul class="hours">
        <li><span>الصبغة والبروتين</span><span>تحتاج ٢–٣ ساعات</span></li>
        <li><span>الإلغاء</span><span>قبل ٢٤ ساعة مجانًا</span></li>
        <li><span>التأخير</span><span>١٥ دقيقة ثم يُعاد الحجز</span></li>
        <li><span>الدفع</span><span>كاش أو إنستاباي في الصالون</span></li>
      </ul>
      <div class="quote"><p>«الأسعار مكتوبة على الموقع، ودفعت نفس الرقم بالظبط. ده اللي خلاني أرجع تاني.»</p><cite>منة ح. — تقييم على فيسبوك</cite></div>
    </div>
  </div>
</div></section>
<section class="sec sec--tight"><div class="wrap" style="text-align:center">
  <h2 style="font-size:clamp(24px,3vw,34px)">موعدك القادم على بُعد دقيقتين</h2>
  <p style="color:var(--ink-2);margin:12px auto 22px;max-width:52ch">اختاري الخدمة والتاريخ والوقت، وسيظهر لك المواعيد المتاحة فعلًا مع الأخصائية المتفرغة.</p>
  <a class="btn btn--primary" href="booking.html">احجزي موعدك</a>
</div></section>
</main>
"""

rows = "".join(
    '<div class="ptable__row"><div><b>%s</b><small>%s</small></div><div class="p">%s ج.م</div><div class="d">%s</div></div>'
    % (n, d, p, t) for n, d, p, t in SERVICES)

SERVICES_PAGE = """
<main id="main">
<section class="sec" style="padding-bottom:20px"><div class="wrap">
  <div class="sec__head"><span class="eyebrow">الخدمات والأسعار</span><h2>كل خدمة، سعرها، ووقتها</h2>
  <p>الأسعار نهائية وتشمل المنتجات والتصفيف. الخدمات التي تحتاج وقتًا أطول مكتوب أمامها الوقت المتوقع، حتى تعرفي ما تحجزينه.</p></div>
  <div class="ptable" data-reveal>__ROWS__</div>
</div></section>
<section class="sec sec--tight"><div class="wrap"><div class="svc">__SVCCARDS3__</div></div></section>
<section class="sec"><div class="wrap">
  <div class="split">
    <div class="panel" data-reveal><h3>ما لا يشمله السعر</h3>
      <ul class="hours">
        <li><span>إطالة الشعر أو الوصلات</span><span>سعر منفصل</span></li>
        <li><span>علاج تقصف شديد</span><span>+ ٣٠٠ ج.م</span></li>
        <li><span>مكياج عروس</span><span>باقة منفصلة</span></li>
        <li><span>الانتقال للمنزل</span><span>الزمالك والجيزة فقط</span></li>
      </ul>
      <p class="hint" style="margin-top:12px">أي إضافة تُقال لك قبل البدء، وتُكتب في الحجز.</p>
    </div>
    <div class="panel" data-reveal><h3>كيف نختار المنتجات</h3>
      <p class="hint">نستخدم صبغات خالية من الأمونيا ومنتجات عناية متاحة في الصيدليات المصرية، حتى تقدري تشتري نفس المنتج بعد الجلسة.</p>
      <ul class="hours">
        <li><span>الصبغات</span><span>خالية من الأمونيا</span></li>
        <li><span>البروتين</span><span>خالٍ من الفورمالين</span></li>
        <li><span>أدوات المانيكير</span><span>تُعقَّم لكل عميلة</span></li>
      </ul>
    </div>
  </div>
</div></section>
<section class="sec sec--tight"><div class="wrap" style="text-align:center"><a class="btn btn--primary" href="booking.html">اختاري موعدًا من المواعيد المتاحة</a></div></section>
</main>
"""

TEAM_CARDS_FULL = "".join("""<article class="svc__card" data-reveal>
  <span class="team__av" style="margin:0 0 8px">%s</span>
  <h3>%s</h3><p>%s</p>
  <div class="svc__row"><span style="color:var(--rose-2);background:var(--rose-soft);padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700">%s</span></div>
</article>""" % (a, n, r, sp) for n, r, sp, a in TEAM)

TEAM_PAGE = """
<main id="main">
<section class="sec"><div class="wrap">
  <div class="sec__head"><span class="eyebrow">الفريق</span><h2>أربع أخصائيات، تخصص واحد لكل واحدة</h2>
  <p>عند الحجز يمكنك اختيار الأخصائية بنفسك، أو ترك الخيار لنا لنعطيك أقرب موعد متاح.</p></div>
  <div class="svc">__TEAMFULL__</div>
</div></section>
<section class="sec sec--tight" style="background:var(--plum-soft)"><div class="wrap">
  <div class="split">
    <div class="panel" data-reveal><h3>جدول التخصص</h3>
      <ul class="hours">
        <li><span>نور الشاذلي</span><span>السبت – الأربعاء</span></li>
        <li><span>سلمى فؤاد</span><span>السبت – الخميس</span></li>
        <li><span>مي عبد الرحمن</span><span>الأحد – الخميس</span></li>
        <li><span>هبة رمضان</span><span>الخميس – الجمعة</span></li>
      </ul>
      <p class="hint" style="margin-top:12px">المواعيد المتاحة في صفحة الحجز تتبع هذا الجدول تلقائيًا.</p>
    </div>
    <div class="panel" data-reveal><h3>تدريب مستمر</h3>
      <p class="hint">كل أخصائية تحضر دورة تدريب واحدة على الأقل سنويًا في القاهرة أو دبي، على حساب الصالون، في تخصصها فقط.</p>
      <div class="quote"><p>«سلمى سألتني عن تاريخ الصبغة السابقة قبل ما تبدأ، وده اللي أنقذ شعري.»</p><cite>دعاء م. — تقييم على جوجل</cite></div>
    </div>
  </div>
</div></section>
</main>
"""

SLOTS = ["١٠:٠٠ ص", "١٠:٣٠ ص", "١١:٠٠ ص", "١١:٣٠ ص", "١٢:٠٠ م", "١٢:٣٠ م", "١:٠٠ م", "١:٣٠ م", "٢:٠٠ م",
         "٢:٣٠ م", "٣:٠٠ م", "٣:٣٠ م", "٤:٠٠ م", "٤:٣٠ م", "٥:٠٠ م", "٥:٣٠ م", "٦:٠٠ م", "٦:٣٠ م", "٧:٠٠ م"]
OFF = {"١٢:٣٠ م", "٣:٣٠ م", "٦:٣٠ م", "١٠:٣٠ ص"}
SLOT_HTML = "".join(
    '<button type="button" class="slot%s%s"%s>%s</button>' % (
        " is-off" if s in OFF else "", " is-on" if s == "٢:٠٠ م" else "",
        " disabled" if s in OFF else "", s) for s in SLOTS)

BOOKING_PAGE = """
<main id="main">
<section class="sec"><div class="wrap">
  <div class="sec__head"><span class="eyebrow">الحجز</span><h2>احجزي موعدك في ثلاث خطوات</h2>
  <p>المواعيد المعروضة هي المتاحة فعلًا لهذا اليوم مع الأخصائية المختارة. الموعد يُثبَّت عند إرسال النموذج.</p></div>
  <div class="booking">
    <div class="card" data-reveal>
      <h3>١ — الخدمة والتاريخ</h3>
      <p class="hint">الخدمة تحدد المدة، والمدة تحدد المواعيد المتاحة.</p>
      <div class="steps"><span class="is-on">١ الخدمة</span><span>٢ الوقت</span><span>٣ بياناتك</span></div>
      <div class="form-row">
        <label class="field"><span>الخدمة</span><select data-svc>
          <option data-price="٤٥٠" data-dur="٤٥">قص وتصفيف — ٤٥ د — ٤٥٠ ج.م</option>
          <option data-price="١٬٢٠٠" data-dur="١٢٠">صبغة كاملة — ١٢٠ د — ١٬٢٠٠ ج.م</option>
          <option data-price="٢٬٥٠٠" data-dur="١٨٠">بروتين ومعالجة — ١٨٠ د — ٢٬٥٠٠ ج.م</option>
          <option data-price="٩٠٠" data-dur="٧٥">مكياج سهرة — ٧٥ د — ٩٠٠ ج.م</option>
          <option data-price="٤٠٠" data-dur="٦٠">مانيكير وبديكير — ٦٠ د — ٤٠٠ ج.م</option>
          <option data-price="٧٥٠" data-dur="٥٠">تنظيف بشرة عميق — ٥٠ د — ٧٥٠ ج.م</option></select></label>
        <label class="field"><span>الأخصائية</span><select data-with><option>بدون تفضيل</option><option>نور الشاذلي</option><option>سلمى فؤاد</option><option>مي عبد الرحمن</option><option>هبة رمضان</option></select></label>
      </div>
      <h3 style="margin-top:24px">٢ — اختاري اليوم</h3>
      <div class="days" data-days>
        <button type="button" class="day"><small>السبت</small><b>٥</b><small>ديسمبر</small></button>
        <button type="button" class="day"><small>الأحد</small><b>٦</b><small>ديسمبر</small></button>
        <button type="button" class="day is-on"><small>الاثنين</small><b>٧</b><small>ديسمبر</small></button>
        <button type="button" class="day"><small>الثلاثاء</small><b>٨</b><small>ديسمبر</small></button>
        <button type="button" class="day"><small>الأربعاء</small><b>٩</b><small>ديسمبر</small></button>
        <button type="button" class="day"><small>الخميس</small><b>١٠</b><small>ديسمبر</small></button>
      </div>
      <h3 style="margin-top:8px">٣ — اختاري الوقت</h3>
      <p class="hint">المشطوب غير متاح — إما محجوز أو خارج مواعيد العمل.</p>
      <div class="slots" data-slots style="margin-top:12px">__SLOTS__</div>
      <form data-book-form style="margin-top:22px">
        <div class="form-row">
          <label class="field"><span>الاسم</span><input name="name" required placeholder="الاسم بالكامل"></label>
          <label class="field"><span>رقم الموبايل</span><input name="phone" required inputmode="tel" placeholder="01xxxxxxxxx"></label>
        </div>
        <div class="form-row">
          <label class="field"><span>البريد (اختياري)</span><input name="email" type="email" placeholder="name@mail.com"></label>
          <label class="field"><span>ملاحظات</span><input name="note" placeholder="حساسية، لون سابق، أو طلب خاص"></label>
        </div>
        <button class="btn btn--primary btn--block" style="margin-top:16px" type="submit">تثبيت الموعد</button>
        <p class="note" data-book-note>تم استلام طلب الحجز. في النسخة التجريبية لا يُحفظ الموعد ولا يُرسل إشعار — راجع دليل التركيب لربط النموذج.</p>
      </form>
    </div>
    <aside class="summary" data-reveal>
      <h3>ملخص الموعد</h3>
      <dl>
        <div><dt>الخدمة</dt><dd data-sum-svc>قص وتصفيف</dd></div>
        <div><dt>الأخصائية</dt><dd data-sum-with>بدون تفضيل</dd></div>
        <div><dt>اليوم</dt><dd data-sum-day>الاثنين ٧ ديسمبر</dd></div>
        <div><dt>الوقت</dt><dd data-sum-time>٢:٠٠ م</dd></div>
        <div><dt>المدة</dt><dd data-sum-dur>٤٥ دقيقة</dd></div>
      </dl>
      <div class="total"><span>الإجمالي</span><b data-sum-price>٤٥٠ ج.م</b></div>
      <p style="color:#cbb6c4;font-size:13px;margin-top:14px">الدفع في الصالون كاش أو إنستاباي. الإلغاء مجاني قبل ٢٤ ساعة.</p>
    </aside>
  </div>
</div></section>
</main>
"""

CONTACT_PAGE = """
<main id="main">
<section class="sec"><div class="wrap">
  <div class="sec__head"><span class="eyebrow">تواصل</span><h2>العنوان والمواعيد</h2>
  <p>الصالون في الدور الأول بمصعد. أقرب مترو: الزمالك، ثم ٦ دقائق سيرًا.</p></div>
  <div class="contact">
    <div class="panel" data-reveal>
      <ul class="info">
        <li><span class="info__ico">⌖</span><div><b>__ADDR__</b><small>الدور الأول — جرس «لوميير»</small></div></li>
        <li><span class="info__ico">☎</span><div><b>__PHONE__</b><small>الحجز والاستفسار</small></div></li>
        <li><span class="info__ico">✆</span><div><b>__WA__</b><small>واتساب — رسالة فقط</small></div></li>
        <li><span class="info__ico">✉</span><div><b>__MAIL__</b><small>للاستفسارات والشراكات</small></div></li>
      </ul>
      <div class="map">الخريطة — استبدل هذه الكتلة بكود تضمين خرائط جوجل</div>
    </div>
    <div class="card" data-reveal>
      <h3>أرسلي رسالة</h3>
      <p class="hint">نرد في نفس يوم العمل. للحجز الفوري استخدمي صفحة الحجز.</p>
      <form data-contact-form style="margin-top:16px">
        <div class="form-row">
          <label class="field"><span>الاسم</span><input name="name" required placeholder="اسمك"></label>
          <label class="field"><span>الموبايل</span><input name="phone" required inputmode="tel" placeholder="01xxxxxxxxx"></label>
        </div>
        <label class="field" style="margin-top:12px"><span>الرسالة</span><textarea name="message" required placeholder="اكتبي استفسارك"></textarea></label>
        <button class="btn btn--primary btn--block" style="margin-top:16px" type="submit">إرسال</button>
        <p class="note" data-contact-note>تم استلام رسالتك. في النسخة التجريبية لا تُرسل الرسالة — راجع دليل التركيب لربط النموذج.</p>
      </form>
      <ul class="hours" style="margin-top:20px">
        <li><span>السبت – الأربعاء</span><span>١٠ ص – ٨ م</span></li>
        <li><span>الخميس</span><span>١٠ ص – ١٠ م</span></li>
        <li><span>الجمعة</span><span>١٢ م – ٦ م</span></li>
      </ul>
    </div>
  </div>
</div></section>
</main>
"""

INDEX = (INDEX.replace("__BOOKBAR__", BOOKBAR)
         .replace("__SVCCARDS__", svc_cards(SERVICES))
         .replace("__TEAMCARDS__", team_cards()))
SERVICES_PAGE = (SERVICES_PAGE.replace("__ROWS__", rows)
                 .replace("__SVCCARDS3__", svc_cards(SERVICES[:3])))
TEAM_PAGE = TEAM_PAGE.replace("__TEAMFULL__", TEAM_CARDS_FULL)
BOOKING_PAGE = BOOKING_PAGE.replace("__SLOTS__", SLOT_HTML)
CONTACT_PAGE = (CONTACT_PAGE.replace("__ADDR__", ADDR).replace("__PHONE__", PHONE)
                .replace("__WA__", WA).replace("__MAIL__", MAIL))

PAGES = [("index.html", "صالون نسائي في الزمالك يعمل بموعد مسبق — قص، صبغة، بروتين، مكياج", INDEX),
         ("services.html", "أسعار وخدمات صالون لوميير بالتفصيل", SERVICES_PAGE),
         ("team.html", "أخصائيات صالون لوميير وتخصصات كل واحدة", TEAM_PAGE),
         ("booking.html", "احجزي موعدك في صالون لوميير — مواعيد متاحة فعلًا", BOOKING_PAGE),
         ("contact.html", "عنوان صالون لوميير في الزمالك ومواعيد العمل", CONTACT_PAGE)]

for fn, desc, body in PAGES:
    html = head(TITLES[fn], desc, fn) + body + footer()
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(html)

FAV = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2a1a2f"/>'
       '<text x="32" y="45" font-family="Georgia,serif" font-size="34" fill="#fdf8f8" text-anchor="middle">ل</text></svg>')
open(os.path.join(ROOT, "assets/img/favicon.svg"), "w", encoding="utf-8").write(FAV)
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print("built:", ", ".join(fn for fn, _, _ in PAGES))
