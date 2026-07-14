# Security Policy / 安全策略

## Reporting a vulnerability

Do not open a public issue for a vulnerability that could expose credentials, private task data, local paths, browser sessions, or unsafe automation behavior. Use GitHub's **Security → Report a vulnerability** flow for this repository.

请不要用公开 Issue 报告可能暴露凭据、私人任务数据、本机路径、浏览器会话或危险自动化行为的漏洞。请使用本仓库 GitHub **Security → Report a vulnerability** 私密入口。

Include the affected file or workflow, reproduction conditions, visible impact, and the smallest safe remediation you can suggest. Do not include live secrets or other people's data.

## Supported version

Security fixes target the current v2 line. Older copies should be upgraded or pinned only as a temporary rollback while the issue is investigated.

## Scope boundary

This repository is a workflow skill and template package. It does not require credential access, system-security changes, browser-session control, global configuration writes, cross-project writes, hooks, or external orchestration. Any adapter that adds those capabilities must document and obtain its own authorization boundary.
