# v0.3.8-rc.16 · 能力速查卡、设计层瘦身、overlay 退役与读回加固

2026-12-06。新增 48 项[能力速查卡](skills/fusion-product-agent/references/capability-digest.md)实现单次读筛查（不改 `knowledge/` 原文），正式退役历史 overlay 重放链转为本仓一手源码，将 `fusion-figma-workflow/SKILL.md` 压进 12KB 默认预算并精简 6 份超大设计方法文档（`-72.7%`），同时补强《检查记录》展开完整 `COPY` 句子读回与“主句+已知事实限定语”叠加表达。

# v0.3.8-rc.15 · 交付脚本硬校验与分发包瘦身

2026-12-06。扩展 `check_delivery.py` 的确定性静态门禁，向后兼容既有最小清单，新增两段式 PRD 确认门禁（`proposal` 未确认禁报 `prd` 完成）、`COPY-*` ID 基线孤儿/未覆盖检测，以及正式 Demo 演示词/占位符扫描（更新 [delivery.example.json](skills/fusion-product-agent/assets/delivery.example.json) 与包测试回归）；清理仓库主干历史 ZIP 并保留回归基准包。

# v0.3.8-rc.14 · 入口与参考瘦身及预算版本校验

2026-12-06。压缩主入口与设计入口满足 12KB 默认读取预算（`fusion-product-agent` 12,459→10,471 B，`fusion-design-core` 11,984→8,658 B，并同步更新 overlay 补丁链）；对 15 份核心参考文档按单一权威源去重瘦身（`references/` 总量 255,949→160,283 B，26/26 文件全部纳入 12KB 单次读取预算）；统一版本标识并在 `validate_package.py` 增加入口字节数与 frontmatter 版本一致性校验。

# v0.3.8-rc.13 · 产品方案审阅与设计阶段衔接

2026-11-29。明确必答异步问题的等待与续接，在产品第 3 阶段展示具体方案及取舍并衔接设计准备，视觉方向样张与正式页面制作按实际决定推进。详见[导航](skills/fusion-product-agent/references/progress-navigation.md)与[方案审阅](skills/fusion-product-agent/references/prd-delivery.md)。

# v0.3.8-rc.12 · 产品事实保留与交付核对

2026-11-26。在规则归类与共用文案中区分当前事实、后续安排和历史依据，避免只补一项清除其他缺口，或由结果补造历史承诺；从原始输入读回规则、文案、下一动作与验收。

# v0.3.8-rc.11 · 产品目标与效果观测

2026-11-25。本地候选基于 rc.10，在产品方案中简写目标对应的观察项、来源与判断，详细PRD按需展开。B端优先复用业务记录，C端按目标补关键行为与适用漏斗，局部复用或说明不新增。产品负责业务语义，技术实现，QA核验；沿用既有阶段和确认。

执行方法见[效果观测](skills/fusion-product-agent/references/effect-observation.md)，由产品方法、方案/PRD及交接入口承接。

# v0.3.8-rc.10 · 本地流程修复与 GitLab 资源优化合并

2026-11-24。本候选合并本地 rc.9 的产品方案/详细 PRD 分工、执行导航和新视觉首稿闭环，以及 GitLab main 的资源按需读取。参考图、预设、组件和检索数据继续按固定提交从 GitLab 下载，校验后缓存。

程序检查与既有行为测评分开记录：rc.9 的全新 Figma 首稿尚未覆盖；本次合并不将它记作通过。

# v0.3.8-rc.6 · 设计资源由 GitLab 按需读取

保留本地 rc.5 修复；参考图片、预设、组件和检索数据迁入独立资源分支，主包保留方法、核心工具及小型索引。目录检索离线完成，使用所选资源时才下载、校验并缓存。私有 GitLab 自动复用现有 HTTPS 凭据。

> 本地候选 v0.3.8-rc.5：局部编辑同一路径使用一次文件操作，避免无效补丁返工；检查、状态及交付要求沿用。

> 本地候选 v0.3.8-rc.9：新视觉首稿串联参考观察、视觉转译、实发任务与实屏自审，质量成立后再交人选择。

# v0.3.8-rc.4 · 已有界面的局部修改与检查交付

明确现有主稿局部执行路径，复用有效准备，连续完成同版修改、实际检查、状态记录和成果交接；不放宽质量及权限要求。

# v0.3.8-rc.3 · 界面表达约束贯穿生成与验收

2026-11-21：在 rc.2 整合基础上，将布局优先表达写入产品、设计、Figma三个入口及子Agent配置；通过文案基线和设计/技术任务传递到生成、精修、Demo还原及实屏验收。保留必要信息与协作引导，沿用现有阶段和确认方式。本地候选，说明见仓库本轮调整记录。

# v0.3.8-rc.2 · 上下文、连续反馈与流程范围整合候选

