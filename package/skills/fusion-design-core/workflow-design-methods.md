# 设计方法全景与分步执行

本文件为按环节查阅的完整方法与验收入口，不是接单必读清单。先走 [当前动作分流](SKILL.md) 仅按缺口加载；只做设计准备、精确还原或局部修订时不重跑全流程。

---

## 统一职责与跨阶段契约

- **定位与资源定位**：作为融合产品锤中的设计模块，统一组织研究、交互、视觉、组件与 QA0 终审，沿用产品主线事实与有效决定。跨 Skill 资料按宿主可用技能清单读取“技能名 + 技能内路径”（不自动触发目标技能全流程）；脚本示例均展开 `<skill-base-dir>/scripts/...` 为本技能真实目录执行，工作目录保持用户业务项目。
- **产品启动、准备与技术边界**：目标/核心范围仍有改向缺口时，回技能 `fusion-product-agent` 内的 `references/product-start.md` 经产品主线提问确认，不得仅凭名称或自猜画像开工（局部改稿与精确还原直接复用已有依据）。所有界面制作（含样张与 Demo 还原）前先核对 `fusion-product-agent` 内的 `references/design-preparation.md`。本地仅在约定范围制正式体验稿，生产工程与业务 Git/发布按 `fusion-product-agent` 内的 `references/technical-handoff.md` 交技术 Agent。
- **进度导航与工具路线**：回复及提问首行均按 `fusion-product-agent` 内的 `references/progress-navigation.md` 显“产品第n/6阶段｜设计第i/4步｜动作｜状态”。工具选择统一按 [TR0](methods-tool-routing.md) 先推荐、解释原因/位置/取舍并请人确认再制作（已有有效路线直接引用）；Figma 工具执行走同包技能 `fusion-figma-workflow` 内的 `SKILL.md`。
- **文案与正式 Demo 标准**：主产品 AI 维护唯一《界面文案基线》（`fusion-product-agent` 内的 `references/product-copy.md`）；设计用就绪原文不临场补字，改字建议回同一基线同步，随成果按“文案审查摘要”可见回传。正式界面与 Demo 遵循 `fusion-product-agent` 内的 `references/formal-design-delivery.md`：优先形成已选主稿再按同版还原，Demo 与目标生产规格一致（仅接入层可用本地/受控数据），不带演示解释、模拟控制或探索稿冒充正式页。
- **共用项与异常承接**：按 `fusion-product-agent` 内的 `references/shared-components-and-rules.md` 映射共用组件与允许变体并按使用页回查；异常按 `exception-presentation-reuse.md` 与 `exception-layers.md` 优先复用并回填对应表，不为异常矩阵逐行造页。
- **成果分流与创意概念**：所有成果共用 [全局共享资源池](methods-resource-routing.md)；接单先看 [methods-deliverable-routing.md](methods-deliverable-routing.md) 确定主成果/独立环节与终点（UI 与网站含界面部分时衔接 [workflow-product-interface.md](workflow-product-interface.md)）。新设计判断或优化现有页面读 [methods-creative-concept.md](methods-creative-concept.md)（`CC1–CC5`，与 `F4` 共用概念记录，不新增审批轮次）。
- **视觉、生图与代表页门禁**：方向未定时先按 `CT7` 核品牌与偏好、按 `RR` 实查参考并由 `DS1`（含“主视觉引领分支”与否决反馈分支）出独立样张自审供选；采用生图必先满足 [V7](methods-visual.md)「生图执行前置」（同次传真实参考图 + 提示词，含独立字形/表现图形），并过 [references/visual-first-draft.md](references/visual-first-draft.md) 与 [references/design-support.md](references/design-support.md)。多页面制作须执行 [methods-close.md](methods-close.md) `0.4`：先做 1 个完整代表页 → 自审/修正 → 获人工确认后再扩展全套 → 整套终审 → 最终确认。
- **评估与试跑**：评估本 Skill 遵循 [独立试跑与方向溯源](WORKFLOW-REVIEW.md#独立试跑与方向溯源)，无前文上下文试跑与带反馈回归测试分开记录，改方法缺口不混同普通改稿。

---

## 一、设计师接单后的完整运作流程（按任务情况分流）

### 第一步：判断需求阶段与切入点（研究 → 竞品 → 流程 → 交互）

先读 [methods-intake.md](methods-intake.md)、[methods-context.md](methods-context.md) 与 [methods-routing.md](methods-routing.md)（`RT0` 决定研究深度）：

1. **0→1 新需求（方向或使用方式未清）**：
   - 先确立使用者、情境、任务与预期，按缺口调用 [methods-research.md](methods-research.md)（`R0–R8`，含 `R0.1` 桌面调研）；缺真实访谈时先桌面调研并把改向关键未知转为带推荐的问题（人不冒充用户验证）。
   - 按问题分三类调用 [methods-competitive.md](methods-competitive.md)（`CMP1/2/3` + `RR`），复用有效证据，不适用说明理由。
   - 按 [methods-flow.md](methods-flow.md)（`F1–F5`）、[methods-interaction.md](methods-interaction.md)（`I1–I6`）与 [methods-ui.md](methods-ui.md)（`U1–U7`）产出页面职责、主路径、信息层级、控件与反馈规则。
2. **已有 PRD / 字段清单 /“交互原型”（局部优化 / 单屏）**：
   - 上游草图多为业务预期，须审视步骤切分（`I1`）、页面职责（`I3`）、异常反馈（`I5–I6`）与控件选型（`U4`）；不合理处带专业推荐请用户确认。
3. **已有正式主稿还原或仅替换已确认文案**：
   - 直接按正式主稿与基线还原，重点做 [methods-close.md](methods-close.md) 还原对齐与一致性检查。

**砍掉 4 项无用功**：
1. 无 `.design-memory/index.json` 的 0→1 新项目不跑 `asset_memory.py search`；
2. 0→1 空白 Figma 文件严禁调用 `figma_search_design_system` / `figma_get_libraries`；
3. 目标为高保真或 Demo 时不默认先画灰框（仅验证特定判断时按 `PROTO1/TR0` 另出独立测试原型）；
4. 游戏/UI 表面纹理不跑 `real_image.py`。

---

### 第二步：交互定型后进入 UI 设计与视觉风格决策（必读 `U0` + `V0` + `DS`）

页面职责、对象尺寸（`U7`）与控件（`U4`）确定后，按 [methods-ui.md](methods-ui.md) `U0` 三路分流：

1. **路线 1｜存量延展**：已有相关页面或设计规范时，经 `DS0` 提取既有色板、卡片层级、圆角、字阶与图标语言，复用已有组件，不重选风格。
2. **路线 2｜纯 B 端 / 企业中后台 0→1**：按 [TR0](methods-tool-routing.md) 确认路线后绑定成熟组件体系（`Ant Design` / `Arco Design` / `TDesign` / `shadcn/ui` / `MUI` / `Fluent UI`）及 `style-presets/systems/`。
3. **路线 3｜C 端 / AI / 游戏 / 强品牌 0→1**：按 [methods-visual.md](methods-visual.md) `V0` 与 [methods-style-engine.md](methods-style-engine.md) `DS1` 在汇报完第一步结论后推导 2–3 个实质不同方向制作隔离样张（或主视觉引领分支做 KV 样张）供人看图选定，由 Agent 配齐 6 维具体参数。

> **选定方向后落盘与准出**：
> 在 `<任务目录>/design-decisions.md` 记录 ① `D1–D9` 状态与模式；② 前置用户/研究/竞品结论、`I3`、`U7`、`U4`；③ 规格来源（`style_preset.py show` 预设 ID 或 `DS2` 任务推导规则）、`color_intelligence.py contrast`、字体（`TY` / `typography_intelligence.py pick`）、组件/配方与真实素材清单；④ 准出标识。方向样张在确认前标为待确认候选。

---

### 第三步：调用真实组件/素材库、设计视觉资产与执行工具（`V5/V7/VT` + `TR0`）

1. **资产选型与获取**：
   - **图标与表现资产（`V5`）**：先定作用、图文权重、尺寸与分组，再经 IconScout MCP 或 `iconscout.py` 成组检索并核对集合、尺寸与色彩（[methods-visual.md](methods-visual.md) `V5`）。
   - **真实世界摄影（`IM`）**：必须先用 `python3 scripts/real_image.py search` 从 Unsplash / Openverse / Pixabay / Wikimedia 检索并 `get` 下载，版权只入资产记录，不印界面。
   - **人物头像**：先搜库过「文化风 + 同屏成套判断门」；不匹配时按已选画风锁统一母体风格前缀成套 AI 生图（`avatar-*.png/jpg`），严禁首字圆圈充数。
   - **组件与配方（`DS3`）**：项目已有组件先复用；需配方时 `component_recipe.py copy <ID...> --to <目录>` 并实际引用。
2. **按交付载体执行（`TR0` + `V7` / `VT`）**：
   - **路线 A｜UI / 产品界面**：按已确认路线走同包 `fusion-figma-workflow`（Figma 主稿精修/生成再还原 Demo）或本地代码实现与实测。
   - **路线 B｜纯单图 / 插画 / 头像**：结构化提示 + `reference_image_paths` 垫图生成并源尺寸精修。
   - **路线 C｜独立海报 / 运营图 / KV**：先做结构组合草稿（`V7 路径 B`）确定主焦点与层次，再拼装或垫图生成/分层合成（程序变量不烘焙进底图）；交付静态图后若场景支持可按范围询问动效升级版。
   - **动效三条链路（[methods-motion.md](methods-motion.md) `TR5`）**：`TR5-A` UI 交互用源码动效库（`MI`）写代码实现（Figma 连线只作 `FIGMA_MOTION_PREVIEW`）；`TR5-C` 轻量矢量动画优先 IconScout `Lottie (.json)` 或矢量动画；`TR5-B` 复杂 3D/宣传视频以首尾帧垫图调生视频模型转码 `MP4/GIF/WebP`（禁位图伪装 Lottie）。

---

### 第四步：设计总监视角交付前终审（[methods-close.md](methods-close.md) `QA0`）

1. **一审（用户可用性）**：3 秒看懂、无需跨页记规则、心理模型零黑话、省力防误触与报错自救。
2. **二审（审美与品位）**：`Read` 实际看成品图，用 `side_by_side.py --mode compare`（还原用 `--mode restore`）对照成熟标杆，核对留白、主次、色彩关系、去 AI 塑料感、头像一致性与关键区整体完成度。
3. **三审（设计标准与实测脚本）**：
   - 本地代码运行：`verify_library_usage.py <目录> --manifest <JSON>`、`ui_geometry_audit.py <html文件> --width <宽> --height <高>`、`color_intelligence.py contrast --css <CSS>`、`style_consistency_audit.py <所有页面>`（预设带 `--preset`，任务推导另补 `DS2` 逐项数值核对）、`a11y_audit.py <html文件>`；主路径与失败分支实际跑通。
   - Figma 原生稿核对组件实例、Variables/Styles、字体、素材与同版截图。
4. **回炉铁律**：三维中任一不达标严禁交付，按 `QA0 0.2` 回炉路由表退回最早受影响节点修改重审。

---

## 二、方法文件与内置资源库索引

| 阶段 / 职责 | 细则文件 | 内置库与脚本 |
| :--- | :--- | :--- |
| **成果、环节与子任务** | [methods-deliverable-routing.md](methods-deliverable-routing.md)、[workflow-product-interface.md](workflow-product-interface.md) | 按范围与依赖调原方法与工具 |
| **总框架与接单分诊** | [framework.md](framework.md)、[methods-intake.md](methods-intake.md)、[methods-routing.md](methods-routing.md)、[methods-dispatch.md](methods-dispatch.md)、[methods-execution.md](methods-execution.md) | [templates.md](templates.md)、[walkthrough.md](walkthrough.md)、[WORKFLOW-REVIEW.md](WORKFLOW-REVIEW.md) |
| **用研、语境与图表支持** | [methods-research.md](methods-research.md)（`R0–R8`）、[methods-context.md](methods-context.md)（`CT0–CT9`、`BR1–BR2`）、[references/design-support.md](references/design-support.md) | `resource_router.py`、`chart_reference.py`（`data/charts.csv`） |
| **竞品与共享参考库** | [methods-competitive.md](methods-competitive.md)（`CMP1–3`）、[methods-resource-routing.md](methods-resource-routing.md)（`RR`、`AM`）、[visual-reference-library/README.md](visual-reference-library/README.md) | `asset_memory.py`、`visual_reference.py` |
| **流程、交互与 UI 架构** | [methods-flow.md](methods-flow.md)（`F1–F5`）、[methods-interaction.md](methods-interaction.md)（`I1–I6`）、[methods-ui.md](methods-ui.md)（`U0–U7`） | `resource_router.py apg`、`component_recipe.py` |
| **视觉、配色、字体与风格引擎** | [methods-creative-concept.md](methods-creative-concept.md)（`CC1–5`）、[methods-visual.md](methods-visual.md)（`V0–V7`、`VT`）、[methods-style-engine.md](methods-style-engine.md)（`DS0–DS6`）、[methods-color.md](methods-color.md)（`CI0–CI6`） | `style_preset.py`、`color_intelligence.py`、`typography_intelligence.py` |
| **图标、摄影、工具与动效** | [methods-image.md](methods-image.md)（`IM`）、[methods-tool-routing.md](methods-tool-routing.md)（`TR0–TR5`）、[methods-motion.md](methods-motion.md)（`M1–M3`、`MI`） | `iconscout.py`、`real_image.py` |
| **原型、终审与质量检验** | [methods-prototype.md](methods-prototype.md)（`PROTO1`）、[methods-close.md](methods-close.md)（`QA0`、`0.1–0.4`、`1–6`） | `side_by_side.py`、`verify_library_usage.py`、`ui_geometry_audit.py`、`style_consistency_audit.py`、`a11y_audit.py` |

---

## 三、向用户提问与沟通的纪律

1. **0→1 方向汇报与询问**：先校准产品目标与核心范围，完成并简洁汇报（使用者/任务依据、研究/竞品结论或复用依据、流程与交互方案）再发看图选择，同轮最多 3 题：① 整体视觉方向（普通用隔离样张，主视觉引领用实际 KV）+ 推荐；② 人物头像画风（有头像时必问：3D Q 版 / 国风精致插画 / 写实人物）；③ 设备/交互取舍与交付载体（本地代码 vs Figma）。发出后停止等待，样张确认不代代表页批准。
2. **其他询问时机**：独立海报缺参考时展示 2–3 张参考图选 1 张；支持动图的海报交静态后按范围问是否做动态版；发现上游流程/字段明显不合理时将优化方案置首项请确认。
3. **直白语言**：用自然设计语言沟通，不向用户抛 `D1–D9`、`V0`、`U0`、`CT9`、`QA0` 等内部代号。
