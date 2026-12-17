![I am human — una huella dactilar dibuja un rostro alrededor de un plumín rojo](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · **🇪🇸&nbsp;Español** · [🇮🇹&nbsp;Italiano](README.it.md) · [🇨🇳&nbsp;中文](README.zh.md)

</div>

**I am human** revisa tus textos en ChatGPT y Codex sin cambiar tu estilo ni los hechos.

| Antes | Después |
| --- | --- |
| Me pongo en contacto contigo para confirmarte la recepción de los dos pagos. | Te confirmo que he recibido los dos pagos. |

## Instalación en Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

Abre un chat nuevo en Codex y prueba esta petición.

```text
$i-am-human:draft-and-edit-prose Acorta el mensaje. Mantén el tono y el número de pagos.
Me pongo en contacto contigo para confirmarte la recepción de los dos pagos.
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

## ✍️ Pruébalo

Copia estas instrucciones en ChatGPT y pega tu texto debajo. También funcionan sin el plugin.

```text
Haz que mi texto sea más fácil de leer. Conserva mi estilo y respeta los hechos.
Corrige los errores y deja como están las frases que ya se entienden bien.
Devuélveme solo el texto corregido.
```

## 📦 Cómo instalar I am human en ChatGPT

1. [Descarga el ZIP](../dist/i-am-human-chatgpt.zip?raw=true). Déjalo sin descomprimir.
2. En [ChatGPT en la web](https://chatgpt.com/), elige **Plugins → Add ZIP file** y selecciona el ZIP.
3. Abre un chat nuevo, escribe `@` y elige **I am human**. Envía tu petición y el texto en un mismo mensaje.

<details>
<summary>📁 ¿No ves la opción «Add ZIP file»?</summary>

[Guarda la guía como `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true) y súbela a un proyecto de ChatGPT. Pega lo siguiente en **Project settings → Instructions** y guarda los cambios.

```text
Para redactar o corregir, usa i-am-human-project.txt. Sigue solo las guías que correspondan al texto.
```

[Cómo importar un plugin](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Cómo configurar un proyecto](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 Otras formas de pedir ayuda</summary>

ChatGPT y Codex pueden elegir el editor automáticamente. También puedes usar estos atajos en el chat.

| Atajo | Qué puedes pedir |
| --- | --- |
| `/human` | Retocar el texto o preparar un borrador a partir de tus notas |
| `/human clean` | Eliminar los caracteres invisibles insertados por error sin cambiar la redacción |
| `/human rewrite` | Reformular o reorganizar el texto |
| `/human review` | Señalar problemas sin reescribir el texto |
| `/human proofread` | Corregir solo los errores claros |
| `/human on` · `/human off` | Dar preferencia al editor o ponerlo en pausa en este chat |
| `/human skip` | Omitir el editor en esta petición |
| `/human status` | Mostrar la preferencia visible y el estado del editor si se conoce |

Los atajos solo se aplican a este chat. Si alguno falla, escribe tu petición con tus propias palabras.

Puedes pedirle a Caveman respuestas breves en el chat y a I am human que te ayude a redactar una carta.

</details>

<details>
<summary>💻 Instalación en Codex y recordatorio opcional</summary>

Para instalar el plugin desde `main`, pega este bloque en la terminal (zsh o bash). Necesitas Git y una versión reciente de Codex CLI. En macOS, el bloque también busca la CLI en ChatGPT Desktop.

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

Comprueba que aparezca `installed, enabled`. En un chat local nuevo, escribe `$` y selecciona `i-am-human:draft-and-edit-prose`.

**Recordatorio opcional.** Antes de autorizarlo en `/hooks`, revisa el [comando de `SessionStart`](../plugins/i-am-human/hooks.json) y los archivos de inicio de tu intérprete de comandos. El recordatorio requiere un intérprete compatible con POSIX. Puedes desactivarlo en `/hooks` y seguir usando el editor. Tras los cambios, inicia una nueva sesión.

**Para actualizar el catálogo**, ejecuta `codex plugin marketplace upgrade i-am-human-local`. Comprueba la versión instalada, vuelve a instalar el plugin si hace falta y revisa el hook si ha cambiado.

**Para desinstalar el plugin**, ejecuta `codex plugin remove i-am-human@i-am-human-local`. Si también quieres eliminar el catálogo, ejecuta `codex plugin marketplace remove i-am-human-local`.

[Comandos de la CLI](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

<details>
<summary>🔒 Privacidad y límites</summary>

Actualiza a mano el ZIP o el archivo del proyecto. Ninguno incluye el recordatorio local de Codex.

El recordatorio muestra un mensaje fijo. Ignora los datos de entrada, no escribe archivos ni se conecta a la red. El plugin no añade mecanismos de seguimiento ni requiere dependencias externas para funcionar. La aplicación procesa tus textos según su propia configuración de privacidad.

Antes de enviar el texto, revisa los nombres, las cifras, los compromisos y los pasajes que mezclen idiomas.

</details>

---

12 idiomas, incluido el chino mandarín en caracteres simplificados y tradicionales · `v0.3.1` · [Licencia MIT](../LICENSE)
