# Changelog

## v2 — supported

- Classifies tasks before selecting workflow weight.
- Adds a direct Small path and a light-contract Medium path.
- Keeps full Gate Records for Large or upgraded work.
- Pairs Positive gates with Negative gates.
- Routes failures to execution, planning, contract repair, evidence collection, pause, or external decision.
- Adds exact Handoff / Resume fields for cross-session recovery.
- Makes external runtimes, hooks, and orchestration optional rather than mandatory.

## Rollback principles

1. Stop new use when a regression affects routing, evidence, or scope safety.
2. Preserve current task evidence and Handoff / Resume records.
3. Pin or restore the last known-good tagged commit in the consuming host.
4. Re-run representative Small, Medium, Large, failure-exit, and resume scenarios before reactivation.
5. Do not silently rewrite active contracts during rollback.

This repository does not perform automatic installation or rollback. Version selection remains an explicit action in the consuming environment.
