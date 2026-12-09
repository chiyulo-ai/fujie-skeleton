# fujie-skeleton
fujie 的骨架版：規章架構、角色表、卡範本給齊，內容自己填；純 Markdown，只附無依賴自檢 `check.py`（[`20_shared/30_tools/check/check.py`](20_shared/30_tools/check/check.py)），任何會讀檔的 AI 都能用。English summary: [English](#english).

狀態：`preview`（預覽）。沒有正式 Release、只在 Windows 11 驗過、有已知限制；字樣定義見 [fujie 的 `CONTRIBUTING.md`「專案狀態」](https://github.com/chiyulo-ai/fujie/blob/main/CONTRIBUTING.md#專案狀態-project-status)。

**AI 會換，你的工作方式不該跟著重來。**

fujie 的核心是一套「規章」：一份寫給 AI 看的完整工作規範，分章節講清楚怎麼分工、怎麼回報、哪些事不能做。它放在你自己的資料夾，不寫在各家 AI 自己的指示檔（AGENTS.md 這類）裡，所以資料夾裡每一個 AI agent 都照同一份規範做事。

你定方向、看成果；AI 照任務卡分工、互審、交接。

全是純文字：換 AI、換廠商照樣用；哪天沒有 AI，資料夾也還看得懂、接得下去。

完整版附的規章是作者的建議，不是規定：每一章都能改、能抽換。例如不喜歡 AI 的回覆方式，改那一章就好。

圖解說明：[`docs/index.zh-TW.html`](docs/index.zh-TW.html)｜[`docs/index.html`](docs/index.html)

## 快速開始
把這行貼給你電腦上的 AI agent：
```
請讀 https://github.com/chiyulo-ai/fujie/blob/main/docs/INSTALL.md 我要裝骨架版 fujie-skeleton；照裡面的步驟先問我問題，我確認後再裝。
```
自己動手：GitHub 頁按 **Use this template** 建自己的 repo 再 clone；沒有 GitHub 帳號就 `git clone https://github.com/chiyulo-ai/fujie-skeleton.git`，或 **Code → Download ZIP**。把 [`START-HERE.md`](START-HERE.md) 複製成你的 AI 會自動讀的檔名（如 `AGENTS.md`、`CLAUDE.md`）。

## 這是什麼
- 規章金字塔：Charter → 規章（5 卷 28 份）→ 區規則 → 專案定義 → 卡；下層只能補充或收窄上層。
- 每份規章留 3 段（Brief、Core、Reference）與範例條（每份 3 條，`governance` 6 條），附起手 [`10_rulebook/glossary.md`](10_rulebook/glossary.md)；其餘留空。
- 範例條與完整版 `fujie` 同文，刻意差異只有：去掉 `〔check: …〕`、`〔guard: …〕` 標記，去掉指向設定表與本包沒有的條號（如 nm-09）；依賴卡工具與角色檔的句子改成手動版（wf-01、[`10_rulebook/60_roles/index.md`](10_rulebook/60_roles/index.md)）；因為骨架沒有規則檢查工具與設定表（只附無依賴自檢 `check.py`）。上次對照：2026-12-06。

3 包怎麼選見完整版 [`fujie` 的 README](https://github.com/chiyulo-ai/fujie/blob/main/README.md)。

## 怎麼填
1. [`10_rulebook/charter.md`](10_rulebook/charter.md)：寫你的 7 條原則，每條 1 行；每行下的註解是範例。
2. `10_rulebook/<卷>/` 各份：先寫 Brief（2–3 行），再寫 Core，每條 1 行：條件、動作、例外。用不到的份可刪；刪了就跑 `python 20_shared/30_tools/check/check.py --parts N`（N 是剩下的份數）。
3. 每條的出處記在 `10_rulebook/origins/<卷>.md`。
4. 角色在 [`10_rulebook/60_roles/index.md`](10_rulebook/60_roles/index.md) 調整。
5. 每件事 1 張卡：複製 [`20_shared/20_work/cards/_template.md`](20_shared/20_work/cards/_template.md)，範例見 [`L0002_example-readme.md`](20_shared/20_work/cards/L0002_example-readme.md)；卡號往上編（L0003…），檔名 `<id>_<name>.md`，檔頭的 `<…>` 佔位要填完，不然自檢 FAIL。
6. 資料夾：公司 [`30_workspace/10_company/`](30_workspace/10_company/)、個人 [`30_workspace/20_personal/`](30_workspace/20_personal/)、專案 `30_workspace/30_projects/<分類>/<名稱>/`；區規則從 [`30_workspace/_zone-template/rules.md`](30_workspace/_zone-template/rules.md) 起手。

卡建好後，對 AI 說第一句，例如：「照 START-HERE 讀，做卡 L0003」。

## 已知限制
- 沒有規則的程式檢查：規則只在你的 AI 讀了並照做時有效；[`20_shared/30_tools/check/check.py`](20_shared/30_tools/check/check.py) 只查連結、檔頭、份數。守門、檢查、卡工具在完整版。
- [`.gitattributes`](.gitattributes) 是 `* -text`：git 照原樣存檔、不轉行尾；要轉就改它。

## 維護
跟著完整版修正與更新；補丁與配套 skill 另外發布，變更見 [`CHANGELOG.md`](CHANGELOG.md) 與 GitHub Releases。維護說法見 [fujie 的 `CONTRIBUTING.md`](https://github.com/chiyulo-ai/fujie/blob/main/CONTRIBUTING.md)。

## 授權
MIT，見 [`LICENSE`](LICENSE)；外部來源與商標說明見 [`NOTICE.md`](NOTICE.md)。

fujie 為獨立作品，與 Anthropic、OpenAI、Google 無隸屬，未獲其背書；Claude、Claude Code 為 Anthropic 的商標。

## English
The skeleton of fujie: a rulebook structure, roles and card templates for working with AI agents. Plain Markdown with one dependency-free self-check, `check.py`; the content is yours to write.

- Status: `preview` — no formal release yet, verified only on Windows 11, with known limitations; definitions in [fujie's `CONTRIBUTING.md`](https://github.com/chiyulo-ai/fujie/blob/main/CONTRIBUTING.md#專案狀態-project-status).
- AI tools change; your way of working should not start over. The rulebook is a written working standard for AI that lives in your own folder, not in any vendor's instruction file, so every agent works from the same standard. You set the direction and review; agents split work by task cards, review each other and hand off. It is plain text: switch vendors, or use no AI, and the folder still makes sense.
- By hand: **Use this template** and clone (no GitHub account: `git clone https://github.com/chiyulo-ai/fujie-skeleton.git`), then copy [`START-HERE.md`](START-HERE.md) to the file name your AI loads. Fill it in following 怎麼填 above; guide page: [`docs/index.html`](docs/index.html).
- Which of the three packages to pick: see the [`fujie` README](https://github.com/chiyulo-ai/fujie/blob/main/README.md).
- Follows the full edition; patches and companion skills are released separately, see [`CHANGELOG.md`](CHANGELOG.md) and GitHub Releases. Maintenance terms: [fujie's `CONTRIBUTING.md`](https://github.com/chiyulo-ai/fujie/blob/main/CONTRIBUTING.md).
- fujie is an independent project, not affiliated with or endorsed by Anthropic, OpenAI or Google.
