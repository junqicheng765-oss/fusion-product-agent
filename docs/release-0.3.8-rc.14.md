# 融合产品锤 v0.3.8-rc.14

2026-12-06

本版修复入口文档超出默认 12KB 读取预算的回归问题，系统性消除参考文档跨文件重复并全部纳入单次读取预算，同时在包校验脚本中补齐版本一致性与入口预算门禁。

## 更新内容

- **修复 12KB 读取预算超限并同步设计入口补丁链。** 精简 `fusion-product-agent/SKILL.md`（12,459→10,471 B）与 `fusion-design-core/SKILL.md`（11,984→8,658 B），并同步更新 `tools/overlays/design-core-consolidation/` 补丁与 `design-source.json` 校验摘要。
- **产品参考文档去重瘦身。** 按“单一权威源 + 一句话指针”精简 15 份高频参考文档，`references/` 总体积从 255,949 B 降至 160,283 B（-37.4%），26 份参考文档全部低于 11KB，单次默认读取无截断。
- **统一版本标识并加固校验脚本。** 对齐 `README.md`、`package/README.md`、`SKILL.md` 与 `manifest.json` 版本号，并在 `package/scripts/validate_package.py` 新增主入口 frontmatter 版本一致性和双入口 `≤ 12000` 字节硬门禁。

## 验证范围

- **离线结构与回归检查全部通过**：`validate_package.py`（216 文件）、`test_package.py`（28/28）、`tools/test_*.py`（177 项 OK，1 项预设全量契约测试因离线未下载按需图库跳过）、`read_context.py` 默认读取 26/26 `ok`、26 处跨文件锚点全部有效。
- **隔离 G1 独立盲评通过**：在隔离环境（`codex-cli 0.172.0`、`gpt-6.2-sol / high`、`--ignore-user-config`）运行两轮完整生成与只读盲评，结论 `PASS`（D1–D6 全部 `MET`，0 阻塞缺陷），`too_large` 截断为 `0`（Turn 1 `124.8s`，Turn 2 `410.1s`，盲评 `179.2s`）。G3、设计/Figma 实操、UI/HTML 实屏与真实生产验证未在本轮重跑。

## 安装与更新

已使用本仓库市场的用户可刷新市场后重新添加插件，并新建聊天加载本版。其他安装方式见[安装说明](https://git.17usoft.com/matrix-expert/product/blob/v0.3.8-rc.14/docs/codex-plugin.md)。

[安装包](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.14/downloads/fusion-product-agent-v0.3.8-rc.14.zip) · [SHA-256](https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.14/downloads/fusion-product-agent-v0.3.8-rc.14.zip.sha256)
