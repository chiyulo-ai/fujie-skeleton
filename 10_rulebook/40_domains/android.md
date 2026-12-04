---
type: Rule
title: Android
volume: domains
status: draft
verified: {by: none, at: none}
---
# Android

## Brief
(2–3 lines: what this part governs.)

## Core
- **ad-01** Delivered APKs use release builds: R8 and shrinkResources on, debuggable off.
- **ad-03** Gradle runs only in all-ASCII paths; if the project path has non-ASCII characters, mirror or `subst` it to an ASCII path before building.
- **ad-04** Ask the user before taking a drive letter with `subst`; release it with `subst /d` right after the build.
- **ad-05** (Your rule: condition, action, exception.)

## Reference
### ad-01
(Details, examples, and the source of this rule.)

### ad-03
(Details, examples, and the source of this rule.)

### ad-04
(Details, examples, and the source of this rule.)
