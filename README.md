# <img src="plugins/i-am-human/assets/icon.svg" width="40" alt=""> I am human

Edit drafts in 12 languages. Keep your voice, your facts and the difference between *may* and *will*.

<div align="center" dir="ltr">

**🇬🇧&nbsp;English** · [🇮🇱&nbsp;עברית](docs/README.he.md) · [🇷🇺&nbsp;Русский](docs/README.ru.md) · [🇺🇦&nbsp;Українська](docs/README.uk.md) · [🇪🇪&nbsp;Eesti](docs/README.et.md) · [🇸🇦&nbsp;العربية](docs/README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](docs/README.de.md) · [🇵🇱&nbsp;Polski](docs/README.pl.md) · [🇫🇷&nbsp;Français](docs/README.fr.md) · [🇪🇸&nbsp;Español](docs/README.es.md) · [🇮🇹&nbsp;Italiano](docs/README.it.md) · [🇨🇳&nbsp;中文](docs/README.zh.md)

</div>

## Install in Codex

With Git and a recent Codex CLI, paste this line into your terminal.

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

[ChatGPT](#chatgpt) · [Claude Code](#claude-code) · [Cursor](#cursor) · [macOS setup and updates](#codex-setup)

Open a new Codex chat and try this.

```text
Use $i-am-human:draft-and-edit-prose to shorten this update.
Keep the uncertainty. Return only the edit.

We anticipate that we may require two additional days
to complete the review.
```

![Codex shortens the draft to “We may need two more days to finish the review.”](assets/codex-demo.gif)

The word **may** matters. Without it, an estimate sounds like a commitment.

## ChatGPT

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

## Claude Code

```sh
claude plugin marketplace add TimurMisharin/i-am-human && claude plugin install i-am-human@i-am-human-local
```

Start a new session and type `/i-am-human:draft-and-edit-prose` followed by your request and draft.

## Cursor

In **Customize → From GitHub Repository**, enter `https://github.com/TimurMisharin/i-am-human` and select **I am human**.

If your version lacks that option, copy the [entire skill folder](plugins/i-am-human/skills/draft-and-edit-prose) into `.cursor/skills/` in your project. Keep the `references/` folder inside it. In a new chat, type `/draft-and-edit-prose` and paste your request and draft.

## Using the editor

You can try a light edit in ChatGPT without installing anything. Paste your draft below this prompt.

```text
Make my text easier to read. Keep my voice and the facts.
Fix mistakes, but leave clear sentences alone.
Return only the edited text.
```

<details>
<summary>💬 More ways to ask</summary>

ChatGPT or Codex may pick the editor automatically. You can also ask in your own words.

| Chat shorthand | What to ask for |
| --- | --- |
| `/human` | Edit lightly or draft from notes |
| `/human clean` | Remove accidental invisible characters without changing the wording |
| `/human rewrite` | Rephrase or restructure the text |
| `/human review` | Report issues without rewriting |
| `/human proofread` | Fix clear errors only |
| `/human on` · `/human off` | Prefer or pause the editor in this chat |
| `/human skip` | Skip the editor for the accompanying task |
| `/human status` | Describe the visible preference and known state |

These are prompts for this chat. If a shortcut doesn’t work, ask in plain words.

The editor also checks for stray invisible characters as it writes or edits. It keeps intentional spacing, text direction and emoji sequences. When in doubt, it leaves the character alone.

You can use Caveman for short chat replies and I am human for the letter you’re writing.

</details>

## Codex setup

Run `codex plugin list --marketplace i-am-human-local` to check for `installed, enabled`.

<details>
<summary>macOS, the optional reminder, updates and removal</summary>

If Terminal says `codex: command not found` on macOS, this version also checks for the CLI bundled with ChatGPT Desktop. Run it in zsh or bash.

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

In a new local chat, type `$` and select `i-am-human:draft-and-edit-prose`.

**Optional reminder.** Review the [`SessionStart` command](plugins/i-am-human/hooks.json) and your shell startup files before trusting it in `/hooks`. The reminder needs a POSIX-compatible shell. You can disable it there and keep using the editor. Start a new session after changes.

**Update** the catalog with `codex plugin marketplace upgrade i-am-human-local`. Check the installed version, reinstall if needed and review any changed hook.

**Remove** the plugin with `codex plugin remove i-am-human@i-am-human-local`. To remove the catalog too, run `codex plugin marketplace remove i-am-human-local`.

[CLI reference](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Privacy and limits</summary>

Update the ZIP or project file manually. Both omit the local Codex reminder.

The reminder prints a fixed message. It ignores input, writes no files and makes no network requests. The plugin adds no tracking or runtime dependencies. Your app still processes your text under its own privacy settings.

The editor can miss invisible characters. Neither cleanup nor rewriting can verify that a statistical watermark is gone, prove authorship or guarantee a detector result.

Check names, numbers, commitments and mixed-language text before sending.

</details>

---

[Security](SECURITY.md) · [Rebuild the client manifests and ChatGPT downloads](scripts/package.py) with `python3 scripts/package.py`.

12 languages, including Mandarin Chinese in Simplified and Traditional scripts · `v0.3.1` · [MIT license](LICENSE)
