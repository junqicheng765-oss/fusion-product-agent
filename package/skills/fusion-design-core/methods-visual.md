# UI 界面视觉方法库

本文件服务界面视觉系统与资产应用，不改变已确认路径、职责与主行动含义，也不独立追加必经阶段。插画/图标/图片属所属页面任务（独立资产见 [methods-tool-routing.md](methods-tool-routing.md) `TR4`），Figma 路线将真实资产导入授权主稿，禁止用近似或占位品冒充完成。

**通用记录铁律**：区分正式来源、设计推导、待确认候选与人的决定；每个值写明来源版本、系统引用或 `CANDIDATE_PENDING_CONFIRMATION`；缺用户独有正式资产/授权阻断受影响项（`MISSING/RESOLVE_NOW` 或 `BLOCKED/WAIT_EXTERNAL`）；先按 [methods-creative-concept.md](methods-creative-concept.md) `CC1–CC4` 接住概念，存量延展必须基于已批准基线（仅给待优化 HTML 不自动跳过设计判断）。

---

## V0 0→1 视觉风格库与 6 维决策漏斗

**适用**：经 `U0` 判为 C 端/游戏/强品牌 0→1（存量延展走 `U0` 路线 1；纯 B 端快搭用公开组件库走 `U0` 路线 2）。若主题主要由主视觉带动，走 [DS1](methods-style-engine.md)「主视觉引领分支」。

### Step 1：按语境展开筛选
从 [全局视觉参考库](visual-reference-library/README.md) 与近期实际案例看图筛选，不按品类/标签硬锁池子：`A(INT)`/`B(CN)`/`D(GAME)` 描述语境，`C(TEX)` 提供质感，均可跨池组合；核对品牌与高风险可读底线、高频操作与浏览展示的任务差异、真实设备/人群辨识条件，按实际传达效果比较方向。

### Step 2：前置汇报后推导 2–3 个方向供选
1. **先交互后视觉**：完成并汇报用研/竞品与交互方案后，才按 `DS1` 在独立草稿出 2–3 个实质不同方向样张（或主视觉引领出实际 KV）供人选，禁止一上来直接锁定风格。
2. **汇报禁令**：向用户描述只用纯粹视觉、色彩、材质与排版语言，**严禁点名“像某某大厂/游戏”及暴露内部编号（如 `INT-01`、`V0`、`D1–D9` 等）**；给生图模型或 Figma 的 Prompt 片段保留具体参照词以保证效果。
3. **技术参数由 Agent 补齐**：用户选定方向后，Agent 按 `DS2` 自动配齐 6 维技术数值，不追问用户技术参数。

#### A. 国际化现代产品风格池（8 类）
| 编号 | 风格名称 | 视觉气质 | 核心视觉特征 | 适用产品 | 需核对风险 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `INT-01` | 现代毛玻璃通透风 | 轻盈通透、呼吸留白 | 大留白、字重强对比、毛玻璃浮层、16px 圆角、克制单主色 | 出海应用、个人效率、健康硬件配套 | 重度多列后台、低端机下沉市场 |
| `INT-02` | 瑞士极简细线网格风 | 理性秩序、内容至上 | 黑白灰、1px 细描边、极少装饰色、强排版秩序 | AI 工具、知识库、生产力 SaaS、专业工作台 | 强促销电商、重娱乐游戏化 |
| `INT-03` | 暗色微光便当盒风 | 前沿科技、深邃精密 | 深炭黑底（非纯黑）、Bento 网格、1px 微光渐变边、低饱和发光 | 开发者工具、AI 前沿、高阶科技官网 | 银发族/民生工具、强日光户外 |
| `INT-04` | 冷灰理性流体渐变风 | 专业可信、局部点睛 | 白/浅冷灰底 + 局部流体渐变或品牌色、等宽数字精良 | 金融科技、跨境支付、企服官网、高客单 SaaS | 极简零装饰内部后台 |
| `INT-05` | 暖纸人文书刊风 | 温润知性、沉浸阅读 | 暖米白纸底、低饱和赤陶/墨绿/深棕点缀、衬线标题+无衬线正文 | AI 阅读、深度内容、文化教育、心理健康 | 高频秒级交易、强促销导购 |
| `INT-06` | 柔和色阶胶囊亲和风 | 温和灵动、色阶分层 | 粉彩 Tonal 表面底色、20px+ 大圆角与胶囊按钮、无重阴影 | 现代移动消费、大众工具、跨设备应用 | 极度冷峻威严或重奢品牌 |
| `INT-07` | 高饱和立体按压糖果风 | 活力欢快、立体按压 | 高饱和友好色、底部实心硬阴影立体按钮、轻几何 | 学习打卡、青少年、轻互动工具 | 严肃金融、医疗、法律政务 |
| `INT-08` | 先锋粗黑描边撞色风 | 张扬锐利、高反差 | 2.5px 纯黑粗描边、无模糊硬阴影、高饱和撞色、超大粗字 | 潮流电商、创作者经济、设计/音乐活动 | 传统金融、医疗政务、中老年产品 |

