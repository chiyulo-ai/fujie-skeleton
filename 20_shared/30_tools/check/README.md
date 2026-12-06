---
type: Readme
title: check 骨架自檢
status: draft
---
# check 骨架自檢

## 用途
唯讀檢查本骨架 4 件事，只用 Python 3 標準庫，不裝任何套件：
- 連結：`.md` 的 `[文字](路徑)` 與 `.html` 的 `href`、`src` 相對路徑要存在；`http:` 等外部網址、`#錨點`、含 `<…>` 或 `〔…〕` 的佔位路徑略過。
- 檔頭：`10_rulebook/`、`20_shared/` 下每個 `.md` 有 front matter，含 `type`、`title`、`status`；`10_rulebook/<NN_卷>/` 下每份規章依序有 `## Brief`、`## Core`、`## Reference`。
- 卡檔頭：`20_shared/20_work/cards/` 下的卡，front matter 不能留 `<…>` 佔位（如範本原樣複製的 `<id>`、`<title>`）；`_template*.md` 略過，內文不查。
- 份數：規章（`10_rulebook/00_`–`40_` 各卷下的 `.md`）共 28 份。

## 用法
在骨架根目錄跑：
```
python 20_shared/30_tools/check/check.py
python 20_shared/30_tools/check/check.py --parts 30
```

| 參數 | 說明 |
|---|---|
| `--root DIR` | 骨架根目錄；預設從本檔往上找有 `START-HERE.md` 與 `10_rulebook/` 的夾；相對路徑會轉成絕對並印出 |
| `--parts N` | 規章應有幾份，預設 28；你刪或加了份就改這個值 |

輸出每行 `[check] OK｜FAIL｜STOP 訊息`。

## 結束碼
- 0：沒有問題。
- 1：有問題，FAIL 行列出每一項。
- 2：中途失敗（找不到根目錄、讀檔失敗）。

## 測試
```
python -m unittest discover -s 20_shared/30_tools/check/tests
```
測試在暫存夾自建迷你骨架，含會失敗的反例（死連結、缺 status、卡檔頭留佔位、段落順序錯、份數不符）。

## 回復
本工具唯讀，不改任何檔；不要了就刪掉 `20_shared/30_tools/check/` 整夾。
