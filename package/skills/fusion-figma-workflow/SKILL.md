---
name: fusion-figma-workflow
description: 在 Fusion Product Agent 中执行 Figma 设计工作流，检查并引导配置实际工具与权限，按设计任务包生成新页或精修旧页，回传真实设计证据，再依据 Dev Mode 定位和 MCP 设计上下文还原、核验 Demo。用于已有或新建产品设计稿的执行，不替代产品判断或自动取得外部工具授权。
---

# Fusion Figma 设计执行与 Demo 还原

本 Skill 随 Fusion Product Agent Plugin 提供，复用同包产品/设计接口与本目录手册，不依赖作者本地全局路径；它仅提供执行方法，不安装 Figma 服务、账号权益、MCP 或 Computer Use 工具。

## 技能与资源定位

跨 Skill 资料以“技能名 + 技能内路径”标识（如“技能 `fusion-product-agent` 内的 `references/product-start.md`”）。先按宿主可用技能清单获取目标技能真实根目录并读取指定文件（不自动启动目标技能全流程）；同名多版本以宿主选中为准，清单缺失仅查宿主配置根。跨文件相对链接按当前文件所在目录解析；执行脚本按所属技能实际目录拼出绝对路径，工作目录保持用户业务项目。依赖缺失时明示缺口并继续不依赖它的部分。

## 前置与跨阶段契约

- **产品前提**：不是从一句想法直接生图的独立入口。执行前核对技能 `fusion-product-agent` 内的 `references/product-start.md` 及任务包目标/范围、有效决定或委托（可先只读查工具/资产，不借初始化直接开工）；精确还原或局部改稿不重跑访谈，探索制作保留假设边界。
- **执行位置回传**：首行按技能 `fusion-product-agent` 内的 `references/progress-navigation.md` 展示“产品第n/6阶段｜设计第i/4步｜动作｜状态｜下一动作”（准备/授权标“设计准备/配置”，方向样张标设计2/4，正式页标设计3/4）；每个 Question 题干带紧凑位置，父汇总与压缩恢复均保留。
- **文案优先与审查回传**：
  > **Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining.**
  执行技能 `fusion-product-agent` 内的 `references/copy-quality.md`“布局优先表达”，将留空要求随正文传入 Agent 提示词、Computer Use 与代码还原，实屏冗余必须修同一文案源与主稿后复验。正式生图/编辑/还原前读技能 `fusion-product-agent` 内的 `references/product-copy.md` 与本轮《界面文案基线》，任务包带 COPY ID、原文与变量；不临场补字或润色，缺失/阻断先回产品文案步骤，随成果按“文案审查摘要”可见回传版本、范围、改动与验证差异。
- **正式设计与 Demo 规格**：承接技能 `fusion-design-core` 内的 `references/visual-first-draft.md` 与技能 `fusion-product-agent` 内的 `references/formal-design-delivery.md`。已选或沿用 Figma 主稿时，先在授权文件完成有效可编辑设计（旧页精修，新整页按需 Agent 生成再精修），再按同版 Dev Mode/MCP 还原与目标生产规格一致的正式前端 Demo（仅接入层可用受控本地数据，禁止演示解释、模拟控制或降级）；探索稿不靠改名转正。
- **共用项、异常与技术分责**：界面按技能 `fusion-product-agent` 内的 `references/shared-components-and-rules.md` 优先复用 Figma 组件实例/变量与前端 Token 并核验；异常按技能 `fusion-product-agent` 内的 `references/exception-presentation-reuse.md` 与 `references/exception-layers.md` 复用已有页/对应表（状态展示 Frame 不自动成路由）。按技能 `fusion-product-agent` 内的 `references/technical-handoff.md` 只写约定体验目录，生产工程/Git/发布交技术 Agent。

## 输入与职责

主产品 Agent 管事实/规则/范围；同包设计专家（技能 `fusion-design-core` 内的 `SKILL.md`）管交互/风格/素材/QA0；本 Skill 负责执行、取证与还原（遇业务语义变更回产品主线）。沿用 [设计任务包](references/task-package.md) 结构，至少可定位：

- 任务包 ID/版本、产品输入/范围及 SC/UC/规则/验收引用；
- 指定 Figma 文件、页面/Frame、允许动作与保护范围；
- 组件/变量/资产、文案 COPY ID/原文及提示词；
- 工具能力证据、推荐路线与原因、人的选择来源、分流、回传与核验要求。

