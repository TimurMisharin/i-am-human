![I am human — a fingerprint forms a face around a red pen nib](assets/i-am-human.jpg)

<div align="center" dir="ltr">

**🇬🇧&nbsp;English** · [🇮🇱&nbsp;עברית](docs/README.he.md) · [🇷🇺&nbsp;Русский](docs/README.ru.md) · [🇺🇦&nbsp;Українська](docs/README.uk.md) · [🇪🇪&nbsp;Eesti](docs/README.et.md) · [🇸🇦&nbsp;العربية](docs/README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](docs/README.de.md) · [🇵🇱&nbsp;Polski](docs/README.pl.md) · [🇫🇷&nbsp;Français](docs/README.fr.md) · [🇪🇸&nbsp;Español](docs/README.es.md) · [🇮🇹&nbsp;Italiano](docs/README.it.md) · [🇨🇳&nbsp;中文](docs/README.zh.md)

</div>

**I am human** helps you edit drafts in ChatGPT and Codex while keeping your voice and the facts.

| Before | After |
| --- | --- |
| We anticipate that we may require two additional days to complete the review. | We may need two more days to finish the review. |

## ✍️ Try it with your own text

Copy this into ChatGPT and paste your draft underneath. You can try it without installing the plugin.

```text
Make my text easier to read. Keep my voice and the facts.
Fix mistakes, but leave clear sentences alone.
Return only the edited text.
```

## 📦 Install I am human in ChatGPT

1. [Download the ZIP](dist/i-am-human-chatgpt.zip?raw=true). Leave it zipped.
2. In [ChatGPT on the web](https://chatgpt.com/), choose **Plugins → Add ZIP file** and select the ZIP.
3. Open a new chat, type `@` and choose **I am human**. Paste your request and your draft, then send them together.

<details>
<summary>📁 Can’t find “Add ZIP file”?</summary>

[Save the guide as `i-am-human-project.txt`](dist/i-am-human-project.txt?raw=true) and add it to a ChatGPT project. Paste this into **Project settings → Instructions** and save.

```text
For writing and editing, use i-am-human-project.txt. Follow only the guides relevant to the text.
```

[Plugin import](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Project setup](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 More ways to ask</summary>

ChatGPT or Codex may pick the editor automatically. You can also ask in your own words.

| Chat shorthand | What to ask for |
| --- | --- |
| `/human` | Edit lightly or draft from notes |
| `/human rewrite` | Restructure the text |
| `/human review` | Report issues without rewriting |
| `/human proofread` | Fix clear errors only |
| `/human on` · `/human off` | Prefer or pause the editor in this chat |
| `/human skip` | Skip the editor for the accompanying task |
| `/human status` | Describe the visible preference and known state |

These are prompts for this chat. If a shortcut doesn’t work, ask in plain words.

You can use Caveman for short chat replies and I am human for the letter you’re writing.

</details>

<details>
<summary>💻 Codex setup and optional reminder</summary>

To install from `main`, paste this block into Terminal (zsh or bash). You need Git and a recent Codex CLI. On macOS the block also looks for the CLI in ChatGPT Desktop.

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

Look for `installed, enabled`. In a new local chat, type `$` and select `i-am-human:draft-and-edit-prose`.

**Optional reminder.** Review the [`SessionStart` command](plugins/i-am-human/plugin.json) and your shell startup files before trusting it in `/hooks`. The reminder needs a POSIX-compatible shell. You can disable it there and keep using the editor. Start a new session after changes.

**Update** the catalog with `codex plugin marketplace upgrade i-am-human-local`. Check the installed version, reinstall if needed and review any changed hook.

**Remove** the plugin with `codex plugin remove i-am-human@i-am-human-local`. To remove the catalog too, run `codex plugin marketplace remove i-am-human-local`.

[CLI reference](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Privacy and limits</summary>

Update the ZIP or project file manually. Both omit the local Codex reminder.

The reminder prints a fixed message. It ignores input, writes no files and makes no network requests. The plugin adds no tracking or runtime dependencies. Your app still processes your text under its own privacy settings.

Check names, numbers, commitments and mixed-language text before sending.

</details>

---

12 languages, including Mandarin Chinese in Simplified and Traditional scripts · `v0.2.0` · [MIT license](LICENSE)
