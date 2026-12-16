![I am human — קווי טביעת אצבע יוצרים פרופיל של פנים ובמרכזו ציפורן עט אדומה](../assets/i-am-human.jpg)

[English](../README.md) · **עברית** · [Русский](README.ru.md) · [Українська](README.uk.md) · [Eesti](README.et.md) · [العربية](README.ar.md)

<div dir="rtl">

# עריכה שמשאירה את הקול שלכם בטקסט

התוסף **I am human** עוזר לנסח, לערוך, להגיה ולתרגם טקסטים ב־ChatGPT ובשיחות מקומיות ב־Codex. אפשר גם לבקש משוב בלי לשנות את הטקסט. [מיומנות עריכה אחת](../plugins/i-am-human/skills/draft-and-edit-prose/SKILL.md) נעזרת לפי הצורך במדריכים לאנגלית, עברית, רוסית, אוקראינית, אסטונית וערבית. ההנחיה למודל היא לשמור על העובדות ולהשאיר ניסוחים ברורים כפי שהם.

> **לפני** · אנחנו עדיין בודקים את הנושא. נמסור לכם עדכון לגבי התקדמות הבדיקה עד יום שישי.<br>
> **אחרי** · אנחנו עדיין בודקים את הנושא. עד יום שישי נעדכן אתכם איך הבדיקה מתקדמת.

## איך מתחילים ב־ChatGPT

