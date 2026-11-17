# rc.26 局部连续交付修复候选

2026-11-17：承接统一rc.25。当前动作依据足够即执行，引用按具体缺口展开；[局部文案修订](skills/fusion-product-agent/references/product-copy.md#局部文案修订)直接使用已有源和质量标准，安全部分先完成，高风险部分交影响/缺口/推荐，保留撤回授权和草稿状态，最后交可见结果。完整产品/设计与正式交接检查保留。本地候选，自动检查不证明实际模型效果或客户端故障已修复。

# rc.25 前序统一候选

2026-11-17：承接rc.24并合入rc.17的任务动作/归属、授权沿用及影响裁剪；默认入口、安装Agent指令、启动/合同、状态及交接同步。其他文案/设计/多选/异常/材料/回执能力保持。未发布或安装；以下为各版历史说明。

# rc.24 本地续接防循环修订

压缩/中断恢复按[检查回执](skills/fusion-product-agent/references/resume-with-receipts.md)处理已有结果、运行句柄和下一动作；有重复风险时调用随包回执工具，文件/需求变化才重查，相同版本最多两次无有效回执尝试。承接rc.23，未发布或安装；不控制宿主自动压缩。

# rc.23 本地候选：异常取舍与碎片材料归集

2026-11-17：异常先辨必需处理、正常变式、可选增强与假设，由AI给采用推荐；碎片材料由AI归集回源、消解差异并形成结论，仅对无法自行解决且影响当前动作的缺口提问。保留有效决定与必要恢复，不新增逐项批准或用户必填表。承接rc.22，rc.17仍独立未汇总；本地候选未发布/安装。见[规则与边界](skills/fusion-product-agent/references/source-synthesis.md)。

以下为对应版本历史记录。

# rc.22 本地候选：AI自主文案与关键决定

2026-11-17：保留独立文案产物与生成、核对环节；AI根据目标用户、产品定位与真实任务生成推荐文案，普通新编和增删改写不自动请求人工审核，只有真实关键取舍/保护项才确认，并展示具体内容。见[本版规则与边界](skills/fusion-product-agent/references/product-copy.md#ai自主生成与关键文案确认)。承接rc.21，rc.17尚未汇总；本地修订尚未发布或安装。

# rc.21 本地布局与文案约束修订

避免多余的辅助标签与描述，让布局表达关系；保留必要提示和无障碍名称。文案审查、设计交接及实屏复核沿用同一[质量标准](skills/fusion-product-agent/references/copy-quality.md#布局优先表达)。承接rc.20，本次仅修改规则与元数据，未发布或安装。

# rc.20 本地多选修复候选

本版统一单选/多选题型与真实控件，提供随包多选表单、明确提交与超时未答边界；原生工具缺多选时可在弹窗自由输入多个编号。使用方法见[提问交互](skills/fusion-product-agent/references/question-interaction.md)。本版保留rc.19，仍未证实读取减负或宿主卡死修复；并行rc.17未混入。未发布或安装，以下按对应历史版本理解。

# 融合产品锤 0.3.6-rc.19 · 本地修订候选

本版在固定rc.18上精简产品入口并前置按动作读取、截断后补缺段的约束；不含并行rc.17独立增量。静态字节减少不代表真实token/耗时或卡死问题已解决。

本版基于rc.16，保留五项体验修订并加强有效规则保真、图内恢复及按角色反馈；并行rc.17的独立三反馈增量未纳入。作者验证与独立复评分开，读取减负、压缩及宿主卡死不因本次修订关闭。

2026-11-13：基于已发布rc.15，补齐业务可读正文、关键业务流程图、任务与当前有效产物入口，强化逐轮导航、局部回查与最小续接；加入只读分段读取工具以控制重复全文输出。保留原产品模型、设计师方法、Figma执行、文案和技术分责。验证边界见[VALIDATION.md](VALIDATION.md)；实际压缩死循环需故障证据，不能由规则修改推导已修复。以下为历史沿革，按对应日期和版本理解。

本机整合版 0.3.6-rc.11.pr4

本机整合版 `0.3.6-rc.12.pr4`，2026-11-09：保留 rc.11 修复及 GitHub main `8d98954` 的 PR #4 更新，再三方合入本地 rc.12 的六份运行时文档修复（键盘/焦点验收、受阻时候选文案准备及真实工具证据边界）。本次已安装到本机；未提交 GitHub 或创建 Release。下方历史记录按原版本理解。


2026-11-09：本目录为 rc.7 基线叠加 GitHub PR #4 的源码增量，含 106 张可检索视觉参考；仓库历史 rc.7 ZIP 不含这次增量。当前来源与检查以本目录清单及 VALIDATION.md 为准，未创建新的正式 Release。


rc.7 整合候选另含已批准的设计流程修订；设计目录按主成果、工作环节与专项子任务组织，方法和资源保留。产品界面与网站已细化各环节的方法、资源和自审，其他主流程及专项细则尚未全部补齐。本候选与已发布 0.3.4 安装包分开，具体范围与重新导入注意事项见 [来源说明](SOURCE-MAP.md)。

**Demo统一定义**：[正式产品的本地前端交付](skills/fusion-product-agent/references/formal-design-delivery.md)，约定范围内的界面、交互、文案与目标生产规格一致；本地数据/受控返回只替代服务接入，不能以Demo名义降低体验标准。

本轮修复第002项：[正式设计交付](skills/fusion-product-agent/references/formal-design-delivery.md)区分探索、主稿与按稿还原，正式页面面向实际用户；保留第001项文案审查可见性。

2026-11-07整合候选，基于正式v0.3.4；经GitHub主分支提供，并已在维护者本机安装试用，未并入独立的v0.3.5-rc.1一致性检查候选。产品领域研究、需求与规则、复杂状态、业务验收和交接沿用融合锤子；设计判断采用同事分支的专家模块；原有Figma执行流程独立随包提供，不再运行旧设计判断方法。GitHub主分支及候选ZIP提供rc.7；最新正式Release仍为v0.3.4。

## 产品主线与设计环节

这是产品锤，设计是其中的专业环节。只有产品名称或粗略想法时，先按[产品启动条件](skills/fusion-product-agent/references/product-start.md)给出候选与推荐，校准用途、使用者/场景和核心范围，再进入方案与制作。普通可逆细节可自主推进，领域知识由锤子研究；有效输入或明确委托充分时不重复确认。直接调用设计或Figma模块也不能绕过产品启动。

- [fusion-product-agent](skills/fusion-product-agent/SKILL.md)：产品主线，提供目标、领域依据、规则、范围与验收预期；接回设计结果，核对业务与版本。
- [fusion-design-core](skills/fusion-design-core/SKILL.md)：设计主责，负责设计研究、竞品、信息架构、流程/交互、风格、组件/素材、提示词与QA0终审。
- [fusion-design-ui-ux-pro-max](skills/fusion-design-ui-ux-pro-max/SKILL.md)：按设计任务检索UI/UX方法与实现建议。
- [fusion-figma-workflow](skills/fusion-figma-workflow/SKILL.md)：初始化与复用、工具/文件权限、生成/精修、真实画布证据、Dev Mode到Demo还原及文案/交互复核。
- [fusion-design-impeccable](skills/fusion-design-impeccable/SKILL.md)：按需制作、审视和精修；服务设计主流程，不另立产品规则或覆盖QA0。

旧设计判断方法已撤换；原有Figma配置、目标绑定、生成/精修、Dev Mode还原和专项复核由同包执行模块承接。产品能力模型保留原文，作为产品判断依据；它不与新设计模块争夺设计执行权。详见[替换范围与来源](SOURCE-MAP.md)。

## 当前工作链

每次成果、修订或提问的最终回复首行按[流程位置展示](skills/fusion-product-agent/references/progress-navigation.md)显示产品六阶段位置，设计中附设计四步骤位置及真实状态；结尾说明下一项产物、责任方或用户动作。导航不增加审批，位置从当前项目状态恢复。

想法与目标 → 产品目标/范围校准 → 领域需求、规则/边界/场景与方案 → [设计交接](skills/fusion-product-agent/references/design-and-demo.md) → 设计研究/交互推导 → [独立文案步骤](skills/fusion-product-agent/references/product-copy.md)与[界面文案基线](skills/fusion-product-agent/assets/interface-copy.md) → 专业设计制作与QA0 → 产品核对业务/版本 → PRD、验收与下游交接。

产品启动条件成立后，0到1设计按同事入口先完成并汇报研究、竞品、流程和具体交互，再原生提问确认风格等事项，随后调组件、主题、字体与真实素材制作；风格问答不能替代产品意图校准。存量延展和按正式稿还原走设计模块对应分流。不是所有任务都重新走0到1。

首次设计先按[执行工作流](skills/fusion-figma-workflow/SKILL.md)读取配置、询问未定路线并绑定用户目标。已有本产品Figma主稿或已选Figma时，先在Figma完成设计；旧页Computer Use精修，新增整页按需Figma Agent生成后精修，核验后由同版Dev Mode / MCP还原Demo。缺工具先恢复，不静默改走本地；明确选本地代码时沿用专业组件与素材。HTML转Figma仅为显式且实际可用的可选分支。

## 使用与完整安装

可在新的试验项目让Agent读取本包`skills/fusion-product-agent/SKILL.md`，按当前需求调用同包设计模块。无需把同事的整个JQ产品流程也装进来。

项目级Skill：

```sh
python3 scripts/install.py --project /absolute/path/to/project --mode skill --dry-run
python3 scripts/install.py --project /absolute/path/to/project --mode skill
```

五项Skill完整复制到项目`.agents/skills/`，新会话使用`$fusion-product-agent`。

项目级Subagent：

```sh
python3 scripts/install.py --project /absolute/path/to/project --mode agent --dry-run
python3 scripts/install.py --project /absolute/path/to/project --mode agent
```

五份完整资源复制到项目`.codex/resources/`，注册一个产品主Subagent。子Agent按相邻路径读取设计模块，不注册第二套项目Skill，也不自动启动额外Agent。主任务统一向用户提问。

两种安装方式互斥；任一同名资源已存在时拒绝整个安装，不覆盖本地定制；复制中途失败撤回本次资源。安装记录包含所有资源路径与摘要。既有项目配置保持原样，无配置时按原安装器规则写入最小Agent配置；不改全局设置。

包内插件元数据同时指向五项Skill和IconScout MCP声明。项目安装器仅复制规则/资源，不修改宿主MCP配置。首次安装后新会话加载；文件存在不代表运行已验证。

## 工具条件

自带方法、组件配方、主题/字体数据、真实素材处理和检查脚本，不提供Figma、Computer Use、浏览器、生图服务账号或付费素材权限。按[工具接入](skills/fusion-product-agent/references/figma-adapter.md)检查；已有有效配置复用，不乱建Figma文件。

当前源码另随设计 Skill 收录 [全局视觉参考库](skills/fusion-design-core/visual-reference-library/README.md)：106 张非 UI 图片、跨成果多维标签与可移植检索 CLI，图片本身随安装分发。完整 UI 参考按任务在线搜索，不进入图包。目录用于筛选，AI 结合任务、设计质量及近期实际作品确定侧重，不逐类尝试全部风格；库图原作日期未知时不冒称流行或最新。该源码增量尚不属于历史 0.3.4 Release 附件。

安装/校验/交付引用辅助脚本使用Python 3.9+标准库；设计脚本依功能还可能依赖Node、Playwright、Pillow、网络或宿主工具，不应沿用旧包“所有脚本只需标准库”的描述。具体见各脚本帮助与实际环境。

## 检查与升级

```sh
python3 scripts/validate_package.py
python3 scripts/test_package.py
```

校验范围见[验证说明](VALIDATION.md)。安装清单`.codex/fusion-product-agent-install.json`包含`resources`及每份资源的摘要；卸载或升级要检查这些资源是否被本地修改，保留项目产物与定制，不整体删除`.agents`或`.codex`。旧版本仍用旧记录处理。

专业设计来源固定为同事分支`6dcc771`，见[设计来源清单](design-source.json)；原JQ 1.1.5的Figma执行层及本地适配见[Figma来源清单](figma-source.json)。明确适配了HTML优先、Figma Agent禁令和仅适合本地CSS的门槛，专业方法与QA0继续保留。脚本、组件和素材未删改。来源的既有许可与权利说明继续适用，本版不添加未经确认的统一开放许可。

文案编写、审查和实屏复核统一使用[界面文案质量标准](skills/fusion-product-agent/references/copy-quality.md)：四组标准与模型相关能力要求合并，文案基线记录适用性、依据和后续验证要求，不逐句重复全模型检查。
