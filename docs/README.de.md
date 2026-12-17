![I am human – ein Fingerabdruck bildet das Profil eines Gesichts um eine rote Schreibfeder](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
**🇩🇪&nbsp;Deutsch** · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** überarbeitet deine Texte in ChatGPT und Codex, ohne deinen Ton oder die Fakten zu verändern.

| Vorher | Nachher |
| --- | --- |
| Wir bitten Sie um Rücksendung der beiden Formulare bis zum 6. Mai. | Bitte schicken Sie uns die beiden Formulare bis zum 6. Mai zurück. |

## Installation in der Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Öffne einen neuen Chat in Codex und probiere diese Bitte aus.

```text
$i-am-human:draft-and-edit-prose Kürze die Bitte. Behalte die höfliche Anrede und die Frist bei.
Wir bitten Sie um Rücksendung der beiden Formulare bis zum 6. Mai.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Probier es aus

Kopiere diese Anweisung in ChatGPT und füge darunter deinen Text ein. Das geht auch ohne Plugin.

```text
Mach meinen Text leichter lesbar. Behalte meinen Ton und alle Fakten bei.
Korrigiere Fehler und lass klare Sätze so stehen.
Gib nur den überarbeiteten Text zurück.
```

## 📦 I am human in ChatGPT installieren

1. [Lade die ZIP-Datei herunter](../dist/i-am-human-chatgpt.zip?raw=true). Entpacke sie nicht.
2. Öffne [ChatGPT im Browser](https://chatgpt.com/), gehe zu **Plugins → Add ZIP file** und wähle die ZIP-Datei aus.
3. Starte einen neuen Chat, tippe `@` ein und wähle **I am human**. Schick deine Bitte und den Text in einer Nachricht.

<details>
<summary>📁 „Add ZIP file“ fehlt?</summary>

[Speichere den Leitfaden als `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) und lade die Datei in einem ChatGPT-Projekt hoch. Füge unter **Project settings → Instructions** diese Anweisung ein und speichere sie.

```text
Nutze zum Schreiben und Überarbeiten i-am-human-project.txt. Beachte nur die Leitfäden, die zum jeweiligen Text passen.
```

[Plugin importieren](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Projekt einrichten](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Weitere Möglichkeiten im Chat</summary>

ChatGPT und Codex können I am human automatisch auswählen. Du kannst auch in eigenen Worten sagen, was du brauchst.

| Kurzform | Was du damit sagst |
| --- | --- |
| `/human` | Überarbeite meinen Text behutsam oder schreibe einen Entwurf aus meinen Notizen. |
| `/human clean` | Entferne versehentlich eingefügte unsichtbare Zeichen, ohne den Wortlaut zu ändern. |
| `/human rewrite` | Formuliere den Text um oder gliedere ihn neu. |
| `/human review` | Zeig mir Schwachstellen, ohne den Text umzuschreiben. |
| `/human proofread` | Korrigiere nur eindeutige Fehler. |
| `/human on` · `/human off` | Nutze I am human in diesem Chat bevorzugt oder pausiere es. |
| `/human skip` | Lass I am human bei dieser Aufgabe aus. |
| `/human status` | Sag mir, welche Einstellung du siehst und was du über den aktuellen Stand weißt. |

Die Kurzformen gelten für diesen Chat. Falls eine davon nicht funktioniert, beschreibe kurz, was du möchtest.

Mit Caveman kannst du die Antworten im Chat kurz halten und mit I am human deinen Brief formulieren.

</details>

<details>
<summary>💻 Codex einrichten und bei Bedarf eine Erinnerung aktivieren</summary>

Du brauchst Git und eine aktuelle Version der Codex CLI. Kopiere für die Installation aus `main` den ganzen Block ins Terminal (zsh oder bash). Unter macOS sucht das Skript auch in ChatGPT Desktop nach der CLI.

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

In der Ausgabe sollte `installed, enabled` stehen. Öffne einen neuen lokalen Chat, tippe `$` ein und wähle `i-am-human:draft-and-edit-prose`.

**Optionale Erinnerung.** Prüfe den [Befehl für `SessionStart`](../plugins/i-am-human/hooks.json) und die Startdateien deiner Shell, bevor du den Hook unter `/hooks` zulässt. Die Erinnerung braucht eine POSIX-kompatible Shell. Du kannst sie dort deaktivieren und I am human weiter nutzen. Starte nach Änderungen eine neue Sitzung.

**Aktualisieren.** Mit `codex plugin marketplace upgrade i-am-human-local` aktualisierst du den Katalog. Prüfe die installierte Version und installiere das Plugin bei Bedarf erneut. Sieh dir den Hook noch einmal an, falls er sich geändert hat.

**Entfernen.** Mit `codex plugin remove i-am-human@i-am-human-local` entfernst du das Plugin. Mit `codex plugin marketplace remove i-am-human-local` entfernst du auch den Katalog.

[CLI-Referenz](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Datenschutz und Grenzen</summary>

Die ZIP-Datei und die Projektdatei musst du selbst aktualisieren. Beide kommen ohne die lokale Codex-Erinnerung aus.

Die Erinnerung gibt einen festen Text aus. Sie ignoriert Eingaben, schreibt keine Dateien und stellt keine Netzwerkanfragen. Das Plugin benötigt keine zusätzliche Software und erfasst keine Nutzungsdaten. Deine App verarbeitet den Text gemäß ihren eigenen Datenschutzeinstellungen.

Prüfe vor dem Versenden Namen, Zahlen, Zusagen und mehrsprachige Passagen.

</details>

---

12 Sprachen, darunter Chinesisch mit Kurz- und Langzeichen · `v0.3.1` · [MIT-Lizenz](../LICENSE)
