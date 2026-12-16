![I am human – sõrmejälje joontest moodustub näoprofiil, mille keskel on punane sulepeaots](../assets/i-am-human.jpg)

[English](../README.md) · [עברית](README.he.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · **Eesti** · [العربية](README.ar.md)

Kopeeri need read ChatGPT-sse ja kleebi nende alla oma tekst.

```text
Tee mu tekst selgemaks. Säilita minu stiil ja kõik faktid.
Paranda vead. Jäta selged laused muutmata.
Saada ainult toimetatud tekst.
```

See palve töötab ka ilma pistikprogrammita. Pistikprogramm lisab kuue keele juhendid.

## Kuidas lisada I am human ChatGPT-sse

1. [Laadi ZIP-fail alla](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip). Ära seda lahti paki.
2. Ava [ChatGPT-s](https://chatgpt.com/) **Plugins → Add ZIP file** ja vali ZIP-fail.
3. Alusta uut vestlust, sisesta `@` ja vali **I am human**.

<details>
<summary>Kas valik „Add ZIP file“ puudub?</summary>

[Laadi juhend alla](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt) ja lisa see ChatGPT projekti. Ava **Project settings → Instructions**, kleebi sinna järgmine lause ja salvesta muudatus.

```text
Kirjutades ja toimetades kasuta faili i-am-human-project.txt ja minu keele juhendit.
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

Need on vestluses kasutatavad palved. Kui rakendus tõlgendab kaldkriipsuga algavat teksti käsuna, kirjuta soov oma sõnadega. Eelistused kehtivad seni, kuni need on vestluse kontekstis nähtavad. Caveman võib hoida vestluse vastused lühikesed, samal ajal kui toimetaja arvestab kirja saaja ja soovitud tooniga. Oskus säilitab erialaterminid ega juhi teiste pistikprogrammide seadeid või käivitamise järjekorda.

</details>

<details>
<summary>Paigaldamine Codexisse ja valikuline meeldetuletus</summary>

Vajad Giti ja Codexi käsurealiidese ajakohast versiooni. Kleebi kogu käsuplokk terminali (zsh või bash). Macis otsitakse käsurealiidest ka ChatGPT töölauarakendusest.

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

Otsi tulemusest märget `installed, enabled`. Ava uus kohalik vestlus, sisesta `$` ja vali `i-am-human:draft-and-edit-prose`. Kui oskus on juba loendis, võid paigaldamise vahele jätta.

### Valikuline meeldetuletus seansi alguses · Ainult kohalikus Codexis

[Manifestis](../plugins/i-am-human/plugin.json) on üks sünkroonne `SessionStart` sündmusekäsitleja ehk haak. See lisab mudeli konteksti kindla meeldetuletuse. Käsu ajalimiit on üks sekund. Meeldetuletus ise ei käivita toimetamist ega taga oskuse valimist.

Ava töölauarakenduses **Settings → Hooks** või käsurealiideses `/hooks`. Enne käivitamise lubamist kontrolli käsku ja seda, mida käsukest käivitumisel teeb. Meeldetuletuste peatamiseks lülita menüüs `/hooks` välja ainult selle pistikprogrammi `SessionStart`. Oskust saad endiselt kasutada. Alusta uut seanssi, sest varasemas vestluses võib meeldetuletus alles olla.

### Uuendamine ja eemaldamine

Kataloogi värskendamiseks käivita `codex plugin marketplace upgrade i-am-human-local`. Kontrolli paigaldatud koopiat ja vajaduse korral paigalda pistikprogramm uuesti. Vaata muudetud haak enne selle lubamist üle. Alusta uut seanssi.

Pistikprogrammi eemaldamiseks käivita `codex plugin remove i-am-human@i-am-human-local`. Kataloogi eemaldamiseks käivita ka `codex plugin marketplace remove i-am-human-local`.

</details>

<details>
<summary>Privaatsus ja piirangud</summary>

ZIP-failist paigaldatud versiooni tuleb ise uuendada. Meeldetuletus töötab ainult kohalikus Codexis.

Haagi käsk eirab sisendit, ei kirjuta faile ega tee võrgupäringuid. Pistikprogramm ei lisa telemeetriat, väliseid teenuseid ega sõltuvusi. Rakendus töötleb päringuid oma privaatsusseadete kohaselt ja võib mudelit käitada kaugserveris.

Versiooni **0.1.0** kontrolliti Apple Siliconi kiibiga Macis, kus töötasid macOS ja Codex CLI `0.178.0-alpha.5`. Projekti haldaja kinnitas, et nii oskus kui ka lubatud meeldetuletus töötasid päris vestluses. Haak vajab POSIX-iga ühilduvat käsukesta. Teisi platvorme ja käsukesti pole veel kontrollitud.

OpenAI toetab kaasasolevaid haake Codexi töölauarakendusse käsitsi paigaldatud pistikprogrammides. Pilvest juhitavad ülesanded ei saa kohalikku meeldetuletust käivitada. Haakidega pistikprogramme ei saa lisada OpenAI avalikku kataloogi. Kättesaadavus sõltub rakendusest ja tööruumi reeglitest. Enne teksti jagamist kontrolli nimesid, arve, lubadusi ja eri kirjutussuundadega tekstilõike.

[Pistikprogrammi struktuur](https://developers.openai.com/plugins/build/plugins) · [Käsud](https://learn.chatgpt.com/docs/cli/reference) · [Haagid](https://learn.chatgpt.com/docs/hooks) · [Oskuse valimine](https://learn.chatgpt.com/docs/skills-and-plugins)

</details>

[MIT-litsents](../LICENSE)
