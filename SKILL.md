---
name: stage-gated-workflow
description: Use when a task is medium-or-higher complexity, multi-stage, needs acceptance gates, handoff/resume, reusable deliverables, or risks expanding into unfocused work.
---

# Stage-Gated Workflow

## Overview

Stage-Gated Workflow turns medium-and-larger work into explicit stages with contracts, evidence, review, and recovery points.

Core rule: classify first. Small tasks take the light path and exit. Medium tasks use a light contract. Large tasks use full gates and Handoff / Resume.

This repository publishes v2 as the supported version. See `CHANGELOG.md` for version history and rollback guidance.

## Trigger Policy

Use automatically when task type indicates Stage-Gated work. The user does not need to explicitly name this skill.

Use for:

- Medium-or-higher tasks.
- Multi-stage work, plans, workflows, reusable deliverables, SOPs, templates, dashboards, knowledge assets, or AI workflow assets.
- Work that needs acceptance criteria before execution.
- Work that may pause, resume, cross sessions, or hand off to another agent/tool/person.
- Work where failure needs triage instead of vague "redo" or "continue".

Do not use for:

- Small reversible edits that are easy to inspect.
- Simple Q&A, translation, typo fixes, or light formatting.
- Emergency direct fixes where the user explicitly asks for fastest handling and no high-risk boundary is present.

Hard-stop first for high-risk work involving credentials, system security, browser sessions, global config, cross-project writes, automation runtime, external orchestration scripts/hooks, or cross-model execution. Do not auto-execute those; ask the user for one explicit decision.

## Required Sub-Skills

Load only when the current stage needs them:

- Use `superpowers:writing-plans` when a written implementation plan is needed before editing.
- Use `superpowers:executing-plans` when executing an existing written plan.
- Use `superpowers:test-driven-development` before code behavior changes.
- Use `superpowers:systematic-debugging` when blocked by an error or failed verification.
- Use `superpowers:verification-before-completion` before claiming a stage or task is complete.
- Use `superpowers:writing-skills` when creating, editing, verifying, or publishing skills.

## Classify First

Before deciding process weight, ask:

1. Can a mistake be undone in one step?
2. Could it spend irreversible money/time or affect others?
3. Can we say what counts as done right now?

| Level | Meaning | Route |
|---|---|---|
| Small | Reversible, low impact, easy to inspect | Do it directly, verify visibly, summarize in one sentence |
| Medium | Some impact, needs acceptance, usually one session | Write a light contract, execute, self-check, review |
| Large | High impact, hard to verify, multi-stage, cross-session, or reusable system work | Plan stages, run gates, write Gate Records and Handoff / Resume |

If it cannot be classified cleanly, write the blocker and escalate to external decision.

## Medium Path

Use one light-contract loop:

1. Write the target-state sentence.
2. Write 1-2 likely failure scenes.
3. Write a light contract.
4. Execute only that contract.
5. Self-check against the contract.
6. Review whether execution passes the contract.
7. Exit only when the contract passes and no external decision is pending.

Medium tasks usually do not need a separate planning stage. Upgrade to large if the target cannot be split, the contract cannot be made observable, scope expands, or the task crosses sessions.

Medium light-contract output should cover input, action, check, correction, and closeout. Do not write full Gate Records just because this skill triggered.

## Large Path

Use full Stage Gate:

1. Write the target-level contract, hard constraints, and non-goals.
2. Split the work into small stages.
3. Review plan vs target before execution.
4. Start each stage with a light contract.
5. Execute the current stage only.
6. Review execution vs contract.
7. Write a Gate Record.
8. Write Handoff / Resume when pausing, changing sessions, handing off, or continuing across stages.

Large tasks cannot be marked `completed` from chat memory alone. They need stage evidence and, when applicable, Handoff / Resume.

## Contract Fields

Every medium task and every large-stage start needs these four fields:

| Field | Question |
|---|---|
| Failure scene | What would make this step fail? |
| Positive gate | What visible result proves it passes? |
| Negative gate | What still fails even if it looks partially done? |
| Failure exit | If it fails, does it go back to execution, planning, pause, or external decision? |

