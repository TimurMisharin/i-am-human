![I am human — خطوط بصمة إصبع ترسم وجهًا من الجانب وفي وسطها سنّ قلم أحمر](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · **🇸🇦&nbsp;العربية**<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

<div dir="rtl">

تحرّر إضافة **I am human** نصوصك في ChatGPT وCodex وتحافظ على أسلوبك والحقائق الواردة فيها.

| قبل التحرير | بعد التحرير |
| --- | --- |
| من المحتمل أن نحتاج إلى يومين إضافيين لإتمام عملية مراجعة الطلب. | قد نحتاج إلى يومين إضافيين لننتهي من مراجعة الطلب. |

## التثبيت في Codex CLI

<div dir="ltr">

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

</div>

افتح محادثة جديدة في Codex وجرّب هذا الطلب.

<div dir="ltr">

```text
$i-am-human:draft-and-edit-prose اختصر النص مع الحفاظ على صيغة الاحتمال.
من المحتمل أن نحتاج إلى يومين إضافيين لإتمام عملية مراجعة الطلب.
```

</div>

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ جرّب بنفسك

انسخ الطلب التالي إلى ChatGPT وألصق نصّك تحته. يمكنك تجربته حتى من دون الإضافة.

```text
اجعل النص أوضح وحافظ على أسلوبي وعلى جميع الحقائق.
صحّح الأخطاء واترك الجمل الواضحة كما هي.
أرسل النص المحرّر فقط.
```

## 📦 كيف تثبّت I am human في ChatGPT

1. [نزّل ملف ZIP](../dist/i-am-human-chatgpt.zip?raw=true) واتركه مضغوطًا.
2. في موقع [ChatGPT](https://chatgpt.com/) اختر <span dir="ltr">**Plugins → Add ZIP file**</span> ثم اختر الملف.
3. ابدأ محادثة جديدة واكتب `@` ثم اختر **I am human**. أرسل طلبك ونصّك في رسالة واحدة.

<details>
<summary>📁 لم يظهر خيار إضافة ZIP؟</summary>

[احفظ الدليل باسم `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) وأضفه إلى مشروع في ChatGPT. ألصق السطر التالي في <span dir="ltr">**Project settings → Instructions**</span> واحفظ التغييرات.

```text
عند الكتابة والتحرير، استخدم ملف i-am-human-project.txt واستعن فقط بأدلة اللغات التي تكتب بها أو تحرّرها.
```

[استيراد الإضافة](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [إعداد المشروع](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 طلبات أخرى يمكنك تجربتها</summary>

قد يختار ChatGPT أو Codex المحرّر تلقائيًا. يمكنك أيضًا كتابة طلبك بكلماتك.

| صيغة مختصرة | ما يمكنك طلبه |
| --- | --- |
| <span dir="ltr">`/human`</span> | تنقيح بسيط أو إعداد مسوّدة من ملاحظات |
| <span dir="ltr">`/human clean`</span> | إزالة المحارف غير المرئية التي أُدرجت عن طريق الخطأ دون تغيير الصياغة |
| <span dir="ltr">`/human rewrite`</span> | إعادة تنظيم النص وصياغته |
| <span dir="ltr">`/human review`</span> | إبداء الملاحظات دون إعادة الصياغة |
| <span dir="ltr">`/human proofread`</span> | تصحيح الأخطاء الواضحة فقط |
| <span dir="ltr">`/human on`</span> · <span dir="ltr">`/human off`</span> | تفضيل استخدام المحرّر أو إيقافه مؤقتًا في هذه المحادثة |
| <span dir="ltr">`/human skip`</span> | تجاوز التحرير في الطلب المرفق |
| <span dir="ltr">`/human status`</span> | عرض التفضيلات الظاهرة وما هو معلوم عن حالة الإضافة |

إذا لم يعمل أحد الاختصارات، فاكتب طلبك بكلماتك. يمكنك أن تطلب من Caveman الإيجاز في المحادثة ومن I am human المساعدة في كتابة رسالة.

</details>

<details>
<summary>💻 التثبيت في Codex والتذكير الاختياري</summary>

للتثبيت من الفرع `main`، الصق الأوامر التالية دفعة واحدة في الطرفية (zsh أو bash). تحتاج إلى Git وإصدار حديث من Codex CLI. على أجهزة Mac يبحث الأمر أيضًا عن الأداة المرفقة بتطبيق ChatGPT لسطح المكتب.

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

ابحث في النتيجة عن <span dir="ltr">`installed, enabled`</span>. ابدأ محادثة محلية جديدة واكتب <span dir="ltr">`$`</span> ثم اختر <span dir="ltr">`i-am-human:draft-and-edit-prose`</span>.

**تذكير اختياري.** راجع [أمر `SessionStart`](../plugins/i-am-human/hooks.json) وملفات بدء تشغيل الصدفة قبل السماح بتنفيذه في <span dir="ltr">`/hooks`</span>. يتطلب التذكير صدفة متوافقة مع POSIX. يمكنك تعطيله من القائمة نفسها ومتابعة استخدام المحرّر. ابدأ جلسة جديدة بعد إجراء أي تغيير.

لتحديث الدليل، نفّذ <span dir="ltr">`codex plugin marketplace upgrade i-am-human-local`</span>. راجع النسخة المثبّتة وأعد تثبيتها عند الحاجة. إذا تغيّر أمر التذكير، فراجعه قبل منحه الثقة مجددًا، ثم ابدأ جلسة جديدة.

لإزالة الإضافة، نفّذ <span dir="ltr">`codex plugin remove i-am-human@i-am-human-local`</span>. ولإلغاء تسجيل الدليل أيضًا، نفّذ <span dir="ltr">`codex plugin marketplace remove i-am-human-local`</span>.

</details>

<details>
<summary>🔒 الخصوصية والقيود</summary>

حدّث ملف ZIP وملف المشروع يدويًا. لا يتضمّن أيّ منهما تذكير Codex المحلي.

يعرض أمر التذكير رسالة ثابتة. يتجاهل المدخلات ولا يكتب ملفات ولا يرسل طلبات عبر الشبكة. لا تجمع الإضافة بيانات الاستخدام ولا تتطلب برامج إضافية. يعالج التطبيق النص وفق إعدادات الخصوصية الخاصة به.

قبل الإرسال، راجع الأسماء والأرقام والالتزامات والمقاطع التي تجمع بين لغات مختلفة.

[مرجع الأوامر](https://learn.chatgpt.com/docs/cli/reference) · [أوامر الأحداث](https://learn.chatgpt.com/docs/hooks)

</details>

---

12 لغة، منها الصينية بالكتابتين المبسّطة والتقليدية · `v0.4.0` · [رخصة MIT](../LICENSE)

</div>
