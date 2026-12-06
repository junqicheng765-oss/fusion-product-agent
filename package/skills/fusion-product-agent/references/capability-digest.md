# 能力速查卡：48 项二级能力全量筛查索引

**用途**：完整基线/正式评审/正式交接做 48 项全量筛查时，用 [分段阅读器](../scripts/read_context.py) 单次读本卡完成逐项判定（**适用有据 / 缺证 / 不适用有理由**），**仅对高风险、取舍或边界模糊项点链接回读原文**。正式定义见对应原文与[维度边界](../knowledge/product-capability-model/standards/dimension-boundaries.md)（全目见[能力索引](../knowledge/product-capability-model/capability-index.md)）。

## P1 产品逻辑
- [P1-1](../knowledge/product-capability-model/standards/P1/P1-1.md) 产品价值及目标理解：锚定背景、对象与核心用户价值（非仅商业指标），用目标检验取舍防偏离。
- [P1-2](../knowledge/product-capability-model/standards/P1/P1-2.md) 领域理解与产品化转译：不越权代专家判断，高保真转译领域规则、因果与例外，缺口回传专家。
- [P1-3](../knowledge/product-capability-model/standards/P1/P1-3.md) 产品对象理解与设计：识别独立核心对象的身份、职责、属性、边界与生命周期，区分属性/动作/记录/页面。
- [P1-4](../knowledge/product-capability-model/standards/P1/P1-4.md) 对象关系设计：明确关系语义、方向、基数（1:1/1:N/M:N）、权属（拥有/管理/可见/引用/共享）、有效期与解除。
- [P1-5](../knowledge/product-capability-model/standards/P1/P1-5.md) 状态体系设计：定义对象/关系的真实产品状态（非代码枚举或UI态）、转换触发、结果、可逆性与历史保留。
- [P1-6](../knowledge/product-capability-model/standards/P1/P1-6.md) 产品规则体系设计：将价值、关系、状态与约束转为可推导权限/资格/条件/限制/结果规则，不同入口一致。
- [P1-7](../knowledge/product-capability-model/standards/P1/P1-7.md) 产品边界与异常设计：排查空值、重复、过期、撤销、并发、冲突、部分完成等异常，先补模型缺口，例外须有恢复。
- [P1-8](../knowledge/product-capability-model/standards/P1/P1-8.md) 产品演进设计：新增能力/规则时评估对既有概念、权限、状态、历史与预期的影响，择定扩展、迁移或重构。

## P2 认知与心理引导
- [P2-1](../knowledge/product-capability-model/standards/P2/P2-1.md) 用户心智模型理解：识别用户对事物、规则与结果的既有概念，排查与产品逻辑一致/缺失/冲突处防误类比。
- [P2-2](../knowledge/product-capability-model/standards/P2/P2-2.md) 认知负担控制：控制注意、比较、记忆与规则学习成本，区分任务固有复杂度与转嫁的内部结构复杂度。
- [P2-3](../knowledge/product-capability-model/standards/P2/P2-3.md) 用户行为动机与引导：确认行为对用户有价值后，拆解启动/能力/信心/风险障碍并给透明可退出引导，不强推。
- [P2-4](../knowledge/product-capability-model/standards/P2/P2-4.md) 用户预期与信任建立：对齐用户对结果、范围、耗时、不确定性与可逆性的预期和真实能力，建立可校准信任。
- [P2-5](../knowledge/product-capability-model/standards/P2/P2-5.md) 认知迁移与习惯形成：借正迁移防负迁移，以情境实践与支持渐退助首次成功，仅在有益时沉淀可控习惯。
- [P2-6](../knowledge/product-capability-model/standards/P2/P2-6.md) 心理状态理解与调节：识别陌生、等待、失败、高压下焦虑/困惑/警觉/过信，修正真问题并匹配风险恢复掌控感。