#### B. 国内主流产品风格池（8 类）
| 编号 | 风格名称 | 视觉气质 | 核心视觉特征 | 适用产品 | 需核对风险 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CN-01` | 标准蓝白高效工作台风 | 严谨清晰、高密有序 | `#F7F8FA` 微冷灰底、科技蓝主色、8px 圆角、高密对齐 | 企业 SaaS、协同办公、政务/医疗端 | 强情绪潮流消费/娱乐 |
| `CN-02` | 清爽大图生活卡片风 | 精致生活、视觉种草 | 纯白底弱分割、大比例实图+精炼标题、12px 卡片、胶囊标签 | 生活社区、品质消费/文旅、新消费 | 纯文字表单重录入 |
| `CN-03` | 深海藏青稳重财富风 | 权威稳重、数据醒目 | 上深下浅、香槟金点缀、金额强制 `DIN` 等宽字体 | 银行、保险、理财、企业财务 | 泛娱乐、儿童教育 |
| `CN-04` | 轻快白卡直达工具风 | 即用即走、零摩擦 | 浅灰底配纯白圆角卡、主按钮醒目、宫格清晰 | 轻小程序、点单、出行/民生便民工具 | 复杂深度桌面软件 |
| `CN-05` | 暖橙红高密导购转化风 | 热闹促动、利益突出 | 暖红/橙渐变、价格券强对比、紧凑宫格、超大粗体到手价 | 综合电商、团购外卖、促销活动 | 奢品、严肃医疗、极简工具 |
| `CN-06` | 东方宣纸留白雅致风 | 温润内敛、东方气韵 | 宣纸白/黛青/竹青/朱砂、1px 细线、留白、人文衬线标题 | 茶饮香氛、文旅景区、文博、中医 | 硬核代码工具、西式高频交易 |
| `CN-07` | 暗黑酸性机能潮酷风 | 先锋酷感、金属玻璃 | 深黑底 + 荧光绿/电光紫高亮、金属玻璃徽章、斜切角宽体字 | 潮玩电竞、演出票务、年轻潮流社交 | 中老年、严肃 B 端、传统金融 |
| `CN-08` | 大字高对比普惠直白风 | 清晰醒目、防误触 | 正文 `>=18px`、AAA 高对比度、52px+ 实心大按钮、图标全带中文标签 | 银发群体、下沉民生、社区基层服务 | 极简小字留白品牌 |

#### C. 通用质感手法（`TEX-01`～`06`，可单选或组合）
- `TEX-01 极简扁平`：纯色块 + 留白 + `1px` 细线，无复杂光影。
- `TEX-02 毛玻璃通透`：`rgba(255,255,255,0.72)`（暗 `rgba(20,22,30,0.68)`）+ `backdrop-filter: blur(20px)` + `1px` 高光边。
- `TEX-03 Bento 便当盒`：统一 `12–16px` 圆角、`12/16px` 固定间距、`1x1 / 2x1 / 2x2` 模块拼合。
- `TEX-04 轻质感微立体`：表面微渐变 + `0 8px 24px rgba(0,0,0,0.06), inset 0 1px 0 rgba(255,255,255,0.8)`。
- `TEX-05 弥散光氛围`：底层 `filter: blur(60px)` 柔和径向光斑（透明度 `12%–22%`），不干扰上层对比。
- `TEX-06 杂志感大字报`：主标题为正文 `2.5x–3.5x`，去卡片外框，`1px` 细线配大留白。

