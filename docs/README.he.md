![I am human — קווי טביעת אצבע יוצרים פרופיל של פנים ובמרכזו ציפורן עט אדומה](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · **🇮🇱&nbsp;עברית** · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

<div dir="rtl">

התוסף **I am human** עורך טקסטים ב־ChatGPT וב־Codex ושומר על הסגנון שלכם ועל העובדות.

| לפני העריכה | אחרי העריכה |
| --- | --- |
| נבקשכם לדאוג להעברת שני הטפסים אלינו עד ליום חמישי. | אנא שלחו לנו את שני הטפסים עד יום חמישי. |

## התקנה ב־Codex CLI

<div dir="ltr">

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

</div>

פתחו צ׳אט חדש ב־Codex ונסו את הבקשה הבאה.

<div dir="ltr">

```text
$i-am-human:draft-and-edit-prose קצר את ההודעה בלי לשנות את הטון או את המועד.
נבקשכם לדאוג להעברת שני הטפסים אלינו עד ליום חמישי.
```

</div>

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ נסו בעצמכם

העתיקו את הבקשה הבאה ל־ChatGPT והדביקו מתחתיה את הטקסט שלכם. אפשר לנסות גם בלי התוסף.

```text
נסחו את הטקסט בצורה ברורה יותר. שמרו על הסגנון שלי ועל כל העובדות.
תקנו טעויות והשאירו משפטים ברורים כמו שהם.
החזירו רק את הטקסט הערוך.
```

## 📦 איך מתקינים את I am human ב־ChatGPT

1. [הורידו את קובץ ה־ZIP](../dist/i-am-human-chatgpt.zip?raw=true) והשאירו אותו דחוס.
2. באתר [ChatGPT](https://chatgpt.com/) פתחו את <span dir="ltr">**Plugins → Add ZIP file**</span> ובחרו בקובץ.
3. פתחו שיחה חדשה, הקלידו `@` ובחרו ב־**I am human**. הדביקו את הבקשה ואת הטקסט ושלחו אותם יחד.

<details>
<summary>📁 אין אפשרות להוסיף ZIP?</summary>

[שמרו את המדריך בשם `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) והוסיפו אותו לפרויקט ב־ChatGPT. הדביקו את השורה הבאה תחת <span dir="ltr">**Project settings → Instructions**</span> ושמרו את השינויים.

```text
בכתיבה ובעריכה יש להיעזר בקובץ i-am-human-project.txt ולבחור רק במדריכים לשפות שבהן כותבים או עורכים.
```

[ייבוא תוסף](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [הגדרת פרויקט](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 מה עוד אפשר לבקש</summary>

לפעמים ChatGPT או Codex יבחרו בעורך אוטומטית. אפשר גם לנסח את הבקשה במילים שלכם.

| קיצור בשיחה | מה אפשר לבקש |
| --- | --- |
| <span dir="ltr">`/human`</span> | עריכה קלה או ניסוח טיוטה לפי נקודות |
| <span dir="ltr">`/human clean`</span> | הסרת תווים בלתי נראים שנוספו בטעות בלי לשנות את הניסוח |
| <span dir="ltr">`/human rewrite`</span> | שינוי המבנה ושכתוב הטקסט |
| <span dir="ltr">`/human review`</span> | משוב בלי לשכתב |
| <span dir="ltr">`/human proofread`</span> | תיקון טעויות ברורות בלבד |
| <span dir="ltr">`/human on`</span> · <span dir="ltr">`/human off`</span> | העדפה או השהיה של העריכה בשיחה הנוכחית |
| <span dir="ltr">`/human skip`</span> | דילוג על העריכה בבקשה המצורפת |
| <span dir="ltr">`/human status`</span> | הצגת ההעדפות הגלויות ומה שידוע על מצב התוסף |

אם קיצור לא עובד, כתבו את הבקשה במילים שלכם. אפשר לבקש מ־Caveman לענות בקצרה בצ׳אט ומ־I am human לעזור בניסוח מכתב.

</details>

<details>
<summary>💻 התקנה ב־Codex ותזכורת אופציונלית</summary>

להתקנה מהענף `main`, הדביקו את כל הקטע במסוף (zsh או bash). צריך Git וגרסה עדכנית של Codex CLI. ב־Mac הפקודה מחפשת את הכלי גם ביישום ChatGPT למחשב.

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

חפשו בפלט את המילים <span dir="ltr">`installed, enabled`</span>. פתחו שיחה מקומית חדשה, הקלידו <span dir="ltr">`$`</span> ובחרו ב־<span dir="ltr">`i-am-human:draft-and-edit-prose`</span>.

**תזכורת לבחירתכם.** לפני שתאשרו את ההפעלה דרך <span dir="ltr">`/hooks`</span>, בדקו את [הפקודה `SessionStart`](../plugins/i-am-human/hooks.json) ואת קובצי האתחול של מעטפת הפקודות. התזכורת דורשת מעטפת שתומכת ב־POSIX. אפשר לכבות אותה באותו תפריט ולהמשיך להשתמש בעורך. אחרי שינוי פתחו שיחה חדשה.

לרענון הקטלוג מריצים <span dir="ltr">`codex plugin marketplace upgrade i-am-human-local`</span>. בודקים את העותק המותקן ומתקינים אותו מחדש במידת הצורך. אם פקודת התזכורת השתנתה, בודקים אותה לפני מתן אישור מחדש ופותחים שיחה חדשה.

להסרת התוסף מריצים <span dir="ltr">`codex plugin remove i-am-human@i-am-human-local`</span>. כדי להסיר גם את רישום הקטלוג מריצים <span dir="ltr">`codex plugin marketplace remove i-am-human-local`</span>.

</details>

<details>
<summary>🔒 פרטיות ומגבלות</summary>

את קובץ ה־ZIP ואת הקובץ לפרויקט מעדכנים ידנית. שניהם מגיעים בלי התזכורת של Codex המקומי.

פקודת התזכורת מציגה הודעה קבועה. היא מתעלמת מהקלט, לא כותבת קבצים ולא שולחת בקשות ברשת. התוסף לא אוסף נתוני שימוש ולא דורש תוכנות נוספות. היישום מעבד את הטקסט לפי הגדרות הפרטיות שלו.

לפני השליחה בדקו שמות, מספרים, התחייבויות וקטעים שמשלבים כמה שפות.

[פקודות CLI](https://learn.chatgpt.com/docs/cli/reference) · [מנגנוני הפעלה](https://learn.chatgpt.com/docs/hooks)

</details>

---

12 שפות, כולל סינית בכתב מפושט ובכתב מסורתי · `v0.4.0` · [רישיון MIT](../LICENSE)

</div>