## P3 产品语义与语言
- [P3-1](../knowledge/product-capability-model/standards/P3/P3-1.md) 产品概念命名：为对象、能力、角色与分类建立边界清晰、防误类比、可扩展命名，统一缩写与单位。
- [P3-2](../knowledge/product-capability-model/standards/P3/P3-2.md) 动作语义设计：让入口/按钮/确认准确表达作用对象、前提、后果与可恢复性（区分删除/移除/归档差异）。
- [P3-3](../knowledge/product-capability-model/standards/P3/P3-3.md) 状态语义表达：说清状态归属对象、是否最终成立、影响谁、原因/时限与下一步，不混用已接收与已完成。
- [P3-4](../knowledge/product-capability-model/standards/P3/P3-4.md) 复杂信息转译：把内部/专业/权限/异常语言转为用户可懂的事实、原因、风险与路径，拆复杂度不失精度。
- [P3-5](../knowledge/product-capability-model/standards/P3/P3-5.md) 产品语言一致性：维护核心概念在跨页/通知/端/角色/版本间一致映射，治理同词异义、同义多词与改名债务。
- [P3-6](../knowledge/product-capability-model/standards/P3/P3-6.md) 语境适配与表达吸引：依用户经验、阅读习惯与压力调词句节奏，先答最关切事实，不用夸张刺激抓注意。

## P4 空间与结构组织
- [P4-1](../knowledge/product-capability-model/standards/P4/P4-1.md) 产品空间与对象组织：围绕目标确立全局/对象/个人/任务空间与主归属，避免用户跨内部模块自行拼接事实。
- [P4-2](../knowledge/product-capability-model/standards/P4/P4-2.md) 分类分组与层级设计：按寻找/比较/决策方式组织同粒度类别、分组与摘要-展开-详情，控复杂度留关键条件。
- [P4-3](../knowledge/product-capability-model/standards/P4/P4-3.md) 空间排布与跨设备适配：同决策区聚拢、高频易达、高危隔离，并在窄屏/多端响应式重组中保持结构含义。
- [P4-4](../knowledge/product-capability-model/standards/P4/P4-4.md) 入口与可发现性设计：按情境/频率/风险设计稳定/搜索/深链/通知入口，多入口直达同对象，不堆入口掩盖缺陷。
- [P4-5](../knowledge/product-capability-model/standards/P4/P4-5.md) 导航、定位与返回设计：分清全局/对象/任务导航，持续标示账号/范围/选中对象，定义返回上级/原位/安全位置。
- [P4-6](../knowledge/product-capability-model/standards/P4/P4-6.md) 任务路径与跨空间连接：贯通主路径、分支、取消、异常与回查，使跨对象/角色/端/线上线下上下文与身份不断。
- [P4-7](../knowledge/product-capability-model/standards/P4/P4-7.md) 结构适应与演进治理：检验结构对老年/低熟练用户、多角色、万级数据与增长的耐受力，防入口堆积与漂移。

## P5 交互与控制
- [P5-1](../knowledge/product-capability-model/standards/P5/P5-1.md) 意图与操作映射：确认点击/输入/选择/拖拽/语音/硬件/批量等方式自然表达意图，作用于准确对象与参数。
- [P5-2](../knowledge/product-capability-model/standards/P5/P5-2.md) 操作可发现与可理解：明确控件可操作/只读/选中/禁用态、热区与禁用原因提示，隐藏手势/快捷键须有替代。
- [P5-3](../knowledge/product-capability-model/standards/P5/P5-3.md) 行为反馈闭环：覆盖接收、即时响应、校验时机到结果确认，防无反馈重复提交并给出下一步可行动作。
- [P5-4](../knowledge/product-capability-model/standards/P5/P5-4.md) 控制、撤销与恢复：保留取消、暂停、退出、撤销、草稿与恢复；不可撤销时给补救，中断不丢已填工作。
- [P5-5](../knowledge/product-capability-model/standards/P5/P5-5.md) 防误操作与风险交互：依风险与可恢复性设成比例限制/核对/确认/延后（防错优于警告），防重复或错对象。
- [P5-6](../knowledge/product-capability-model/standards/P5/P5-6.md) 多路径与多输入一致性：同意图经页面/快捷键/触控/语音/批量入口须语义、范围、权限与结果一致，禁绕过校验。
- [P5-7](../knowledge/product-capability-model/standards/P5/P5-7.md) 高频效率与熟练度：不损首次理解与风控下，为真高频/批量配默认、复用、模板与专家路径，由产品担重复成本。