#### D. 游戏与互动娱乐 UI 风格池（10 类）
| 编号 | 风格名称 | 视觉气质 | 核心视觉与材质特征 | 适用场景 | 需核对风险 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GAME-01` | 史诗暗黑锻金重拟物 | 恢弘厚重、古典雕琢 | 岩石/羊皮肌理底、锻造黄铜铆钉框、发光宝石按钮、浮雕阴影、罗马衬线 | 西幻 MMO、暗黑 ARPG、策略卡牌官网 | 极简效率、日常小程序 |
| `GAME-02` | 高饱和粗描边 Q 弹卡通 | 明快爽脆、强按压 | 高饱和色块、2.5px 纯黑描边、顶高光+6px 厚底硬影按钮、微斜描边粗字 | 休闲竞技、卡牌对战、盲盒转盘活动 | 写实军事恐怖、严肃政务 |
| `GAME-03` | 深海鎏金斜切流光竞技 | 荣耀仪式、锐利流光 | 深海蓝半透磨砂、45° 斜切双层鎏金框、青蓝能量流光、锐利斜体字 | MOBA/战术竞技大厅战绩、赛事战报 | 低龄绘本、无装饰文档 |
| `GAME-04` | 哥特羊皮纸手绘拼贴 | 复古怪诞、手绘悬疑 | 做旧羊皮纸、钢笔交叉排线阴影、纽扣/火漆/撕纸边、哥特衬线与打字机字 | 非对称竞技、剧本杀推理、怪谈活动 | 阳光健康、民生后台 |
| `GAME-05` | 珠光毛玻璃玫瑰金轻奢 | 梦幻通透、浪漫高定 | 珠光毛玻璃、0.8px 玫瑰金细线+四角星芒 `✦`、纤细衬线宽字距、弥散光斑 | 女性向恋爱换装、美妆香氛联名 | 重工业血腥、高密后台 |
| `GAME-06` | 水墨丹青鎏金云纹仙侠 | 写意山水、东方仙侠 | 宣纸水墨晕染、鎏金回纹折角、朱砂印章、书法标题配宋刻正文、纱感层 | 国风武侠仙侠、志怪卡牌、国潮文旅 | 西式赛博、代码工具 |
| `GAME-07` | 斜切战术面板轻机能二次元 | 利落干练、幻想科技 | 深灰/冷白 45° 斜切面板、高亮黄/青蓝条、微缩机能英文与准星 `+` | 二次元开放世界、科幻抽卡、漫展 | 中老年、古典写实历史 |
| `GAME-08` | 复古阶梯 8-Bit 像素街机 | 怀旧颗粒、硬朗阶梯 | 严格 8px 像素网格、4px 阶梯像素框（禁抗锯齿模糊）、8-Bit 点阵字 | 独立像素游戏、肉鸽、复古彩蛋页 | 写实高精奢品或金融 |
| `GAME-09` | 绿毡胡桃木奢金棋牌桌游 | 贵宾厅台呢、完整牌面 | 祖母绿台呢、胡桃木与金线桌沿、完整白卡纸牌面（角标+花色图）、胶囊大按钮 | 掼蛋、德扑、斗地主、麻将牌桌 | 冷淡文档、政务医疗 |
| `GAME-10` | 等轴立体棋盘果冻漆富豪 | 缤纷立体、强庆典爽感 | 2.5D 等轴彩色棋盘格、果冻漆面、底部居中超大投骰子圆按钮、丝带横幅弹窗 | 大富翁棋盘、掷骰闯关领奖活动 | 阴郁恐怖、严肃 B 端 |

### Step 3：由 Agent 配齐 6 维视觉参数
确认方向后先按 [CI](methods-color.md) 建整页色彩框架，再由 Agent 配齐并贯穿落实到关键文字、标签、按钮、面板与图标（确保最弱元素也成立）：
1. **主色与表现**：引用有效品牌/预设/候选框架明确主、辅、中性及状态色职责（纯色 vs 渐变 vs 材质依可读性与风格定，高后果区保持稳定可辨）；辅助色采用单色克制 / 双色冷暖 / 多色分类。
2. **背景底色与中性色**：亮色 / 暖纸 / 深色 / 上深下浅；中性色依主题选择（不强制固定冷暖比例）。
3. **容器分隔与表面**：无框留白细线 / 浅底白卡 / 微阴影悬浮 / 毛玻璃叠层。
4. **圆角与几何**：全套统一——`0–4px` 利落、`6–10px` 标准、`12–16px` 亲和（+胶囊）、`20px+` 超圆角。
5. **字体与密度**：按作用与语言选可用字体及字形资产，联动字重/字距/行高；密度分紧凑/均衡/舒展。
6. **图标与配图边界**：图标按 `V5` 组规范定形态与检索；现实对象按 `U7`；真实摄影走 `IM`，禁先 AI 生图充当照片。

### Step 4：代表页先行与模块化扩展
选定方向后先出 **1 个完整代表页** + 核心状态，`QA0` 自审通过并经用户确认后再提炼组件扩展其余页面，全部完成后再整套终审确认。

### Step 5：参数查表加载 → 任务包 → 执行指令
1. **5.1 汇报与选方向**：先报前置推导，隔离出样张供人看图选择（用大白话，不问技术细项）。
2. **5.2 加载参数落盘**：预设路线运行 `python3 scripts/style_preset.py show <编号> [--json]` 读取真实规则与绑定资源（逻辑路径 `style-presets/dto/<编号>-*.json`，未采用不虚构编号）；任务推导路线直接读取 `DS2`。写入唯一数据源 `V0 视觉方向与 6 维决策卡`（或 `DESIGN-<模块>-任务包.md`）。
3. **5.3 组装制作交接指令**：按确认路线传 `U3/DS2` 区域组织、语言转译、参考与资产文件、分层边界、参数字典实值与核对范围；B 端路线绑定对应组件库 token；HTML/代码运行 `python3 scripts/style_preset.py apply <编号> --css <全局CSS>` 或写集中 `DS2` 主题；生图须替换历史参数后按 `V7` 传参考图。

```text
[视觉制作交接：引用原决定记录，不另建平行报告]
- 目标与范围：{deliverable_and_page_role}；目标尺寸/状态={platform_viewport_states}；终点={scope}
- 有效输入：{approved_content_version}；方向与确认={direction_version_and_status}；约束={constraints}
- 区域组织与语言转译：{content_group_ids_and_decisions} | {visible_language_and_component_mapping}
- 实际参考与资产：{reference_ids_files_regions_roles} | {asset_files_versions_roles_and_placements} | {component_mapping}
- 分层与参数来源：{native_text_dynamic_data_controls_vs_visual_assets} | {actual_image_inputs} | {effective_spec_version}
- 样式参数：Canvas={bg_hex} / Card={card_hex} / Text={text_primary}/{text_secondary}/{text_muted} / Primary={primary_hex} ({solid_or_gradient}) / Accent={accent_hex} / Border={border_spec} / Shadow={shadow_spec} / Blur={blur_spec} / Radius={card_radius}/{control_radius} / Font={font_family} ({numeric_font_rule}, {type_scale_and_spacing}, {font_file_or_system_resolution}) / Icon={icon_spec} / Imagery={imagery_rule}
- 工艺提示参考：{resolved_style_prompt_snippet}（已替换历史色板）
- 制作后对照：{target_size_render_and_reference_comparison_scope}
```

#### 国际化风格方向参数参考字典（`INT-01`～`INT-08`，生效 CSS/DTO 以 `show --json` 的 `cssVars` 为准）
| 编号 | 底色 / 卡片 / 字色（主·次·弱） | 默认主色参考 | 边框 / 阴影 / 模糊 | 圆角阶梯（卡 / 控） | 字族 / 字阶 / 间距 | Figma / 代码 / 生图 Prompt 片段 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `INT-01` | 底 `#F2F2F7` / 卡 `#FFFFFF` 或 `rgba(255,255,255,0.78)` / 字 `#000`/`#3C3C43`/`#8E8E93` | `#007AFF` | `0.5px solid rgba(0,0,0,0.06)` / `0 4px 20px rgba(0,0,0,0.05)` / `blur(20px)` | `16px` / `12px` 或 `999px` | `-apple-system`/`PingFang SC`（不嵌 SF Pro 文件）；`28/20/16/13px`；pad `16–20px` | `Apple HIG modern iOS aesthetic, frosted glass translucent bar (blur 20px), #F2F2F7 canvas, 16px card radius, generous whitespace, crisp SF typography, subtle elevation` |
| `INT-02` | 底 `#FFFFFF`/`#FAFAFA` / 卡 `#FFFFFF` / 字 `#09090B`/`#52525B`/`#A1A1AA` | `#111827` + 点缀 `#2563EB` | `1px solid #E4E4E7` / 无或 `0 1px 2px rgba(0,0,0,0.04)` / 无 | `8px` / `6px` | `Inter`/`Geist`+`PingFang SC`；`24/18/14/12px`（-0.02em）；pad `16–24px` | `Swiss minimal SaaS UI, crisp 1px #E4E4E7 hairline borders, high-contrast monochrome with single accent, 8px radius, zero clutter, Notion/Vercel inspired` |
| `INT-03` | 底 `#08090A` / 卡 `rgba(255,255,255,0.03)` / 字 `#F7F8F8`/`#8A8F98`/`#575BC7` | `#5E6AD2` 或 `#4EA7FC -> #B59AFF` | `1px solid rgba(255,255,255,0.08)` / 微光 `0 0 24px rgba(94,106,210,0.22)` / `blur(16px)` | `12px` / `8px` | `Inter`/`Geist`+`JetBrains Mono`；`28/20/14/12px`；pad `20–24px` | `Dark mode Bento grid UI, deep charcoal #08090A surface, 1px rgba(255,255,255,0.08) luminous border, subtle ambient glow, blur 16px, Linear/Cursor aesthetic` |
| `INT-04` | 底 `#F6F9FC` / 卡 `#FFFFFF` / 字 `#0A2540`/`#425466`/`#8898AA` | `#635BFF`（局部流体渐变） | `1px solid #E3E8EE` / `0 6px 24px rgba(15,23,42,0.06)` / 局部 `blur(12px)` | `10px` / `6px` | `Inter`+`tabular-nums`；`28/20/15/13px`；pad `20–24px` | `Refined fintech UI, clean cool-grey #F6F9FC canvas, structured white 10px cards, #635BFF primary, controlled fluid mesh gradient accent, precise tabular numbers` |
| `INT-05` | 底 `#F5F0E8` / 卡 `#FAF7F2` / 字 `#191918`/`#5C5852`/`#8C857B` | `#CC785C` 或 `#1F4E3D` | `1px solid #E6DEC8` / 无 / 无 | `8px` / `6px` | `Fraunces`/`Newsreader`/`宋体` 600 + 无衬线；`30/22/16/13px`（行高 1.65）；pad `24–32px` | `Warm editorial UI, cream paper #F5F0E8 background, #CC785C terracotta accent, high-contrast serif headlines with clean sans body, bookish calm` |
| `INT-06` | 底 `#FEF7FF` / 卡 `#F3EDF7` / 字 `#1D1B20`/`#49454F`/`#79747E` | `#6750A4`（容器 `#EADDFF`） | 无边框（Tonal 色阶） / 极轻 / 无 | `20–24px` / `999px` | `Roboto`/`Google Sans`/`思源黑体`；`28/22/16/12px`；pad `16–24px` | `Material You expressive UI, tonal surface color hierarchy (#FEF7FF / #F3EDF7) without heavy shadows, pill-shaped buttons, 20px rounded containers` |
| `INT-07` | 底 `#FFFFFF` / 卡 `#F7F9FA` / 字 `#3C3C3C`/`#777777`/`#AFAFAF` | `#58CC02`+`#FFC800`+`#1CB0F6` | `2px solid #E5E5E5` / 按钮硬影 `0 4px 0 #46A302` / 无 | `16px` / `14px` | `Nunito`/`Baloo 2`/圆体 700-800；`26/20/16/14px`；pad `16–20px` | `Friendly gamified UI, vibrant candy colors (#58CC02 / #FFC800), tactile 3D pressable buttons with 4px solid bottom shadow, 16px chunky rounded corners` |
| `INT-08` | 底 `#FFFDF7`/`#F8E000` / 卡 `#FFFFFF` / 字 `#000`/`#222`/`#555` | `#FF433D` / `#5200FF` | `2.5px solid #000` / 硬偏移 `4px 4px 0 #000` / 无 | `0–4px` / `4px` | `Space Grotesk`/`Archivo Black` 800；`36/22/15/12px`；pad `16–24px` | `Neo-brutalist UI, thick 2.5px solid #000 borders, hard 4px offset drop shadows without blur, high-saturation color blocks, bold display type` |

