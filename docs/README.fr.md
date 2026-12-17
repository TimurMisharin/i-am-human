![I am human — une empreinte digitale dessine un visage autour d’une plume rouge](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · **🇫🇷&nbsp;Français** · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

Dans ChatGPT et Codex, **I am human** retravaille vos textes en respectant votre style et les faits.

| Avant | Après |
| --- | --- |
| Nous devrions être en mesure de vous faire parvenir le devis d’ici vendredi. | Nous devrions pouvoir vous envoyer le devis d’ici vendredi. |

## Installation avec Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Ouvrez une nouvelle conversation dans Codex et essayez cette demande.

```text
$i-am-human:draft-and-edit-prose Raccourcis ce message sans faire de la date une promesse.
Nous devrions être en mesure de vous faire parvenir le devis d’ici vendredi.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Faites l’essai

Copiez ces consignes dans ChatGPT, puis collez votre texte à la suite. Vous pouvez essayer sans installer le plugin.

```text
Rends mon texte plus clair. Garde mon ton et respecte les faits.
Corrige les erreurs sans toucher aux phrases déjà claires.
Renvoie uniquement le texte corrigé.
```

## 📦 Installer I am human dans ChatGPT

1. [Téléchargez le fichier ZIP](../dist/i-am-human-chatgpt.zip?raw=true) sans le décompresser.
2. Dans [ChatGPT sur le Web](https://chatgpt.com/), choisissez **Plugins → Add ZIP file**, puis sélectionnez le fichier ZIP.
3. Ouvrez une nouvelle conversation, tapez `@` et choisissez **I am human**. Envoyez votre demande et votre texte dans le même message.

<details>
<summary>📁 Vous ne trouvez pas « Add ZIP file » ?</summary>

[Enregistrez le guide sous le nom `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) et ajoutez-le à un projet ChatGPT. Dans les paramètres du projet (**Project settings → Instructions**), collez le texte suivant et enregistrez.

```text
Pour rédiger ou corriger un texte, utilise i-am-human-project.txt. Suis uniquement les guides utiles pour ce texte.
```

[Importer un plugin](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Configurer un projet](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Que peut-on demander à I am human ?</summary>

ChatGPT et Codex peuvent choisir I am human automatiquement. Vous pouvez aussi formuler votre demande avec vos propres mots.

| Raccourci | Demande |
| --- | --- |
| `/human` | Retoucher légèrement un texte ou rédiger à partir de notes |
| `/human clean` | Supprimer les caractères invisibles ajoutés par erreur sans reformuler le texte |
| `/human rewrite` | Reformuler ou restructurer le texte |
| `/human review` | Signaler les problèmes sans réécrire le texte |
| `/human proofread` | Corriger uniquement les erreurs manifestes |
| `/human on` · `/human off` | Utiliser I am human par défaut ou le mettre en pause dans cette conversation |
| `/human skip` | Se passer d’I am human pour cette demande |
| `/human status` | Indiquer la préférence visible et ce qu’on sait de l’état du plugin |

Ces raccourcis valent pour la conversation en cours. Si l’un d’eux ne fonctionne pas, écrivez votre demande en toutes lettres.

Vous pouvez demander à Caveman de répondre brièvement dans la conversation et à I am human de rédiger votre lettre.

</details>

<details>
<summary>💻 Installation dans Codex et rappel facultatif</summary>

Pour installer le plugin depuis la branche `main`, collez ce bloc dans le terminal (zsh ou bash). Il vous faut Git et une version récente de Codex CLI. Sur macOS, ces commandes cherchent aussi Codex CLI dans l’application de bureau ChatGPT.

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

Vérifiez que la mention `installed, enabled` s’affiche. Dans une nouvelle conversation locale, tapez `$` et sélectionnez `i-am-human:draft-and-edit-prose`.

**Rappel facultatif.** Vérifiez la [commande `SessionStart`](../plugins/i-am-human/hooks.json) et les fichiers de démarrage de votre shell avant d’autoriser le rappel dans `/hooks`. Il faut un shell compatible POSIX. Vous pouvez désactiver le rappel dans ce même menu et continuer à utiliser I am human. Ouvrez une nouvelle session après chaque changement.

**Mise à jour.** Actualisez le catalogue avec `codex plugin marketplace upgrade i-am-human-local`. Vérifiez la version installée et réinstallez le plugin si nécessaire. Si la commande du rappel a changé, relisez-la.

**Désinstallation.** Exécutez `codex plugin remove i-am-human@i-am-human-local`. Pour supprimer aussi le catalogue, exécutez `codex plugin marketplace remove i-am-human-local`.

[Référence de la CLI](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Confidentialité et limites</summary>

Mettez à jour manuellement le ZIP ou le fichier du projet. Aucun des deux ne contient le rappel local de Codex.

Le rappel affiche toujours le même message. Il ignore les données reçues, n’écrit aucun fichier et n’envoie aucune requête réseau. Le plugin n’ajoute aucun suivi et fonctionne sans dépendance externe. Votre application traite toujours vos textes selon ses propres paramètres de confidentialité.

Avant l’envoi, vérifiez les noms, les chiffres, les engagements et les passages qui mêlent plusieurs langues.

</details>

---

12 langues, dont le chinois en caractères simplifiés et traditionnels · `v0.3.1` · [Licence MIT](../LICENSE)
