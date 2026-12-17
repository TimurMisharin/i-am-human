![I am human — le linee di un’impronta digitale disegnano un volto di profilo intorno a un pennino rosso](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · **🇮🇹&nbsp;Italiano** · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** rivede i tuoi testi in ChatGPT e Codex rispettando il tuo stile e i fatti.

| Prima | Dopo |
| --- | --- |
| Con la presente le comunichiamo che la riunione del 12 giugno è stata annullata. | La riunione del 12 giugno è stata annullata. |

## Installazione in Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Apri una nuova chat in Codex e prova questa richiesta.

```text
$i-am-human:draft-and-edit-prose Accorcia il messaggio mantenendo la data e il tono formale.
Con la presente le comunichiamo che la riunione del 12 giugno è stata annullata.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Fai una prova

Copia queste istruzioni in ChatGPT e incolla il tuo testo subito sotto. Puoi farlo anche senza il plugin.

```text
Rendi il mio testo più leggibile. Mantieni il mio stile e non cambiare i fatti.
Correggi gli errori e lascia come sono le frasi già chiare.
Restituisci solo il testo corretto.
```

## 📦 Come installare I am human in ChatGPT

1. [Scarica il file ZIP](../dist/i-am-human-chatgpt.zip?raw=true) senza decomprimerlo.
2. Apri [ChatGPT nel browser](https://chatgpt.com/), scegli **Plugins → Add ZIP file** e seleziona il file ZIP.
3. Apri una nuova chat, digita `@` e scegli **I am human**. Invia la richiesta e il testo in un unico messaggio.

<details>
<summary>📁 Non trovi «Add ZIP file»?</summary>

[Salva la guida con il nome `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) e aggiungila a un progetto ChatGPT. Apri **Project settings → Instructions**, incolla queste istruzioni e salva.

```text
Quando scrivi o rivedi un testo, usa i-am-human-project.txt. Segui solo le guide pertinenti al testo.
```

[Importare un plugin](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Configurare un progetto](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Altri modi per chiedere una revisione</summary>

ChatGPT e Codex possono scegliere I am human in automatico. Puoi anche spiegare a parole tue cosa ti serve.

| Scorciatoia | Cosa chiedere |
| --- | --- |
| `/human` | Ritocca il testo o prepara una bozza dai miei appunti |
| `/human clean` | Rimuovi i caratteri invisibili inseriti per errore senza riformulare il testo |
| `/human rewrite` | Riformula o riorganizza il testo |
| `/human review` | Segnala i problemi senza riscrivere il testo |
| `/human proofread` | Correggi solo gli errori evidenti |
| `/human on` · `/human off` | Dai la preferenza a I am human o sospendine l’uso in questa chat |
| `/human skip` | Salta I am human per questa richiesta |
| `/human status` | Dimmi quali preferenze vedi e cosa sai sullo stato del plugin |

Le scorciatoie valgono per questa chat. Se una non funziona, scrivi la richiesta per esteso.

Puoi usare Caveman per avere risposte brevi in chat e I am human per scrivere una lettera.

</details>

<details>
<summary>💻 Installazione in Codex e promemoria facoltativo</summary>

Per installare il plugin dal ramo `main`, incolla tutto il blocco nel terminale (zsh o bash). Servono Git e una versione recente di Codex CLI. Su macOS lo script cerca la CLI anche in ChatGPT Desktop.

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

Verifica che compaia `installed, enabled`. Apri una nuova chat locale, digita `$` e scegli `i-am-human:draft-and-edit-prose`.

**Promemoria facoltativo.** Prima di autorizzare il [comando `SessionStart`](../plugins/i-am-human/hooks.json) in `/hooks`, controlla il comando e i file di avvio della shell. Il promemoria richiede una shell compatibile con POSIX. Puoi disattivarlo in `/hooks` e continuare a usare il plugin. Dopo ogni modifica, avvia una nuova sessione.

**Per aggiornare il catalogo**, esegui `codex plugin marketplace upgrade i-am-human-local`. Controlla la versione installata, reinstalla il plugin se necessario e verifica eventuali modifiche all’hook.

**Per rimuovere il plugin**, esegui `codex plugin remove i-am-human@i-am-human-local`. Per rimuovere anche il catalogo, esegui `codex plugin marketplace remove i-am-human-local`.

[Comandi della CLI](https://learn.chatgpt.com/docs/cli/reference) · [Hook](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Privacy e limiti</summary>

Se usi il file ZIP o il file di progetto, aggiornalo manualmente. Nessuno dei due include il promemoria locale di Codex.

Il comando del promemoria stampa sempre lo stesso messaggio. Ignora i dati in ingresso, non scrive file e non effettua richieste di rete. Il plugin non aggiunge strumenti di tracciamento né richiede dipendenze esterne per funzionare. L’app che usi tratta il testo secondo le proprie impostazioni di privacy.

Prima di inviare il testo, ricontrolla nomi, numeri, impegni presi e passaggi in più lingue.

</details>

---

12 lingue, compreso il cinese in caratteri semplificati e tradizionali · `v0.4.0` · [Licenza MIT](../LICENSE)