2026-11-20：整合 GitLab MR !2 的上下文确认、问题决策授权与连续反馈，保留本地范围变更、跨阶段依赖和插入任务恢复修复。四项 Skill 同包交付。合并来源和验证边界见下述整合说明；上一轮独立测评只对应 GitLab 原版本，不转记为本整合版成绩。

# v0.3.7-rc.3 · 本地整合候选

2026-11-19：设计核心统一，移除两项辅助Skill独立入口；按当前动作加载规则、同任务已读复用、主体成果分段保存与及时交付。继承rc.2设计/Figma及阶段出口修改。尚未真实模型复测，不据包检查宣称设计质量或执行效率已通过；本轮不发布或安装。

# 融合产品锤

载体未定的设计准备先保存实际候选与必要问题，不提前宣称正式文案或设计就绪；该分支独立复评四项必须项全部达到。包含产品主线、产品领域能力校验、专业设计、界面文案和 Figma 执行工作流，帮助使用者从业务想法形成需求、边界、界面体验及研发交接材料。

本版承接 rc.2 有效产品与设计/Figma规则。所有界面制作先执行[设计准备](skills/fusion-product-agent/references/design-preparation.md)，核对现状资产、正式主稿要求、路线、目标与执行条件；复用已有有效决定和配置。选定 Figma 后完成主稿，再按同版设计还原本地体验。

