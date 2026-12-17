![I am human — 指纹勾勒出人脸的轮廓，中间是一枚红色笔尖](../assets/i-am-human.jpg)

<div align="center" dir="ltr">

[🇬🇧&nbsp;English](../README.md) · [🇮🇱&nbsp;עברית](README.he.md) · [🇷🇺&nbsp;Русский](README.ru.md) · [🇺🇦&nbsp;Українська](README.uk.md) · [🇪🇪&nbsp;Eesti](README.et.md) · [🇸🇦&nbsp;العربية](README.ar.md)<br>
[🇩🇪&nbsp;Deutsch](README.de.md) · [🇵🇱&nbsp;Polski](README.pl.md) · [🇫🇷&nbsp;Français](README.fr.md) · [🇪🇸&nbsp;Español](README.es.md) · [🇮🇹&nbsp;Italiano](README.it.md) · **🇨🇳&nbsp;中文**

</div>

[简体中文](#简体中文) · [繁體中文](#繁體中文) · [Codex](#codex)

## 简体中文

在 ChatGPT 和 Codex 里，**I am human** 能帮你润色文字，保留你的语气和原文中的事实。

| 修改前 | 修改后 |
| --- | --- |
| 请在周五前完成这两份表格的填写工作，并通过电子邮件发给我。 | 请在周五前填好这两份表格，用邮件发给我。 |

### Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

在 Codex 中打开新对话，试试下面的请求。

```text
$i-am-human:draft-and-edit-prose 请精简这句话，保留截止时间和表格数量。
请在周五前完成这两份表格的填写工作，并通过电子邮件发给我。
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

### ✍️ 试试看

把下面这段话贴到 ChatGPT 里，再贴上你的原文。没装插件也能试。

```text
请把这段话改得更好懂，保留我的语气和原文中的事实。
有错就改，已经写清楚的句子不用动。
只回复修改后的正文。
```

### 📦 在 ChatGPT 中安装 I am human

1. [下载 ZIP 文件](../dist/i-am-human-chatgpt.zip?raw=true)，不用解压。
2. 打开 [ChatGPT 网页版](https://chatgpt.com/)，点击 **Plugins → Add ZIP file**，选择刚下载的文件。
3. 新建对话，输入 `@`，选择 **I am human**。把你的要求和原文一起发出去。

<details>
<summary>📁 找不到“Add ZIP file”？</summary>

[把指南保存为 `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true)，上传到 ChatGPT 项目。打开 **Project settings → Instructions**，粘贴下面这句话并保存。

```text
写作或编辑时，请使用 i-am-human-project.txt，只参考与当前文字有关的语言指南。
```

