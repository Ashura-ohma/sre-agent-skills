# SRE Agent Skills · 面向真实运维的 AI 技能库

不追求技能数量，追求更准确的判断、可复核的证据和更小的变更风险。

[English](README.md) · [设计与致谢](DESIGN.md)

- incident-triage：故障定位与影响分析
- kubernetes-diagnosis：K8s 工作负载诊断
- observability-design：监控、SLO 和告警设计
- change-review：上线与回滚方案审查
- cost-review：云成本分析
- runbook：知识库和运维手册
- postmortem：故障复盘
- weekly-plan：每周 SRE 工作规划

安装：检查源码，将 `skills/` 下对应的完整 `sre-*` 目录复制到 AI 客户端的 Skills 目录。Codex 常见位置为 `~/.codex/skills`，Claude Code 常见位置为 `~/.claude/skills`。

示例：使用 sre-observability-design，结合我提供的脱敏指标，为服务设计一套低噪音告警规则，说明无数据和低流量时的行为。

技能不等于权限控制。生产变更需要独立授权和真实环境的访问控制。本项目仅提供分析、方案和验证指导，不自动修改生产系统。

v0.1.0 预览版：提供静态结构测试和待执行模型评测案例。不声称已通过真实生产环境测试。
