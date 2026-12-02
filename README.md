# قالب موقع حجز — صالون لوميير
**VIZORA · Salon & Spa Booking Template (Arabic, RTL)**

قالب موقع حجز كامل بالعربية لصالون أو مركز تجميل: خمس صفحات تعريفية، صفحة حجز بمواعيد حقيقية، لوحة إدارة، وبوابة عميلة — بلا أي مكتبة خارجية، وبسرعة تحميل أقل من ثانية.

A complete Arabic (RTL) booking website template for salons and beauty lounges: five public pages with a working appointment flow, an admin dashboard and a client portal. No frameworks, no external fonts, no icon libraries.

| | |
| --- | --- |
| **معاينة مباشرة / Live preview** | https://volex960.github.io/booking/ |
| **ديمو تفاعلي / Interactive demo** | https://volex960.github.io/booking/demo/ |
| **لوحة الإدارة / Admin dashboard** | https://volex960.github.io/booking/admin/ |
| **بوابة العميلة / Client portal** | https://volex960.github.io/booking/portal/ |
| **دليل التركيب** | [`INSTALL-ar.md`](INSTALL-ar.md) |
| **الترخيص** | VIZORA Commercial License v1.0 — [`LICENSE.md`](LICENSE.md) |

## بيانات دخول الديمو
| الدور | البريد | كلمة المرور |
| --- | --- | --- |
| مديرة الصالون | `admin@demo.com` | `demo1234` |
| عميلة | `client@demo.com` | `demo1234` |

الديمو يعمل في المتصفح فقط، ببيانات وهمية، ولا يحتاج خادمًا.

---

## ما يوجد داخل القالب

1. **الصفحة الرئيسية** — واجهة كبيرة، شريط مواعيد متاح اليوم، أرقام الصالون، الخدمات، آراء العميلات، ودعوة للحجز.
2. **الخدمات والأسعار** — ست خدمات بأسعارها ومدتها، مقسّمة إلى شعر / أظافر / وجه، مع ملاحظات ما قبل الجلسة.
3. **الفريق** — أربع أخصائيات بملف لكل واحدة وتخصصها ومواعيدها.
4. **احجزي موعدك** — نموذج حجز كامل: الخدمة، الأخصائية، التاريخ، ثم ١٩ فتحة زمنية متاحة، مع ملخّص حيّ للسعر والمدة قبل التأكيد.
5. **تواصل معنا** — العنوان وساعات العمل والفرع ونموذج رسالة.
6. **لوحة الإدارة** (`/admin/`) — جدول مواعيد اليوم بالساعة، مؤشرات اليوم (حجوزات، إشغال، إيراد متوقع، إلغاءات)، حمل الأخصائيات، جدول الحجوزات مع بحث وإضافة حجز، ولوحة الفريق.
7. **بوابة العميلة** (`/portal/`) — موعدها القادم، نقاط الولاء، سجل الزيارات، وإعادة الحجز بضغطة.
8. **صفحة الديمو** (`/demo/`) — الدخول إلى اللوحتين بضغطة واحدة.

## الملفات

```
index.html  services.html  team.html  booking.html  contact.html
admin/index.html      لوحة الإدارة (ديمو)
portal/index.html     بوابة العميلة (ديمو)
demo/index.html       صفحة الدخول للديمو
assets/css/style.css  تصميم الموقع
assets/css/dash.css   تصميم اللوحات
assets/js/main.js     حركة الموقع، شريط المواعيد، ونموذج الحجز
assets/js/dash.js     منطق اللوحات (جلسة، بحث، إضافة، حمل الأخصائيات)
assets/img/           صور القالب + الأيقونة
INSTALL-ar.md         دليل التركيب خطوة بخطوة
LICENSE.md            الترخيص
```

## التقنية
HTML5 · CSS3 (متغيّرات، Grid، Flexbox) · JavaScript خالص. **لا** jQuery، **لا** Bootstrap، **لا** خطوط أو أيقونات خارجية. الأيقونات SVG مضمّنة، والخطوط من نظام الزائر، فتفتح الصفحة فورًا حتى على شبكة ضعيفة.

## التخصيص في دقيقة
- الألوان: أول ٢٠ سطرًا في `assets/css/style.css` (متغيّرات `:root`: البرقوقي `--brand`، الوردي `--accent`).
- النصوص: مباشرة في ملفات HTML.
- الصور: استبدل ما في `assets/img/` بنفس الأسماء.
- الشعار: نص «ل» داخل `.brand__mark` — استبدله بصورة أو حرف آخر.
- فتحات المواعيد: في `booking.html`، كل زر `<button class="slot">` هو فتحة؛ احذف أو أضف ما يطابق مواعيدك.

## ما لا يفعله القالب
- لا يشمل خادمًا أو قاعدة بيانات: الحجوزات تُحفظ في المتصفح فقط (ديمو)، ولا تُرسل لصالونك.
- لا يمنع الحجز المزدوج على نفس الفتحة بين زائرين مختلفين — هذا يحتاج خادمًا.
- لا يشمل بوابة دفع؛ الدفع في الصالون، والمكافآت ونقاط الولاء توضيحية.
- لا يرسل رسائل تذكير تلقائية (SMS/واتساب).

## الترخيص
الاستخدام بموجب **VIZORA Commercial License v1.0** (ترخيص VIZORA التجاري، الإصدار ١٫٠) — النص الكامل في [`LICENSE.md`](LICENSE.md). للباقة الكاملة (تعديل واستخدام في أعمال العملاء) تواصل معنا.

## الدعم
لا يتضمن الشراء فترة دعم. لأي سؤال قبل الشراء، أو لأي دعم لاحق يُتفق عليه كتابةً: واتساب +44 7426 112003.

---

### English summary
Five-page Arabic RTL salon booking website (home, services, team, booking, contact) plus an admin dashboard and a client portal, written in plain HTML/CSS/JS with no frameworks, no external fonts and no icon libraries. The booking page has a service/stylist/date picker, 19 time slots and a live price-and-duration summary. Demo logins are on `/demo/`. Install steps are in `INSTALL-ar.md` (Arabic). Licensed under the VIZORA commercial licence.
