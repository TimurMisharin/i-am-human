![I am human — профіль людини з ліній відбитка пальця й червоне перо в центрі](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · **🇺🇦&nbsp;Українська** · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** допомагає редагувати тексти в ChatGPT і Codex, зберігаючи ваш стиль і всі факти.

| Було | Стало |
| --- | --- |
| Повідомляємо, що 7 квітня ми здійснили повернення коштів за обидва квитки. | 7 квітня ми повернули гроші за обидва квитки. |

## Встановлення в Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Відкрийте новий чат у Codex і спробуйте такий запит.

```text
$i-am-human:draft-and-edit-prose Скороти повідомлення. Збережи дату й кількість квитків.
Повідомляємо, що 7 квітня ми здійснили повернення коштів за обидва квитки.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Спробуйте на своєму тексті

Вставте цей запит у ChatGPT, а під ним — свій текст. Запит працює й без плагіна.

```text
Зроби текст зрозумілішим. Збережи мій стиль і всі факти.
Виправ помилки. Вдалі речення залиш без змін.
Надішли лише готовий текст.
```

## 📦 Як установити I am human у ChatGPT

1. [Завантажте ZIP](../dist/i-am-human-chatgpt.zip?raw=true). Не розпаковуйте архів.
2. У [вебверсії ChatGPT](https://chatgpt.com/) відкрийте **Plugins → Add ZIP file** і виберіть архів.
3. Почніть новий чат, введіть `@` і виберіть **I am human**. Надішліть запит і текст одним повідомленням.

<details>
<summary>📁 Немає пункту «Add ZIP file»?</summary>

[Збережіть посібник як `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) і додайте його до проєкту ChatGPT. Вставте цей текст у **Project settings → Instructions** і збережіть зміни.

```text
Для написання й редагування тексту користуйся файлом i-am-human-project.txt. Вибирай лише розділи для тих мов, якими потрібно писати чи редагувати.
```

[Імпорт плагіна](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Налаштування проєкту](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Про що ще можна попросити</summary>

ChatGPT або Codex може вибрати редактор автоматично. Можна просто написати прохання своїми словами.

| Короткий запит | Про що попросити |
| --- | --- |
| `/human` | Злегка відредагувати текст або скласти чернетку за нотатками |
| `/human clean` | Видалити випадково вставлені невидимі символи, зберігши формулювання |
| `/human rewrite` | Змінити структуру й переписати текст |
| `/human review` | Дати зауваження без правок |
| `/human proofread` | Виправити лише очевидні помилки |
| `/human on` · `/human off` | Надавати перевагу редактору або призупинити його в цьому чаті |
| `/human skip` | Пропустити редагування для поточного запиту |
| `/human status` | Описати видимі налаштування й відомий стан |

Якщо скорочення не спрацює, напишіть прохання своїми словами. Можна попросити Caveman відповідати в чаті стисло, а I am human — допомогти з листом.

</details>

<details>
<summary>💻 Установлення в Codex і нагадування</summary>

Щоб установити версію з `main`, вставте весь блок у термінал (zsh або bash). Потрібні Git і нова версія Codex CLI. На Mac команда також шукає CLI у застосунку ChatGPT для комп’ютера.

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

Перевірте, чи є в списку `installed, enabled`. У новому локальному чаті введіть `$` і виберіть `i-am-human:draft-and-edit-prose`.

**Нагадування за бажанням.** Перш ніж дозволити запуск у `/hooks`, перевірте [команду `SessionStart`](../plugins/i-am-human/hooks.json) і файли запуску оболонки. Потрібна оболонка з підтримкою POSIX. У `/hooks` можна вимкнути нагадування й далі користуватися редактором. Після змін відкрийте новий чат.

Оновіть каталог командою `codex plugin marketplace upgrade i-am-human-local`. Перевірте встановлену копію й за потреби перевстановіть плагін. Якщо хук змінився, перевірте його перед повторним запуском. Почніть новий сеанс.

Щоб видалити плагін, виконайте `codex plugin remove i-am-human@i-am-human-local`. Щоб також вилучити каталог, виконайте `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>🔒 Конфіденційність і обмеження</summary>

ZIP і файл для проєкту потрібно оновлювати вручну. Вони не містять нагадування для локального Codex.

Команда нагадування виводить той самий текст, ігнорує вхідні дані, не записує файлів і не звертається до мережі. Плагін не збирає статистики й не потребує додаткових програм. Застосунок обробляє текст відповідно до власних налаштувань конфіденційності.

Перед надсиланням перевірте імена, числа, обіцянки й уривки різними мовами.

[Команди CLI](https://learn.chatgpt.com/docs/cli/reference) · [Хуки](https://learn.chatgpt.com/docs/hooks)

</details>

---

12 мов, зокрема китайська зі спрощеними й традиційними ієрогліфами · `v0.4.0` · [Ліцензія MIT](../LICENSE)