缺专业信息由主 Agent 补齐；缺需人决定的事实/文件/权限时按技能 `fusion-product-agent` 内的 `references/dialogue-and-state.md` 弹出原生 Question，不让用户评内部清单或重复批准已有范围。

## 1. 初始化与恢复

先补齐或引用技能 `fusion-product-agent` 内的 `references/design-preparation.md`。读取 [设计能力初始化与复用](references/initialization.md)，按设计专家 TR0（技能 `fusion-design-core` 内的 `methods-tool-routing.md`）推荐并确认路线（已有有效选择不重问；已有主稿优先沿用；未获明确选择不写入/生成）。按本次动作逐项核对：

| 本次动作 | 实际所需能力 | 验证与缺项恢复 |
| --- | --- | --- |
| 读取现状、定位设计 | 可用 Figma MCP 及目标读权限 | 读节点元数据/上下文或截图；区分认证/权限/节点问题并 Question 引导官方连接 |
| 旧页直接精修 | 当前宿主可用 Computer Use、编辑权与可定位图层 | 核对应用/文件/页面/选区，先观察不写；缺 Agent 生成不阻断此动作 |
| 新整页生成 | 可用 Figma Agent/插件入口、对应账号权益与编辑权 | 实测可用入口，不从 MCP 已连接推定生成可用 |
| Dev Mode 到 Demo | 准确 Frame/节点、MCP 上下文/截图/素材、本地代码与浏览器验证 | 能读同版设计并运行核验 Demo；缺项只交任务包与证据，不报已还原 |

工具安装/权益依官方说明引导，不编造命令或索取密码/令牌/Cookie。普通文件/节点链接可直接定位即复用，无需再要 Dev Mode 链接。无底层工具时说明受阻项，通过 Question 引导配置、协作方回传或按 [初始化与复用](references/initialization.md) 转 HTML 设计稿并同步记录路线变更；已有主稿不得静默换本地设计。

## 2. 在 Figma 执行

写入前核对有效路线批准，按 [执行前核对卡](references/preflight.md) 锁定任务包、授权目标与保护范围；无目标时请人指定，不擅自建团队或文件。专业设计判断与风格沿用设计专家决定。

读取 [生成与直接精修手册](references/figma-execution.md)：旧页直接编辑，新整页按已有组件/风格生成后精修（与用户指定方式冲突先回主 Agent），同区域生成与精修串行。**标为 Figma Agent 的页面不得自行改走 HTML、代码或其他生成器**（除非按 TR0 说明影响并获新的明确路线选择）。无既定风格基线需选方向时，于授权文件独立草稿分区按 DS1 做候选、先自审再让人选；选中后完成完整代表页、自审并另确认扩展用途，再批量展开（样张不冒充代表页）。代表链路先出主稿页面/状态再还原 Demo，扩展模块先改主稿再同步 Demo。

## 3. 设计回传与 Demo 还原

设计形成后交设计专家按 QA0（技能 `fusion-design-core` 内的 `methods-close.md`）核对画面、状态、组件与相邻影响，回传文件/Frame、版本与实际截图（不以完成提示代画面核验）；关键视觉/体验取舍由主 Agent 弹 Question，已有决定不重问。

还原前读 [Dev Mode 到 Demo 手册](references/design-to-demo.md)：按同版节点、设计上下文、截图与真实素材还原本地代码并复用组件（缺设计先回主稿补齐）；不覆盖未授权生产接口或部署。

## 4. 返回与恢复

结果并入现有回传、Demo 说明与状态记录，不另建台账；每次记录任务包版本、执行标识、目标、动作、结果节点/证据、核验结论、差异与下一责任方（结果不明先查原结果，返工保留原证据）。分别报告工具可用、主稿已形成、审阅依据、Demo 还原与动态核验（缺项实报）；最终按技能 `fusion-product-agent` 内的 `references/progress-navigation.md` 展示位置与下一步。Demo 交付前自动执行 [文案与交互专项复核](references/demo-review.md)。

## 存量系统的资产延续

已有本产品正式 Figma 文件是迭代设计基线（非仅取色）：包括新增页在内优先复用其组件实例、Variables/Styles、字体、布局、图标与状态惯例，不重造风格。需新增或偏离基线时说明缺口与影响，按 [执行手册](references/figma-execution.md) 记录复用/新增资产与设计—代码映射。
