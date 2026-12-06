# 融合产品锤 v0.3.8-rc.16

2026-12-06

本版新增 48 项能力速查卡、正式退役历史 3 层 overlay 重放链与最后 2 个历史基准 ZIP、压缩 Figma 入口与 6 份超大设计文档，并补强边界读回与文案叠加规则；离线校验与独立 Codex G1 盲评全部通过。

## 更新内容

- **新增 48 项能力速查卡（`capability-digest.md`）**：新增 [capability-digest.md](../package/skills/fusion-product-agent/references/capability-digest.md)（11,085 B，<= 12,000 B），提炼全部 48 项能力定义、触发信号与原文相对链接，保持 `knowledge/` 下 84 个哈希锁定文件零改动；主线入口及筛查流程改为单次读速查卡完成 48 项筛查、仅对高风险/模糊项回读原文，并在 `validate_package.py` 新增 48 项覆盖与 12 KB 预算硬校验。
- **退役历史 overlay 重放链与最后 2 个基准 ZIP**：`fusion-design-core` 与 `fusion-figma-workflow` 正式转为本仓一手源码维护（保留 [design-source.json](../package/design-source.json) 295 条 `external_resources` 与 [figma-source.json](../package/figma-source.json) 上游出处），包内完整性统一由 `manifest.json` 校验；移除 `tools/overlays/`、7 个历史导入/适配脚本、2 份重放测试及 `downloads/` 下最后 2 个基准包（`v0.3.1`、`v0.3.7-rc.2`），并将非重放契约回归测试迁入 `tools/test_design_core_contracts.py`（`downloads/` 仅保留当前最新版，约 1.2 MB）。
- **入口预算收口与 6 份超大设计文档瘦身（`-72.7%`）**：将 [fusion-figma-workflow/SKILL.md](../package/skills/fusion-figma-workflow/SKILL.md) 从 17,293 B 压缩至 8,820 B 并纳入 `validate_package.py` 12 KB 入口硬校验；对 `fusion-design-core/` 最大的 6 份方法文档（`methods-visual.md`、`methods-close.md`、`methods-style-engine.md`、`workflow-design-methods.md`、`WORKFLOW-REVIEW.md`、`templates.md`）去重精简，7 个文件总体积由 408,269 B 降至 111,587 B。
- **补强边界读回与文案叠加表达规则**：修订 [prd-delivery.md](../package/skills/fusion-product-agent/references/prd-delivery.md) 与 [review-and-handoff.md](../package/skills/fusion-product-agent/references/review-and-handoff.md)，禁止在《检查记录》中仅写 `COPY-xxx` 编号代过（须填入具体参数展开完整句子逐字核对），要求存在附加已知前提时允许“核心状态主句 + 已知事实限定语”叠加表达并额外读回补齐后的组合句，同时规范《检查记录》48 项筛查表为“编号与能力名 + 结论 + 一行依据”。

## 验证范围

- `validate_package.py` 通过（217 文件、4 个可发现 Skill、93 处跨 Skill 逻辑引用、3 个入口与 `capability-digest.md` 均 <= 12,000 B、48 项能力定义与 84 个知识文件全过）。
- `test_package.py` **36/36 全部通过**。
- `tools/test_*.py` **161 项通过**（`skipped=1`，原本依赖外网拉取全目录的离线测试）。
- **Codex G1 隔离两轮实测 + 只读独立盲评（`gpt-6.2-sol / high / --ignore-user-config`）结论 `PASS`**：D1–D6 全部 `MET`，0 阻断缺陷（Turn 1: `198.47s`、Turn 2: `593.85s`、盲评: `107.95s`，`too_large = 0`）。G3、真实 Figma、浏览器/HTML 实屏与真人业务签审未在本轮重跑。

## 安装与更新

已使用本仓库市场的用户可刷新市场后重新添加插件，并新建聊天加载本版。其他安装方式见[安装说明](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.16/docs/codex-plugin.md)。

[安装包](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.16/downloads/fusion-product-agent-v0.3.8-rc.16.zip) · [SHA-256](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.16/downloads/fusion-product-agent-v0.3.8-rc.16.zip.sha256)
