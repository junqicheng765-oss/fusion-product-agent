# 融合产品锤 v0.3.8-rc.12

2026-11-26

本版修复产品规则归类和共用文案中事实被丢失或错误补全的问题，让详细规格、可见文字与验收保持一致。

## 更新内容

- **保留已有事实与缺口。** 当前事实、已确认后续安排和尚未核实分别表达；承诺不算完成，未知不等于否定。只补齐一项，不清除其他缺口或重问已知项。
- **历史说明有据才写。** 相同结果可能来自不同路径，不能把一个样例的承诺、补齐、原因或责任写成所有路径的共同事实。共用文案按有、无相应前提具体读回。
- **从原始输入核对交付。** 关键规则单一维护，关联可观察的验收；沿输入、规则、文字、下一动作与验收检查，再从接力角色的实际查找任务核对入口。
- **延续既有交付流程。** 保留方案先审阅、有效确认后生成独立详细PRD；检查记录独立维护，不新增审批轮次或为状态组合另造一整套规则。已有宿主交付约定兼容说明保留。

## 验证结论

独立产品文档专项 **PASS**：原失败的会议准备卡与异业务物流交接代表回归，各完成一次真实的方案→脚本确认→详细PRD，两案六维必须项全部达到，无超时、无重试、无阻断。独立只读模型评审和协调者语义复核分别留证；脚本确认不是真人签审。

本次结论限产品文档修复及代表回归。Matrix原生交付归其项目单独验证；真实Figma/UI、已安装插件、工程实现和业务效果不在本次通过范围。详情见[测评摘要](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.12/docs/verification-0.3.8-rc.12/independent-evaluation.md)及[机器判定](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.12/docs/verification-0.3.8-rc.12/decision.json)。

版本号调整后的203份技能文件与受测快照逐字节一致；仅插件版本元数据、构建日期和相应清单摘要变化。包结构、28项离线检查及4项引用测试通过。[打包等价证据](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.12/docs/verification-0.3.8-rc.12/release-equivalence.json)。

## 安装与更新

需要公司GitLab仓库读取权限。已使用本仓库市场的用户可执行：

```sh
codex plugin marketplace upgrade fusion-product-agent
codex plugin add fusion-product-agent@fusion-product-agent
```

更新后新建聊天加载。其他来源或固定版本安装见[安装说明](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.12/docs/codex-plugin.md)。发布到GitLab与维护者本机安装分别处理，本次没有修改本机插件。

[安装包](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.12/downloads/fusion-product-agent-v0.3.8-rc.12.zip) · [SHA-256](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.12/downloads/fusion-product-agent-v0.3.8-rc.12.zip.sha256)

固定发布包SHA-256：`4e57c41ad6ff24878fdae64255ac1ba684568f05e0deb619aaaca99762dc133a`。
