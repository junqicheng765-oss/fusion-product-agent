# 融合产品锤 · Fusion Product Agent

公司内网维护仓库：[matrix-expert/product](https://git.17usoft.com/matrix-expert/product)。2026-11-13 首次初始化，采用 GitHub 已正式发布的 `v0.3.6-rc.15`，来源提交 `86a756caff3336a7beaac571f0ce0651ab5d41b1`。完整源码、资源和安装包保持来源版本一致；本次仅调整仓库入口及交付说明。详见[首次初始化记录](docs/gitlab-initial-import.md)。

**Demo统一定义**：[正式产品的本地前端交付](package/skills/fusion-product-agent/references/formal-design-delivery.md)，约定范围内的界面、交互、文案与目标生产规格一致；本地数据/受控返回只替代服务接入，不能以Demo名义降低体验标准。

**v0.3.6-rc.15 · 2026-11-10（已正式发布，版本号保留 rc.15）**

在 rc.14 上修正共用动作与局部权限例外的收敛方法，补充跨文档历史返回的上下文、焦点及实际键盘复核；保留既有文案、请求判定、状态映射和专业设计能力。范围及验证边界见[修复说明](docs/rc15-evaluation-fixes.md)。[GitHub 正式发布](https://github.com/junqicheng765-oss/fusion-product-agent/releases/tag/v0.3.6-rc.15)提供固定安装包及校验文件；正式发布状态不代表全量质量验收已通过。

本次 GitHub 交付沿用已冻结并用于定向复评的 rc.15 包，679 个文件逐项一致。包内“本地候选”“未提交/发布”等说明是冻结时状态；当前分发状态以仓库根说明、版本记录及 Release 为准。本次发布未更新维护者本机插件。

帮助有业务想法、但缺乏产品与领域知识的使用者，完成领域研究、产品规则、范围、专业设计、可操作体验及上下游交接。支持产品领域能力校验；首期可在Codex下运行，也可由具备文件读取能力的Agent按入口使用。

本版明确产品主线先于设计：只有一句想法时，先给候选方向和推荐，通过必要问答校准目标与核心范围；依据足够或已有明确委托后再进入方案、设计和制作。设计是产品锤中的专业环节，采用设计同事的方法与QA0，保留Figma执行工作流及Dev Mode / MCP还原。已有充分需求或局部任务直接复用，不逐步审批。

本候选包含[独立文案编写与审查](package/skills/fusion-product-agent/references/product-copy.md)及[界面文案基线模板](package/skills/fusion-product-agent/assets/interface-copy.md)，继续保留既有 Figma 资产复用、异常分层、原生 Question 和技术交接规则。本轮未执行完整模型评测或实际 Figma 操作，不以离线检查代替运行效果。

## 安装使用

```sh
codex plugin marketplace add git@git.17usoft.com:matrix-expert/product.git --ref main
codex plugin add fusion-product-agent@fusion-product-agent
```

安装后新建聊天，选择“融合产品锤”或输入：

> 使用 $fusion-product-agent。请理解我的想法与业务目标，主动研究领域需求和边界，按本次范围完成方案、设计与交接。

已有本仓库来源安装，可先执行`codex plugin marketplace upgrade fusion-product-agent`，再执行上面的`codex plugin add`更新插件。同名市场若仍指向 GitHub 或本地目录，升级不会自动切换至本仓库；切换来源见[插件说明](docs/codex-plugin.md)。访问需要公司 GitLab 仓库权限及 SSH 配置。当前运行中的旧会话不保证热加载；菜单没有刷新时重新打开Codex。

产品过程持续展示位置：每次成果/修订/提问首行显示产品第几/6阶段；进入设计时附设计第几/4步、当前状态，结尾说明下一动作。首次展示路线和本次终点，已有输入复用、确认仅限关键决定。详见[流程位置展示](package/skills/fusion-product-agent/references/progress-navigation.md)。

独立插件名与市场仍为`fusion-product-agent`，可与JQ正式版、设计试用版并存。安装本包不需要同时安装原来的三套产品锤子。

[PR #1 合并范围与验证说明](docs/pr1-merge-notes.md)

## 完整能力包与工作方式

- 当前版本：[v0.3.6-rc.15 完整包](downloads/fusion-product-agent-v0.3.6-rc.15.zip) · [SHA-256](downloads/fusion-product-agent-v0.3.6-rc.15.zip.sha256)
- 历史快照：[v0.3.6-rc.7 候选完整包](downloads/fusion-product-agent-v0.3.6-rc.7.zip) · [SHA-256](downloads/fusion-product-agent-v0.3.6-rc.7.zip.sha256)（不含本次整合增量）
- [详细使用、五项Skill与项目级Skill/Subagent安装](package/README.md)
- [rc.11归回与验证记录](docs/rc11-integration.md)
- [完整工作流程](docs/workflow.md)
- [产品主入口](package/skills/fusion-product-agent/SKILL.md) · [设计专家入口](package/skills/fusion-design-core/SKILL.md) · [Figma执行入口](package/skills/fusion-figma-workflow/SKILL.md)
- [设计替换范围及固定来源](package/SOURCE-MAP.md) · [版本记录](CHANGELOG.md)
- [检查结果与能力边界](package/VALIDATION.md)

设计环节：有效产品输入 → 设计专家判断切入点 → 研究/流程/交互 → 文案编写与审查（独立交付文案基线）→ 风格确认 → 组件与素材制作 → QA0及实际验证 → 产品核对业务与版本 → 下游交接。存量延展、已有稿还原和从0到1按设计专家规则分流。

完整主线：想法与业务目标 → 产品目标/范围校准 → 领域需求、边界及方案 → 设计与体验 → PRD、验收与上下游交接。上面的设计流程只在有效产品输入支持的范围内启动；直接调用设计或Figma模块也要核对[产品启动条件](package/skills/fusion-product-agent/references/product-start.md)。

已有本产品Figma主稿或已选Figma时，先在指定Figma完成设计：旧页Computer Use精修，新整页按需Figma Agent生成后精修，再由Dev Mode / MCP还原Demo。明确选择本地代码时才走本地组件路线；HTML转Figma为实际可用且显式选择的可选分支。

包内包含设计主模块、UI/UX Pro Max、Impeccable、Figma执行工作流及完整资源。方法和资源不附带Figma、素材、生图或浏览器账号与权限，需检查宿主实际能力和授权。

## 验证

```sh
python3 package/scripts/validate_package.py
python3 package/scripts/test_package.py
```

当前源码已通过结构、来源摘要与121项离线安装/交付、导入适配、图库、风格及视觉检查回归；历史rc.7快照对应38项。v0.3.4的流程试用反馈不能代表本候选已验证。本候选尚需新会话检查文案前置、设计直接使用及修改回流，不以离线检查代替真实Figma或模型行为验证。

来源的许可与权利说明继续适用；本包不添加未经确认的统一开放许可。历史[0.2.0 ZIP](downloads/fusion-product-agent-v0.2.0.zip)保留供回查，与本版内容不同。

本轮冲突逐项处理及能力保留说明见[本地整合说明](docs/local-integration-notes.md)。