文案、设计与实屏检查采用同一[布局优先表达标准](skills/fusion-product-agent/references/copy-quality.md#布局优先表达)：删除没有新增信息价值的辅助文字，允许说明位为空，保留必要状态、风险、恢复及无障碍信息，审查结果和关键修改可见。

**Demo定义**：[正式产品的本地前端交付](skills/fusion-product-agent/references/formal-design-delivery.md)，约定范围内的界面、交互和文案与目标生产规格一致；本地数据或受控返回替代服务接入，不降低前端交付标准。

安装与完整性、验证边界见[VALIDATION.md](VALIDATION.md)。历史版本形成状态保留在仓库更新日志及对应版本说明中，不作为本版当前安装或发布状态。

## 产品主线与设计环节

这是产品锤，设计是其中的专业环节。只有产品名称或粗略想法时，先按[产品启动条件](skills/fusion-product-agent/references/product-start.md)给出候选与推荐，校准用途、使用者/场景和核心范围，再进入方案与制作。普通可逆细节可自主推进，领域知识由锤子研究；有效输入或明确委托充分时不重复确认。直接调用设计或Figma模块也不能绕过产品启动。

- [fusion-product-agent](skills/fusion-product-agent/SKILL.md)：产品主线，提供目标、领域依据、规则、范围与验收预期；接回设计结果，核对业务与版本。
- [fusion-design-core](skills/fusion-design-core/SKILL.md)：设计主责，负责设计研究、竞品、信息架构、流程/交互、风格、组件/素材、提示词与QA0终审。
- [fusion-figma-workflow](skills/fusion-figma-workflow/SKILL.md)：初始化与复用、工具/文件权限、生成/精修、真实画布证据、Dev Mode到Demo还原及文案/交互复核。
- [tiexin-doc](skills/tiexin-doc/SKILL.md)：Toca 文档、在线 Sheet 和登录恢复能力；在产品主线收到明确反馈指令时承接查重、写入及回读。

旧设计判断方法已撤换；原有Figma配置、目标绑定、生成/精修、Dev Mode还原和专项复核由同包执行模块承接。产品能力模型保留原文，作为产品判断依据；它不与新设计模块争夺设计执行权。详见[替换范围与来源](SOURCE-MAP.md)。

## 当前工作链

每次成果、修订或提问的最终回复首行按[流程位置展示](skills/fusion-product-agent/references/progress-navigation.md)显示产品六阶段位置，设计中附设计四步骤位置及真实状态；结尾说明下一项产物、责任方或用户动作。导航不增加审批，位置从当前项目状态恢复。

想法与目标 → 产品目标/范围校准 → 领域需求、规则/边界/场景 → 产品方案稿 → 人审阅与调整 → [设计交接](skills/fusion-product-agent/references/design-and-demo.md) → 设计研究/交互推导 → [独立文案步骤](skills/fusion-product-agent/references/product-copy.md)与[界面文案基线](skills/fusion-product-agent/assets/interface-copy.md) → 专业设计制作与QA0 → 产品核对业务/版本 → 独立详细PRD、验收与下游交接。

仅文档任务按“产品方案稿→人审阅与调整→详细PRD”推进。两份材料分别服务人的方案判断和下游的规格使用；最终回复显式展示实际状态、审阅动作及后续产出。只做方案则按约定终点结束，并说明详细PRD尚未生成；已有有效决定直接复用。详见[方案审阅与详细PRD](skills/fusion-product-agent/references/prd-delivery.md)。

产品启动条件成立后，0到1设计按同事入口先完成并汇报研究、竞品、流程和具体交互，再原生提问确认风格等事项，随后调组件、主题、字体与真实素材制作；风格问答不能替代产品意图校准。存量延展和按正式稿还原走设计模块对应分流。不是所有任务都重新走0到1。

首次设计先按[执行工作流](skills/fusion-figma-workflow/SKILL.md)读取配置、询问未定路线并绑定用户目标。已有本产品Figma主稿或已选Figma时，先在Figma完成设计；旧页Computer Use精修，新增整页按需Figma Agent生成后精修，核验后由同版Dev Mode / MCP还原Demo。缺工具先恢复，不静默改走本地；明确选本地代码时沿用专业组件与素材。HTML转Figma仅为显式且实际可用的可选分支。

## 使用与完整安装

可在新的试验项目让Agent读取本包`skills/fusion-product-agent/SKILL.md`，按当前需求调用同包设计模块。无需把同事的整个JQ产品流程也装进来。

项目级Skill：

```sh
python3 scripts/install.py --project /absolute/path/to/project --mode skill --dry-run
python3 scripts/install.py --project /absolute/path/to/project --mode skill
```

四项Skill完整复制到项目`.agents/skills/`，新会话使用`$fusion-product-agent`。

项目级Subagent：

```sh
python3 scripts/install.py --project /absolute/path/to/project --mode agent --dry-run
python3 scripts/install.py --project /absolute/path/to/project --mode agent
```

四份完整资源复制到项目`.codex/resources/`，注册一个产品主Subagent。子Agent按相邻路径读取设计与文档模块，不注册第二套项目Skill，也不自动启动额外Agent。主任务统一向用户提问。

两种安装方式互斥；任一同名资源已存在时拒绝整个安装，不覆盖本地定制；复制中途失败撤回本次资源。安装记录包含所有资源路径与摘要。既有项目配置保持原样，无配置时按原安装器规则写入最小Agent配置；不改全局设置。

包内插件元数据同时指向四项Skill和IconScout MCP声明。项目安装器仅复制规则/资源，不修改宿主MCP配置。`tiexin-doc` 自带幂等 CLI 安装与认证恢复方法，但本反馈流程默认运行依赖可用，只在实际缺少 Toca 登录时发起一次登录。首次安装后新会话加载；文件存在不代表运行已验证。

## 工具条件

自带方法、组件配方、主题/字体数据、真实素材处理和检查脚本，不提供Figma、Computer Use、浏览器、生图服务账号或付费素材权限。按[工具接入](skills/fusion-product-agent/references/figma-adapter.md)检查；已有有效配置复用，不乱建Figma文件。

当前源码另随设计 Skill 收录 [全局视觉参考库](skills/fusion-design-core/visual-reference-library/README.md)：106 张非 UI 图片、跨成果多维标签与可移植检索 CLI，图片本身随安装分发。完整 UI 参考按任务在线搜索，不进入图包。目录用于筛选，AI 结合任务、设计质量及近期实际作品确定侧重，不逐类尝试全部风格；库图原作日期未知时不冒称流行或最新。本版安装包包含该参考库及其来源登记。

安装/校验/交付引用辅助脚本使用Python 3.9+标准库；设计脚本依功能还可能依赖Node、Playwright、Pillow、网络或宿主工具，不应沿用旧包“所有脚本只需标准库”的描述。具体见各脚本帮助与实际环境。

## 检查与升级

```sh
python3 scripts/validate_package.py
python3 scripts/test_package.py
```

校验范围见[验证说明](VALIDATION.md)。安装清单`.codex/fusion-product-agent-install.json`包含`resources`及每份资源的摘要；卸载或升级要检查这些资源是否被本地修改，保留项目产物与定制，不整体删除`.agents`或`.codex`。旧版本仍用旧记录处理。

设计核心最初源自同事分支`6dcc771`，Figma 执行层源自原 JQ 1.1.5，现已作为本仓一手源码持续维护（包内完整度统一由`manifest.json`校验），上游出处与外置素材清单见[设计来源清单](design-source.json)和[Figma来源清单](figma-source.json)。明确适配了HTML优先、Figma Agent禁令和仅适合本地CSS的门槛，专业方法与QA0继续保留。设计核心原有脚本、组件和素材保留；两个辅助包已移除，仅择要保留图表数据。来源的既有许可与权利说明继续适用，本版不添加未经确认的统一开放许可。

文案编写、审查和实屏复核统一使用[界面文案质量标准](skills/fusion-product-agent/references/copy-quality.md)：四组标准与模型相关能力要求合并，文案基线记录适用性、依据和后续验证要求，不逐句重复全模型检查。