#### 国内风格方向参数参考字典（`CN-01`～`CN-08`）
| 编号 | 底色 / 卡片 / 字色（主·次·弱） | 默认主色参考 | 边框 / 阴影 / 模糊 | 圆角阶梯（卡 / 控） | 字族 / 字阶 / 间距 | Figma / 代码 / 生图 Prompt 片段 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CN-01` | 底 `#F7F8FA` / 卡 `#FFFFFF` / 字 `#1D2129`/`#4E5969`/`#86909C` | `#1677FF` / `#3370FF` | `1px solid #E5E6EB` / `0 2px 8px rgba(0,0,0,0.04)` / 无 | `8px` / `6px` | `PingFang SC`/`HarmonyOS Sans`；`20/16/14/12px`；pad `16–20px` | `Enterprise clean blue-and-white workbench UI, #F7F8FA cool-grey canvas, #1677FF primary, structured 8px white cards, high information clarity` |
| `CN-02` | 底 `#F8F8F8`/`#FFF` / 卡 `#FFF` / 字 `#111`/`#666`/`#999` | `#FF2442` 或黑金青灰 | 弱化线 / 极淡 `0 2px 12px rgba(0,0,0,0.03)` | `12px` / `999px` | `PingFang SC`；`22/17/15/12px`；pad `12–16px` | `Modern Chinese lifestyle magazine feed UI, clean 12px white cards, high-ratio photography, refined pill tags, airy spacing` |
| `CN-03` | 上深 `#0F2942` + 下浅 `#F5F7FA` / 卡 `#FFF`·`#1A2233` / 字 `#141E28`/`#5A6675`/`#8C97A6` | `#0F2942` / `#165DFF` + `#D4AF37` | `1px solid #E8EDF3` / `0 4px 16px rgba(15,41,66,0.06)` / 无 | `8–10px` / `8px` | `PingFang SC`+`DIN Alternate` 700；`26(金额)/18/14/12px`；pad `16–20px` | `Trustworthy wealth management & banking UI, deep navy #0F2942 and champagne gold #D4AF37 header card, crisp white data cards, bold DIN tabular numbers` |
| `CN-04` | 底 `#F5F5F5` / 卡 `#FFFFFF` / 字 `#191919`/`#576B95`/`#888` | `#07C160` 或高亮主色 | 无多余描边，底栏 `0 -2px 10px rgba(0,0,0,0.04)` | `10–12px` / `8px` 或 `999px` | `PingFang SC`；`20/17/15/12px`；pad `12–16px` | `Lightweight WeChat Mini-Program native style, #F5F5F5 background with clean 12px white rounded cards, prominent single bottom CTA, zero friction` |
| `CN-05` | 底 `#F4F4F4`（局部深暖红头） / 卡 `#FFF` / 字 `#111`/`#666`/`#FF5000` | `#FF5000` / `#E1251B`（`#FF7A00 -> #FF2A00`） | 券标签 `1px solid #FFD6CC` / 紧凑无阴影 | `12px` / `999px` | `PingFang SC`+`DIN` 700；`28(价)/16/13/11px`；pad `10–12px` | `High-conversion e-commerce promotional UI, warm orange-red gradient (#FF7A00 to #FF2A00) CTA, bold DIN price callouts, compact grid entry, clear coupon badges` |
| `CN-06` | 底 `#F7F4ED` / 卡 `#FCFBF7` / 字 `#2B2B28`/`#6E6A63`/`#9E988E` | `#2F4F4F` / `#5B7A57` / `#9E2A2B` | `1px solid #DED6C6` / 禁刺眼荧光 | `4–6px` / `4px` | 宋体/衬线 600 + 清秀黑体；`24/18/15/12px`（1.6）；pad `20–24px` | `Modern Oriental neo-Chinese aesthetic UI, warm Xuan-paper #F7F4ED background, muted slate-green and cinnabar accents, 1px #DED6C6 border, serif headlines, poetic whitespace` |
| `CN-07` | 底 `#0B0C10` / 卡 `#161821` / 字 `#FFF`/`#A0A6B8`/`#CCFF00` | `#CCFF00` 或 `#7000FF -> #00F0FF` | `1px solid rgba(204,255,0,0.35)` / `0 0 16px rgba(204,255,0,0.2)` | `4px` 或斜切 / `4px` 或胶囊 | 粗黑/宽体 800+等宽；`28/20/14/11px`；pad `16px` | `Gen-Z cyber street-culture UI, pitch dark #0B0C10 background, acid neon lime #CCFF00 accent, metallic glass badges, kinetic bold typography` |
| `CN-08` | 底 `#F5F5F5` / 卡 `#FFFFFF` / 字 `#000`/`#333`（禁浅灰） | `#D93025` / `#0066CC` | `1.5px solid #CCC` / 对比度 $\ge 7:1$ AAA | `12px` / `10px`（高 $\ge 52\text{px}$） | `PingFang SC`；`26/22/18/16px`（正文 $\ge 18$）；pad `16–20px` | `Senior-friendly high-visibility accessible UI, extra-large 18px+ body text, 52px+ tall solid buttons, explicit Chinese text labels under every icon, ultra-high AAA contrast` |

