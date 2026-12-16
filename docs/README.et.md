![I am human – sõrmejälje joontest moodustub näoprofiil, mille keskel on punane sulepeaots](../assets/i-am-human.jpg)

[English](../README.md) · [עברית](README.he.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · **Eesti** · [العربية](README.ar.md) · [Deutsch](README.de.md) · [Polski](README.pl.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [中文](README.zh.md)

Kopeeri need read ChatGPT-sse ja kleebi nende alla oma tekst.

```text
Tee mu tekst selgemaks. Säilita minu stiil ja kõik faktid.
Paranda vead. Jäta selged laused muutmata.
Saada ainult toimetatud tekst.
```

See palve töötab ka ilma pistikprogrammita. I am human **0.2.0** pakub toimetamisjuhiseid 12 keele jaoks. Hiina keeles saab kasutada nii lihtsustatud kui ka traditsioonilisi kirjamärke.

## Kuidas lisada I am human ChatGPT-sse

1. [Laadi ZIP-fail alla](../dist/i-am-human-chatgpt.zip?raw=true). Ära seda lahti paki.
2. Ava [ChatGPT veebiversioonis](https://chatgpt.com/) **Plugins → Add ZIP file** ja vali ZIP-fail.
3. Alusta uut vestlust, sisesta `@` ja vali **I am human**.

<details>
<summary>Kas valik „Add ZIP file“ puudub?</summary>

[Salvesta juhend nimega `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) ja lisa see ChatGPT projekti. Ava **Project settings → Instructions**, kleebi sinna järgmine tekst ja salvesta muudatus.

```text
Kirjutades ja toimetades kasuta faili i-am-human-project.txt. Lähtu ainult nende keelte juhistest, milles teksti kirjutad või toimetad.
```

[Pistikprogrammi importimine](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Projekti seadistamine](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>Mida veel küsida</summary>

ChatGPT või Codex võib toimetaja ise valida. Võid oma soovi ka oma sõnadega kirja panna.

| Lühivorm | Mida paluda |
| --- | --- |
| `/human` | Toimeta teksti kergelt või koosta märkmete põhjal mustand |
| `/human rewrite` | Muuda teksti ülesehitust ja sõnastust |
| `/human review` | Anna tagasisidet ilma teksti muutmata |
| `/human proofread` | Paranda ainult selged vead |
| `/human on` · `/human off` | Eelista selles vestluses toimetajat või peata selle kasutamine |
| `/human skip` | Jäta toimetaja selle ülesande puhul vahele |
| `/human status` | Kirjelda nähtavaid eelistusi ja teadaolevat olekut |

Kui lühivorm ei tööta, kirjuta soov oma sõnadega. Võid paluda Cavemanil vestluses lühidalt vastata ja kasutada kirja koostamiseks pistikprogrammi I am human.

</details>

<details>
<summary>Paigaldamine Codexisse ja valikuline meeldetuletus</summary>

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

**Valikuline meeldetuletus.** Enne käivitamise lubamist menüüs `/hooks` vaata üle [käsk `SessionStart`](../plugins/i-am-human/plugin.json) ja käsukesta käivitusfailid. Vaja on POSIX-iga ühilduvat käsukesta. Samas menüüs saad meeldetuletuse välja lülitada ja toimetajat edasi kasutada. Pärast muudatusi alusta uut seanssi.

Kataloogi värskendamiseks käivita `codex plugin marketplace upgrade i-am-human-local`. Kontrolli paigaldatud koopiat ja vajaduse korral paigalda pistikprogramm uuesti. Vaata muudetud haak enne selle lubamist üle. Alusta uut seanssi.

Pistikprogrammi eemaldamiseks käivita `codex plugin remove i-am-human@i-am-human-local`. Kataloogi eemaldamiseks käivita ka `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>Privaatsus ja piirangud</summary>

ZIP-faili ja projektifaili tuleb ise uuendada. Kumbki ei sisalda kohaliku Codexi meeldetuletust.

Meeldetuletuse käsk väljastab alati sama teksti. See eirab sisendit, ei kirjuta faile ega tee võrgupäringuid. Pistikprogramm ei kogu kasutusandmeid ega vaja lisatarkvara. Rakendus töötleb teksti oma privaatsusseadete kohaselt.

Enne saatmist kontrolli nimesid, arve, lubadusi ja mitmekeelseid lõike.

[Käsud](https://learn.chatgpt.com/docs/cli/reference) · [Haagid](https://learn.chatgpt.com/docs/hooks)

</details>

[MIT-litsents](../LICENSE)
