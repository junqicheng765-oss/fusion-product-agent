# 界面文案统一质量标准

## 依据与使用方式

本标准整合文案四维要求与包内[七大能力、48项二级能力](../knowledge/product-capability-model/capability-index.md)对应条目，用于编写、审查、修订与实屏复核（归属按[维度边界](../knowledge/product-capability-model/standards/dimension-boundaries.md)）。P3 主责文字语义，P1 供业务事实，P2/P4/P5/P6/P7 按情境补认知、结构、反馈、过程与感知要求；后五类涉及行为或呈现时必须回对应环节修，不能只靠改字。

每轮只选下表适用行直接应用；能力链接仅在判据有疑义时回查原文，不重跑48项（全模型筛查见[产品评审](review-and-handoff.md)）。

## A. 面向实际用户：命名、理解与语境

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 概念与命名 | 名称准指稳定对象并与近义概念区分；优先用户熟悉叫法，校准易误导词，必要缩写/单位须解释。 | [P3-1](../knowledge/product-capability-model/standards/P3/P3-1.md)、[P2-1](../knowledge/product-capability-model/standards/P2/P2-1.md)；[P1-3](../knowledge/product-capability-model/standards/P1/P1-3.md) |
| 信息顺序与负担 | 按用户判断顺序组织，摘要保必需决策信息、细节按需展开；低风险熟练任务去长教学，高风险不删代价与限制，不让用户跨页拼条件。 | [P3-4](../knowledge/product-capability-model/standards/P3/P3-4.md)、[P2-2](../knowledge/product-capability-model/standards/P2/P2-2.md)、[P4-2](../knowledge/product-capability-model/standards/P4/P4-2.md) |
| 语气、引导与心理状态 | 匹配熟练度、场景压力与风险；失败给事实与真实恢复，不责备、卖萌或靠虚假稀缺/恐惧催促，允许拒绝、暂停与退出。 | [P3-6](../knowledge/product-capability-model/standards/P3/P3-6.md)、[P2-3](../knowledge/product-capability-model/standards/P2/P2-3.md)、[P2-6](../knowledge/product-capability-model/standards/P2/P2-6.md) |

界面文本仅服务真实任务，禁写“此Demo展示”等演示/评审口吻；环境模拟与进度放交付说明，用户输入/引用原文不擅改。

### 用户与定位适配

