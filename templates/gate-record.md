# Gate Record Template

Use this record after a large stage, or when a medium task grows beyond a light contract. A Gate Record is an acceptance boundary, not a progress diary.

```markdown
### Stage N: <stage name>

- Stage status: draft / ready / running / reviewing / passed / failed / paused / cancelled / completed
- Current target: <visible result this stage must produce>
- Boundary: <what this stage may change>
- Non-goals: <what this stage must not change>
- Output: <file, page, template, record, or other inspectable artifact>
- Failure scene: <the most likely unacceptable outcome>

#### Gate contract

- Positive gate: <observable yes/no evidence that proves the stage passes>
- Negative gate: <condition that prevents a pass even when partial work exists>
- Completion evidence: <paths, commands, test output, or visible result a reviewer can inspect>

#### Review seams

- Execution vs contract: pass / fail / not applicable; <did the output satisfy the active contract?>
- Plan vs target: pass / fail / not applicable; <did the plan preserve the requested target?>

#### Failure exit

- Exit destination: execution / planning / pause / external decision
- Reason: <why this destination is correct>
- Preserved work: <what remains valid and must not be redone>
- Next executable action: <one concrete correction, check, or decision>

#### Review record

- B self-check: <evidence-based self-check>
- C review: <pass/fail decision and reason>
- Delivery check: <findable, reusable, handoff-ready, maintainable?>
- Test check: <fresh verification appropriate to the task level>

#### External decision

- Decision item: none / contract activation / scope change / high risk / final acceptance
- Question for the user: <one explicit decision, or none>
- Forbidden before decision: <actions that must not continue>

#### Gate result

- Decision: pass / fail / paused / needs external decision
- Next stage: <one concrete action; never write only “continue”>
```

Rules:

- Pair every Positive gate with a Negative gate.
- Evidence must be inspectable by someone who was not present in the chat.
- A failure exit must name the destination, preserved work, and next action.
- `passed` means this stage passed; it does not mean the full task is `completed`.
- Goal, scope, publication, high-risk, and final-acceptance choices belong under External decision.