1. [הורידו את קובץ ה־ZIP של התוסף](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip). השאירו אותו דחוס.
2. ב[אתר ChatGPT](https://chatgpt.com/) פתחו את <span dir="ltr">**Plugins → Add ZIP file**</span> ובחרו בקובץ <span dir="ltr">`i-am-human-chatgpt.zip`</span>. אם מופיע הכפתור **Install plugin**, לחצו עליו.
3. פתחו שיחה חדשה, הקלידו <span dir="ltr">`@`</span> ובחרו ב־**I am human**. נסו את הבקשה הבאה.

```text
תקנו רק את ההתאמה בין הנושא לפועל. שמרו על המועד המקורי. ״אנחנו ישלח את הדוח עד יום שישי.״
```

התיקון הצפוי הוא ״אנחנו נשלח את הדוח עד יום שישי.״

הקובץ כולל את כל ששת מדריכי השפה. העדכונים ידניים. התזכורת זמינה ב־Codex המקומי.

### אין אפשרות להוסיף ZIP? אפשר להשתמש בפרויקט ב־ChatGPT

[הורידו את המדריך כקובץ טקסט](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt) והוסיפו אותו למקורות בפרויקט. פתחו את <span dir="ltr">**⋯ → Project settings → Instructions**</span> והוסיפו את השורה הבאה. שמרו ונסו את הדוגמה בשיחה חדשה בפרויקט. המדריך יחול רק על הפרויקט הזה.

```text
בכתיבה ובעריכה יש להיעזר בקובץ i-am-human-project.txt ובמדריך לשפה המתאימה. חשוב לשמור על המשמעות, על העובדות ועל הסגנון שלי.
```

[ייבוא תוסף](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [הגדרת פרויקט](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## התקנה מקומית ב־Codex

צריך Git וגרסה עדכנית של Codex CLI. הדביקו את כל הקטע במסוף (zsh או bash). ב־Mac הפקודה מחפשת את כלי שורת הפקודה גם בתוך יישום ChatGPT למחשב.

</div>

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

<div dir="rtl">

חפשו בפלט את המילים <span dir="ltr">`installed, enabled`</span>. פתחו שיחה מקומית חדשה, הקלידו <span dir="ltr">`$`</span> ובחרו ב־<span dir="ltr">`i-am-human:draft-and-edit-prose`</span>. אם המיומנות כבר מופיעה ברשימה, אין צורך להתקין שוב.

## איך משתמשים בתוסף

```text
אפשר לקצר את ההודעה הזו? ״אנחנו עדיין בודקים את הנושא. נמסור לכם עדכון לגבי התקדמות הבדיקה עד יום שישי.״ חשוב לשמור על ההבטחה לעדכן עד יום שישי בלי להבטיח שהבעיה תיפתר עד אז.
```

לפי תוכן הבקשה, Codex עשוי לבחור במיומנות אוטומטית. לבחירה ידנית מקלידים `$` ובוחרים ב־<span dir="ltr">`i-am-human:draft-and-edit-prose`</span>. אם המיומנות זמינה בסביבת העבודה שלכם ב־ChatGPT, אפשר לבחור בה באמצעות `@`. התקנה מקומית לא יוצרת עותק בענן.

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

## תזכורת אופציונלית בתחילת השיחה · רק ב־Codex המקומי

[קובץ ההגדרות של התוסף](../plugins/i-am-human/plugin.json) כולל מנגנון סינכרוני אחד מסוג `SessionStart`. הוא מוסיף להקשר של המודל תזכורת בנוסח קבוע. זמן הריצה מוגבל לשנייה אחת. התזכורת לא מתחילה לערוך בעצמה ולא מבטיחה שהמודל יבחר במיומנות.

פותחים את **Settings → Hooks** ביישום למחשב או מקלידים <span dir="ltr">`/hooks`</span> ב־CLI. לפני שנותנים אישור, בודקים את הפקודה ואת מה שרץ עם הפעלת מעטפת הפקודות. כדי להפסיק את התזכורות, משביתים ב־<span dir="ltr">`/hooks`</span> רק את הרשומה `SessionStart` של התוסף הזה. המיומנות נשארת זמינה. אחרי השינוי פותחים שיחה חדשה כי התזכורת עשויה להישאר בהקשר של שיחה קודמת.

## פרטיות ומגבלות

פקודת התזכורת מתעלמת מהקלט, לא כותבת קבצים ולא שולחת בקשות ברשת. התוסף לא מוסיף איסוף נתוני שימוש, שירותים חיצוניים או תלויות נוספות. היישום עדיין מעבד את הבקשות לפי הגדרות הפרטיות שלו, והמודל עשוי לפעול בשרת מרוחק.

גרסה **0.1.0** נבדקה ב־macOS על מחשב Mac עם שבב Apple Silicon ועם Codex CLI בגרסה <span dir="ltr">`0.178.0-alpha.5`</span>. מפתח התוסף אישר שהמיומנות והתזכורת שאושרה פעלו בשיחה אמיתית. התזכורת דורשת מעטפת פקודות תואמת POSIX. פלטפורמות ומעטפות אחרות טרם נבדקו.

חברת OpenAI תומכת במנגנוני הפעלה כאלה בתוספים שמותקנים ידנית ביישום Codex למחשב. משימות שמנוהלות בענן לא יכולות להפעיל את התזכורת המקומית. תוספים שכוללים מנגנונים כאלה אינם זכאים להופיע בקטלוג הציבורי של OpenAI. הזמינות תלויה ביישום ובמדיניות סביבת העבודה. לפני שיתוף הטקסט כדאי לבדוק שמות, מספרים, התחייבויות וקטעים שמשלבים כיווני כתיבה שונים.

## עדכון והסרה · רק ב־Codex המקומי

לרענון הקטלוג מריצים <span dir="ltr">`codex plugin marketplace upgrade i-am-human-local`</span>. בודקים את העותק המותקן ומתקינים אותו מחדש במידת הצורך. אם פקודת התזכורת השתנתה, בודקים אותה לפני מתן אישור מחדש ופותחים שיחה חדשה.

להסרת התוסף מריצים <span dir="ltr">`codex plugin remove i-am-human@i-am-human-local`</span>. כדי להסיר גם את רישום הקטלוג מריצים <span dir="ltr">`codex plugin marketplace remove i-am-human-local`</span>.

[רישיון MIT](../LICENSE) · [מבנה התוסף](https://developers.openai.com/plugins/build/plugins) · [פקודות CLI](https://learn.chatgpt.com/docs/cli/reference) · [מנגנוני הפעלה](https://learn.chatgpt.com/docs/hooks) · [בחירת מיומנות](https://learn.chatgpt.com/docs/skills-and-plugins)

</div>
