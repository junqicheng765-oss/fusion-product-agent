# 界面文案统一质量标准

## 依据与使用方式

本标准把文案步骤的四组检查与包内[七大能力、48项二级能力](../knowledge/product-capability-model/capability-index.md)中的相关要求合在一处，用于编写、审查、修订和制作后复核。它是原模型在文案工作中的应用，不改写正式能力定义，也不另建一套产品模型；判断归属按[维度边界](../knowledge/product-capability-model/standards/dimension-boundaries.md)。

P3负责具体文字与语义，P1提供产品事实；P2约束用户理解、预期与引导；P4约束信息位置、结构和到达；P5约束操作反馈与控制；P6约束时间过程和恢复；P7约束实际感知与品质。后五类问题涉及行为或呈现时，必须回到对应环节处理，不能只改文案就算解决。

每轮按当前实际变化选下表适用行，直接应用其中的要求；能力链接用于回查判据来源，有具体疑义或当前判据尚未覆盖时细读对应原文，不是每条链接均须加载的导航任务。文案以P3六项为主，其他能力按情境触发；本轮已读且未变的条款不重复读。不要求每句文字重跑48项或交48行表。正式产品交接的全模型适用性筛查仍按[产品评审](review-and-handoff.md)执行。下面是来源要求的应用提炼，示例不是项目事实。

## A. 面向实际用户：命名、理解与语境

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 概念与命名 | 名称准确指向稳定对象，与近义概念可区分；优先采用用户熟悉的叫法，必要专业词、缩写、数字与单位需解释。熟悉名称若会造成错误类比，应校准，不能只为亲切而误导。 | [P3-1](../knowledge/product-capability-model/standards/P3/P3-1.md)、[P2-1](../knowledge/product-capability-model/standards/P2/P2-1.md)；事实依据[P1-3](../knowledge/product-capability-model/standards/P1/P1-3.md) |
| 信息顺序与负担 | 从用户最关心的问题进入，按其判断顺序组织事实、条件和行动；摘要保留当前决策必需信息，细节按需展开。低风险熟练任务避免长篇教学，高风险不能为了短而删掉代价与限制。正文、帮助与字段提示分工，不让用户靠记忆跨页拼条件。 | [P3-4](../knowledge/product-capability-model/standards/P3/P3-4.md)、[P2-2](../knowledge/product-capability-model/standards/P2/P2-2.md)、[P4-2](../knowledge/product-capability-model/standards/P4/P4-2.md) |
| 语气、引导与心理状态 | 匹配用户经验、年龄、语言能力、任务压力和风险；让信息易进入、愿意读。失败时说明事实与真实恢复办法，避免责备、羞辱、空泛安抚、过度卖萌；不靠虚假稀缺、催促或恐惧推动行为。收益引导须真实、适度，允许用户拒绝、暂停和退出。 | [P3-6](../knowledge/product-capability-model/standards/P3/P3-6.md)、[P2-3](../knowledge/product-capability-model/standards/P2/P2-3.md)、[P2-6](../knowledge/product-capability-model/standards/P2/P2-6.md) |

标题、菜单、按钮、字段、提示、通知和帮助都服务用户真实任务；不写“此Demo展示”“点击体验流程”等演示或评审口吻。必要的新手帮助、规则和安全说明保留；环境模拟边界及协作进度写入交付说明。用户输入和引用原文不作为官方文案擅自重写。

### 用户与定位适配

