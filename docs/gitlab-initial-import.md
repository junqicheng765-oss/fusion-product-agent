# 内网仓库首次初始化

日期：2026-11-13（Asia/Shanghai）。

## 来源与目标

- 目标仓库：https://git.17usoft.com/matrix-expert/product
- 初始分支：`main`，以独立根提交初始化，不导入 GitHub 的 Git 历史。
- 来源仓库：https://github.com/junqicheng765-oss/fusion-product-agent
- 来源版本：`v0.3.6-rc.15`，GitHub Release 已正式发布并标为 Latest，版本号保留 rc.15。
- 来源主分支及版本标签指向提交：`86a756caff3336a7beaac571f0ce0651ab5d41b1`。
- 本次完整导入来源提交的 778 个文件；调整根 README、CHANGELOG、插件安装说明，新增本记录。其余文件及 `package/` 保持来源内容一致。

## 包完整性

- 插件版本：`0.3.6-rc.15`。
- 冻结包：679 个文件，包含 5 项 Skill 和完整设计资源。
- ZIP：`downloads/fusion-product-agent-v0.3.6-rc.15.zip`。
- SHA-256：`ca1d810c30f1852d8818dea80bb71142e67125d7d867ab3fcd2d3da27591968b`。
- 包内构建日期、“本地候选”“未发布”等字样保留冻结时元数据，不代表当前 Release 发布状态。

## 验证

本次提交前执行包结构与清单校验、97 项仓库回归和 24 项安装/交付检查，并逐文件比较来源与本仓库包内容、核对安装包 SHA-256。提交推送后回读远端分支及代码树。

离线检查不代替模型或 Figma 实际验收。完整 Figma、多轮生成稳定性及整包正式评估未在本次执行；既有定向复评的证据缺口继续保留，详见 [rc.15 修复说明](rc15-evaluation-fixes.md)。

本次仅初始化新仓库；维护者本机插件、GitHub 代码及其他 GitLab 仓库另行管理。来源的许可与权利说明继续适用，不新增未经确认的统一开放许可。
