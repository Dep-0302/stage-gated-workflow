# Contributing / 参与贡献

Contributions are welcome when they make routing, acceptance, failure recovery, or handoff behavior clearer without forcing heavy process onto small tasks.

欢迎提交能让任务路由、验收、失败恢复或交接更清楚的改进，但不要让小任务被迫走完整 Gate。

## Before opening a pull request

1. Keep changes host-neutral unless the change is explicitly documented as an adapter.
2. Do not add credentials, private task inputs, local machine paths, run logs, browser-session data, or internal project records.
3. Preserve the explicit Small, Medium, and Large routes.
4. Preserve external-decision stops for goal, scope, publication, high-risk, and final-acceptance choices.
5. Run:

```bash
python3 -m unittest discover -s tests -v
```

Explain the failure scene your change addresses, the Positive gate, the Negative gate, and the evidence used to validate the change.

提交 PR 前，请确认没有加入凭据、私人任务输入、本机绝对路径、运行日志、浏览器会话或内部项目记录，并附上失败场景、正面门槛、反面封堵和验证证据。
