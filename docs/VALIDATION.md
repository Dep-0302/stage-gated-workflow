# Validation Summary

## What has been validated

Stage-Gated Workflow v2 was promoted from an isolated candidate after structured scenario tests, an A/B comparison, real multi-stage tasks, pause/resume checks, and post-release observation. The evidence supports these claims:

- Small work can bypass the full Gate process.
- Medium work can close through a light contract.
- Large work can be split into inspectable stages.
- Positive and negative gates can prevent “partially done” work from passing.
- Failure exits distinguish execution failure, plan drift, unclear contracts, insufficient evidence, and external decisions.
- Handoff / Resume records preserve the active contract, completed facts, forbidden scope, and first restart action.
- Runtime tooling is optional; the workflow remains useful as a documentation and reasoning method.

## Public-package checks

`tests/test_package.py` verifies:

- required open-source files are present;
- `SKILL.md` has the supported name and core routes;
- the README contains Chinese, English, French, and Japanese summaries;
- both templates retain their minimum observable fields;
- the public package does not contain known local absolute paths, candidate-only notices, private-key markers, or common GitHub token patterns.

Run:

```bash
python3 -m unittest discover -s tests -v
```

## Evidence boundary

This repository publishes a clean, reviewable distribution. It intentionally excludes local task inputs, private run records, machine paths, internal candidate ledgers, and raw historical evidence. The summary above describes the validated behavior without turning internal project material into public data.

## What validation does not mean

- It does not prove every host will discover or invoke the skill automatically.
- It does not authorize credentials, security changes, browser-session access, global configuration changes, cross-project writes, or external automation.
- It does not make every task “large”; over-processing small work is a failure mode.
- It does not replace user acceptance where the goal, scope, risk, publication, or final decision belongs to the user.
