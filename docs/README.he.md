![I am human — קווי טביעת אצבע יוצרים פרופיל של פנים ובמרכזו ציפורן עט אדומה](../assets/i-am-human.jpg)

[English](../README.md) · **עברית** · [Русский](README.ru.md) · [Українська](README.uk.md) · [Eesti](README.et.md) · [العربية](README.ar.md)

<div dir="rtl">

העתיקו את הבקשה ל־ChatGPT והדביקו מתחתיה את הטקסט שלכם.

```text
נסחו את הטקסט בצורה ברורה יותר. שמרו על הסגנון שלי ועל כל העובדות.
תקנו טעויות והשאירו משפטים ברורים כמו שהם.
החזירו רק את הטקסט הערוך.
```

הבקשה עובדת גם בלי התקנה. התוסף מוסיף הנחיות לעריכה בשש שפות.

## איך מתקינים את I am human ב־ChatGPT

1. [הורידו את קובץ ה־ZIP](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip) והשאירו אותו דחוס.
2. באתר [ChatGPT](https://chatgpt.com/) פתחו את <span dir="ltr">**Plugins → Add ZIP file**</span> ובחרו בקובץ.
3. פתחו שיחה חדשה, הקלידו `@` ובחרו ב־**I am human**.

<details>
<summary>אין אפשרות להוסיף ZIP?</summary>

[הורידו את המדריך](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt) והוסיפו אותו לפרויקט ב־ChatGPT. הדביקו את השורה הבאה תחת <span dir="ltr">**Project settings → Instructions**</span> ושמרו את השינויים.

```text
בכתיבה ובעריכה יש להיעזר בקובץ i-am-human-project.txt ובמדריך לשפה שלי.
```

[ייבוא תוסף](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [הגדרת פרויקט](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>מה עוד אפשר לבקש</summary>

לפעמים ChatGPT או Codex יבחרו בעורך אוטומטית. אפשר גם לנסח את הבקשה במילים שלכם.

| קיצור בשיחה | מה אפשר לבקש |
| --- | --- |
| <span dir="ltr">`/human`</span> | עריכה קלה או ניסוח טיוטה לפי נקודות |
| <span dir="ltr">`/human rewrite`</span> | שינוי המבנה ושכתוב הטקסט |
| <span dir="ltr">`/human review`</span> | משוב בלי לשכתב |
| <span dir="ltr">`/human proofread`</span> | תיקון טעויות ברורות בלבד |
| <span dir="ltr">`/human on`</span> · <span dir="ltr">`/human off`</span> | העדפה או השהיה של העריכה בשיחה הנוכחית |
| <span dir="ltr">`/human skip`</span> | דילוג על העריכה בבקשה המצורפת |
| <span dir="ltr">`/human status`</span> | הצגת ההעדפות הגלויות ומה שידוע על מצב התוסף |

הקיצורים הם בקשות שאפשר לכתוב בצ׳אט. אם היישום מפרש אותם כפקודות, אפשר לנסח את הבקשה במילים שלכם. ההעדפות תקפות כל עוד הן מופיעות בהקשר השיחה. למשל, Caveman יכול לקצר את התשובות בצ׳אט בזמן שהתוסף מתאים את סגנון המכתב לנמען. המיומנות שומרת על המינוח המקצועי ולא משנה את ההגדרות של תוספים אחרים או את סדר הפעלתם.

</details>

<details>
<summary>התקנה ב־Codex ותזכורת אופציונלית</summary>

צריך Git וגרסה עדכנית של Codex CLI. הדביקו את כל הקטע במסוף (zsh או bash). ב־Mac הפקודה מחפשת את כלי שורת הפקודה גם בתוך יישום ChatGPT למחשב.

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

חפשו בפלט את המילים <span dir="ltr">`installed, enabled`</span>. פתחו שיחה מקומית חדשה, הקלידו <span dir="ltr">`$`</span> ובחרו ב־<span dir="ltr">`i-am-human:draft-and-edit-prose`</span>. אם המיומנות כבר מופיעה ברשימה, אין צורך להתקין שוב.

### תזכורת אופציונלית בתחילת השיחה · רק ב־Codex המקומי

[קובץ ההגדרות של התוסף](../plugins/i-am-human/plugin.json) כולל מנגנון סינכרוני אחד מסוג `SessionStart`. הוא מוסיף להקשר של המודל תזכורת בנוסח קבוע. זמן הריצה מוגבל לשנייה אחת. התזכורת לא מתחילה לערוך בעצמה ולא מבטיחה שהמודל יבחר במיומנות.

פותחים את **Settings → Hooks** ביישום למחשב או מקלידים <span dir="ltr">`/hooks`</span> ב־CLI. לפני שנותנים אישור, בודקים את הפקודה ואת מה שרץ עם הפעלת מעטפת הפקודות. כדי להפסיק את התזכורות, משביתים ב־<span dir="ltr">`/hooks`</span> רק את הרשומה `SessionStart` של התוסף הזה. המיומנות נשארת זמינה. אחרי השינוי פותחים שיחה חדשה כי התזכורת עשויה להישאר בהקשר של שיחה קודמת.

### עדכון והסרה

לרענון הקטלוג מריצים <span dir="ltr">`codex plugin marketplace upgrade i-am-human-local`</span>. בודקים את העותק המותקן ומתקינים אותו מחדש במידת הצורך. אם פקודת התזכורת השתנתה, בודקים אותה לפני מתן אישור מחדש ופותחים שיחה חדשה.

להסרת התוסף מריצים <span dir="ltr">`codex plugin remove i-am-human@i-am-human-local`</span>. כדי להסיר גם את רישום הקטלוג מריצים <span dir="ltr">`codex plugin marketplace remove i-am-human-local`</span>.

</details>

<details>
<summary>פרטיות ומגבלות</summary>

את הגרסה מקובץ ה־ZIP מעדכנים ידנית. התזכורת זמינה רק ב־Codex המקומי.

פקודת התזכורת מתעלמת מהקלט, לא כותבת קבצים ולא שולחת בקשות ברשת. התוסף לא מוסיף איסוף נתוני שימוש, שירותים חיצוניים או תלויות נוספות. היישום עדיין מעבד את הבקשות לפי הגדרות הפרטיות שלו, והמודל עשוי לפעול בשרת מרוחק.

גרסה **0.1.0** נבדקה ב־macOS על מחשב Mac עם שבב Apple Silicon ועם Codex CLI בגרסה <span dir="ltr">`0.178.0-alpha.5`</span>. מפתח התוסף אישר שהמיומנות והתזכורת שאושרה פעלו בשיחה אמיתית. התזכורת דורשת מעטפת פקודות תואמת POSIX. פלטפורמות ומעטפות אחרות טרם נבדקו.

חברת OpenAI תומכת במנגנוני הפעלה כאלה בתוספים שמותקנים ידנית ביישום Codex למחשב. משימות שמנוהלות בענן לא יכולות להפעיל את התזכורת המקומית. תוספים שכוללים מנגנונים כאלה אינם זכאים להופיע בקטלוג הציבורי של OpenAI. הזמינות תלויה ביישום ובמדיניות סביבת העבודה. לפני שיתוף הטקסט כדאי לבדוק שמות, מספרים, התחייבויות וקטעים שמשלבים כיווני כתיבה שונים.

[מבנה התוסף](https://developers.openai.com/plugins/build/plugins) · [פקודות CLI](https://learn.chatgpt.com/docs/cli/reference) · [מנגנוני הפעלה](https://learn.chatgpt.com/docs/hooks) · [בחירת מיומנות](https://learn.chatgpt.com/docs/skills-and-plugins)

</details>

[רישיון MIT](../LICENSE)

</div>