#### 游戏与互动娱乐 UI 方向参数参考字典（`GAME-01`～`GAME-10`）
| 编号 | 底 / 面 / 字色 | 主色与能量色 | 边框 / 高光 / 阴影 | 圆角与切角 | 字族与字阶 | Figma / 代码 / 生图 Prompt 片段 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GAME-01` | `#0D0A08` / `#1C1613`·`#D8C39E` / `#F3E5AB`·`#B8A68E`·`#7A6A58` | `#FF8000` / `#A335EE` / `#9E1B1B` | `2px solid #8C6D3F` / `inset 0 1px 0 rgba(255,230,160,0.45)` / `0 8px 24px rgba(0,0,0,0.85)` | `2–4px` 包角 / `4px` 浮雕 | `Cinzel`/`Friz Quadrata` 700；`32/22/15/12px` | `Blizzard dark fantasy RPG UI, forged aged brass & stone frame, glowing gemstone CTA button, deep bevel embossing, Cinzel serif gold-leaf typography, Diablo/Warcraft HUD aesthetic` |
| `GAME-02` | `#1E5799`·`#2C3E50` / `#F4F6F9` / `#FFF`(2px黑边)·`#FFE600` | `#FFCC00 -> #FF9900` / `#38E54D` / `#B537F2` | `2.5px solid #000` / 顶高光 `inset 0 3px 0 rgba(255,255,255,0.65)` / `0 6px 0 #995500` | `16–20px` / `14px`（按压下沉 4px） | `Supercell-Magic`/`Lilita One`/超粗圆 900；`30/22/16/13px`（-3deg） | `Supercell Clash Royale tactile cartoon game UI, vibrant glossy 3D button with top white highlight bar, thick black outline, 6px solid bottom press shadow, chunky tilted outlined typography` |
| `GAME-03` | `#0A1324` / `rgba(16,28,52,0.82)` / `#F7E6C4`·`#D0DDF0`·`#6C84A6` | `#F5D08A -> #C49346` + `#00E5FF` | `1.5px solid #C89D54` 45°双线 / `0 0 18px rgba(245,208,138,0.35)` / `blur(12px)` | `clip-path` 45°切角 `8–12px` / `2px` | 斜体粗黑/`剑体`+`DINPro-Bold`；`28/20/14/12px` | `Honor of Kings competitive MOBA game lobby UI, deep navy translucent HUD with 45-degree chamfered metallic gold borders, cyan energy glow, sharp italic bold Chinese typography, esports crest` |
| `GAME-04` | `#1A1615` / `#D8CBB8` / `#241C18`·`#5E4B3E`·`#8C1D1D` | `#8C1D1D` / `#9C7A44` | 不规则双墨线 `2px dashed/solid #2B221E` + 撕纸边 / `4px 6px 14px rgba(0,0,0,0.65)` | 手绘折角 `2px`+火漆角标 | `Special Elite`/`Playfair Display`；`28/20/15/12px` | `Identity V gothic vintage detective game UI, distressed parchment paper dossier, hand-drawn crosshatch ink lines, wax seal & button fasteners, eerie serif & typewriter typography` |
| `GAME-05` | `#F8F4F9`·`#161426` / `rgba(255,255,255,0.68)` / `#2E2532`·`#7A6B82`·`#B5A3BE` | `#E5C1BD -> #C99E9A` / `#F0EBF8` | `0.8px solid rgba(229,193,189,0.75)` + `✦` / `blur(24px)` / `0 8px 32px rgba(180,140,190,0.18)` | `12px` 菱/拱切角 / `999px` | `Cormorant Garamond`/`Didot`/`清刻悦宋` 500；`26/18/14/11px` | `Papergames Love and Deepspace / Shining Nikki otome luxury game UI, pearlescent frosted glass panel, ultra-thin rose-gold hairline frame with 4-point star sparkles, dreamy aurora bokeh, elegant serif` |
| `GAME-06` | `#ECE6DA`·`#141619` / `rgba(247,244,237,0.85)` / `#1F1E1B`·`#5C574F`·`#9E2A2B` | `#C89B57` + `#B82923` + `#3B6E6C` | `1px solid #C89B57` 回纹角花 / `0 6px 20px rgba(31,30,27,0.12)` | `4px` 海棠折角 / 卷轴玉佩胶囊 | 书法标题 + `思源宋体`/`方正宋刻`；`30/20/15/12px` | `Oriental Xianxia ink-and-gold game UI (Justice Online / Onmyoji style), Xuan paper & mist wash surface, delicate gold cloud-fretwork corners, cinnabar red seal stamp, calligraphy title` |
| `GAME-07` | `#121316`·`#ECEFF4` / `rgba(24,26,32,0.88)` / `#FFF`·`#9AA4B2`·`#FFE600` | `#FFE600` / `#00D2FF` / `#FF6B00` | `1px solid rgba(255,255,255,0.15)` + `3px` 高亮条与 `+` | `2px` + 单侧 45°斜切 | `HarmonyOS Sans`/`Rajdhani`/`DIN` 700；`8px` 机能码 | `Hoyoverse / Arknights anime sci-fi tactical flat UI, sleek dark translucent HUD, sharp geometric diagonal cut corners, bright yellow/cyan accent bar, micro-tech typography & crosshair decals` |
| `GAME-08` | `#1A1C2C` / `#333C57`·`#8F563B` / `#F4F4F4`·`#94B0C2`·`#FFCD75` | `#E43B44` / `#FEAE34` / `#38B764` | `4px` 阶梯像素框（零模糊） / 硬影 `4px 4px 0 #0F101A` | `0px` 纯像素阶梯 | `Press Start 2P`/`Zpix`/`VT323`；`24/16/12/8px` | `Retro 16-bit pixel art indie game UI (Stardew Valley / Balatro style), crisp pixelated stepped frame, zero anti-aliasing blur, 8-bit bitmap font, tactile arcade button with hard pixel shadow` |
| `GAME-09` | `#0F5132 -> #072B1A`（或 `#0C2340`） / 完整白卡纸牌面 / `#FFF8E7`·`#FFD700`·`#D92626`·`#1A1A1A` | `#FFB800 -> #E67E00` / `#2ECC71` / `#4A6572` | 以目标稿皮肤为准（占位：木沿 `6px #3E2723`+`1.5px #D4AF37`；牌阴 `0 4px 10px rgba(0,0,0,0.45)`） | 牌 `6–8px` / 按钮 `999px`（高 $\ge 48\text{px}$） | 牌面用图片；角标 `DIN`/`Roboto Condensed` 800 仅画在牌图内 | `Guandan card table, emerald felt, mahogany and gold rail, full playing-card faces with corner index and center pip, glossy pill buttons. Do not reduce the hand to corner indexes` |
| `GAME-10` | `#E0F7FA`+`#FFFDF9` / `#FFF`配彩条 / `#FFF`(描边)·`#2D3436`·`#00B894` | `#FFD700 -> #FFA502` / `#00C853` / `#FF3838` | `2px solid #FFF` 内高光 + 果冻漆 / 投骰 `0 8px 0 #C23616` | 格 `10px` / 弹窗 `24px` 丝带头 / 圆骰按钮 | `Fredoka`/`Baloo 2` 800；`32/22/16/13px` | `Monopoly GO! & Richman 3D board game UI, isometric colorful property tiles, glossy candy-coated 3D dice roll centerpiece button, floating cash & gold coin counters, festive ribbon banner modal` |

