![I am human — z linii papilarnych wyłania się profil twarzy, a w środku widać czerwoną stalówkę](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · **🇵🇱&nbsp;Polski** · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** pomaga redagować teksty w ChatGPT i Codex, zachowując twój styl i wszystkie fakty.

| Przed redakcją | Po redakcji |
| --- | --- |
| Istnieje możliwość, że obie paczki wyślemy dopiero w piątek. | Być może obie paczki wyślemy dopiero w piątek. |

## Instalacja w Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Otwórz nowy czat w Codex i wypróbuj to polecenie.

```text
$i-am-human:draft-and-edit-prose Skróć wiadomość. Zaznacz, że termin wysyłki jest niepewny.
Istnieje możliwość, że obie paczki wyślemy dopiero w piątek.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Wypróbuj

Wklej do ChatGPT poniższą prośbę, a pod nią swój tekst. Prośba działa też bez wtyczki.

```text
Przeredaguj tekst tak, żeby łatwiej się go czytało. Zachowaj mój styl i wszystkie fakty.
Popraw błędy. Jeśli zdanie jest już jasne, zostaw je bez zmian.
Podaj tylko gotowy tekst.
```

## 📦 Jak zainstalować I am human w ChatGPT

1. [Pobierz plik ZIP](../dist/i-am-human-chatgpt.zip?raw=true). Nie rozpakowuj go.
2. Otwórz [ChatGPT w przeglądarce](https://chatgpt.com/). Wybierz **Plugins → Add ZIP file** i wskaż pobrany plik.
3. W nowym czacie wpisz `@` i wybierz **I am human**. Wyślij prośbę i tekst w jednej wiadomości.

<details>
<summary>📁 Nie widzisz opcji „Add ZIP file”?</summary>

[Zapisz poradnik jako `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) i dodaj go do projektu w ChatGPT. W sekcji **Project settings → Instructions** wklej poniższą instrukcję i zapisz zmiany.

```text
Gdy piszesz lub poprawiasz tekst, korzystaj z pliku i-am-human-project.txt. Stosuj tylko wskazówki dotyczące języków danego tekstu.
```

[Import wtyczki](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Ustawienia projektu](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 O co jeszcze możesz poprosić?</summary>

ChatGPT i Codex mogą wybrać wtyczkę automatycznie. Możesz też opisać własnymi słowami, czego potrzebujesz.

| Skrót w czacie | O co prosisz |
| --- | --- |
| `/human` | Wprowadź drobne poprawki lub napisz szkic na podstawie notatek |
| `/human clean` | Usuń przypadkowo wstawione niewidoczne znaki bez zmiany brzmienia tekstu |
| `/human rewrite` | Napisz tekst innymi słowami lub zmień jego strukturę |
| `/human review` | Wskaż problemy bez przerabiania tekstu |
| `/human proofread` | Popraw tylko oczywiste błędy |
| `/human on` · `/human off` | W tym czacie korzystaj z wtyczki w pierwszej kolejności lub wstrzymaj jej używanie |
| `/human skip` | Pomiń wtyczkę przy tym zadaniu |
| `/human status` | Opisz widoczne ustawienia i to, co wiesz o działaniu wtyczki |

Skróty dotyczą bieżącego czatu. Jeśli któryś nie działa, napisz wprost, o co prosisz.

Możesz poprosić Caveman o krótkie odpowiedzi w czacie, a I am human o pomoc w pisaniu listu.

</details>

<details>
<summary>💻 Instalacja w Codex i opcjonalne przypomnienie</summary>

Do instalacji z gałęzi `main` potrzebujesz narzędzia Git i aktualnej wersji Codex CLI. Wklej cały blok do terminala (zsh lub bash). W systemie macOS polecenia szukają też Codex CLI w aplikacji ChatGPT Desktop.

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

Sprawdź, czy widzisz `installed, enabled`. W nowym lokalnym czacie wpisz `$` i wybierz `i-am-human:draft-and-edit-prose`.

**Opcjonalne przypomnienie.** Zanim zezwolisz na uruchamianie [polecenia `SessionStart`](../plugins/i-am-human/hooks.json) w `/hooks`, sprawdź jego treść i pliki startowe powłoki. Przypomnienie wymaga powłoki zgodnej z POSIX. Możesz je wyłączyć w `/hooks` i nadal korzystać z wtyczki. Po zmianach rozpocznij nową sesję.

**Aktualizacja.** Odśwież katalog poleceniem `codex plugin marketplace upgrade i-am-human-local`. Sprawdź wersję wtyczki i w razie potrzeby zainstaluj ją ponownie. Jeśli polecenie przypomnienia się zmieniło, sprawdź je jeszcze raz.

**Usuwanie.** Aby usunąć wtyczkę, wpisz `codex plugin remove i-am-human@i-am-human-local`. Jeśli chcesz też usunąć katalog, wpisz `codex plugin marketplace remove i-am-human-local`.

[Polecenia CLI](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Prywatność i ograniczenia</summary>

Plik ZIP i plik projektu trzeba aktualizować ręcznie. Żaden z nich nie zawiera przypomnienia dla lokalnej wersji Codex.

Polecenie przypomnienia zwraca zawsze ten sam komunikat. Ignoruje dane wejściowe, nie zapisuje plików i nie łączy się z siecią. Wtyczka nie śledzi użytkowników i nie wymaga instalowania dodatkowych składników. Aplikacja nadal przetwarza tekst zgodnie z własnymi ustawieniami prywatności.

Przed wysłaniem tekstu sprawdź imiona, nazwiska, nazwy, liczby, zobowiązania i fragmenty w różnych językach.

</details>

---

12 języków, w tym chiński w zapisie uproszczonym i tradycyjnym · `v0.4.0` · [Licencja MIT](../LICENSE)
