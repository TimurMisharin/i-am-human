![I am human – sõrmejälje joontest moodustub näoprofiil, mille keskel on punane sulepeaots](../assets/i-am-human.jpg)

[English](../README.md) · [עברית](README.he.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · **Eesti** · [العربية](README.ar.md)

# Toimetaja, mis jätab alles sinu kirjutamisstiili

**I am human** aitab sul kohalikus Codexi vestluses tekste koostada, toimetada, üle vaadata ja tõlkida ning kirjavigu parandada. Üks [toimetamisoskus](../plugins/i-am-human/skills/draft-and-edit-prose/SKILL.md) kasutab vajaduse järgi inglise, heebrea, vene, ukraina, eesti ja araabia keele juhendeid. Eesmärk on hoida faktid paigas ja jätta selged laused muutmata.

> **Enne** · Uurime veel põhjust. Anname teile reedeks teada, millises seisus on meie töö.<br>
> **Pärast** · Uurime veel põhjust. Anname teile reedeks teada, kuidas töö edeneb.

## ChatGPT ilma terminalita

**[Laadi alla ChatGPT pistikprogrammi ZIP-fail](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-chatgpt.zip)**. Ava ChatGPT veebiversioonis **Plugins → Add ZIP file**, vali ZIP-fail seda lahti pakkimata ja alusta uut vestlust. Kui menüüs `@` on **I am human**, vali see. Fail sisaldab toimetamisoskust ja kõiki kuut keelejuhendit. Sellel koopial pole seansi alguse meeldetuletust ega automaatseid uuendusi.

**Valik Add ZIP file puudub?** [Laadi alla projekti juhend](https://github.com/TimurMisharin/i-am-human/releases/download/v0.1.0/i-am-human-project.txt), lisa see ChatGPT projekti allikate hulka ja täienda jaotises **Project settings → Instructions** juhiseid järgmise lausega. Juhend kehtib ainult selles projektis. Pistikprogrammi pole vaja paigaldada.

> Teksti kirjutades või toimetades kasuta faili i-am-human-project.txt ja vastava keele juhendit. Säilita mõte, faktid ja minu kirjutamisstiil.

[Pistikprogrammi importimine](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Projekti seadistamine](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## Kohalik Codex ja valikuline meeldetuletus

Vaja on Giti ja Codexi käsurealiidese ajakohast versiooni, mis toetab käsku `codex plugin`. Käivita terminalis järgmised käsud.

```sh
codex plugin marketplace add TimurMisharin/i-am-human --ref main
codex plugin add i-am-human@i-am-human-local
codex plugin list --marketplace i-am-human-local
```

Esimene käsk registreerib [selle hoidla](https://github.com/TimurMisharin/i-am-human) [kataloogina](../.claude-plugin/marketplace.json) nimega `i-am-human-local`. Kasuta korraga üht allikat, et vältida topeltmeeldetuletusi. Kui käsurealiides toetab ainult kataloogi lisamist, ava pärast esimest käsku töölauarakenduses **Plugins Directory** ja paigalda **I am human** kataloogist **I am human (local)**. Veendu, et pistikprogramm oleks sisse lülitatud, ja alusta uut kohalikku vestlust. Vajaduse korral taaskäivita rakendus.

## Proovi ise

> Lühenda sõnumit „Uurime veel põhjust. Anname teile reedeks teada, millises seisus on meie töö.“ Jäta alles lubadus anda reedeks teada, kuidas töö edeneb. Ära luba, et probleem saab selleks ajaks lahendatud.

Codex võib kirjutamisülesande puhul oskuse ise valida. Käsitsi valimiseks sisesta `$` ja vali `i-am-human:draft-and-edit-prose`. Kui oskus on sinu ChatGPT tööruumis saadaval, kasuta seal märki `@`. Kohalik paigaldus ei loo pilve koopiat.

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

## Valikuline meeldetuletus seansi alguses

[Manifestis](../plugins/i-am-human/plugin.json) on üks sünkroonne `SessionStart` sündmusekäsitleja ehk haak. See lisab mudeli konteksti kindla meeldetuletuse. Käsu ajalimiit on üks sekund. Meeldetuletus ise ei käivita toimetamist ega taga oskuse valimist.

Ava töölauarakenduses **Settings → Hooks** või käsurealiideses `/hooks`. Enne käivitamise lubamist kontrolli käsku ja seda, mida käsukest käivitumisel teeb. Meeldetuletuste peatamiseks lülita menüüs `/hooks` välja ainult selle pistikprogrammi `SessionStart`. Oskust saad endiselt kasutada. Alusta uut seanssi, sest varasemas vestluses võib meeldetuletus alles olla.

## Privaatsus ja piirangud

Haagi käsk eirab sisendit, ei kirjuta faile ega tee võrgupäringuid. Pistikprogramm ei lisa telemeetriat, väliseid teenuseid ega sõltuvusi. Rakendus töötleb päringuid oma privaatsusseadete kohaselt ja võib mudelit käitada kaugserveris.

Versiooni **0.1.0** kontrolliti Apple Siliconi kiibiga Macis, kus töötasid macOS ja Codex CLI `0.178.0-alpha.5`. Projekti haldaja kinnitas, et nii oskus kui ka lubatud meeldetuletus töötasid päris vestluses. Haak vajab POSIX-iga ühilduvat käsukesta. Teisi platvorme ja käsukesti pole veel kontrollitud.

OpenAI toetab kaasasolevaid haake Codexi töölauarakendusse käsitsi paigaldatud pistikprogrammides. Pilvest juhitavad ülesanded ei saa kohalikku meeldetuletust käivitada. Haakidega pistikprogramme ei saa lisada OpenAI avalikku kataloogi. Kättesaadavus sõltub rakendusest ja tööruumi reeglitest. Enne teksti jagamist kontrolli nimesid, arve, lubadusi ja eri kirjutussuundadega tekstilõike.

## Uuendamine ja eemaldamine

Kataloogi värskendamiseks käivita `codex plugin marketplace upgrade i-am-human-local`. Kontrolli paigaldatud koopiat ja vajaduse korral paigalda pistikprogramm uuesti. Vaata muudetud haak enne selle lubamist üle. Alusta uut seanssi.

Pistikprogrammi eemaldamiseks käivita `codex plugin remove i-am-human@i-am-human-local`. Kataloogi eemaldamiseks käivita ka `codex plugin marketplace remove i-am-human-local`.

[MIT-litsents](../LICENSE) · [Pistikprogrammi struktuur](https://developers.openai.com/plugins/build/plugins) · [Käsud](https://learn.chatgpt.com/docs/cli/reference) · [Haagid](https://learn.chatgpt.com/docs/hooks) · [Oskuse valimine](https://learn.chatgpt.com/docs/skills-and-plugins)