生成和审查均以本案有效的目标用户、知识/熟练度、使用情境、产品定位与任务目标为依据，检查术语、语气、信息密度和行动表达是否适合，不以AI个人偏好或通用模板替代。独立基线保留这些依据与关键表达理由；未知事实不编造，采用后再结合真实画面和反馈修订。AI生成、自行核对、必要人工决定和实屏验证分别记录，质量检查不自动转成人工逐句审核，触发条件统一按[关键文案确认](product-copy.md#ai自主生成与关键文案确认)。

## 布局优先表达

> Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining.

**适用整个界面产出链。** 这不是仅在文案终审时使用的建议：构思页面/交互及文案、准备候选、风格样张、正式设计、共享组件、正常/异常状态、HTML与可操作Demo、Figma Agent生成、Computer Use精修、Dev Mode还原及局部改字/评审均应用。只处理当前任务及受影响使用位置，不为执行本条重开全流程、全系统扫描或新审批。咨询中提出用户可见文字时同样遵守；工作汇报、PRD解释、阶段导航和协作说明仍按各自用途提供必要信息，不能把“界面少解释”误用于取消对使用者的流程引导。

**默认不添加装饰性副标题、区域释义和页底操作说明。** 先用分组、位置、间距、对齐与层级表达关系和操作顺序；模板有说明位也可以留空或移除，不为填满版式自动补字。此约束适用于新编、沿用及制作时新增的文字，不能仅凭“已进文案基线”判通过。

**逐处做删除判断。** 暂时去掉辅助文字，结合标题、字段、控件和布局判断用户是否仍能识别对象、理解当前结果并完成任务。若信息已被表达，直接删除，不换一句解释、不缩成装饰标签，也不默认搬到工具提示。布局不清先修结构；对确需保留的说明，指出它补充的具体事实、条件、风险或帮助，以及为什么不能由当前界面充分表达。按同职责组件归组记录，无需逐句建表。

优先查三类冗余：复述页面/区域用途；讲解显而易见的点击、筛选或跳转操作；向普通用户交代内部实现、记录权威归属或制作/评审过程。内部机制仅在影响用户保存、同步、只读/编辑边界等实际判断时转译为就近可操作信息，同一情境只表达一次。业务关系有混淆风险时先改善列名、分组或入口；确有剩余风险才补情境帮助，不能机械删除真实约束。

**必要信息受保护。** 保留不能从布局获知的状态差异、字段名与单位、使用条件、不可逆后果、错误恢复、确需的新手帮助及无障碍名称，不能让用户只靠位置、颜色或图标猜测。营销/品牌表达按真实任务评价；法律、用户原文及明确保护项遵守原有修改边界，不因本条擅自改动。

**生成前传递，生成后核对。** 给其他Agent、设计工具或编码执行者的本轮任务，带入上述英文原句、同版就绪文案、哪些辅助槽位无需填字及必要保留项；有已就绪原文就直接使用，不允许下游为“完整”“专业”“好看”另添副标签、小字或讲解。原文与约束按实际任务传递，无须复制整套标准或强制重读所有方法。局部改字只检查受影响内容及邻接布局；准备候选只做能据实完成的内容判断，待有实屏再验呈现，不因此阻塞首次保存。共享组件去冗余沿既有使用关系检查受影响页，不另建文案副本。

**作为本轮交付门槛。** 文案就绪前检查辅助文字必要性，把应为空的说明位、删除项及保留理由随同一基线交设计。U6与QA0、Figma及本地前端复核再看实际画面中的页头、区域、控件周边、表格页脚和状态页；仍有无增量解释即为该范围未通过，回同一基线修正并同步受影响设计/前端后复验。只有文字/截图证据就只报相应范围，不能冒充动态验证。被保护原稿中的问题记录为受限缺口，不静默偏离设计主稿；普通去冗余不增加独立阶段或人工确认。已有审查摘要展示“删除/保留什么、为什么、实屏是否核过”，不另建全量台账。

## B. 准确且一致：事实、风险与演进

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 事实、后果与可信预期 | 说明正确的对象、关系、权限、条件、范围、费用、期限、影响和可逆性；高风险决定前可知关键后果。区分已接收、处理、待外部确认、最终完成，不能把局部成功写成整体成功。不编造时间、概率、保存、退款、撤销或人工处理承诺。没有依据的事实先补证，文案不能补出产品能力。 | [P3-2](../knowledge/product-capability-model/standards/P3/P3-2.md)、[P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)、[P2-4](../knowledge/product-capability-model/standards/P2/P2-4.md)；回查[P1对象关系](../knowledge/product-capability-model/standards/P1/P1-4.md)、[状态](../knowledge/product-capability-model/standards/P1/P1-5.md)、[规则](../knowledge/product-capability-model/standards/P1/P1-6.md)、[边界](../knowledge/product-capability-model/standards/P1/P1-7.md) |
| 跨位置、角色、渠道和版本一致 | 内部概念和用户名称有稳定映射，同一事实含义一致，真实不同的对象不能强行同名。界面、通知、邮件、帮助及本轮涉及的客服材料同步；改名、规则变化或旧入口迁移时，明确旧称、过渡、历史解释和受影响位置。语义一致不要求所有情境逐字相同，但本轮选定的原文应进入有效基线，下游不得自行另改。 | [P3-5](../knowledge/product-capability-model/standards/P3/P3-5.md)；发生变化时回查[P1-8](../knowledge/product-capability-model/standards/P1/P1-8.md)、[P2-5](../knowledge/product-capability-model/standards/P2/P2-5.md)、[P4-7](../knowledge/product-capability-model/standards/P4/P4-7.md) |

不因列举了异常就新增页面、弹窗、按钮或恢复能力。若上游允许通用兜底，检查该兜底能否准确表达必要结果；真正缺少业务规则或恢复机制时回对应环节判断，不用文案掩盖。

部分结果的准确性按事实范围核对：已证实的动作完成要明确保留，仅将未证实的关联结果写为待确认；核实后按真实结果更新。依[按角色核对异常反馈](product-copy.md#按角色核对异常反馈)逐个检查实际受影响角色，不能以处理人员已有反馈代替发起者反馈；下一步既须存在，也须是当前角色有权使用或有依据的责任承接。具体渠道缺证不能包装成已有按钮或已转交。

## C. 可理解、可行动：操作、反馈与时间过程

| 检查点 | 统一要求 | 能力依据 |
| --- | --- | --- |
| 动作、选项与用户控制 | 按钮说清对什么做什么，选项平行可比；区分返回、关闭、退出、取消和撤销的真实作用。不可用时说明原因及确实可行的解锁/替代办法。告知不可逆或有范围影响的后果；保护强度与风险相称，低风险高频动作不机械加确认。新手引导可随熟练度减少，不为效率隐藏必要信息。 | [P3-2](../knowledge/product-capability-model/standards/P3/P3-2.md)；按情境回查[P5-1](../knowledge/product-capability-model/standards/P5/P5-1.md)、[P5-2](../knowledge/product-capability-model/standards/P5/P5-2.md)、[P5-4](../knowledge/product-capability-model/standards/P5/P5-4.md)、[P5-5](../knowledge/product-capability-model/standards/P5/P5-5.md)、[P5-7](../knowledge/product-capability-model/standards/P5/P5-7.md) |
| 即时结果与可继续行动 | 校验指向正确字段/对象，反馈匹配实际动作和结果；成功、失败、部分完成、没有发生、冲突和未知不能混用。批量结果说明已完成与未完成范围。提示中的查看、补充、重试、撤销等行动须真实存在、适用且安全。 | [P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)、[P3-4](../knowledge/product-capability-model/standards/P3/P3-4.md)、[P5-3](../knowledge/product-capability-model/standards/P5/P5-3.md) |
| 等待、变化、中断与异步结果 | 有长过程才检查：当前阶段、变化原因/影响、下一责任方及是否需用户行动；进度和剩余时间须有可靠依据，无依据不编百分比或承诺。说明能否离开、后台是否继续、结果从哪里回查；中断后的保留、恢复和有效期符合规则。结果未知不能写成失败并诱导重复提交；旧通知不能冒充当前状态，跨端/角色交接不丢对象与待办。 | [P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md)；分别回查[P6-1阶段](../knowledge/product-capability-model/standards/P6/P6-1.md)、[P6-2变化](../knowledge/product-capability-model/standards/P6/P6-2.md)、[P6-3等待](../knowledge/product-capability-model/standards/P6/P6-3.md)、[P6-4中断](../knowledge/product-capability-model/standards/P6/P6-4.md)、[P6-5异步](../knowledge/product-capability-model/standards/P6/P6-5.md)、[P6-6异常](../knowledge/product-capability-model/standards/P6/P6-6.md)、[P6-7衔接](../knowledge/product-capability-model/standards/P6/P6-7.md) |

## D. 能交给设计与实现：位置、呈现和可验证性

| 检查点 | 制作前的输入要求 | 制作后才能判定的内容与依据 |
| --- | --- | --- |
| 使用位置与上下文 | 每组文字注明页面/状态/控件及触发；标题、导航和通知有必要的账号/组织/对象语境，链接和下一步指向已定义目标。关键条件与风险明确何时、何处必须出现，不能只放在远处帮助。 | 实际位置、到达对象、返回去向、信息邻接和阅读顺序：[P4-3](../knowledge/product-capability-model/standards/P4/P4-3.md)、[P4-4](../knowledge/product-capability-model/standards/P4/P4-4.md)、[P4-5](../knowledge/product-capability-model/standards/P4/P4-5.md)、[P4-6](../knowledge/product-capability-model/standards/P4/P4-6.md)。 |
| 动态文字、重点与包容性 | 动态模板注明变量含义、格式/单位、代表值和缺值策略；必要的强调、不可省略事实和可访问名称传给设计。根据用户和情境定义可读底线，避免只规定机械字数或固定风格。 | 检查长值/空值、字号变化、截断遮挡、风险显著性、不同设备及适用设置；不只靠颜色、短暂提示或不可访问图标承载关键事实：[P7-1](../knowledge/product-capability-model/standards/P7/P7-1.md)、[P7-2](../knowledge/product-capability-model/standards/P7/P7-2.md)、[P7-6](../knowledge/product-capability-model/standards/P7/P7-6.md)。 |
| 多通道、呈现一致与品质 | 涉及语音、硬件、辅助输入或通知预览时，定义等价含义和必要隐私约束。正常、空、等待和异常都使用同一有效文案来源，内容语气与产品定位相称。 | 验证不同输入路径/通道的作用、结果和时序一致；文字不能写未知，画面却庆祝成功，也不能为了精致弱化风险。检查本轮适用的通道降级及异常品质：[P5-6](../knowledge/product-capability-model/standards/P5/P5-6.md)、[P7-3](../knowledge/product-capability-model/standards/P7/P7-3.md)、[P7-4](../knowledge/product-capability-model/standards/P7/P7-4.md)、[P7-5](../knowledge/product-capability-model/standards/P7/P7-5.md)、[P7-7](../knowledge/product-capability-model/standards/P7/P7-7.md)。 |

## 审查结果与进入下一步

在项目已有独立检查记录中按页面/共享组件组及文案版本记录适用标准、实际依据、发现、修订及残留项；《界面文案基线》只保留有效文案、使用约束、简要就绪状态和证据入口。需要下游执行的风险显著性、动态值等具体验证要求留在基线或设计任务中，不因证据分离而遗漏。区分：

- **内容已审查**：原文、变量和事实依据已核对；不存在本范围关键含义、条件、风险或必要决定的阻断。
- **需制作后验证**：文字内容可交设计，呈现/行为要求已经传入，明确后续检查对象和方式；不能提前写成通过。
- **受阻或缺证据**：定位具体事实/操作/呈现缺口、受影响范围和恢复动作。不能将缺证据写成不适用。
- **不适用**：当前范围不含对应情境，写简短理由，不为适配标准增造功能或状态。

文案就绪不要求所有实屏检查提前完成；要求它们被明确交给设计/执行并在展示交付前复核。实际理解需要代表用户验证，Agent文本推演只算推演；源码、静态看图、动态操作、真实系统和用户决定分别记录，不用平均分或“48项通过”替代证据。
