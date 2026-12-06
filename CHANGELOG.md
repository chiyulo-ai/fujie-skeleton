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
- 新增 `CHANGELOG.md`（本檔）。原因：使用者 2026-12-06 10:02 要每個大改動記原因與變更紀錄；本包原本沒有變更紀錄。
- 新增 `.gitignore`（OS 雜檔、scratch、回收夾、`__pycache__/`、`*.log`）。原因：3 包中本包與 fujie-claude-code 沒有 ignore 檔，日後易誤提交雜檔。
- `README.md` 方案比較表改列 3 包（加 fujie-claude-code 欄與「單獨能用」列）。原因：使用者 2026-12-06 09:57 定 3 包全列；原表只比骨架與完整版。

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