Positive and negative gates must be paired and observable. "Looks better", "basically complete", and "continue improving" are not contracts.

## Role Mapping

| Role | Responsible for | Not responsible for |
|---|---|---|
| A Planning | Split goals, sequence work, expose plan drift | Changing the user's goal, expanding scope, making user decisions |
| B Execution | Build only the current contract, self-check, submit evidence | Doing contract-external work or pretending incomplete work passes |
| C Review | Draft observable contracts, review plan vs target and execution vs contract | Praise, vague approval, final user acceptance |

The user is an external decision boundary, not a fourth agent. Goal changes, publication scope, cross-project writes, runtime risk, and final acceptance must go to the user.

## Failure Triage

Do not turn every failure into "redo all".

| Failure type | Destination |
|---|---|
| Execution did not meet contract | Back to B execution |
| Plan drifted from target | Back to A planning |
| Contract is unclear or not observable | Pause and fix the contract |
| Evidence is insufficient | Add evidence; do not pass |
| Same slot keeps failing | Pause and mark local loop |
| Goal, scope, high risk, or final acceptance needs judgment | External decision |
| Practice proves direction wrong | Stop and revisit target/method |

Failure records must say what is preserved, what is redone, where it goes next, and what evidence will be used for re-review.

## Handoff / Resume

Write Handoff / Resume when a task pauses, crosses sessions, hands off, or involves multi-file / multi-stage long-running work.

Minimum fields:

- Current goal.
- Current stage.
- Current status: `draft`, `ready`, `running`, `reviewing`, `passed`, `failed`, `paused`, `cancelled`, or `completed`.
- Current active contract.
- Completed facts.
- Incomplete work.
- Blocker.
- External decision item.
- First resume step.
- Key files or locations.
- Do not do.

Resume rule: read the Handoff / Resume first, confirm the current stage and forbidden scope, then do the first resume step. Do not restart, rewrite passed work, or expand because adjacent files are visible.

The "do not do" list must cover: do not rewrite completed work, do not touch unauthorized directories, do not announce publication, and do not fill in other package conclusions unless explicitly authorized.

## Gate Record

Use this compact record after a large stage or when a medium task upgrades:

```markdown
### Stage N: <name>

- Stage status: draft / ready / running / reviewing / passed / failed / paused / cancelled / completed
- Current target:
- Boundary:
- Non-goals:
- Output:
- Failure scene:
- Positive gate:
- Negative gate:
- Completion evidence:
- Execution vs contract:
- Plan vs target:
- Failure exit:
- B self-check:
- C review:
- Delivery check:
- Test check:
- External decision:
- Decision: pass / fail / paused / needs external decision
- Next stage:
```

`passed` is not `completed`. A passed stage only means that stage passed.

## Completion Rule

Before claiming completion, collect fresh evidence for the task level:

| Level | Minimum evidence |
|---|---|
| Small | Result is visible and scope did not expand |
| Medium | Light contract passes, self-check and review point to the output |
| Large | Gate Records exist, required Handoff / Resume exists, and no failed or external-decision state is hanging |

For skills, templates, workflows, and reusable assets, also verify:

- Use and non-use cases are clear.
- Inputs, outputs, completion judgment, and stop conditions are clear.
- Small tasks can bypass heavy process.
- Medium tasks can finish through light contract.
- Large tasks can pause/resume.
- Failure exits are executable.
- The user is not modeled as an agent.
- Runtime/tooling such as Ruflo, hooks, scripts, or external orchestration is not made mandatory unless explicitly approved.

## Common Mistakes

| Mistake | Correction |
|---|---|
| Dragging tiny tasks into full gates | Classify first; small tasks exit through the light path |
| Writing a contract after execution | Define the contract before doing the stage |
| Saying "continue" as the next step | Name the exact next action |
| Passing without evidence | Keep status `reviewing`, `failed`, or `paused` until evidence exists |
| Treating the user as an agent | Put user-dependent choices under external decision |
| Using v2 to auto-run high-risk tooling | Pause and ask before runtime, hooks, credentials, global config, or cross-project writes |
