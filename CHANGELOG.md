---
type: Changelog
title: fujie-skeleton 變更紀錄
status: draft
---
# fujie-skeleton 變更紀錄 Changelog
每版 1 段，新的在上。每段固定 3 小段：變更、遷移步驟、已知問題。格式同 [fujie](https://github.com/chiyulo-ai/fujie) 的 `CHANGELOG.md`。
One section per release, newest first. Each has: changes, migration steps, known issues.

## 未發布 Unreleased
### 變更 Changes
- 新增 `CHANGELOG.md`（本檔）。原因：每個大改動要記原因與變更紀錄；本包原本沒有變更紀錄。
- 新增 `.gitignore`（OS 雜檔、scratch、`__pycache__/`、`*.log`）。原因：3 包中本包與 fujie-claude-code 沒有 ignore 檔，日後易誤提交雜檔。
- `README.md` 方案比較表改列 3 包（加 fujie-claude-code 欄與「單獨能用」列）。原因：3 包定案全列；原表只比骨架與完整版。
- `CHANGELOG.md` 原因欄去掉日期時刻與引述，改寫成通用原因。原因：公開包不留維護者私人對話紀錄。
- 新增 `20_shared/30_tools/check/`：唯讀自檢腳本（只用 Python 標準庫）查相對連結、`10_rulebook/`、`20_shared/` 的 front matter 與規章段落、規章 28 份；附 README 與 10 個測試（含失敗反例）。原因：本包原本 0 測試，改動後沒有東西能抓死連結或缺檔頭（backlog #18）。
- `START-HERE.md` 閱讀順序加 `10_rulebook/glossary.md`、`10_rulebook/60_roles/index.md`。原因：與 `README.md` 填寫步驟一致（backlog #17）。
- `README.md` 加 1 行：範例條與 fujie 同文，刻意差異只有去掉檢查標記、設定表指向與本包沒有的條號。原因：14 條範例條與 fujie 字面不同，對照後判為刻意，不是漂移（backlog #16）。
- 新增 `NOTICE.md`：外部來源指到 fujie 的 `NOTICE.md`，商標與隸屬說明與 fujie 同文；`README.md` 授權段指向它。原因：3 包的商標說法不一（backlog #19）。
- 自檢 `check.py`：卡檔頭留 `<…>` 佔位時列 FAIL，範本本身略過（commit 16cacd2）。原因：照範本複製後忘了填，自檢原本仍 OK。
- `README.md` 統一寫只附無依賴自檢；刪份後改跑 `check.py --parts N`；補字面 `git clone` 指令、卡號與檔名格式、第一句範例（commit 3517669、589133d、c632f7d、3a4ecbd、ae781cd、5bdbe5e）。原因：照 README 實走時有落差。

### 遷移步驟 Migration steps
- 已用本模板建好自己 repo 的人：不必做事。只有新增檔與說明改動，規章、範本沒變；要 `.gitignore` 就自己複製過去。

### 已知問題 Known issues
- 見 `README.md`「已知限制」。

## 2026-12-04 首次公開 First public release
### 變更 Changes
- 首次公開：規章架構與示範條、角色表、卡範本、空區 README。

### 遷移步驟 Migration steps
- 無（首版）。None (first release).

### 已知問題 Known issues
- 見 `README.md`「已知限制」。
