---
type: Rule
title: Architecture
volume: engineering
status: draft
verified: {by: none, at: none}
---
# Architecture

## Brief
(2–3 lines: what this part governs.)

## Core
- **ar-01** Code has 3 kinds: skill (a folder with `SKILL.md`), CLI tool (has a command entry), component (loaded by other code).
- **ar-02** Only code used by 2 or more projects or areas goes in the shared tools folder; code used by only 1 skill goes in that skill's folder.
- **ar-03** 1 purpose has only 1 skill or tool; subcommands are not split out; if too large, split files, not skills.
- **ar-04** (Your rule: condition, action, exception.)

## Reference
### ar-01
(Details, examples, and the source of this rule.)

### ar-02
(Details, examples, and the source of this rule.)

### ar-03
(Details, examples, and the source of this rule.)