---

## V1 视觉依据
- 记录每项来源 ID、所有者、文件/节点、版本与锁定/探索边界（正式系统/主稿优先）；0→1 无品牌规范时 `V0` 预设或组件库默认值即合法起点（标“可替换为品牌值”）；仅当用户声明有正式规范未提供、或缺乏用户独有真实资产/授权时阻断对应项。

## V2 语义色
1. 先定主行动、文字、边框、焦点、状态（成功/警告/错误/禁用）与多层背景角色再配氛围；引用 `CI` 框架，无基线时按 [methods-color.md](methods-color.md) 生成（禁凭空选色），并明确纯色/渐变/材质层次。
2. 对 default/hover/pressed/focus/disabled 及亮暗表面运行 `python3 scripts/color_intelligence.py contrast --css <主题CSS>`（渐变/叠加背景须补最不利点人工取样证据）；关键状态必须配非颜色辅助线索。
3. **Token 记录字段**：`Token ID / 语义角色 / 用途 / 来源与版本 / 值状态 / 实际值或系统引用 / 前景与背景 token / default·hover·pressed·focus·disabled 映射 / 对比标准·实测结果 / 非颜色辅助 / 亮暗表面映射 / 适用范围 / 确认人`。

## V3 文字表达、字形资产与密度
- **作用与动态区分**：按 `U1/U3` 明确各文字角色与更新频率。正文、控件与动态数据保持真实文本与可用字体（核对 `TY` 语言/字重覆盖与真实文件命中，不靠拉丁+fallback 宣称中文风格）；静态表达主副标题/眉题按需要选可用字体排版、矢量或独立字形资产（用户明确指定方式时必须真实落实）。
- **图上文字承托与字形合同**：准确合成检查阴影/渐变/底板与背景的自然接合（禁无意硬黑块或光晕）；独立字形资产优先透明输出，若去底须查透明边缘、逐字准确性、最小尺寸清晰度、立体/笔画工艺与等价语义文字，禁将整段文案烘焙成整页底图。真实最窄宽度与最长文本实测防溢出。
- **排版记录字段**：`Typography Token / 字形资产 ID / 内容 ID·角色·原文 / 固定或动态·语言·可编辑性 / 实现方式（排版·矢量·图像字形） / 字族与授权 / 字号·字重·色·行高·字距·断行 / 材质承托 / 来源与状态 / 适用范围`。

