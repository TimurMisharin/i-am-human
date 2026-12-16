![I am human — a fingerprint forms a face around a red pen nib](assets/i-am-human.jpg)

**English** · [עברית](docs/README.he.md) · [Русский](docs/README.ru.md) · [Українська](docs/README.uk.md) · [Eesti](docs/README.et.md) · [العربية](docs/README.ar.md)

# An editor that keeps your voice

**I am human** helps you draft, edit, proofread, review and translate prose in local Codex sessions. It asks the model to keep your voice, preserve facts and leave clear writing alone.

One shared [editorial skill](plugins/i-am-human/skills/draft-and-edit-prose/SKILL.md) draws on six language guides as needed. It covers **English, Hebrew, Russian, Ukrainian, Estonian and Arabic**.

> **Before** · We’re still looking into it. We’ll provide you with an update by Friday.<br>
> **After** · We’re still looking into it. We’ll update you by Friday.

## ChatGPT without a terminal

**[Download the ChatGPT plugin ZIP](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip)**. On ChatGPT web, open **Plugins → Add ZIP file**, select the ZIP without extracting it, then start a new chat. Choose **I am human** with `@` if available. This copy includes the editorial skill and all six guides. It has no startup hook or automatic updates.

**No ZIP option?** [Download the project guide](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt), add it as a source in a ChatGPT project, then append this line in **Project settings → Instructions**. This gives that project a writing reference without installing a plugin.

> For writing and editing tasks, use i-am-human-project.txt and its relevant language guide. Preserve my meaning, facts and voice.

[Plugin import](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Project setup](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## Local Codex with the optional reminder

Use Git and a current Codex CLI with `codex plugin` support. Run these commands in your terminal.

```sh
codex plugin marketplace add TimurMisharin/i-am-human --ref main
codex plugin add i-am-human@i-am-human-local
codex plugin list --marketplace i-am-human-local
```

The first command registers [this repository](https://github.com/TimurMisharin/i-am-human) as a marketplace. Its [catalog](.claude-plugin/marketplace.json) is named `i-am-human-local`. If you already use a local checkout under that name, use one source at a time to avoid duplicate reminders.

Check that the plugin is enabled, then start a fresh local chat. Restart the desktop app if necessary. If your CLI only supports marketplace registration, open the desktop Plugins Directory after the first command, choose **I am human (local)** and install **I am human** there.

## Try it

**Automatic selection.** Ask for a writing task in ordinary language. Codex may select the skill when your request matches its description.

> Shorten “We’re still looking into it. We’ll provide you with an update by Friday.” Keep the promise to send an update by Friday. Don’t promise a fix.

**Manual selection.** Type `$` in Codex and choose `i-am-human:draft-and-edit-prose` from the skill picker. If the skill is available in your ChatGPT workspace, use the `@` picker there. A local installation does not add a cloud copy.

| Chat shorthand | What to ask for |
| --- | --- |
| `/human` | Edit lightly or draft from notes |
| `/human rewrite` | Restructure the text |
| `/human review` | Report issues without rewriting |
| `/human proofread` | Fix clear errors only |
| `/human on` · `/human off` | Prefer or pause the editor in this chat |
| `/human skip` | Skip the editor for the accompanying task |
| `/human status` | Describe the visible preference and known state |

These phrases are prompts. If the app intercepts a slash command, use the wording in the second column. Chat preferences apply while visible in context and leave host settings unchanged.

**Caveman and other plugins.** You can ask Caveman to keep chat replies brief while I am human follows the intended reader’s tone in a letter. The skill respects specialist terminology and has no control over other plugins or their execution order.

## Optional session reminder

Installation includes one synchronous `SessionStart` hook in [plugin.json](plugins/i-am-human/plugin.json). It prints a fixed reminder into the model’s context with a one-second timeout. The skill also works with the hook disabled.

1. Open **Settings → Hooks** in the desktop app or `/hooks` in the Codex CLI. Review the command and your shell’s startup behavior. Trust the hook only if you approve them.
2. Start a fresh local session. The reminder does not start an edit or guarantee skill selection.
3. To stop reminders, disable just this plugin’s `SessionStart` entry in `/hooks`. Leave the plugin enabled and start a new session. Earlier conversations can retain prior context.

## Privacy and limits

The hook command ignores its input, writes no files and makes no network requests. The plugin adds no telemetry, external service or runtime dependency. Your host still processes prompts under its own privacy settings. Local installation does not imply local model inference.

Version **0.1.0** was checked on Apple Silicon macOS with Codex CLI `0.178.0-alpha.5`. The maintainer confirmed live skill activation and the trusted reminder. Other platforms and shells remain unverified. The hook needs a compatible POSIX-style shell.

OpenAI supports bundled hooks for manually installed Codex desktop plugins. Cloud-coordinated tasks cannot run this local reminder. Plugins with hooks are ineligible for OpenAI’s public directory. Availability depends on your client and workspace policy. Review important edits, especially names, numbers, commitments and mixed-direction text.

## Update or remove

Run `codex plugin marketplace upgrade i-am-human-local` to refresh the catalog. Check the installed copy, reinstall if needed and review any changed hook before trusting it. Start a fresh session.

To uninstall, run `codex plugin remove i-am-human@i-am-human-local`. To unregister this catalog too, run `codex plugin marketplace remove i-am-human-local`.

[MIT license](LICENSE) · [OpenAI packaging](https://developers.openai.com/plugins/build/plugins) · [CLI reference](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks) · [Skill selection](https://learn.chatgpt.com/docs/skills-and-plugins)
