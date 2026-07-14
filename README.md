# Stage-Gated Workflow v2

**A lightweight-to-rigorous control layer for AI-assisted work.**

[中文](#中文) · [English](#english) · [Français](#français) · [日本語](#日本語) · [Installation](#installation) · [Files](#repository-map)

Stage-Gated Workflow (SGW) classifies work before choosing process weight: Small tasks stay fast, Medium tasks use a light acceptance contract, and Large tasks use explicit gates, evidence, failure exits, and Handoff / Resume records.

It can complement multi-model systems—including workflows designed to maximize Antigravity's value—by making resource allocation, review, and completion evidence explicit. The workflow does not require Antigravity, Ruflo, hooks, or any external runtime.

## 中文

Stage-Gated Workflow v2 是一套面向 AI 协作任务的阶段门工作流。它先判断任务是小档、中档还是大档，再决定流程重量：小事直接做并验证，中档使用轻合同，大档使用阶段、Gate、证据、失败出口与 Handoff / Resume（交接 / 恢复）。

项目目的不是增加流程，而是让复杂任务更准确、更可复核、更容易暂停和续跑。它可以作为多模型协作系统的控制层，帮助最大化发挥 Antigravity 等高价值模型的价值：把不同工作分配给合适资源，通过交叉审查与独立验收提高整体准确性，并在不牺牲准确性的前提下减少无效调用和额度消耗。

适合多阶段、可复用、需要验收、可能跨会话或容易失控扩张的任务；不适合把错别字、简单问答或可一步撤销的小修改拖进完整 Gate。

## English

Stage-Gated Workflow v2 is a control method for AI-assisted work. It classifies each task before selecting process weight: Small tasks stay direct, Medium tasks use a light acceptance contract, and Large tasks use stages, gates, evidence, failure exits, and Handoff / Resume records.

Its purpose is not to add ceremony. It improves accuracy, auditability, and recovery for complex work. As a control layer for multi-model systems, it can help maximize the value of Antigravity and other high-value models: route work to suitable resources, raise overall accuracy through cross-review and independent acceptance, and reduce wasted quota without trading away accuracy.

Use it for multi-stage, reusable, acceptance-sensitive, cross-session, or scope-expansion-prone work. Small tasks should bypass the heavy path.

## Français

Stage-Gated Workflow v2 est une méthode de pilotage pour le travail assisté par IA. Elle classe d’abord chaque tâche : les petites tâches restent directes, les tâches moyennes utilisent un contrat d’acceptation léger, et les grandes tâches utilisent des étapes, des portes de validation, des preuves, des sorties d’échec et des fiches Handoff / Resume.

Son objectif n’est pas d’ajouter de la bureaucratie, mais d’améliorer la précision, la vérifiabilité et la reprise des travaux complexes. Comme couche de contrôle d’un système multimodèle, elle aide à maximiser la valeur d’Antigravity et d’autres modèles à forte valeur : affectation des ressources adaptées, revue croisée, validation indépendante et réduction des quotas gaspillés sans sacrifier la précision.

Elle convient aux travaux multi-étapes, réutilisables, sensibles à la validation ou répartis sur plusieurs sessions. Les petites tâches doivent éviter le parcours lourd.

## 日本語

Stage-Gated Workflow v2 は、AI 支援作業を管理するための方法です。最初にタスクを分類し、小規模タスクは直接処理、中規模タスクは軽量な受け入れ契約、大規模タスクは段階、ゲート、証拠、失敗時の戻り先、Handoff / Resume 記録を使います。

目的は手続きを増やすことではなく、複雑な作業の正確性、検証可能性、再開性を高めることです。マルチモデル環境の制御層として、Antigravity など高価値モデルの価値を最大化できます。適切なリソース配分、相互レビュー、独立した受け入れ確認によって全体の精度を高め、精度を犠牲にせず無駄な利用枠消費を抑えます。

複数段階、再利用、受け入れ確認、セッションをまたぐ作業、または範囲拡大の危険がある作業に適しています。小規模タスクに重いゲートを強制しません。

## Core routes

| Task level | Route | Minimum completion evidence |
|---|---|---|
| Small | Execute directly, inspect, close | Visible result and unchanged scope |
| Medium | Light contract → execute → self-check → review | Positive/negative gates pass |
| Large | Plan → stage contract → execute → review → Gate Record → handoff when needed | Gate records, fresh evidence, no unresolved failure or decision |

High-risk actions involving credentials, system security, browser sessions, global configuration, cross-project writes, or external automation must stop for an explicit external decision.

## Installation

Clone the repository:

```bash
git clone https://github.com/Dep-0302/stage-gated-workflow.git
```

To use it as an agent skill, place this repository (or at minimum `SKILL.md` with its templates) in the skill directory supported by your host. Skill locations and discovery commands differ across Codex, Claude, Hermes, WorkBuddy, and other hosts; consult the host's documentation. Public source availability does not automatically install or activate the skill.

## Repository map

| Path | Purpose |
|---|---|
| `SKILL.md` | Supported v2 behavior and routing contract |
| `templates/gate-record.md` | Full-stage acceptance and failure-routing record |
| `templates/handoff-resume.md` | Pause, handoff, and exact resume point |
| `docs/VALIDATION.md` | Validation scope and evidence summary |
| `CHANGELOG.md` | Supported version and rollback principles |
| `tests/test_package.py` | Public-package structure and leakage checks |

## Validation

Run the repository checks with Python 3:

```bash
python3 -m unittest discover -s tests -v
```

The tests verify the public file set, skill routes, required template fields, four-language documentation, and absence of known local-path, candidate-only, private-key, and GitHub-token patterns. See [`docs/VALIDATION.md`](docs/VALIDATION.md) for the broader evidence boundary.

## License

MIT. See [`LICENSE`](LICENSE).