[导入插件](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [设置项目](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 还可以怎么用？</summary>

ChatGPT 或 Codex 可能会自动选用 I am human。你也可以直接说想怎么改。

| 对话简写 | 想让它做什么 |
| --- | --- |
| `/human` | 稍作润色，或根据笔记起草 |
| `/human clean` | 只删除误插入的不可见字符，保留原文措辞 |
| `/human rewrite` | 按要求调整结构、改写文字 |
| `/human review` | 只指出问题，不改原文 |
| `/human proofread` | 只改明显的错误 |
| `/human on` · `/human off` | 在当前对话中优先使用或暂停使用 |
| `/human skip` | 这次跳过编辑 |
| `/human status` | 说明当前能看到的偏好和已知状态 |

这些简写只用于当前对话。如果简写没起作用，直接说出要求就行。比如，你可以让 Caveman 简短回复，同时让 I am human 帮你写信。

</details>

<details>
<summary>🔒 隐私与使用限制</summary>

ZIP 文件和项目文件都需要手动更新，两者都不含本地 Codex 的提醒功能。

提醒命令只输出一条固定消息。它忽略输入，不写文件，也不发送网络请求。插件运行时不依赖外部组件，也不跟踪使用情况。你使用的应用仍会按照自身的隐私设置处理文本。

发送前，请核对姓名、数字、承诺和多种语言混用的段落。

</details>

支持 12 种语言，中文支持简体和繁体。

## 繁體中文

在 ChatGPT 和 Codex 裡，**I am human** 能幫你潤飾文字，保留你的語氣和原文中的事實。

| 修改前 | 修改後 |
| --- | --- |
| 我們可能還需要兩天的時間，才能完成這份報告的校對工作。 | 我們可能還要兩天才能校對完這份報告。 |

### Codex CLI

```sh
codex plugin marketplace add TimurMisharin/i-am-human && codex plugin add i-am-human@i-am-human-local
```

在 Codex 開啟新對話，試試這個請求。

```text
$i-am-human:draft-and-edit-prose 請精簡這句話，保留不確定的語氣。
我們可能還需要兩天的時間，才能完成這份報告的校對工作。
```

[Claude Code](../README.md#claude-code) · [Cursor](../README.md#cursor) · [Codex GIF](../assets/codex-demo.gif)

### ✍️ 試試看

把下面這段話貼到 ChatGPT，再貼上你的原文。沒裝外掛也能試。

```text
請把這段話改得更好懂，保留我的語氣和原文中的事實。
有錯就改，已經寫清楚的句子不用動。
只回覆修改後的正文。
```

### 📦 在 ChatGPT 安裝 I am human

1. [下載 ZIP 檔](../dist/i-am-human-chatgpt.zip?raw=true)，不用解壓縮。
2. 開啟 [ChatGPT 網頁版](https://chatgpt.com/)，點選 **Plugins → Add ZIP file**，選取剛下載的檔案。
3. 開啟新對話，輸入 `@`，選擇 **I am human**。把你的要求和原文一起送出。

<details>
<summary>📁 找不到「Add ZIP file」？</summary>

[將指南另存為 `i-am-human-project.txt`](../dist/i-am-human-project.txt?raw=true)，上傳到 ChatGPT 專案。開啟 **Project settings → Instructions**，貼上下方這句話並儲存。

```text
寫作或編輯時，請使用 i-am-human-project.txt，只參考與這段文字相關的語言指南。
```

[匯入外掛](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [設定專案](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

</details>

<details>
<summary>💬 還能怎麼用？</summary>

ChatGPT 或 Codex 可能會自動選用 I am human。你也可以直接說想怎麼改。

| 對話簡寫 | 想讓它做什麼 |
| --- | --- |
| `/human` | 稍作潤飾，或根據筆記起草 |
| `/human clean` | 只移除誤插入的不可見字元，保留原文措辭 |
| `/human rewrite` | 依需求調整結構、改寫文字 |
| `/human review` | 只指出問題，保留原文 |
| `/human proofread` | 只改明顯的錯誤 |
| `/human on` · `/human off` | 在這段對話中優先使用或暫停使用 |
| `/human skip` | 這次跳過編輯 |
| `/human status` | 說明目前能看到的偏好和已知狀態 |

這些簡寫只適用於這段對話。如果簡寫沒起作用，直接說出需求就好。例如，你可以讓 Caveman 簡短回覆，同時請 I am human 幫你寫信。

</details>

<details>
<summary>🔒 隱私與使用限制</summary>

ZIP 檔和專案檔都需要手動更新，兩者都不含本機版 Codex 的提醒功能。

提醒指令只會顯示一則固定訊息。它會忽略輸入，不會寫入檔案或發出網路請求。外掛執行時無須額外元件，也不會追蹤使用情形。你使用的應用程式仍會依照本身的隱私設定處理文字。

傳送前，請核對姓名、數字、承諾和多種語言混用的段落。

</details>

支援 12 種語言，中文支援繁體和簡體。

## Codex

<details>
<summary>💻 安装与可选提醒 · 安裝與選用提醒</summary>

**简体**　安装前请准备好 Git 和较新版的 Codex CLI。将下面整段命令粘贴到终端（zsh 或 bash），从 `main` 安装。在 macOS 上，命令还会查找 ChatGPT 桌面版自带的 CLI。

**繁體**　請先準備好 Git 和較新版的 Codex CLI。將下方整段指令貼到終端機（zsh 或 bash），從 `main` 安裝。在 macOS 上，指令也會尋找 ChatGPT 桌面版隨附的 CLI。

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

### 简体

看到 `installed, enabled` 后，在新的本地对话中输入 `$`，选择 `i-am-human:draft-and-edit-prose`。

**可选提醒**　在 `/hooks` 中设为信任前，请先检查 [`SessionStart` 命令](../plugins/i-am-human/hooks.json) 和 shell 启动文件。提醒需要兼容 POSIX 的 shell。在 `/hooks` 中关闭提醒后，仍可使用编辑功能。更改后请新建对话。

**更新**　运行 `codex plugin marketplace upgrade i-am-human-local` 刷新目录。检查已安装的版本，必要时重新安装。如果钩子有变化，请重新检查。

**卸载**　运行 `codex plugin remove i-am-human@i-am-human-local`。如需一并移除目录，再运行 `codex plugin marketplace remove i-am-human-local`。

### 繁體

看到 `installed, enabled` 後，在本機開啟新對話，輸入 `$`，選擇 `i-am-human:draft-and-edit-prose`。

**選用提醒**　在 `/hooks` 中設為信任前，請先檢查 [`SessionStart` 指令](../plugins/i-am-human/hooks.json) 和 shell 啟動檔。提醒需要相容於 POSIX 的 shell。在 `/hooks` 中關閉提醒後，仍可使用編輯功能。變更後請開啟新對話。

**更新**　執行 `codex plugin marketplace upgrade i-am-human-local` 重新整理目錄。檢查已安裝的版本，必要時重新安裝。如果掛鉤有變動，請重新檢查。

**移除**　執行 `codex plugin remove i-am-human@i-am-human-local`。如需一併移除目錄，再執行 `codex plugin marketplace remove i-am-human-local`。

[Codex CLI](https://learn.chatgpt.com/docs/cli/reference) · [Hooks](https://learn.chatgpt.com/docs/hooks)

</details>

---

`v0.3.1` · [MIT 许可协议 · MIT 授權條款](../LICENSE)