## P6 时间、过程与变化
- [P6-1](../knowledge/product-capability-model/standards/P6/P6-1.md) 生命周期与阶段设计：将时间过程组织为有意义的开始、里程碑、等待点、终点与历史，隐藏纯内部步骤。
- [P6-2](../knowledge/product-capability-model/standards/P6/P6-2.md) 状态变化过程可理解：合法变化时交代此前/现在/触发源/影响/有效成果/后续，区分未开始/变化中/已变化/未知。
- [P6-3](../knowledge/product-capability-model/standards/P6/P6-3.md) 等待与进度设计：依耗时、波动与在场要求选可信进度（百分比/数量/阶段/时窗），明确何时转后台，禁假进度。
- [P6-4](../knowledge/product-capability-model/standards/P6/P6-4.md) 中断、暂停与恢复：界定暂停边界，明确断网/锁屏/退出/超时自动保留的输入、成果、有效期与续做定位。
- [P6-5](../knowledge/product-capability-model/standards/P6/P6-5.md) 异步过程与结果到达：设计离场后后台/多方任务，明确继续方、取消/修改权、通知事件、精准回跳对象与有效期。
- [P6-6](../knowledge/product-capability-model/standards/P6/P6-6.md) 超时、失败与降级：区分超时失败与结果未知，设计成果保护、影响说明及等待/重试/回退/降级/人工补救。
- [P6-7](../knowledge/product-capability-model/standards/P6/P6-7.md) 跨场景连续性与状态保持：长任务跨端/渠道/线下/角色交接时保持同对象身份、阶段与待办同步，控隐私过期风险。

## P7 感知体验与品质
- [P7-1](../knowledge/product-capability-model/standards/P7/P7-1.md) 感知目标定义：从 P1 事实、P2 心理目标与环境（设备/光线/时间压力）定先感知什么与底线，先于风格偏好。
- [P7-2](../knowledge/product-capability-model/standards/P7/P7-2.md) 感知层级与重点判断：评估字号/对比/留白/位置/动效的第一注意点与扫描顺序，主次/风险/完成度须与装饰相称。
- [P7-3](../knowledge/product-capability-model/standards/P7/P7-3.md) 感知一致性与秩序：检验色/字/图标/版式/动效与声触灯线索在跨页/端/状态中同义同线索、异义可辨，禁同形异义。
- [P7-4](../knowledge/product-capability-model/standards/P7/P7-4.md) 感知心理影响判断：评估视觉/节奏/声触线索引发的信任、紧迫、风险联想是否与事实和 P2 目标相称，不虚张刺激。
- [P7-5](../knowledge/product-capability-model/standards/P7/P7-5.md) 多感官反馈判断：评估视/动/音/语音/触觉/灯在当前情境下的分工、失效替代与高危冗余，避免冲突、打扰与泄密。
- [P7-6](../knowledge/product-capability-model/standards/P7/P7-6.md) 感知可用性与包容性：检验跨年龄、视听障碍、强光噪声与系统大字/高对比/减动态设置可读性，禁颜色/声音单通道表义。
- [P7-7](../knowledge/product-capability-model/standards/P7/P7-7.md) 产品品味与品质判断：检验整体气质一致、克制、比例协调且覆盖正常/空/等待/失败/离线全态，可信且值得偏好。
