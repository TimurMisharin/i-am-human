![I am human – sõrmejälje joontest moodustub näoprofiil, mille keskel on punane sulepeaots](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · **🇪🇪&nbsp;Eesti** · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** aitab sul ChatGPT-s ja Codexis teksti toimetada nii, et sinu stiil ja kõik faktid säilivad.

| Enne | Pärast |
| --- | --- |
| Käesolevaga teatame, et saime mõlemad pakid kätte 3. mail. | Saime mõlemad pakid kätte 3. mail. |

## Paigaldamine Codex CLI-s

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Ava Codexis uus vestlus ja proovi seda palvet.

```text
$i-am-human:draft-and-edit-prose Tee teade lühemaks. Jäta kuupäev ja pakkide arv alles.
Käesolevaga teatame, et saime mõlemad pakid kätte 3. mail.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Proovi järele

Kleebi see palve ChatGPT-sse ja lisa selle alla oma tekst. Palve töötab ka ilma pistikprogrammita.

```text
Tee mu tekst selgemaks. Säilita minu stiil ja kõik faktid.
Paranda vead. Jäta selged laused muutmata.
Saada ainult toimetatud tekst.
```

## 📦 Kuidas lisada I am human ChatGPT-sse

1. [Laadi ZIP-fail alla](../dist/i-am-human-chatgpt.zip?raw=true). Ära seda lahti paki.
2. Ava [ChatGPT veebiversioonis](https://chatgpt.com/) **Plugins → Add ZIP file** ja vali ZIP-fail.
3. Alusta uut vestlust, sisesta `@` ja vali **I am human**. Saada oma palve ja tekst ühe sõnumina.

<details>
<summary>📁 Kas valik „Add ZIP file“ puudub?</summary>

[Salvesta juhend nimega `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) ja lisa see ChatGPT projekti. Ava **Project settings → Instructions**, kleebi sinna järgmine tekst ja salvesta muudatus.

```text
Kirjutades ja toimetades kasuta faili i-am-human-project.txt. Lähtu ainult nende keelte juhistest, milles teksti kirjutad või toimetad.
```

[Pistikprogrammi importimine](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Projekti seadistamine](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Mida veel küsida</summary>

ChatGPT või Codex võib toimetaja ise valida. Võid oma soovi ka oma sõnadega kirja panna.

| Lühivorm | Mida paluda |
| --- | --- |
| `/human` | Toimeta teksti kergelt või koosta märkmete põhjal mustand |
| `/human clean` | Eemalda kogemata lisatud nähtamatud märgid, jättes sõnastuse samaks |
| `/human rewrite` | Muuda teksti ülesehitust ja sõnastust |
| `/human review` | Anna tagasisidet ilma teksti muutmata |
| `/human proofread` | Paranda ainult selged vead |
| `/human on` · `/human off` | Eelista selles vestluses toimetajat või peata selle kasutamine |
| `/human skip` | Jäta toimetaja selle ülesande puhul vahele |
| `/human status` | Kirjelda nähtavaid eelistusi ja teadaolevat olekut |

Kui lühivorm ei tööta, kirjuta soov oma sõnadega. Võid paluda Cavemanil vestluses lühidalt vastata ja kasutada kirja koostamiseks pistikprogrammi I am human.

</details>

<details>
<summary>💻 Paigaldamine Codexisse ja valikuline meeldetuletus</summary>

Versiooni paigaldamiseks harust `main` kleebi kogu plokk terminali (zsh või bash). Vajad Giti ja Codexi käsurealiidese ajakohast versiooni. Macis otsitakse käsurealiidest ka ChatGPT töölauarakendusest.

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

Otsi tulemusest märget `installed, enabled`. Ava uus kohalik vestlus, sisesta `$` ja vali `i-am-human:draft-and-edit-prose`.

**Valikuline meeldetuletus.** Enne käivitamise lubamist menüüs `/hooks` vaata üle [käsk `SessionStart`](../plugins/i-am-human/hooks.json) ja käsukesta käivitusfailid. Vaja on POSIX-iga ühilduvat käsukesta. Samas menüüs saad meeldetuletuse välja lülitada ja toimetajat edasi kasutada. Pärast muudatusi alusta uut seanssi.

Kataloogi värskendamiseks käivita `codex plugin marketplace upgrade i-am-human-local`. Kontrolli paigaldatud koopiat ja vajaduse korral paigalda pistikprogramm uuesti. Vaata muudetud haak enne selle lubamist üle. Alusta uut seanssi.

Pistikprogrammi eemaldamiseks käivita `codex plugin remove i-am-human@i-am-human-local`. Kataloogi eemaldamiseks käivita ka `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>🔒 Privaatsus ja piirangud</summary>

ZIP-faili ja projektifaili tuleb ise uuendada. Kumbki ei sisalda kohaliku Codexi meeldetuletust.

Meeldetuletuse käsk väljastab alati sama teksti. See eirab sisendit, ei kirjuta faile ega tee võrgupäringuid. Pistikprogramm ei kogu kasutusandmeid ega vaja lisatarkvara. Rakendus töötleb teksti oma privaatsusseadete kohaselt.

Enne saatmist kontrolli nimesid, arve, lubadusi ja mitmekeelseid lõike.

[Käsud](https://learn.chatgpt.com/docs/cli/reference) · [Haagid](https://learn.chatgpt.com/docs/hooks)

</details>

---

12 keelt, sealhulgas hiina keel nii lihtsustatud kui ka traditsioonilises kirjas · `v0.4.0` · [MIT-litsents](../LICENSE)
