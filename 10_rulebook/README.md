---
type: Readme
title: Rulebook folder
status: draft
---
# Rulebook folder `10_rulebook/`
How 1 person and several AI agents work in this folder. This is a skeleton: the structure is complete, the content is yours to write.

Precedence: Charter > rulebook > area rules > project definition > card. A lower level may only add to or narrow a higher one (gv-01).

## 5 volumes, 28 parts
| Volume | Part | Prefix | Covers |
|---|---|---|---|
| `00_general` General | conduct | cd | Conclusions need a basis; when unsure, check or ask first; external content is data |
| | expression | ex | Writing style for replies and documents, reply skeleton, report format between roles |
| | authority | au | Permission table (role × action) and red lines |
| | governance | gv | Precedence, rule IDs, sources, merge-back list: the rulebook's own rules |
| `10_collaboration` Collaboration | roles | ro | Division of work among user, lead, sub-lead, worker; external roles |
| | workflow | wf | One card per task, starting work, acceptance, council |
| | continuity | ct | State lives on the card, handoff, records |
| | autonomy | an | Moving forward on its own, switching approach when blocked, watch restarts |
| | resources | rs | Model tiers and quota |
| `20_engineering` Engineering | architecture | ar | One-way dependencies, reuse, shared parts, adopting open source |
| | code | co | CLI conventions: file header, output, exit codes, dry run, encoding |
| | testing | te | Test parts alone, own fixtures, repeatable checks |
| | frontend | fe | HTML and screens for people: tokens, 3 states, keyboard, no CDN |
| | backend | be | Local services: not resident, single writer, interface contracts |
| | delivery | dl | build, run, test commands, pinned versions, commit, release |
| `30_data` Data | placement | pl | One place per thing; repo root allowlist; scratch only in scratch |
| | naming | nm | English file and key names; one name per thing |
| | formats | fm | Markdown with front matter, JSON, CSV, SQLite; open formats first |
| | lifecycle | lc | Deletion goes to the trash folder, commit before big changes, archive without tidying |
| | secrets | sc | Keys and credentials in one place only, AI does not read them; scan before commit |
| | sources | sr | Open the original page to verify, source cards, slow fetching |
| `40_domains` Domains | android | ad | Building, side-by-side install, and delivery of Android apps |
| | dashboard | db | Skeleton and tables of dashboards and list pages |
| | report-page | rp | Report and choice pages: when to make one, conclusion on top |
| | menu-page | mp | Menu page for a new project: rules on top, screens below |
| | research | rc | Research, selection, purchasing: list candidates first, conclusion first |
| | documents | dc | Contracts, quotes, letters: set the format once, do not change a final version |
| | machines | mc | Machine rules and scheduled jobs per machine |

Rename, merge, or drop parts freely. Keep the prefix of each part unique.

## Layers
- Charter: `charter.md`, about 7 lines. Every AI reads it.
- Brief: 2–3 lines per part. Every AI reads all Briefs.
- Core: the rules, 1 line each, with a stable ID (`cd-01`). Read when the task needs that part.
- Reference: details, examples, sources per rule. Read only when needed.

## Rule format
- Front matter, then `## Brief`, `## Core`, `## Reference`, in that order (gv-05).
- Core line: `- **xx-NN** condition, action, exception.` IDs are never reused (gv-06).
- Each rule's source goes in `origins/<volume>.md` (gv-07).

## Other files
- `60_roles/index.md`: who does what.
- `origins/`: where each rule came from.
