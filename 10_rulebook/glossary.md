---
type: Glossary
title: Glossary
status: draft
verified: {by: none, at: none}
---
# Glossary

One name per thing; this table decides. Check it before using a new term. Parentheses hold rule IDs. Rows below are examples; add your own.

## The rulebook itself
| Term | English or code | Definition | Avoid |
|---|---|---|---|
| Charter | `charter.md` | Principles across all volumes; highest precedence; changing it is a red line (gv-01, au-04) | 憲章、總綱 |
| rulebook (規章) | rulebook | Written rules for how work is done in this folder; 5 volumes, 28 parts (gv-03) | 規則集、守則 |
| volume (卷) | volume | Top grouping of the rulebook: general, collaboration, engineering, data, domains | 冊、章 |
| part (份) | part | 1 rulebook file within a volume, e.g. `data/naming` | 篇、節 |
| Brief | Brief | 2–3 lines at the top of each part: what it covers, what matters most (gv-05) | 摘要、提要 |
| Core | Core | Rules each part must keep; each has a stable rule ID (gv-05, gv-06) | 正文、主條 |
| Reference | Reference | Details, exceptions, and sources of each part; read when needed | 附錄、附註 |
| pyramid (金字塔) | pyramid | Precedence: Charter > rulebook > area rules > project definition > card; a lower level only adds to or narrows a higher one | 階層、分層包 |
| public package (公開包) | public package | The part of this folder released for others to reuse; its rules are the tip of the same pyramid, not a separate rulebook | 發行版、開源版 |
| area rules (區規則) | `rules.md` | Rules of the company area or personal area; below the rulebook in precedence | 區規章、部門規則 |
| project definition (專案定義) | `definition.md` + `spec.json` | What one project needs and when it counts as done (gv-03) | 專案規章、需求書 |
| (term) | (code or file) | (definition; rule ID) | (words to avoid) |

## Roles and work
| Term | English or code | Definition | Avoid |
|---|---|---|---|
| role (角色) | role | Who does what and may do what; 1 role file per role | 職位、人設 |
| lead | lead | The only overall owner: sets goals, splits cards, dispatches, verifies, faces the user; does not do details (ro-01, ro-03,) | 統籌、總統籌、orchestrator |
| worker | worker | Finishes 1 task per 1 card and reports with evidence | 受派方、施工棒 |
| (term) | (code or file) | (definition; rule ID) | (words to avoid) |

## Data and files
| Term | English or code | Definition | Avoid |
|---|---|---|---|
| repo root (根目錄) | repo root | The level that has both `10_rulebook` and `20_shared`; paths are relative to it | 站根、站 |
| README | README.md | Description file of each folder (pl-01) | 夾說明 |
| changelog | git log | History comes from git; no copies of old versions (lc-06) | 沿革檔 |
| (term) | (code or file) | (definition; rule ID) | (words to avoid) |

## Mechanisms and common terms
| Term | English or code | Definition | Avoid |
|---|---|---|---|
| gap table (缺口表) | gap table | Mechanisms a vendor's AI cannot do, and substitutes; required for each new vendor | — |
| machine rules (機器規則) | `rules.md` (machine folder) | 1 per machine; only what differs from other machines (mc-01, mc-02) | 機器設定 |
| quota (額度) | quota | Plan usage limits, 5-hour and 7-day; checkpoints and what to do when used up per setting | 配額 |
| (term) | (code or file) | (definition; rule ID) | (words to avoid) |

## Card status values
| Term | Code | Definition | Avoid |
|---|---|---|---|
| doing (做中) | `doing` | A responsible session is working on it; the watch checks these per | `in_progress`、做到一半 |
| blocked (卡住) | `blocked` | Waiting on the user or outside; what it waits for goes in State's Waiting | 卡點、待輸入、blocker |
| review (待審) | `review` | The worker finished and wrote the Result; waiting for the lead to read the review result (wf-02) | 待驗 |
| (term) | (code or file) | (definition; rule ID) | (words to avoid) |