## V4 气质句
按固定句式写出可验收约束：`气质 = 两个可观察特征；不做 = 三条具体禁令；来源 = 准确材料或委托；范围 = 页面 / 组件 / 平台 / 版本`（禁用“高级、国际化、有灵魂”等空词）。

## V5 图标与图片
### 图标选择与分组：唯一决策入口
1. **由内容定必要性、作用与主次**：先明知识别/操作/表达增益（无增益不添；关键内容区图形需求不可用箭头等界面图标交差）；关系性内容先定顺序与节奏再组织，不用仅加编号排等宽栏充数。
2. **先定义组，再选形式**：按共同用途、交互层级与状态定义图标组（参考 Fluent 2 / Material Symbols 调节填充、字重与光学尺寸）；线/面、2D/3D、线宽与材质可组合，组内一致、组间通过色彩与权重协调，允许同一页面存在多组。
3. **成组检索、真尺寸对比与按组补缺**：先核既有资产，再按语义+造型筛选（不凭关键词/同作者/风格标签误判同集合，记录 Pack ID/链接或“未知”）；在真实目标尺寸并排审语义辨识、线宽、光学尺度与跨组关系；缺项优先同集合变体或有依据的定制/完整替换，禁静默混搭。按承担任务与中心表达验收，不只是按下载来源。

### 图标颜色与 SVG 适配
依 `CI/V2` 语义色映射到单色、同色分层、有限调色板或固有多色（尊重品牌锁定色）；先查实际 SVG 结构，保留透明留空与完整状态映射（禁仅改宿主 CSS 或只改 `fill` 冒充合格面性图标），并在最不利背景/亮暗态复核。

### 资产 Manifest、IconScout 双通道与头像同屏闭环
- **Manifest 必备字段**：`资产 ID / 类型 / 用途与位置 / 作用依据 / 图标组 ID / 语义与重量 / 尺寸与变体 / 组规范 / 主题与颜色适配 / 集合来源 / 风格继承 / 来源与授权 / 文件与版本 / 尺寸比例 / 裁切与安全区 / 真实内容要求 / 状态(APPROVED·AVAILABLE_UNVERIFIED·NEEDS_EXPORT·NEEDS_LICENSE·MISSING·BLOCKED) / 责任人 / 缺失阻断`。
- **IconScout 双通道**：
  - **通道 A（优先官方 MCP：`https://mcp.iconscout.com/mcp`）**：已连接则核对真实能力调用；未连接时在 `TR0`/宿主授权覆盖下按宿主配置引导用户浏览器登录授权（插件自带 `.mcp.json`；Codex 运行 `codex mcp login iconscout`，独立装先 `codex mcp add iconscout --url https://mcp.iconscout.com/mcp`；Cursor/Claude Desktop 写入 `mcpServers`；Claude Code 用 `claude mcp add --transport http iconscout https://mcp.iconscout.com/mcp`；ChatGPT 用 Settings → Connectors）。
  - **通道 B（内置 `scripts/iconscout.py` 兜底，含 `Client-ID: 232598791050530`）**：`python3 scripts/iconscout.py search -q "<语义>" -a <icon|3d|lottie|illustration> [-s <风格>] [--icon-grid <网格>] [-d <预览目录>]`；注意 `styles[]` 仅适于 `icon/illustration`，`grid` 仅适于 `icon`，脚本仅提供 `search/item/download`（不含 Pack 检索/整包下载/改色，格式与许可仍须实文件核验）。
- **参数映射**：头像 `3d`/`illustration`；细线性 `icon`+`line`/`rounded`；面性 `icon`+`glyph`/`flat`；双色 `icon`+`dualtone`/`colored-outline`；渐变 `icon`+`gradient`；3D 道具 `3d`；扁平/手绘插画 `illustration`；**真实摄影不走 IconScout（走 `IM` `real_image.py`）**；微动效 `lottie`。
- **人物头像四步闭环**：① 首轮提问顺带确认偏好画风（3D 潮玩 Q 版 / 国风插画 / 写实肖像）；② `iconscout` 搜后用 `Read` 看图过“文化风匹配 + 同套系一致”两问；③ 任一不过立即放弃库结果，**禁首字圆圈**；④ 锁死同一**母体风格前缀词**（居中胸像 75%、同光影与协调底色，禁纯黑块），仅换角色变量成套 AI 生成 `avatar-*.png/jpg`。
- **机器资产视图**：供 `python3 scripts/verify_library_usage.py <目录> --manifest <JSON>` 读取（`entrypoints`、`stylesheets[{file,role,required}]`、`assets[{file,provider,source,role,required}]`，候选未用标 `required:false`）。

