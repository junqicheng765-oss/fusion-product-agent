# 设计风格引擎（Design Style Engine）

风格引擎把选定视觉语言落成可执行规格、映射到项目技术栈、批量应用到全产品并验收跨页一致性。职责分工：[methods-visual.md](methods-visual.md) `V0` 管语境选风；[methods-color.md](methods-color.md) `CI` 管整体色彩框架与对比度；[methods-motion.md](methods-motion.md) `MI` 管动效检索；本文件管落地与一致。

多页批量应用须严格遵守 [methods-close.md](methods-close.md) `0.4` 代表页门禁：先完成 1 个完整代表页并经 `QA0` 实屏审修、获用户明确确认后再扩展其余页面，全部完成再整套终审。

## 资源能力边界与四个资源层

| 资源层 | 作用 | 本地/按需目录与核心入口 | 线上补充（遵循来源与许可审查） |
| :--- | :--- | :--- | :--- |
| 风格与主题库 | 选整套语言或参数 | `style-presets/systems/`、`style-presets/dto/`、`style-presets/themes/tweakcn/` | [Tweakcn](https://tweakcn.com)、[shadcn 预设](https://ui.shadcn.com/create)、[Material Theme Builder](https://github.com/material-foundation/material-theme-builder) |
| 设计系统库 | 组件、token 与交互规则 | `systems/`（Apple HIG、Material 3、Ant Design） | [shadcn/ui](https://ui.shadcn.com)、[Ant Design](https://ant.design)、[Material 3](https://m3.material.io)、[Apple HIG](https://developer.apple.com/design/human-interface-guidelines) |
| 组件/区块配方 | 结构、行为与页面骨架 | `component-recipes/registry.json` + 13 风格族绑定的 `recipes`/`layout` | [shadcn Blocks](https://ui.shadcn.com/blocks)、[Magic UI](https://magicui.design)、[Origin UI](https://originui.com)、[Float UI](https://floatui.com)、[Shadcn Studio](https://shadcnstudio.com)（[Tailwind Plus](https://tailwindcss.com/plus) 仅限已购） |
| 视觉参考与动效 | 构图/工艺标杆与交互动效 | [全局视觉参考库](visual-reference-library/README.md) + `MI` 动效库 | Awwwards / Dribbble / Mobbin / `MI` 源码库 |

- **能力边界**：主题预设只供参数（不代构图与完整控件）；配方提供行为骨架（仍须按本轮语言重塑文字、图像与材质，项目已有适用组件先复用）；视觉参考须看图转译（不能凭读图写“已应用”）。
- **技术边界**：shadcn/Tailwind 改 CSS 变量即可换肤；复杂 React / Flutter / SwiftUI 须先清点写死样式再组件映射（`DS3`）。
- **按需读取（`style_preset.py` / `style-presets/registry.json`）**：覆盖 13 个风格族（苹果原生、安卓/Material、企业中后台、极简 SaaS、AI 产品、编辑式/强排版、柔和 Soft UI、玻璃拟态、科技感暗色、内容电商流、大字普惠、游戏与互动娱乐、旅行与目的地）。先用 `style_preset.py list` 索引，选中后再 `show <ID> [--json]` 拉取并缓存，不为检索单条目下载全库；`export` 导出格式，`apply` 写入全局 CSS；`style_consistency_audit.py` 做 `DS5` 一致性验收。
- **画面级配方优先**：新建整体构图且采用配方时，按任务先 copy 画面级骨架（如目的地 `destination-hero`、行程 `itinerary-preview-card`/`itinerary-timeline`、地图 `map-with-sheet`、流 `hero-media`/`feed-masonry`/`photo-card`、牌桌 `felt-table`/`playing-card`/`hand-fan`/`seat-nameplate`、AI 对话 `prompt-composer`/`ai-result-card`），再按 `VT` 重做字体/照片/材质。

---

## DS0 识别现状

**触发问题**：当前技术栈、现有 token 与页面写死样式分布在哪？（从零新建无页面可跳过）
1. **辨识技术栈**：`components.json` → shadcn；`antd` → Ant Design；`@mui/material` → MUI；`pubspec.yaml` → Flutter；`.swift`+SwiftUI → iOS；`build.gradle`+Compose → Android；纯 HTML/CSS → Web 实现（仍按 `U0` 核对目标端体验）。
2. **清点样式与写死值**：读主题/CSS 变量配置，用不带 `--preset` 的 `style_consistency_audit.py` 扫代表页；搜索写死的颜色（`#xxxxxx`、`rgb(`）、圆角、字体与阴影位置及数量。已有用户要求沿用的有效基线时走存量延展，不重选风格。

---

## DS1 方向样张、方向确认与正式应用

遵守 [首稿执行闭环](references/visual-first-draft.md) 与布局优先约束（差异靠构图、层级、图像与控件，不靠强塞副标题或解释小字）；样张同样带入就绪原文与 `CT7` 约束（缺主观偏好可直接推导，未知不冒充“无偏好”）。
**跳过**：已有有效正式方向或明确委托方向，或纯研究/流程任务。

### 通用方向筛选与比较规则
1. **先展开表达，再筛方向**：依据 `CT7`、`CC1–CC3` 分开固定业务/品牌约束与可变表现；同一目标比较不同感知侧重与组织方式，按 `CI0–CI3` 建候选色彩框架，调用 [全局视觉参考库](visual-reference-library/README.md) 与 `RR` 实图（不逐类凑数）。**共同内容不等于共同表现资产**：核心内容区（入口/对象/行动）也要参与差异判断，不得先锁定同一母题与参考图后仅换色/媒介词凑变体。
2. **隔离样张（2–3 个实质不同方向）**：在 `<任务目录>/explorations/<候选>/` 或独立草稿分区制作同一代表对象与 `U1` 就绪内容的可查看完整画面（含背景、空间、主体、标题排版/字形及主要控件，不用色板或情绪板代替）。横看简报与画面验证：单案适配、单案工艺/完成度与整组跨度须分别成立，趋同变体不冒充独立方向。
3. **自审与看图选择**：跑适用 `QA0` 修正后并用大白话请人选择，同时保留“都不喜欢/都要调”出口（记录相对偏好、接受范围与待解决项，`PENDING_CONFIRMATION`，未回复前禁止扩页）。
4. **选定后应用**：转入 `DS2–DS5` 与 `design-decisions.md`，完成完整代表页 → 自审 → 确认扩展用途（`0.4`）→ 其余页面 → 整套终审 → 最终确认。

### 条件分支 A：候选均未接受或选后质量不足时的定向修订
承接已知反馈与认可部分，不要求用户懂术语；若需补问，按宿主真实能力给可多项作答的具象维度（画风气质、主题/主体、配色明暗浓淡、构图空间、字形排版、精细度、信息文案）与期望倾向；定位回受影响方法（`CT7/DS1`、`CC`、`CI`、`U3`、`V3`、`V7`、`U1/U6`）定点修订、跑适用 `QA0` 后返回原选择点。否决特征仅作本轮记录，不擅删通用库条目。

### 条件分支 B：主视觉引领分支（主题主要由主视觉建立并延展整页）
1. **建依据与看参考**：引用 `CT/BR/RT0/CT7/CC1–CC4` 及有效流程/交互；按 `RR` 查同题材、实际活动与成熟产品参考（标明原作与查阅日期）。
2. **AI 推导可成图方案**：承接 `CC2` 核心关系与主角，筛去无关堆砌后形成各案同一画布的构图输入与分界/接合要求（无需先做文字方案审批；纯文字咨询除外）。
3. **直接出完整 KV 样张并自审**：在已确认 `TR0` 路线内于隔离分区出 2–3 个实质不同完整首屏/KV（含表达文字、标签、控件与关键内容区，按 `V7` 实传参考图），`QA0` 自审并比较整组跨度后请人看图选定（不再叠加整页方向）。
4. **延展整页**：由选定 KV 经 `DS2` 转为唯一任务规格落实到代表页与核心状态，继续代表页确认与最终确认。

---

## DS2 提取风格规格

**触发问题**：将选定风格/KV/有效系统转为可执行数值与语言规则（方向阶段可先记候选状态）。
1. **整页视觉语言转译（所有路线共用）**：引用 `U3` 内容组与组织决定，明确顶部、内容入口、图像/背景、主要控件（`DS3`）、文字角色（`V3/TY`）与图标组（`V5`）中哪些保留、改造或有意中性；不可用“无 KV”或“套了配方”跳过关键区设计。主视觉引领分支须将 KV 色彩转为可读语义色、区分静态资产层与真实数据控件（倒计时/日期由数据驱动，不烘焙入底图）。
2. **先辨资源并按规取数**：
   - 运行 `python3 scripts/style_preset.py show <ID> [--json]` 读取真实规则；CSS/DTO 以当前模式 `cssVars` 为唯一生效色源，原生导出另核 `platform_export_contracts`。不以局部默认值不合而整套排斥有效规则，也不强套近似预设（任务推导规则写明来源与适用范围）。
   - 预设缺项顺序补齐：同族其他本地预设 → 官方规范 → 参数推导并标“推导”。
   - 仅用户提供正式品牌色才覆盖预设主色（禁无根据运行 `from-brand`），并验证正文对比 ≥ 4.5:1、大字/图标 ≥ 3:1（不把浅色字改黑硬贴高饱和底，优先加深底色）。
   - 写入唯一规格卡及 `design-decisions.md`；**界面共用基线接入**：读取技能 `fusion-product-agent` 内的 `references/shared-components-and-rules.md`，把共用项 ID/版本/变体映射到实际组件与 Token，代表页新共用项回填后再扩展。

---

## DS3 组件映射（风格适配器）

把 `DS0` 写死值与现有组件映射到 `DS2` 规格与技术栈，标明仅换 token 还是改结构，复用项目已有适用组件；需配方时先 `component_recipe.py preview --preset <编号> --tag <标签>` / `list --tag <标签>`，实际采用须 `copy` 并引用（自写新配方放 `component-recipes/recipes/<id>.html` 后跑 `index`）。

| 技术栈 | 应用方式 | 关键注意 |
| :--- | :--- | :--- |
| shadcn / Tailwind | `style_preset.py apply <ID> --css <全局CSS>` 或 `npx shadcn@latest add/apply` | 自写组件写死值改为 `var(--...)` |
| 纯 HTML / CSS | `component_recipe.py copy` + `style_preset.py export <ID> --format css -o theme.css`；任务推导按 `DS2` 落盘 | 集中主题变量；样式变量不能代替页面构图 |
| Ant Design | `style_preset.py export <ID> --format antd` 注入 `ConfigProvider theme`（暗色加 `darkAlgorithm`） | 组件差异写 `theme.components` |
| MUI / Arco / TDesign / Fluent | 按各自官方主题机制逐项填入 `DS2` 规格卡数值 | 不编造未存在的本地预设 |
| Flutter / SwiftUI / Compose | `ThemeData` / Asset Catalog + `ViewModifier` / `MaterialTheme` | 写死色值收进主题；不跨平台嵌入 SF Pro |

---

## DS4 批量应用到整个产品

遵循 `0.4` 代表页确认门禁后按固定顺序执行：**先集中 token（全站唯一定义处）→ 收口写死值 → 改组件（含区块库来源组件）→ 修页面特有布局**（极少数合理例外标 `data-style-exempt` 并写理由）。严禁逐页手调色值/圆角、同组件跨页两样、换皮顺手改业务逻辑，完成后仍须重跑 `ui_geometry_audit.py`。

---

## DS5 跨页一致性验收

1. **跑脚本查漏**：
   - 预设路线：`python3 scripts/style_consistency_audit.py <所有页面> --preset <ID>`；
   - 任务推导规格：运行不带 `--preset` 的 `style_consistency_audit.py` + 逐项核对 `DS2` 实际颜色/字体/圆角/状态（禁传虚构 ID 或整页 `data-style-exempt`；专门 `V3` 标题字形豁免须补人工检查）；线上页用 `--probe-js` 与 `--from-json`。
   - 全部清除 `OFF_TOKEN_COLOR`、`OFF_SCALE_RADIUS`、`OFF_TOKEN_FONT`、`CROSS_PAGE_DRIFT`；任何失败均回 `DS4` 修正重测。
2. **并排看图**：每类页面截一张并排检查全站最弱组件是否达到 `V0 Step 3` 要求，合理语义/状态变体按 `U3` 保留不误杀。本检查为 `QA0` F 层组成部分，不替代完整 `QA0`。

---

## DS6 线上补充与沉淀（验收标准见下）

1. **按族检索与源码安全审查**：从风格族绑定线上库（Magic UI / shadcn Blocks / Origin UI / Float UI / Tweakcn / `MI`）找缺项；先审源码与依赖，不运行未审命令，不使用付费/未授权登录资源（已购许可证如 Tailwind Plus 由用户提供代码）。
2. **记来源与许可**：登记来源 URL 与许可证（含 Float UI / Shadcn Studio 免费版禁单独再分发条款）；无合适外部资源时自写并记“自写”，禁编造来源。
3. **沉淀入库**：仅经真实项目验收通过的主题/风格存入 `style-presets/themes/` 或 `dto/` 并在 `registry.json` 登记（视觉参考提炼标“人工提取”）。

**验收清单**：`DS0` 写死值有去向；`DS1` 探索与应用分开；`DS2` 规格项有来源；`DS4` token 唯一定义无新写死；`DS5` 脚本通过且并排无漂移；`DS6` 来源/许可完备。
