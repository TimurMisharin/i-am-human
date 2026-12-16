![I am human — خطوط بصمة إصبع ترسم وجهًا من الجانب وفي وسطها سنّ قلم أحمر](../assets/i-am-human.jpg)

[English](../README.md) · [עברית](README.he.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Eesti](README.et.md) · **العربية**

<div dir="rtl">

انسخ هذا الطلب إلى ChatGPT وألصق نصّك تحته.

```text
اجعل النص أوضح وحافظ على أسلوبي وعلى جميع الحقائق.
صحّح الأخطاء واترك الجمل الواضحة كما هي.
أرسل النص المحرّر فقط.
```

يمكنك استخدام الطلب دون تثبيت أي شيء. توفّر الإضافة أدلة للتحرير بست لغات.

## كيف تثبّت I am human في ChatGPT

1. [نزّل ملف ZIP](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip) واتركه مضغوطًا.
2. في موقع [ChatGPT](https://chatgpt.com/) اختر <span dir="ltr">**Plugins → Add ZIP file**</span> ثم اختر الملف.
3. ابدأ محادثة جديدة واكتب `@` ثم اختر **I am human**.

<details>
<summary>لم يظهر خيار إضافة ZIP؟</summary>

[نزّل الدليل](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt) وأضفه إلى مشروع في ChatGPT. ألصق السطر التالي في <span dir="ltr">**Project settings → Instructions**</span> واحفظ التغييرات.

```text
عند الكتابة والتحرير، استخدم ملف i-am-human-project.txt ودليل اللغة التي أكتب بها.
```

[استيراد الإضافة](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [إعداد المشروع](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>طلبات أخرى يمكنك تجربتها</summary>

قد يختار ChatGPT أو Codex المحرّر تلقائيًا. يمكنك أيضًا كتابة طلبك بكلماتك.

| صيغة مختصرة | ما يمكنك طلبه |
| --- | --- |
| <span dir="ltr">`/human`</span> | تنقيح بسيط أو إعداد مسوّدة من ملاحظات |
| <span dir="ltr">`/human rewrite`</span> | إعادة تنظيم النص وصياغته |
| <span dir="ltr">`/human review`</span> | إبداء الملاحظات دون إعادة الصياغة |
| <span dir="ltr">`/human proofread`</span> | تصحيح الأخطاء الواضحة فقط |
| <span dir="ltr">`/human on`</span> · <span dir="ltr">`/human off`</span> | تفضيل استخدام المحرّر أو إيقافه مؤقتًا في هذه المحادثة |
| <span dir="ltr">`/human skip`</span> | تجاوز التحرير في الطلب المرفق |
| <span dir="ltr">`/human status`</span> | عرض التفضيلات الظاهرة وما هو معلوم عن حالة الإضافة |

هذه صيغ لطلبات تكتبها في المحادثة. إذا تعامل التطبيق معها بوصفها أوامر، فاكتب طلبك بكلماتك. تسري التفضيلات ما دامت ظاهرة في سياق المحادثة. يمكن أن يختصر Caveman ردود المحادثة بينما يراعي المحرّر النبرة التي تناسب متلقّي الرسالة. تحافظ المهارة على المصطلحات المتخصصة ولا تتحكم في إعدادات الإضافات الأخرى أو ترتيب تشغيلها.

</details>

<details>
<summary>التثبيت في Codex والتذكير الاختياري</summary>

تحتاج إلى Git وإصدار حديث من Codex CLI. الصق الأوامر التالية دفعة واحدة في الطرفية (zsh أو bash). على أجهزة Mac يبحث الأمر أيضًا عن واجهة سطر الأوامر المرفقة بتطبيق ChatGPT لسطح المكتب.

<div dir="ltr">

```sh
(
  if ! command -v codex >/dev/null 2>&1; then
    PATH="/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin:$PATH"
  fi
  codex plugin marketplace add TimurMisharin/i-am-human --ref main &&
  codex plugin add i-am-human@i-am-human-local &&
  codex plugin list --marketplace i-am-human-local
)
```

</div>

ابحث في النتيجة عن <span dir="ltr">`installed, enabled`</span>. ابدأ محادثة محلية جديدة واكتب <span dir="ltr">`$`</span> ثم اختر <span dir="ltr">`i-am-human:draft-and-edit-prose`</span>. إذا كانت المهارة موجودة بالفعل في القائمة، فلا حاجة لإعادة التثبيت.

### تذكير اختياري في بداية الجلسة · في Codex المحلي فقط

يتضمن [ملف تعريف الإضافة](../plugins/i-am-human/plugin.json) أمرًا متزامنًا واحدًا يعمل عند حدث `SessionStart`. يضيف الأمر تذكيرًا ثابتًا إلى سياق النموذج، ومهلة تنفيذه ثانية واحدة. لا يبدأ التذكير تحرير النص ولا يضمن اختيار المهارة.

افتح **Settings → Hooks** في تطبيق سطح المكتب أو اكتب <span dir="ltr">`/hooks`</span> في واجهة سطر الأوامر. راجع الأمر وما يُنفّذ عند بدء تشغيل الصدفة قبل منحه الثقة. لإيقاف التذكيرات، عطّل فقط بند `SessionStart` الخاص بهذه الإضافة في <span dir="ltr">`/hooks`</span>. تظل المهارة متاحة. ابدأ جلسة جديدة بعد التغيير، فقد يبقى التذكير في سياق المحادثات السابقة.

### التحديث والإزالة

لتحديث الدليل، نفّذ <span dir="ltr">`codex plugin marketplace upgrade i-am-human-local`</span>. راجع النسخة المثبّتة وأعد تثبيتها عند الحاجة. إذا تغيّر أمر التذكير، فراجعه قبل منحه الثقة مجددًا، ثم ابدأ جلسة جديدة.

لإزالة الإضافة، نفّذ <span dir="ltr">`codex plugin remove i-am-human@i-am-human-local`</span>. ولإلغاء تسجيل الدليل أيضًا، نفّذ <span dir="ltr">`codex plugin marketplace remove i-am-human-local`</span>.

</details>

<details>
<summary>الخصوصية والقيود</summary>

تحتاج نسخة ZIP إلى تحديث يدوي. يتوفر التذكير في Codex المحلي فقط.

يتجاهل أمر التذكير مدخلاته ولا يكتب ملفات ولا يرسل طلبات عبر الشبكة. لا تعتمد الإضافة على خدمات خارجية أو حزم برمجية إضافية ولا تجمع بيانات استخدام. يعالج التطبيق طلباتك وفق إعدادات الخصوصية الخاصة به، وقد يعمل النموذج على خادم بعيد.

جرى اختبار الإصدار **0.1.0** على نظام macOS بجهاز Mac مزوّد بشريحة Apple Silicon باستخدام Codex CLI بالإصدار <span dir="ltr">`0.178.0-alpha.5`</span>. أكّد مطوّر الإضافة أن المهارة والتذكير المصرّح به عملا في جلسة فعلية. يتطلب التذكير صدفة متوافقة مع POSIX. لم تُختبر المنصات والصدفات الأخرى بعد.

تدعم OpenAI هذه الأوامر المضمّنة في الإضافات المثبّتة يدويًا في تطبيق Codex لسطح المكتب. لا تستطيع المهام التي تُدار سحابيًا تشغيل التذكير المحلي. ولا تقبل OpenAI الإضافات التي تتضمن هذه الأوامر في دليلها العام. يعتمد التوفّر على التطبيق وسياسة مساحة العمل. قبل مشاركة النص، راجع الأسماء والأرقام والالتزامات والمقاطع التي تجمع بين اتجاهَي الكتابة.

[بنية الإضافة](https://developers.openai.com/plugins/build/plugins) · [مرجع الأوامر](https://learn.chatgpt.com/docs/cli/reference) · [أوامر الأحداث](https://learn.chatgpt.com/docs/hooks) · [اختيار المهارة](https://learn.chatgpt.com/docs/skills-and-plugins)

</details>

[رخصة MIT](../LICENSE)

</div>
