# Handoff / Resume Template

Use this record when work pauses, crosses sessions, changes executor, waits for a decision, or continues across multiple stages. It preserves the active contract and restart point; it does not decide whether a stage passes.

```markdown
### Handoff / Resume Record

- Record type: handoff / resume / pause / failed-handoff
- Task name: <name>
- Current goal: <final target state>
- Current stage: <stage number and name>
- Current status: draft / ready / running / reviewing / passed / failed / paused / cancelled / completed
- Active contract: <Gate Record, light contract, version, or “none” with reason>
- Completed facts: <inspectable work and evidence already finished>
- Incomplete work: <specific remaining actions>
- Blocker: none / external decision / insufficient evidence / unclear contract / goal change / tool failure / scope conflict
- External decision: <none, or one explicit decision item>
- First resume step: <one action to perform immediately after reading this record>
- Read before resume: <essential files, records, and outputs>
- Key files or locations: <repository-relative paths or other stable handles>
- Do not do: <completed work not to rewrite, unauthorized areas not to touch, and scope not to expand>
```

Resume instruction:

```markdown
Read `<handoff record>` and `<active contract>` first. Resume only from
`<current stage>`. The first action is `<first resume step>`. Do not modify
`<forbidden scope>` or rewrite completed work.
```

Rules:

- Current stage must answer “where exactly did the work stop?”
- Active contract must answer “what decides whether this stage passes?”
- Completed facts must point to evidence, not memory.
- First resume step must be an action, not “keep improving” or “continue”.
- Do not do must cover completed work, unauthorized directories, publication claims, and adjacent scope where relevant.
- When an external decision is pending, status cannot be `passed` or `completed`.
