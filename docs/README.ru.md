![I am human — профиль лица из линий отпечатка пальца с красным пером в центре](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · **🇷🇺&nbsp;Русский** · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** помогает редактировать тексты в ChatGPT и Codex, сохраняя ваш стиль и все факты.

| Было | Стало |
| --- | --- |
| Сообщаем, что 12 мая мы произвели оплату обоих счетов. | 12 мая мы оплатили оба счёта. |

## Установка в Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Откройте новый чат в Codex и попробуйте такой запрос.

```text
$i-am-human:draft-and-edit-prose Сократи сообщение. Сохрани дату и количество счетов.
Сообщаем, что 12 мая мы произвели оплату обоих счетов.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Попробуйте на своём тексте

Вставьте этот запрос в ChatGPT, а под ним — свой текст. Запрос работает и без плагина.

```text
Сделай текст понятнее. Сохрани мой стиль и все факты.
Исправь ошибки. Удачные фразы оставь как есть.
Пришли только готовый текст.
```

## 📦 Как установить I am human в ChatGPT

1. [Скачайте ZIP](../dist/i-am-human-chatgpt.zip?raw=true). Не распаковывайте архив.
2. В [веб-версии ChatGPT](https://chatgpt.com/) откройте **Plugins → Add ZIP file** и выберите архив.
3. Откройте новый чат, введите `@` и выберите **I am human**. Отправьте запрос и текст одним сообщением.

<details>
<summary>📁 Нет пункта «Add ZIP file»?</summary>

[Сохраните руководство как `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) и добавьте его в проект ChatGPT. Вставьте этот текст в **Project settings → Instructions** и сохраните изменения.

```text
Для работы с текстом используй i-am-human-project.txt. Выбирай только разделы для тех языков, на которых нужно писать или редактировать.
```

[Импорт плагина](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Настройка проекта](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Что ещё можно попросить</summary>

ChatGPT или Codex может выбрать редактор автоматически. Можно просто написать просьбу своими словами.

| Короткий запрос | Что попросить |
| --- | --- |
| `/human` | Слегка отредактировать текст или составить черновик по заметкам |
| `/human clean` | Удалить случайно вставленные невидимые символы, сохранив формулировки |
| `/human rewrite` | Изменить структуру и переписать текст |
| `/human review` | Дать замечания без правок |
| `/human proofread` | Исправить только явные ошибки |
| `/human on` · `/human off` | Включить или приостановить редактор в этом чате |
| `/human skip` | Пропустить редактуру для текущего запроса |
| `/human status` | Описать видимые настройки и известное состояние |

Если сокращение не сработает, напишите просьбу своими словами. Можно попросить Caveman отвечать в чате кратко, а I am human — помочь с письмом.

</details>

<details>
<summary>💻 Установка в Codex и напоминание</summary>

Чтобы установить версию из `main`, вставьте весь блок в терминал (zsh или bash). Понадобятся Git и свежая версия Codex CLI. На Mac команда также ищет CLI в приложении ChatGPT.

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

Проверьте, что в списке есть `installed, enabled`. В новом локальном чате введите `$` и выберите `i-am-human:draft-and-edit-prose`.

**Напоминание по желанию.** Прежде чем разрешить запуск в `/hooks`, проверьте [команду `SessionStart`](../plugins/i-am-human/hooks.json) и файлы запуска оболочки. Нужна оболочка с поддержкой POSIX. В `/hooks` можно отключить напоминание и продолжать пользоваться редактором. После изменений откройте новый чат.

Обновите каталог командой `codex plugin marketplace upgrade i-am-human-local`. Проверьте установленную копию и при необходимости переустановите плагин. Если хук изменился, проверьте его перед повторным разрешением. Откройте новый сеанс.

Чтобы удалить плагин, выполните `codex plugin remove i-am-human@i-am-human-local`. Чтобы убрать и каталог, выполните `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>🔒 Конфиденциальность и ограничения</summary>

ZIP и файл для проекта нужно обновлять вручную. В них нет напоминания для локального Codex.

Команда напоминания выводит один и тот же текст, игнорирует входные данные, не записывает файлы и не обращается к сети. Плагин не собирает статистику и не требует дополнительных программ. Приложение обрабатывает текст согласно своим настройкам конфиденциальности.

Перед отправкой проверьте имена, числа, обещания и фрагменты на разных языках.

[Команды CLI](https://learn.chatgpt.com/docs/cli/reference) · [Хуки](https://learn.chatgpt.com/docs/hooks)

</details>

---

12 языков, включая китайский с упрощёнными и традиционными иероглифами · `v0.4.0` · [Лицензия MIT](../LICENSE)
