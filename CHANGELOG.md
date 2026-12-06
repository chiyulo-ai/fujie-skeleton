---
type: Changelog
title: fujie-skeleton 變更紀錄
status: draft
---
# fujie-skeleton 變更紀錄 Changelog
每版 1 段，新的在上。每段固定 3 小段：變更、遷移步驟、已知問題。格式同 [fujie](https://github.com/chiyulo-ai/fujie) 的 `CHANGELOG.md`。
One section per release, newest first. Each has: changes, migration steps, known issues.

## v1.0.0（未發布 Unreleased）
本版不附逐條 commit；打 tag 後附版本對比連結。發布後各版變更也見 GitHub Releases。
This release lists no per-item commits; a version compare link is added once tagged. After release, see also GitHub Releases.

### 變更 Changes
#### 自檢
- 新增 `20_shared/30_tools/check/`：無依賴（只用 Python 標準庫）的唯讀自檢，查相對連結與 `href`、front matter、規章段落與份數；刪份後跑 `check.py --parts N`；卡檔頭留 `<…>` 佔位時 FAIL（範本本身略過）；附 README 與含失敗反例的測試。

#### 起步說明
- `README.md`：字面 `git clone` 指令、卡號與檔名格式、第 1 張卡的第一句範例；卡工具句改成手動版；專案路徑補分類。
- `START-HERE.md` 閱讀順序加 `10_rulebook/glossary.md`、`10_rulebook/60_roles/index.md`。
- 範本佔位附舉例。

#### 與 fujie 的關係
- 3 包對照表、維護方式改連 fujie 的 README 與 `CONTRIBUTING.md`（只定義在 1 處）。
- `README.md` 註明範例條與 fujie 同文，刻意差異只有去掉檢查標記、設定表指向與本包沒有的條號。
- 說明頁由 fujie 的說明頁範本產出。

#### 檔案
- 新增 `CHANGELOG.md`（本檔）、`NOTICE.md`（外部來源指到 fujie 的 `NOTICE.md`，商標說明與 fujie 同文）、`.gitignore`（OS 雜檔、scratch、`__pycache__/`、`*.log`）。

### 遷移步驟 Migration steps
- 已用本模板建好自己 repo 的人：不必做事。規章沒變，範本只加佔位舉例；要自檢或 `.gitignore` 就把 `20_shared/30_tools/check/`、`.gitignore` 複製過去。

### 已知問題 Known issues
- 見 `README.md`「已知限制」。

## 2026-12-04 首次公開 First public release
### 變更 Changes
- 首次公開：規章架構與示範條、角色表、卡範本、空區 README。

### 遷移步驟 Migration steps
- 無（首版）。None (first release).

### 已知問題 Known issues
- 見 `README.md`「已知限制」。
