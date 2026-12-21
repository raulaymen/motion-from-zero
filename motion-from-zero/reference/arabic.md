# دليل الكتابة العربي
- حط `dir="rtl"` و`lang="ar"`. متقلبش النص بإيدك ومتستخدمش مكتبات بتعكس الحروف.
- **متفصلش الكلمة حروف** في عناصر منفصلة: الحروف بتتقطع. حرك الكلمة كاملة، أو استخدم قناع `clip-path` يكشفها من اليمين.
- متحطش `letter-spacing` على العربي أبدا.
- حمل الخط من ملف جوه المشروع بـ `@font-face` واستنى `document.fonts.ready` قبل أول فريم.
- في canvas: `ctx.direction='rtl'` و`textAlign='center'`.
- سيب مسافة فوق وتحت (line-height 1.4 أو أكتر) عشان النقط والهمزات متتقصش.
- كلمة إنجليزي جوه جملة عربي: حطها في `<bdi>`.
- من غير تشكيل على الشاشة، إلا لو الكلمة ليها قرايتين.
- افحص كل كلمة على الشاشة مقابل النص قبل التسليم.

## خطوط مجانية (رخصة OFL، من Google Fonts)
عناوين: Katibeh (كاتبة، إيد دافية)، Lalezar، Aref Ruqaa، Reem Kufi، Lemonada، Changa، Rakkas
نص: Alexandria، Cairo، Tajawal، Almarai، IBM Plex Sans Arabic، Markazi Text، Amiri، Noto Kufi Arabic

**ورقة الخطوط**: `python scripts/fonts.py <فولدر>` بيعمل صفحة فيها كل خط مكتوب بنفسه (محتاجة نت عشان تعرض). لما يختار: نزل ملف الخط من صفحته على Google Fonts باستئذان، وحطه في `assets/fonts/`، واكتبه في `TASTE.md`.
