---
type: Rule
title: Testing
volume: engineering
status: draft
verified: {by: none, at: none}
---
# Testing

## Brief
(2–3 lines: what this part governs.)

## Core
- **te-01** Components are testable on their own: paths are passed in as parameters; the test builds its own scratch folder.
- **te-02** Fixtures are only those the test builds itself; no real cards, real data, real credentials, or the real user settings folder.
- **te-04** Tests leave no cache at the repo root; pytest runs with `-p no:cacheprovider`.
- **te-05** (Your rule: condition, action, exception.)

## Reference
### te-01
(Details, examples, and the source of this rule.)

### te-02
(Details, examples, and the source of this rule.)

### te-04
(Details, examples, and the source of this rule.)