## V6 同结构单变量比较
仅在需要对比单一局部视觉参数时使用（整体方向走 `DS1`）。每轮冻结其余变量与准确版本，同一代表页及关键态仅变 1 个参数出 2–3 候选并记录：`比较 ID / 固定变量与版本 / 唯一变化变量 / 候选及依据 / 代表页与状态 / 比较结果 / 结论 / 确认人 / 当前状态 / 选择来源`。未经确认保持 `PENDING_CONFIRMATION`。

## VT 已确认工具路线中的视觉执行
工具路由只按 [TR0](methods-tool-routing.md)。设计软件路线核实真实编辑能力（Figma 走同包工作流）；代码路线实际运行检查；非 UI 选对应工具；不承诺未经验证的“一键转换”，缺工具不静默换载体。

## V7 视觉素材拼装与图片生成双路径协议

### 生图执行前置：参考图与提示词同次提交
每次调用生图（方向样张、KV、字形或表现图形）必须通过工具真实图片输入通道**同步传入已看过且适用的参考图（来自 `RR`/正式主稿）+ 提示词**，分别标明风格/构成/主体/编辑角色并记录文件或图像 ID；缺图或工具收不到图须先补证或停受影响部分（按 `TR0` 处理），严禁退回纯文字生图或事后补参考。

### 生成资产工艺目标与精修
1. 生前依 `RR`/有效参考确立可观察工艺目标（形体、负形、细节尺度、边缘、光源、色阶与合成关系），由 `CC2` 核心关系与 `DS1` 主导构图推导提示词，并在提交前核对是否漂移为泛情绪或关键词拼盘。
2. 成图先查源尺寸轮廓、结构、透明残留与光影缺陷，再查目标尺寸辨识与整页合成节奏；仅针对缺陷资产精修/重做并复核（不凭文件大或字对放行）。

### 生产分层与动态合成
先定完整组合画布与图层衔接（延续/遮罩/淡出/分界，非机械矩形块堆叠），再规划分层：日期/倒数/余额等程序信息由真实数据与文本渲染（特殊艺术数字提供可复用 0–9/字形 + 等价可访问文本，禁每日重生整图）；静态标题/主图/装饰按独立替换或动画需要拆出真实透明资产并留层合同（层 ID、锚点、混合方式、依赖），实测替换日期/单层不破坏构图与（若委托）减弱动效状态。

### 路径 A：UI 界面内头像 / 图标 / 配图 / 背景
- **核心选型铁律**：复用适用配方必须执行 `component_recipe.py copy` 且依 `DS2` 改外观（只 `show` 不算采用）；0→1 空白 Figma 跳过 `search_design_system`/`get_libraries`；图标按 `V5` 成组；头像过四步闭环禁首字圆圈；**真实摄影（风景/地标/建筑/生活）必先跑 `real_image.py search` 并 `get`（游戏/UI 表面纹理不跑 `real_image.py`）**；无匹配或必须虚构时按实际尺寸、宽高比与主视觉色值生图导入。

### 路径 B：独立海报 / 运营图 / 主视觉 KV
严禁跳过版面结构直接生图（`DS1` 主视觉样张共用同一流程，不另开独立海报审批或重复垫图审批）：
1. **Step 1 图文角色**：引用 `RR` 实图与 `DS1` 定主焦点、图文穿插/分界与阅读顺序（不设固定面积比）。
2. **Step 2 结构草图与选路**：出可查看组合草稿，再选 **方式 1 现成素材合成**（IconScout 透明 `3d`/`illustration`/`lottie` + `V3` 文字，核对尺度光影对齐）或 **方式 2a 真实摄影(`IM`)+矢量叠字** 或 **方式 2b 垫图生成/编辑所需资产**。
3. **Step 3 参考检索（可选风格词表）**：先从 `RR` 查同题材近期实图；独立海报无有效参考时并排 2–3 张让用户选 1 张垫图（用大白话）。参考语汇：`KV-01` C4D 礼盒微距渲染、`KV-02` 清透亚克力液态玻璃、`KV-03` 杂志静物摄影、`KV-04` 软萌粘土膨化、`KV-05` 新中式宣纸东方美学、`KV-06` 扁平噪点插画、`KV-07` 暗黑赛博液态金属、`KV-08` 温暖胶片生活纪实。
4. **Step 4 转提示输入**：在已传参考图基础上写明表达任务、构成权重、造型工艺、色场接合与内容约束并留结果版本。
5. **Step 5 动效升级判断**：仅独立成品且场景支持并受益于动图时，交付静态后用原生提问对齐预期（可做微动氛围 Loop，需准确识读的文字则拿无字/少字底图作首帧送 `TR5-B` 生视频后转高清 `GIF`/`动态 WebP`/`MP4`）。

## 视觉规格通过门
- [ ] `V0–V7` 适用项均有输入、产物与证据（跳过写理由）；UI 先过三路分流，方向确认不代代表页确认。
- [ ] 所有色/字/间距/资产来自正式源、`V0/DS2` 或明确待确认候选；语义色过状态、主题与对比度（复合表面补最不利采样）及非颜色线索。
- [ ] 文字作用、动态性与字体实际命中/字形合同核实，窄宽极值防溢出。
- [ ] 资产 `manifest`、图标组规范与最小尺寸对齐、头像同套系、真实摄影来源及生图同次传参考图与分层合成均有实证。
- [ ] 方向样张保持共性任务与实质差异，`V6` 严格单变量；实现与验收均可按记录直接复核。