以本案有效目标用户、熟练度、场景、产品定位与任务为据定术语、语气和信息密度，不套模板偏好。关键文案决定边界统一按[关键文案确认](product-copy.md#ai自主生成与关键文案确认)执行，不自动转逐句人工审核。

## 布局优先表达

> Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining.

- **全链适用**：构思文案、准备候选、风格样张、正式设计、共享组件、异常状态、HTML/Demo、Figma Agent/Computer Use/Dev Mode 还原及局部改字均适用（只处理受影响范围，不删工作汇报/导航引导，也不重开全流程）。
- **默认留空**：先靠分组、位置、间距、对齐与层级表达关系和顺序；**默认不加装饰性副标题、区域释义和页底操作说明**，模板说明位可留空或删除。
- **逐处删减判断**：先假定去掉辅助文字，若标题/字段/控件与布局已充分表达则直接删除（不换句重述、不缩成装饰标签、不默认塞进 tooltip）；布局不清先改结构，确须保留须说明补充了何种无法由布局表达的事实/条件/风险。
- **三类高发冗余**：① 复述页面/区域用途；② 讲解显而易见的点击/筛选/跳转；③ 向普通用户交代内部实现或制作过程（内部机制仅在影响保存/编辑边界时转译就近表达一次）。
- **必要信息受保护**：必须保留无法从布局获知的状态差异、字段名与单位、使用条件、不可逆后果、错误恢复、确需新手帮助与无障碍名称；法律/用户原文与保护项遵守原有边界。
- **传递与门槛**：下游任务必须携带上述英文原句、留空要求与保护项，不允许下游自行补字；文案就绪与后续 QA0/实屏复核均以无增量冗余为通过门槛（问题回同一文案基线修正并同步设计/前端），摘要记录“删/留什么、为何、实屏是否已核”。

## B. 准确且一致：事实、风险与演进

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 事实、后果与可信预期 | 准确说明对象、权限、条件、费用、期限、影响与可逆性；区分已接收、处理中、待外部确认与最终完成，不编造保存/退款/撤销/时限或人工承诺，缺证先补证。 | [P3-2](../knowledge/product-capability-model/standards/P3/P3-2.md)、[P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)、[P2-4](../knowledge/product-capability-model/standards/P2/P2-4.md)；[P1-4](../knowledge/product-capability-model/standards/P1/P1-4.md)、[P1-5](../knowledge/product-capability-model/standards/P1/P1-5.md)、[P1-6](../knowledge/product-capability-model/standards/P1/P1-6.md)、[P1-7](../knowledge/product-capability-model/standards/P1/P1-7.md) |
| 跨位置、角色、渠道和版本一致 | 内部与用户概念映射稳定，同一事实语义一致；改名或规则变更同步通知/帮助/旧称过渡说明；本轮选定原文入唯一基线，下游不另改。 | [P3-5](../knowledge/product-capability-model/standards/P3/P3-5.md)；[P1-8](../knowledge/product-capability-model/standards/P1/P1-8.md)、[P2-5](../knowledge/product-capability-model/standards/P2/P2-5.md)、[P4-7](../knowledge/product-capability-model/standards/P4/P4-7.md) |

部分成功/待确认场景保留已证实事实并限定未知范围；按[按角色核对异常反馈](product-copy.md#按角色核对异常反馈)逐角色核对权限、下一步及真实渠道依据。

## C. 可理解、可行动：操作、反馈与时间过程

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 动作、选项与用户控制 | 按钮说清对什么做什么，选项可比；区分返回/关闭/退出/取消/撤销；不可用说明原因与解锁办法；保护强度与风险相称。 | [P3-2](../knowledge/product-capability-model/standards/P3/P3-2.md)；[P5-1](../knowledge/product-capability-model/standards/P5/P5-1.md)、[P5-2](../knowledge/product-capability-model/standards/P5/P5-2.md)、[P5-4](../knowledge/product-capability-model/standards/P5/P5-4.md)、[P5-5](../knowledge/product-capability-model/standards/P5/P5-5.md)、[P5-7](../knowledge/product-capability-model/standards/P5/P5-7.md) |
| 即时结果与可继续行动 | 校验准指字段/对象；成功、失败、部分完成、未发生、冲突与未知不混用；批量说明已/未完成范围；查看/重试/撤销须真实安全。 | [P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)、[P3-4](../knowledge/product-capability-model/standards/P3/P3-4.md)、[P5-3](../knowledge/product-capability-model/standards/P5/P5-3.md) |
| 等待、变化、中断与异步结果 | 长过程才查：写清阶段、变化原因、下一责任方与可否离开/后台续跑/回查入口；无据不编百分比；结果未知不写失败并防重提；旧通知不冒充当前状态。 | [P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)；[P6-1](../knowledge/product-capability-model/standards/P6/P6-1.md)、[P6-2](../knowledge/product-capability-model/standards/P6/P6-2.md)、[P6-3](../knowledge/product-capability-model/standards/P6/P6-3.md)、[P6-4](../knowledge/product-capability-model/standards/P6/P6-4.md)、[P6-5](../knowledge/product-capability-model/standards/P6/P6-5.md)、[P6-6](../knowledge/product-capability-model/standards/P6/P6-6.md)、[P6-7](../knowledge/product-capability-model/standards/P6/P6-7.md) |

## D. 能交给设计与实现：位置、呈现和可验证性

| 检查点 | 制作前输入要求 | 制作后实屏判定与依据 |
| --- | --- | --- |
| 使用位置与上下文 | 注明页面/状态/控件与触发、账号/对象语境及目标去向，关键风险标明出现时机。 | 实际位置、返回去向、邻接与阅读顺序：[P4-3](../knowledge/product-capability-model/standards/P4/P4-3.md)、[P4-4](../knowledge/product-capability-model/standards/P4/P4-4.md)、[P4-5](../knowledge/product-capability-model/standards/P4/P4-5.md)、[P4-6](../knowledge/product-capability-model/standards/P4/P4-6.md)。 |
| 动态文字、重点与包容性 | 注明变量含义、单位、代表值、缺值策略、必须强调与无障碍名称，定可读底线而非死字数。 | 长/空值、截断遮挡、风险显著性、跨设备与可访问性（不纯靠颜色/图标表达）：[P7-1](../knowledge/product-capability-model/standards/P7/P7-1.md)、[P7-2](../knowledge/product-capability-model/standards/P7/P7-2.md)、[P7-6](../knowledge/product-capability-model/standards/P7/P7-6.md)。 |
| 多通道、呈现一致与品质 | 定义语音/通知预览等价含义与隐私；正常/空/等待/异常共基线且语气合定位。 | 跨通道时序与结果一致（文字未知时画面不庆祝）、降级与品质：[P5-6](../knowledge/product-capability-model/standards/P5/P5-6.md)、[P7-3](../knowledge/product-capability-model/standards/P7/P7-3.md)、[P7-4](../knowledge/product-capability-model/standards/P7/P7-4.md)、[P7-5](../knowledge/product-capability-model/standards/P7/P7-5.md)、[P7-7](../knowledge/product-capability-model/standards/P7/P7-7.md)。 |

## 审查结果与进入下一步

详细检查入项目已有独立检查记录；基线仅留有效原文、约束、就绪状态与记录入口，明确区分：**内容已审查**（无阻断可交设计）、**需制作后验证**（要求已传设计待实屏核对，不可提前报全通过）、**受阻或缺证据**（不写成不适用）与**不适用**（简注理由，不为标准造功能）。文本推演、静态看图、动态操作与真实用户理解分别记录。
