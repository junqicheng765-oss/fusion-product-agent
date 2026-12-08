# 融合产品锤 v0.3.8-rc.15

2026-12-06

本版扩展交付检查脚本的确定性静态门禁，并清理仓库主分支冗余历史分发包以缩减克隆与工作区体积。

## 更新内容

- **扩展 `check_delivery.py` 确定性硬校验（向后兼容）。** 在保持既有 `schema_version: 1` 最小清单兼容的基础上，新增三项可选静态门禁：
  1. 两段式 PRD 门禁：`kind == "prd"` 为 `done` 时要求具备 `proposal_confirmed: true` 或合法 `proposal_decision_evidence`，且关联 `proposal` 不得处于未确认或未完成状态；
  2. `COPY-*` 基线覆盖与孤儿检测：核对 `prd`/`demo`/`design`/`handoff` 等产物中的 `COPY-*` 引用均出自 `copy_baseline`，并在 `require_all_used: true` 时拦截未使用文案条目；
  3. 正式 Demo 演示词扫描：拦截 `kind == "demo"` 中的演示说明与占位词（如“本Demo展示”“仅供演示”“Lorem ipsum”等）。
  同步更新 [delivery.example.json](../package/skills/fusion-product-agent/assets/delivery.example.json) 与 `package/scripts/test_package.py` 回归测试（28 → 36 项）。
- **清理仓库主分支历史分发包。** 移除 `HEAD` 中 26 个过期历史 ZIP（共 52 个文件，历史版本仍完整保留在 Git 标签与提交历史中，未重写历史），仅保留测试基准包（`v0.3.1`、`v0.3.7-rc.2`）与最新分发包，新增 [downloads/README.md](../downloads/README.md) 并更新 `README.md` 历史链接至对应标签直链。

## 验证范围

- `validate_package.py` 通过（216 文件、109 处跨 Skill 逻辑引用、版本及 12KB 预算门禁全过）。
- `test_package.py` **36/36 全部通过**（含原 28 项及新增 8 项交付门禁单测）。
- `tools/test_*.py` **177 项通过**（`skipped=1`），基准包重放测试全绿。
- 上述新增检查仍为离线脚本与合成夹具验证；真实模型行为盲评沿用 `v0.3.8-rc.14` 的 G1 PASS 记录，本轮未重跑新模型会话。

## 安装与更新

已使用本仓库市场的用户可刷新市场后重新添加插件，并新建聊天加载本版。其他安装方式见[安装说明](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.15/docs/codex-plugin.md)。

[安装包](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.15/downloads/fusion-product-agent-v0.3.8-rc.15.zip) · [SHA-256](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.15/downloads/fusion-product-agent-v0.3.8-rc.15.zip.sha256)
