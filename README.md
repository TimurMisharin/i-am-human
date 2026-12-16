![I am human — a fingerprint forms a face around a red pen nib](assets/i-am-human.jpg)

**English** · [עברית](docs/README.he.md) · [Русский](docs/README.ru.md) · [Українська](docs/README.uk.md) · [Eesti](docs/README.et.md) · [العربية](docs/README.ar.md)

Copy this into ChatGPT, then paste your text underneath.

```text
Make my text easier to read. Keep my voice and the facts.
Fix mistakes, but leave clear sentences alone.
Return only the edited text.
```

The prompt works on its own. The plugin adds guides for six languages.

## Install I am human in ChatGPT

1. [Download the ZIP](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip). Leave it zipped.
2. In [ChatGPT](https://chatgpt.com/), choose **Plugins → Add ZIP file** and select the ZIP.
3. Open a new chat, type `@` and choose **I am human**.

<details>
<summary>Can’t find “Add ZIP file”?</summary>

[Download the guide](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt) and add it to a ChatGPT project. Paste this into **Project settings → Instructions** and save.

```text
For writing and editing, use i-am-human-project.txt and the guide for my language.
```

[Plugin import](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Project setup](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>More ways to ask</summary>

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

These shortcuts apply within the current chat. If one doesn’t work, try the wording on the right.

You can use Caveman for short chat replies and I am human for the letter you’re writing.

</details>

<details>
<summary>Codex setup and optional reminder</summary>

With Git and a current Codex CLI, paste the whole block into Terminal (zsh or bash). On a Mac it also checks for the CLI bundled with ChatGPT Desktop.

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

Look for `installed, enabled`. Open a new local chat, type `$` and select `i-am-human:draft-and-edit-prose`. If you already see the skill, skip installation.

### Optional session reminder · Local Codex only

The local installation includes one synchronous `SessionStart` hook in [plugin.json](plugins/i-am-human/plugin.json). It prints a fixed reminder into the model’s context with a one-second timeout. The skill also works with the hook disabled.

1. Open **Settings → Hooks** in the desktop app or `/hooks` in the Codex CLI. Review the command and your shell’s startup behavior. Trust the hook only if you approve them.
2. Start a fresh local session. The reminder does not start an edit or guarantee skill selection.
3. To stop reminders, disable just this plugin’s `SessionStart` entry in `/hooks`. Leave the plugin enabled and start a new session. Earlier conversations can retain prior context.

### Updates and removal

Run `codex plugin marketplace upgrade i-am-human-local` to refresh the catalog. Check the installed copy, reinstall if needed and review any changed hook before trusting it. Start a fresh session.

To uninstall, run `codex plugin remove i-am-human@i-am-human-local`. To unregister this catalog too, run `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>Privacy and limits</summary>

The ZIP needs manual updates. Only local Codex supports the reminder.

The hook command ignores its input, writes no files and makes no network requests. The plugin adds no telemetry, external service or runtime dependency. Your host still processes prompts under its own privacy settings. Local installation does not imply local model inference.

Version **0.1.0** was checked on Apple Silicon macOS with Codex CLI `0.178.0-alpha.5`. The maintainer confirmed live skill activation and the trusted reminder. Other platforms and shells remain unverified. The hook needs a compatible POSIX-style shell.

OpenAI supports bundled hooks for manually installed Codex desktop plugins. Cloud-coordinated tasks cannot run this local reminder. Plugins with hooks are ineligible for OpenAI’s public directory. Availability depends on your client and workspace policy. Review important edits, especially names, numbers, commitments and mixed-direction text.

[OpenAI packaging](https://developers.openai.com/plugins/build/plugins) · [CLI reference](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks) · [Skill selection](https://learn.chatgpt.com/docs/skills-and-plugins)

</details>

[MIT license](LICENSE)
