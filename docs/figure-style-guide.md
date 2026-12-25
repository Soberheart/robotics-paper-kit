# 机器人论文 Matplotlib 绘图规范与检查清单

最后更新：2026-12-25　|　配套代码：[`style_setup.py`](../style_setup.py)、[`schematic.py`](../schematic.py)、[`figcheck.py`](../figcheck.py)、[`examples/`](../examples)　|　参考图库：[`refs/`](../refs)

## 速查卡

开工前确认会议版式并实测栏宽；出图用 1:1 尺寸、8 / 7 / 7 pt、两色加灰；导出前跑体检，投前过第 6 节清单。

开工前，每篇论文做一次：

1. 确认目标会议当年的版式（双栏或单栏宽版）、页数上限、是否双盲、附录和补充材料规则。
2. 在模板里实测 `\the\columnwidth` 和 `\the\textwidth`，登记到 3.1 节的表里。
3. 绘图脚本开头写 `S.use(columnwidth_pt=…, textwidth_pt=…)`。

| 项目 | 硬性数值 |
| --- | --- |
| 宽度 | `figsize` 的宽 = 实测栏宽或版心宽；LaTeX 只写 `width=\columnwidth` 或 `width=\textwidth` |
| 字号 | 标题和轴标签 8 pt，刻度和标注 7 pt，面板字母 9 pt 加粗；下限 7 pt |
| 线宽 | 主线 1.3、辅线 1.0、参照虚线 0.8、轴线 0.6、网格 0.5、误差棒 0.8 pt；不细于 0.4 pt |
| 颜色 | 本文 `#004488`，对照 `#D55E00`，强调 `#DDAA33`，其余灰阶；每张图 ≤ 2 个身份色 + 1 个强调色 |
| 冗余编码 | 实线实心圆 → 虚线空心方 → 点线三角 → 点划线菱形 |
| 导出 | 矢量 PDF，`pdf.fonttype = 42`，不用 `bbox_inches="tight"` |
| 位图 | 源像素：照片和渲染 ≥ 300 × 印刷英寸，线稿和截图 ≥ 600 × 印刷英寸 |
| 体检 | `S.save(fig, path, strict=True)`，再跑 `python figcheck.py --widths … figs/*.pdf paper.pdf` |
| 红线 | 柱图从 0 起；个体点和误差定义不省；样例的选取规则写明；图中数字与正文一致 |

## 1. 机器人论文图型决策矩阵

先写下“这张图要让读者相信哪一句话”，再选图型。一张图只回答一个问题，一个面板只有一个视觉主角。

| 图型 | 论证目标与数据关系 | 推荐栏宽（高度单位 in） | 视觉主角 | 最常见误用 |
| --- | --- | --- | --- | --- |
| 头图 / Teaser | “一眼看懂核心能力、真机挑战或反直觉冲突”。1 个场景 × 2 种结果，或 1 个能力 × 3–4 个代表任务；冲突型头图配 1 个关键数字 | 双栏版式：第 1 页右栏顶，单栏宽，高 2.0–2.8；并排 ≥ 3 个场景才通栏，高 ≤ 2.4。单栏宽版：通栏，高 ≤ 2.2 | 唯一一处差异或能力（同一视角下的失败 vs 成功），只框或箭头标这一处 | 把 pipeline 塞进头图；面板 > 4 个；看完说不出一句断言；两侧图像的视角、裁切或色标不一致；放最好看的一次试验却不注明 |
| 全景 Bento Overview（2026 首页一图流） | “一页看穿数据规模、核心机制、量化收益与跨本体泛化”。适合技术报告、大系统论文或宽版首页 Fig. 1 | 通栏顶部，高 2.5–3.0（单栏放不下） | 单一高饱和主色点亮的本文核心卡/微柱，配合 01/02/03 徽章或色条竖杠引导扫视 | 画成无主次的九宫格海报；卡片用 1 pt 粗黑框；高饱和色 > 1 个；手画假柱子而不调用真坐标轴；塞进未经正文核对的数字 |
| 系统架构 / 算法 Pipeline 与软硬件闭环框图 | “数据从哪来、经过哪几步、在哪闭环，本文改了哪一块”。流程与因果结构，非数值 | 通栏顶部，高 1.8–2.6；模块 ≤ 5 个可单栏纵排，高 2.6–3.2 | 本文新增或替换的模块（全图唯一上色），加上闭环的那条反馈箭头 | 每个方框一种颜色；箭头交叉；连线不标信号内容和频率（如 30 Hz 图像、1 kHz 力控）；框内堆超参数；在 PPT 画大图再缩放，字号掉到 7 pt 以下 |
| 真机 / 仿真关键帧条带（Filmstrip / Rollout） | “过程怎样随时间展开，关键事件在哪一帧”。时间有序的 4–6 帧 × 1–3 行（方法或条件），可下挂同一时间轴的力曲线、差分图或热力图 | 通栏，每帧宽 1.1–1.7，总高 = 行数 × 帧高 + 曲线 0.8–1.0；单栏最多 3 帧 | 发生接触、失败或恢复的那一帧（强调色边框），以及它在时间轴上的对应位置 | 帧不等间隔却不标时间戳；各行不是同一时刻；只放成功的那一次，不写第几次、共几次、怎么挑的；帧与曲线的时间轴不对齐；差分放大倍数不标；真机与仿真混排不标识 |
| 配对差距哑铃图（Paired Dumbbell） | “同一任务或条件下，两种做法差多少、朝哪边”。配对数据，每对 2 个值，5–15 对 | 单栏，高 0.6 + 0.20 × 行数 | 连接两端点的线段（差距本身）和行尾的 Δ 标注 | 用分组柱状图让读者自己做减法；不按 Δ 排序；两端点只靠颜色区分；不同量纲的行共用一条轴 |
| 消融 / 误差 / 成功率阶梯柱图 | “去掉一项或降一级，指标掉多少”。有序等级或消融项 × 1 个量，每柱 n 个种子或试次 | 单栏，高 2.2–2.5；> 8 根柱改通栏或水平柱 | 相邻台阶的高度差（括号标倍数或差值），个体种子或试次的点叠在柱上 | 等级不按物理顺序排；数值轴不从 0 起；只画均值不画个体点或区间；成功率不写 k/n（如 17/20）；误差棒不注明 SD / SEM / CI；3D 或渐变柱 |
| 物理 / 训练 / 时序响应曲线图 | “x 增大时 y 怎么变，拐点、交叉点或稳态在哪”。连续 x（力、位移、时间、样本数、延迟）→ y，≤ 4 条方法曲线，叠个体运行细线或区间带 | 单栏，高 2.2–2.6；长时序通栏，高 1.6–2.0 | 拐点、交叉点或 sim 与 real 之间的缺口，标出它的 x 值和单位 | x 是类别却连线；双 y 轴；> 4 条线全靠图例；平滑不注窗口；只画均值不画区间；对数轴不标注；各方法训练步数或采样率不同却直接同轴比较 |
| 跨指标 / 跨方法胜负矩阵（点 / 叉或语义符号） | “谁在哪些指标或任务上输”。方法 × 指标的三值结果（胜 / 平 / 负） | ≤ 6 列单栏，高 0.5 + 0.22 × 行数；> 6 列通栏 | 失败格的分布形状（整行输、整列输） | 只用红绿区分；不写胜负判定阈值；丢掉原始数值且无对应表格；用字体里没有的符号，导出成方框 |
| 多任务 / 跨基准汇总与帕累托权衡散点图 | “跨 N 个任务系统性更好”，或“同等代价下更好”（成功率 vs 推理延迟、参数量、算力预算）。每点 = 1 个任务或 1 个方法，2 个连续量 | 单栏近方形，高 ≈ 0.85 × 宽；分面 2–3 幅通栏，高 2.2–2.4 | y = x 对角线或帕累托前沿，以及点落在线的哪一侧；用一个箭头标出“更好”的方向 | 两轴范围不等却画对角线；代价跨 2 个量级以上却不用对数轴；点重叠不加透明；用雷达图；跨量纲指标直接求平均；只给赢的点加标签；不同硬件上测的延迟连成一条前沿 |
| 失败模式分类与诊断图 | “失败集中在哪一类、哪个阶段，本文消除了哪一类”。失败试次 × 类别（计数与占比），可按方法或条件分组 | 单栏，水平堆叠条，高 0.5 + 0.28 × 行数；类别 ≤ 5 | 占比最大的那一类失败，以及它在两种方法之间的变化 | 饼图或环图；只给百分比，不给计数和总试次数；类别不互斥，或事后归类却不写标注规则；“其他”超过 20%；不同方法试次数不同却直接比计数 |

### 选型速判

- 数据是配对的（同一任务、两种条件）→ 哑铃图，不用分组柱。
- x 轴连续且有物理单位 → 曲线；x 轴是有序等级或消融项 → 阶梯柱；x 轴是无序类别 → 按数值排序的水平柱或点图。
- 证据是“过程”而不是一个数 → 关键帧条带，下挂同一时间轴的曲线。
- 要比的是“格局”而不是数值 → 胜负矩阵，同时在正文或附录保留数值表。
- 任务或基准数 ≥ 8 → 对角线散点图；≤ 6 → 直接用表格，不画图。
- 部分与整体（失败类别占比）→ 水平堆叠条，不用饼图。
- 柱图的数值轴必须从 0 起。差异太小看不清时，改画差值，或改用点 + 区间并在轴上写明“轴不从 0 起”。
- 真机成功率的 n 通常只有 10–20 次：写成 k/n，区间用二项分布的 Wilson 区间，不用 SD。

### 各图型的 Matplotlib 落点

- **头图、框图与 Bento 全景图**：`D.canvas(fig)` 英寸画布搭骨架；Bento 卡片用 `D.bento_card`、`D.pill_tag`、`D.stage_chevrons`、`D.dock_strip`，内嵌量化微柱必须用 `D.plot_axes` 真坐标轴。积木和模板见第 7 节。
- **关键帧条带**：`GridSpec(height_ratios=[帧高, 曲线高])`；帧用 `ax.imshow(img)` + `ax.set_axis_off()`；时间戳用 `ax.text(0.03, 0.05, "t = 1.2 s", transform=ax.transAxes)` 加深色底；下方曲线用 `ax.axvline` 标出每一帧的时刻。
- **哑铃图**：`ax.hlines(y, x0, x1, lw=1.2)` 画差距，两次 `ax.scatter` 画端点（基线空心方块、本文实心圆）；`y` 按 Δ 排序；行尾 `ax.text` 写 Δ。
- **阶梯柱**：`ax.bar(x, h, width=0.62)`，`ax.set_ylim(0, None)`；个体点用 `ax.scatter(x + 均匀错开量, y, s=7)`，不用随机抖动；台阶差用 `ax.annotate('', xy=..., xytext=..., arrowprops=dict(arrowstyle='<->', lw=0.6))`。
- **响应曲线**：`ax.plot` + `ax.fill_between(alpha=0.18, lw=0)`；曲线旁 `ax.text` 直接标名；拐点用 `ax.axvline(ls=(0, (4, 2)), lw=0.8)`。
- **胜负矩阵**：`ax.scatter` 配 marker `'o'`（胜，实心）、`'x'`（负）、空心 `'s'`（平）；不要用 `ax.text('✓')` 之类依赖字体的符号。
- **帕累托散点**：其余方法灰色空心、本文上色实心；前沿用 `ax.step(..., where='post')`；对角线图要 `ax.set_aspect('equal')` 且两轴同范围。
- **失败模式**：`ax.barh(y, w, left=累计值, hatch=...)` 逐段堆叠；段内 `ax.text` 写计数，行尾写 n。

## 2. 视觉语法与跨领域可读性规范

每张图用一句结论当标题，最多两个高饱和身份色加一个强调色，其余全灰；非机器人读者需要的方向、单位和参照必须写在图里。

### 2.1 标题法：结论前置（Assertion-Evidence）

- 标题是一句可以被证伪的完整结论：主语 + 变化 + 数量（带单位）+ 条件。不写图型名，不写“变量 vs. 变量”。
- 长度 1 行。8 pt 无衬线字体约每英寸 20 个英文字符：单栏图 ≤ 45 字符，通栏四联图每个面板 ≤ 24 字符。
- 字重 regular、左对齐，从 y 轴上方起读；面板字母加粗，放在 Axes 左上角外侧。
- 结论必须对图中每一行、每一类都成立。有例外就写出来（“on 5 of 6 tasks”），或者改成描述句。
- 标题里的数字必须能在图上读到，并且与正文、表格用同一个舍入。
- 图注第一句重复这个结论，后面写 n、固定条件、误差棒定义和缩写。模板不允许图内标题时，结论只放图注第一句。

| 报幕式（Don’t） | 结论前置（Do） |
| --- | --- |
| Success rate vs. payload | Baseline fails 0.6 kg earlier than ours |
| Ablation study | Removing tactile input doubles slip rate (12% → 25%) |
| Comparison of tracking error | Error drops on all 6 tasks, most on cable routing (−3.8 mm) |
| Sim-to-real results | Real-robot success stays within 5 points of simulation |
| Failure analysis | 9 of 14 failures are grasp slips, none after contact |
| Inference latency of different models | Ours is on the Pareto front at 30 ms |

表中数字为虚构，只示范句式。

### 2.2 色彩系统

| 角色 | HEX | 亮度 L\* | 与白底对比度 | 用途与限制 |
| --- | --- | --- | --- | --- |
| 主色（本文 / 条件 A） | `#004488` | 29 | 9.6:1 | 线、点、柱、文字都可以 |
| 对比色（关键基线 / 条件 B） | `#D55E00` | 54 | 3.9:1 | 线、点、柱；写文字时换加深色 `#B85100`（5.0:1） |
| 第 3 身份色（只在必须时） | `#009988` | 57 | 3.5:1 | 配点线和三角标记；写文字时换 `#00807A`（4.8:1） |
| 强调色 | `#DDAA33` | 73 | 2.1:1 | 关键帧边框、底带、图像上的框和箭头，线宽 ≥ 1.5 pt；不用于白底上的细线和文字 |
| 语义·正向 | `#009988` | 57 | 3.5:1 | 提升、成功、胜；必须同时带 + 号或 ▲ |
| 语义·负向 | `#CC3311` | 46 | 5.2:1 | 下降、失败、负；必须同时带 − 号或 ▼ |
| 墨色 | `#222222` | 13 | 15.9:1 | 文字、坐标轴、个体数据点 |
| 深灰 | `#595959` | 38 | 7.0:1 | 次要文字、引线（灰色文字也可用 `#6B6B6B`，5.3:1） |
| 中灰 | `#8C8C8C` | 58 | 3.4:1 | 其他基线的数据标记、参照线 |
| 浅灰 | `#C8C8C8` | 81 | 1.7:1 | 非主角柱体的填充，必须加 `#222222` 描边 |
| 网格灰 | `#E6E6E6` | 91 | 1.3:1 | 网格、底纹 |

这套颜色在色觉模拟下的实测分离度（CAM02-UCS 色差 ΔE，100% 严重度）：

| 颜色对 | 正常 | 绿色弱 | 红色弱 | 蓝色弱 | 灰度 ΔL\* | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| 主色 `#004488` 与对比色 `#D55E00` | 66 | 63 | 53 | 61 | 25 | 单靠颜色或单靠灰度都能分开 |
| 正向 `#009988` 与负向 `#CC3311` | 59 | 31 | 30 | 65 | 11 | 色弱可分，灰度不可靠，必须加符号 |
| 对比色 `#D55E00` 与第 3 色 `#009988` | 53 | 33 | 26 | 60 | 3 | 灰度下分不开，必须靠线型和标记 |
| 对比色 `#D55E00` 与中灰 `#8C8C8C` | 35 | 29 | 28 | 38 | 4 | 灰度下分不开，必须靠线型和标记 |
| 对比色 `#D55E00` 与负向 `#CC3311` | 13 | 8 | 12 | 9 | 8 | 太接近，不得出现在同一张图 |

使用规则：

- 单张图的高饱和色上限：2 个身份色 + 1 个强调色。第 3 个身份色只在三方对比避不开时启用；≥ 4 条序列时，其余一律中灰加直接标注。
- 颜色、线型、标记、填充同步变化，顺序固定：

| 序列 | 颜色 | 线型（`linestyle`） | 标记 | 柱体纹理（`hatch`） |
| --- | --- | --- | --- | --- |
| 本文 | `#004488` | 实线 `'-'` | 实心圆 `'o'` | 无 |
| 关键基线 | `#D55E00` | 虚线 `(0, (4, 2))` | 空心方 `'s'` | `'////'` |
| 第 3 条 | `#009988` | 点线 `(0, (1, 1.2))` | 实心三角 `'^'` | `'....'` |
| 其余基线 | `#8C8C8C` | 点划线 `(0, (4, 1.5, 1, 1.5))` | 空心菱形 `'D'` | `'xxxx'` |

- 任意两条数据序列的 ΔL\* < 15 时，必须同时改线型和标记，并且直接标注名称。
- 颜色语义全文锁定：同一方法在所有图、表格着色和正文着色里用同一个 HEX。身份色和语义色不在同一张图里混用。
- 连续量用感知均匀的顺序色图（`viridis`、`cividis`）。有符号量（差分图、残差）用发散色图 `RdBu_r`，中心固定在 0（`vmin=-v, vmax=v`），色条刻度含 0。不用 `jet` 和 `rainbow`。
- 自查：`pdftoppm -gray -r 200 -png fig.pdf gray` 看灰度；色弱用 Color Oracle 或 `colorspacious` 模拟。

### 2.3 做减法

| 元素 | Do | Don’t |
| --- | --- | --- |
| 边框 | 只留左、下两条 spine，0.6 pt；图像面板和条带用 `ax.set_axis_off()` 全关 | 四边全框；边框比数据线粗 |
| 网格 | 只开数值轴方向，`#E6E6E6`、0.5 pt、实线、压在数据下面；哑铃图和水平柱开 x 向 | 双向网格；虚线网格；颜色深于 `#D0D0D0` |
| 图例 | 曲线旁、柱尾直接标注。只有 ≥ 4 条序列且无处直标时才用图例：无框，放 Axes 外，`fig.legend(loc="outside lower center", ncols=4)` | 带框图例压在数据上；图例顺序与曲线上下顺序不一致 |
| 图上数字 | 每个面板只把 1 个头条数字写在标记旁，其余由坐标轴读出；≤ 2 位有效数字 | 每根柱顶都写数；4 位小数 |
| 刻度 | 每条数值轴 4–6 个带标签的刻度；共享轴的小图只在最左、最下显示刻度标签 | 每个面板重复同样的刻度标签；少于 3 个刻度 |
| 轴范围 | 数据离 spine 至少 1 个标记半径，`ax.margins(0.04)`；柱体从 0 起 | 标记被轴线切掉一半 |
| 文字与线 | 网格线、参照线、曲线都不穿过文字；避不开就给文字加白底 `bbox=dict(facecolor="white", edgecolor="none", pad=1)` | 标注压在曲线或网格线上 |
| 对齐 | 同一行面板共用上沿和基线；同一批单栏图用同一个 `figsize`；面板字母在同一位置 | 逐张手调宽高 |

空间不够时按这个顺序删：图例 → 次要注释 → 重复的刻度标签 → 轴标签里的重复词。最后才动字号，且不得低于 7 pt。

### 2.4 跨领域可读性：图中不可省略的 8 项

| 信息 | 写在哪 | 写法 |
| --- | --- | --- |
| 指标方向 | 水平文字里（x 轴标签、表头、标题）用 ↑ / ↓ | 旋转 90° 的 y 轴标签里不放箭头，它会跟着文字一起转。改在面板角上放正立提示“↓ lower is better”，每行面板一次 |
| 基准线 / 真值参照 | 0.8 pt 参照虚线，旁边直接标名 | 写它是什么（“human teleop 92%”“ground truth”“chance 25%”），不写“baseline”这种角色名 |
| 相对谁 | 轴标签 | “Error vs. ground truth (mm)”或“Δ success vs. baseline (points)”；相对基线和相对真机不放在同一条轴上 |
| 差异放大倍数 | 差分图面板角或色条标签 | “2× diff”；同一组对比用同一倍数、同一色条范围 |
| 物理与时间单位 | 每个轴标签的括号里 | N、N·m、mm、rad、s、ms、Hz、kg；百分点之差写“points”，不写 % |
| 坐标与动作方向 | 图像面板内 | 坐标系三轴小箭头（标 x / y / z），运动方向箭头，比例尺（“10 mm”） |
| 真实 vs. 仿真 | 面板角标签或行标题 | 文字“Real”/“Sim”，再用边框线型区分（Real 实线、Sim 虚线），不只靠颜色 |
| 样本量与误差定义 | 面板内或图注 | “n = 5 seeds”“20 real trials per task”“band = min–max”“bars = 95% CI” |

缩写第一次出现时写全称。任务名用自然语言（“Peg insert”），不用代码里的标识符（`peg_ins_v2`）。

## 3. 1:1 印刷尺寸、字号与元素参数表

`figsize` 的宽度等于目标模板的实测栏宽，LaTeX 里用 `width=\columnwidth` 或 `width=\textwidth` 引入，缩放比恒为 1，图内的 8 pt 印出来就是 8 pt。

### 3.1 三个宽度档位

| 档位 | 单栏宽 | 通栏宽 | 起点值（pt） | 核实情况 |
| --- | --- | --- | --- | --- |
| IEEE 系双栏 | 3.3–3.5 in | 6.9–7.16 in | 252 / 516（3.49 / 7.14 in） | ICME 2027 模板说明：栏宽约 3.49 in，版心宽约 7.14 in，栏间距 0.166 in |
| CVPR 系双栏 | 3.3 in 左右 | 6.9 in 左右 | 237.14 / 496.86（3.28 / 6.88 in） | CVPR 2027 官方 author kit 编译实测：`\columnwidth` = 237.13594 pt，`\textwidth` = 496.85625 pt |
| 单栏宽版 | 无 | 约 5.5 in | 397.48（5.50 in） | 按 5.5 in 标称值换算，未实测 |

- 这三档只是起点。ICRA、IROS、RA-L、RSS、CoRL、NeurIPS、ICLR、T-RO、IJRR 的模板每年可能调整，开工前在当年模板里实测并登记到下表。
- IEEE 官方写的 3.5 in / 7.16 in 是 21 / 43 picas 按每英寸 72 pt 折算；TeX 按每英寸 72.27 pt，所以同样的 252 / 516 pt 在 LaTeX 里是 3.487 / 7.140 in。两者差 0.4%，不影响可读性，但以实测为准。

版面实测登记表（每投一个新会议加一行）：

| 会议与年份 | 版式 | `\columnwidth` | `\textwidth` | 页数上限 | 核实日期 |
| --- | --- | --- | --- | --- | --- |
| ICME 2027 | 双栏，US Letter，IEEE SPS 模板（`ieeeconf.cls`） | 约 3.49 in（模板说明，待本地实测） | 约 7.14 in（模板说明，待本地实测） | 6 页，含正文、图和参考文献 | 2026-12-24 |
| CVPR 2027 | 双栏，US Letter（`cvpr.sty`） | 237.14 pt = 3.281 in | 496.86 pt = 6.875 in | 以当年征稿通知为准 | 2026-12-24 |

### 3.2 1:1 出图流程

1. 在目标模板正文里临时加一行 `\typeout{columnwidth=\the\columnwidth, textwidth=\the\textwidth}`，编译后在 `.log` 里读出 pt 值。
2. 换算：英寸 = pt ÷ 72.27。不要除以 72。
3. 把实测值交给样式文件：`S.use(columnwidth_pt=252.0, textwidth_pt=516.0)`，然后 `figsize=S.figsize("col", 2.4)` 或 `S.figsize("text", 2.2)`。
4. LaTeX 里单栏图写 `\includegraphics[width=\columnwidth]{fig.pdf}`，通栏图用 `figure*` 加 `width=\textwidth`。不写 `scale=`，不写 `width=0.9\columnwidth`。
5. 需要比栏宽窄的图（两张并排各占 0.48 版心宽）时，`figsize` 也按同一比例出：`S.figsize(0.48, 2.0)`，LaTeX 写 `width=0.48\textwidth`。
6. 验证：`pdfinfo fig.pdf` 的 Page size 除以 72 应等于目标英寸，误差小于 0.01 in。`pdfinfo` 用的是 1/72 in 的点，3.487 in 的图显示为 251.06 pts，不是 252。

按这个流程做过一次端到端测试：252 pt 栏宽的双栏文档里，单栏图和通栏图引入后文字宽度与原图逐字相同，缩放比 1.0000。

### 3.3 字号（印刷 100% 尺寸）

| 元素 | 推荐 | 范围 | 参数 |
| --- | --- | --- | --- |
| 面板字母 a、b、c | 9 pt 加粗 | 9–10 pt | `S.panel_letter(ax, "a")` |
| 子图标题（结论句） | 8 pt | 8–9 pt | `axes.titlesize` |
| 坐标轴标签 | 8 pt | 8–9 pt | `axes.labelsize` |
| 刻度标签 | 7 pt | 7–8 pt | `xtick.labelsize`、`ytick.labelsize` |
| 直接标注、图例、图内注释 | 7 pt | 7–8 pt | `legend.fontsize`、`fontsize=` |
| 图像条带内的时间戳、比例尺数字 | 6.5 pt | 6–7 pt | 只有这一类允许低于 7 pt |

- 可读下限：承载论证的文字 7 pt，条带内的辅助文字 6 pt。低于 6 pt 的文字不出图。
- 全图只用三档字号加面板字母。标签放不下时改布局或缩短文字，不临时加一档更小的字号。
- 单栏 3.3–3.5 in 的图用 8 / 7 / 7；通栏图和 5.5 in 宽版可以整体升一档到 9 / 8 / 8：`S.use(..., base=9)`。
- IEEE Author Center 建议图内文字在成品尺寸下约 9–10 pt；ICME 2027 模板的图注是 8 pt、正文 10 pt。所以空间允许就取范围上限，图内最大字号不超过正文字号。
- 字体用 IEEE 推荐的 Helvetica 或 Arial，全文所有图表同一套字体和字号。

### 3.4 线宽、标记与透明度

| 元素 | 推荐 | 范围 | 参数 |
| --- | --- | --- | --- |
| 主曲线（本文） | 1.3 pt | 1.2–1.6 pt | `lines.linewidth` |
| 辅曲线（基线） | 1.0 pt | 0.9–1.2 pt | `lw=1.0` |
| 个体运行细线 | 0.5 pt，alpha 0.35 | 0.4–0.6 pt | `lw=0.5, alpha=0.35` |
| 基准 / 参照虚线 | 0.8 pt，`(0, (4, 2))` | 0.7–0.9 pt | `ax.axhline`、`ax.axvline` |
| 坐标轴与刻度线 | 0.6 pt，刻度长 2.5 pt | 0.5–0.8 pt | `axes.linewidth`、`xtick.major.size` |
| 网格线 | 0.5 pt，`#E6E6E6` | 0.4–0.5 pt | `grid.linewidth` |
| 误差棒 | 0.8 pt，帽宽 2 pt | 0.7–1.0 pt | `elinewidth=0.8`、`errorbar.capsize` |
| 区间带 | alpha 0.18，无边线 | 0.15–0.25 | `fill_between(alpha=0.18, lw=0)` |
| 柱体 | 宽 0.62，描边 0.6 pt | 宽 0.55–0.70 | `width=0.62`、`patch.linewidth` |
| 纹理线 | 0.5 pt | 0.4–0.6 pt | `hatch.linewidth` |
| 折线上的标记 | 直径 4 pt，边线 0.7 pt | 3.5–5 pt | `lines.markersize` |
| 汇总 / 帕累托散点（N ≤ 30） | `s=16`–`30`，不透明 | 直径 4–5.5 pt | `ax.scatter(s=20)` |
| 个体种子 / 试次点 | `s=7`，`#222222`，alpha 0.75 | `s=6`–`9` | 均匀错开，不随机抖动 |
| 密集散点（N > 200） | `s=5`，alpha 0.4 | alpha 0.3–0.5 | 加 `rasterized=True` |
| 图像上的框和箭头 | 1.5 pt，强调色 | 1.2–2.0 pt | `linewidth=1.5` |

任何线不细于 0.4 pt。

### 3.5 高度与版面预算

- 单栏统计图高 2.2–2.6 in（高宽比 0.62–0.75）；通栏多联图高 1.8–2.4 in，超过 2.6 in 要有明确理由。
- 一张通栏图占掉 2 × 高度的栏长。预算公式：可用栏长 = 页数 × 栏数 × 版心高；图表连同图注占 25%–35%。
- 以 ICME 2027 为例：6 页 × 2 栏 × 9.31 in ≈ 112 栏英寸，30% 约 33 栏英寸。1 张单栏头图（2.9）+ 1 张通栏方法图（2 × 2.7）+ 3 张单栏结果图（3 × 2.9）+ 2 张表（2 × 2.5）= 22 栏英寸，仍在预算内。括号内的高度已含约 0.5 in 图注。

## 4. Matplotlib 配置模板与导出 QA

每个绘图脚本开头调用 `S.use(...)`，结尾调用 `S.save(fig, path)`：导出的是矢量 PDF，页面宽度等于栏宽，字体是嵌入的 TrueType。下面的代码在 Matplotlib 3.11 上实跑通过。

### 4.1 `style_setup.py`（核心部分）

```python
"""style_setup.py —— 机器人论文 Matplotlib 统一样式（跨会议复用）"""
import matplotlib as mpl
from cycler import cycler

# ---- 1. 版面宽度：不写死会议。先在目标 LaTeX 模板里实测，再传给 use() ----
TEX_PT_PER_IN = 72.27   # TeX 的 pt：1 in = 72.27 pt（Matplotlib 字号用的是 1/72 in，两者不同）
PRESETS = {             # 三个基准档位（栏宽 pt, 版心宽 pt），只当起点用
    "ieee_2col": (252.0, 516.0),    # IEEE 系双栏：3.49 / 7.14 in
    "cvpr_2col": (237.14, 496.86),  # CVPR 系双栏：3.28 / 6.88 in
    "wide_1col": (397.48, 397.48),  # 单栏宽版（NeurIPS / ICLR / CoRL 类）：5.50 in
}
_PAGE = {"col": 252.0 / TEX_PT_PER_IN, "text": 516.0 / TEX_PT_PER_IN}


def set_page(columnwidth_pt, textwidth_pt=None):
    """登记版面宽度（pt）。单栏版式只给一个数。"""
    _PAGE["col"] = columnwidth_pt / TEX_PT_PER_IN
    _PAGE["text"] = (textwidth_pt or columnwidth_pt) / TEX_PT_PER_IN


def figsize(width="col", height=None, aspect=0.68):
    """返回 1:1 印刷尺寸 (宽, 高)，单位 in。width: "col" | "text" | 0~1 的版心宽度占比。"""
    w = _PAGE.get(width) if isinstance(width, str) else float(width) * _PAGE["text"]
    return (w, height if height is not None else w * aspect)


# ---- 2. 色彩系统：色盲友好；主对比双色在灰度下亮度差 ΔL* = 25 ----
C = {
    "ours": "#004488",        # 主色：本文方法 / 条件 A
    "base": "#D55E00",        # 对比色：关键基线 / 条件 B
    "third": "#009988",       # 第 3 个身份色，只在必须时用
    "accent": "#DDAA33",      # 强调色：高亮框、底带、图像上的标注；不用于细线和文字
    "pos": "#009988",         # 语义色·正向（提升 / 成功）
    "neg": "#CC3311",         # 语义色·负向（下降 / 失败）；不与 base 同图出现
    "ink": "#222222",         # 文字、坐标轴
    "gray_dark": "#595959",   # 次要文字、引线
    "gray_mid": "#8C8C8C",    # 其他基线的数据标记、参照线
    "gray_light": "#C8C8C8",  # 非主角柱体的填充
    "grid": "#E6E6E6",        # 网格、底纹
}
# 用系列颜色写文字时换成这些加深色，保证与白底对比度 >= 4.5:1
TEXT = {"ours": "#004488", "base": "#B85100", "third": "#00807A",
        "pos": "#00807A", "neg": "#CC3311", "gray_mid": "#6B6B6B"}
# 颜色、线型、标记、实心/空心同步变化；顺序固定：本文 → 关键基线 → 第 3 条 → 其余基线
SERIES = [
    dict(key="ours", ls="-", marker="o", filled=True),
    dict(key="base", ls=(0, (4, 2)), marker="s", filled=False),
    dict(key="third", ls=(0, (1, 1.2)), marker="^", filled=True),
    dict(key="gray_mid", ls=(0, (4, 1.5, 1, 1.5)), marker="D", filled=False),
]
HATCHES = ["", "////", "....", "xxxx"]   # 柱体填充纹理，顺序同上

# ---- 3. 字号阶梯（pt，印刷 100% 尺寸）：全图只用这三档 + 面板字母 ----
FS = {"label": 8.0, "annot": 7.0, "tick": 7.0, "panel": 9.0}
MIN_FS = 7.0   # 可读下限；6 pt 只留给图像条带内的时间戳、比例尺数字


def use(columnwidth_pt=None, textwidth_pt=None, base=8.0):
    """写入全局 rcParams。base: 标题与轴标签字号，单栏用 8，通栏或 5.5 in 宽版可用 9。"""
    if columnwidth_pt is not None:
        set_page(columnwidth_pt, textwidth_pt)
    FS.update(label=base, annot=base - 1, tick=base - 1, panel=base + 1)
    mpl.rcParams.update({
        # ---- 字体：无衬线优先，缺字体时按顺序回退 ----
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans",
                            "Nimbus Sans", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",   # 公式符号也用无衬线
        "mathtext.default": "regular",      # 单位、下标不自动变斜体
        "axes.unicode_minus": True,         # 负号用 U+2212，而不是连字符
        "font.size": FS["annot"],
        "axes.titlesize": FS["label"],
        "axes.titleweight": "regular",
        "axes.titlelocation": "left",       # 结论式标题左对齐，从 y 轴上方起读
        "axes.titlepad": 4.0,
        "axes.labelsize": FS["label"],
        "axes.labelpad": 2.5,
        "xtick.labelsize": FS["tick"],
        "ytick.labelsize": FS["tick"],
        "legend.fontsize": FS["annot"],
        "figure.titlesize": FS["label"],
        # ---- 字体嵌入：TrueType（Type 42），不产生 Type 3 字体 ----
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        # ---- 坐标轴与刻度：去掉上、右边框 ----
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.6,
        "axes.edgecolor": C["ink"],
        "axes.labelcolor": C["ink"],
        "text.color": C["ink"],
        "xtick.color": C["ink"],
        "ytick.color": C["ink"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.minor.size": 1.5,
        "ytick.minor.size": 1.5,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "xtick.major.pad": 2.0,
        "ytick.major.pad": 2.0,
        # ---- 轻量网格：只开 y 向，压在数据下面 ----
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "grid.color": C["grid"],
        "grid.linewidth": 0.5,
        "grid.linestyle": "-",
        # ---- 线、标记、误差棒、填充 ----
        "lines.linewidth": 1.3,
        "lines.markersize": 4.0,
        "lines.markeredgewidth": 0.7,
        "errorbar.capsize": 2.0,
        "patch.linewidth": 0.6,
        "hatch.linewidth": 0.5,
        "axes.prop_cycle": cycler(color=[C[s["key"]] for s in SERIES]),
        # ---- 图例：无框、紧凑（优先直接标注，图例只做兜底）----
        "legend.frameon": False,
        "legend.handlelength": 1.8,
        "legend.handletextpad": 0.5,
        "legend.labelspacing": 0.3,
        "legend.columnspacing": 1.0,
        "legend.borderaxespad": 0.2,
        # ---- 布局：画布尺寸就是印刷尺寸，由 constrained_layout 在画布内排版 ----
        "figure.figsize": figsize("col", 2.4),
        "figure.dpi": 150,                              # 只影响屏幕预览
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.w_pad": 0.02,        # 画布边缘留白，in
        "figure.constrained_layout.h_pad": 0.02,
        "figure.constrained_layout.wspace": 0.03,       # 子图间距，占子图宽度的比例
        "figure.constrained_layout.hspace": 0.03,
        # ---- 导出：不裁切、白底；600 dpi 用于栅格化元素和 imshow 重采样 ----
        "savefig.dpi": 600,
        "savefig.bbox": "standard",                     # 不用 "tight"，保证多图宽度一致
        "savefig.pad_inches": 0.0,
        "savefig.facecolor": "white",
        "savefig.transparent": False,
        "image.interpolation": "nearest",               # 传感器原图不做平滑插值
    })
```

完整文件另有 6 个辅助函数：

| 函数 | 作用 |
| --- | --- |
| `S.style(i)` | 第 i 条序列的颜色、线型、标记、实心或空心，直接解包给 `ax.plot(**S.style(0))` |
| `S.panel_letter(ax, "a")` | Axes 左上角外侧的加粗面板字母，偏移量用 pt |
| `S.better(ax, "lower")` | 面板角上的正立方向提示“↓ lower is better”，带白底 |
| `S.label_line_end(ax, line, key="ours")` | 曲线末端直接标名，文字用加深色 |
| `S.fixed_axes(fig, left, right, bottom, top)` | 按固定英寸边距放 Axes，用于多图数据区对齐 |
| `S.save(fig, path, strict=False)` | 先体检再导出；`strict=True` 时有问题就报错不出图 |

最小用法：

```python
import matplotlib.pyplot as plt
import style_setup as S

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)        # 目标模板的实测值
fig, ax = plt.subplots(figsize=S.figsize("col", 2.4))
line, = ax.plot(x, y, **S.style(0))
S.label_line_end(ax, line, "Ours", key="ours")
ax.set_xlabel("Normal force (N)")
ax.set_ylabel("Tracking error (mm)")
S.better(ax, "lower")
ax.set_title("Error stays below 1 mm up to 8 N")
S.save(fig, "figs/fig3_force_curve.pdf", strict=True)
```

### 4.2 导出标准

| 图的内容 | 格式 | 要求 |
| --- | --- | --- |
| 纯图表、框图 | 矢量 `.pdf` | `S.save(fig, "x.pdf")`；不经过 PNG 或 JPG 中转 |
| 含真机照片、仿真渲染、传感器图像的混合图 | `.pdf`，位图嵌在里面 | 照片和渲染：源图像素 ≥ 300 × 印刷英寸（1.5 in 宽的帧至少 450 px）。含细线或文字的截图、线稿：≥ 600 × 印刷英寸 |
| 密集散点（> 10⁴ 个标记） | `.pdf`，标记层栅格化 | 该层加 `rasterized=True`，按 `savefig.dpi = 600` 栅格化；坐标轴和文字保持矢量 |
| 触觉、深度、差分等传感器图 | 同上 | `interpolation="nearest"`，不做平滑；同一组对比共用 `vmin` / `vmax` 和一条色条 |

- IEEE 对非矢量图的要求是彩色和灰度图 300 dpi 以上、黑白线稿 600 dpi 以上；RAS 会议的投稿系统把彩色和灰度图降采样到 300 dpi、单色图到 600 dpi。
- Matplotlib 在 `interpolation` 不是 `"none"` 时，会把位图重采样到 `savefig.dpi`。实测：160 × 120 px 的源图放进 1.55 in 宽的面板，嵌入后是 928 × 696 px、600 ppi；设成 `"none"` 则原样嵌入，只有 103 ppi。
- 所以 `pdfimages -list` 报的 ppi 只说明嵌入分辨率，不能证明源图够清晰。源图分辨率要单独算：源像素 ÷ 印刷英寸。
- 只含照片的图把 `savefig.dpi` 降到 300 可以明显减小文件；含线稿或文字截图的保持 600。

### 4.3 布局与防裁切

| 策略 | 何时用 | 写法 | 代价 |
| --- | --- | --- | --- |
| `constrained_layout`（模板默认） | 单张图、多面板、带色条、带 Axes 外图例 | rcParams 已开启，或 `plt.subplots(layout="constrained")` | 数据区大小随标签长短变化，两张图的数据区不一定对齐 |
| 固定英寸边距 | 多张同宽图上下相邻，要求数据区左右对齐且等宽；批量生成同构图 | `ax = S.fixed_axes(fig, left=0.50, right=0.08, bottom=0.40, top=0.26)`，或等价的 `fig.subplots_adjust` | 标签变长不会自动让位，只能靠体检发现越界 |
| `bbox_inches="tight"` | 只用于没有坐标轴的纯图像面板，或交给别人自由排版的独立图 | `fig.savefig(path, bbox_inches="tight")` | 输出页面宽度不再等于 `figsize` |

- 批量出论文图时不用 `bbox_inches="tight"`。实测：同为 3.487 in 的画布，不开 `constrained_layout` 时，tight 把短标签的图裁成 3.08 in，把带长标注的图撑到 4.19 in。用 `width=\columnwidth` 引入后，前者被放大 13%（8 pt 变 9.1 pt），后者被缩小 17%（8 pt 变 6.7 pt）。
- 模板用 `savefig.bbox = "standard"`：页面尺寸恒等于 `figsize`，但超出画布的文字会被直接切掉，所以导出前必须体检。
- 实测固定边距的效果：y 轴标签一短一长的两张图，`S.fixed_axes` 下数据区位置完全相同；`constrained_layout` 下左边界分别在画布的 12.6% 和 16.5%。
- `tight_layout()` 不与 `constrained_layout` 混用。

### 4.4 自动体检

`figcheck.audit_figure(fig)` 在导出前检查四件事：文字超出画布、文字互相重叠、字号低于下限、字体缺字。`S.save` 会自动调用它。

```python
import itertools
import warnings


def audit_figure(fig, min_pt=7.0, tol_px=1.0):
    """返回问题列表，空列表表示通过。在所有元素画完之后、savefig 之前调用。"""
    if not hasattr(fig.canvas, "get_renderer"):     # 非 Agg 后端时换成 Agg 画布
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        FigureCanvasAgg(fig)
    renderer = fig.canvas.get_renderer()
    drawn = []
    original = renderer.draw_text

    def spy(gc, x, y, s, prop, angle, ismath=False, mtext=None):
        if mtext is not None and mtext not in drawn:
            drawn.append(mtext)                 # 只记录真正画出来的文字
        return original(gc, x, y, s, prop, angle, ismath=ismath, mtext=mtext)

    renderer.draw_text = spy
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fig.draw(renderer)                  # 触发布局，constrained_layout 在这一步生效
    finally:
        del renderer.draw_text

    fb = fig.bbox                               # 画布边界，单位像素
    boxes, problems = [], []
    for w in caught:                            # 字体里没有的符号会被画成方框
        if "missing from" in str(w.message):
            problems.append("缺字：" + str(w.message).splitlines()[0])
    for t in drawn:
        s = " ".join(t.get_text().split())
        bb = t.get_window_extent(renderer)
        if not s or bb.width == 0 or bb.height == 0:
            continue
        boxes.append((s, bb, t))
        over = max(fb.x0 - bb.x0, bb.x1 - fb.x1, fb.y0 - bb.y0, bb.y1 - fb.y1)
        if over > tol_px:
            problems.append(f"越界：“{s[:30]}”超出画布 {over / fig.dpi * 72:.1f} pt")
        if t.get_fontsize() < min_pt - 1e-6:
            problems.append(f"字号过小：“{s[:30]}”为 {t.get_fontsize():.1f} pt，下限 {min_pt:g} pt")
    # 两两检查外接矩形是否相交；旋转 45° 之类的文字按外接矩形判断，可能误报
    for (s1, b1, _), (s2, b2, _) in itertools.combinations(boxes, 2):
        w = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
        h = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
        if w > tol_px and h > tol_px:
            problems.append(f"重叠：“{s1[:20]}”与“{s2[:20]}”")
    return problems
```

它查不出文字压在数据上、标注引线指错对象这类问题，这些留给第 6 节的目视检查。

导出后的命令行检查：

```bash
pdffonts fig.pdf                          # type 列不能出现 Type 3，emb 列必须全是 yes
pdffonts paper.pdf | grep -i "type 3"     # 整篇论文再查一遍，没有输出才算通过
pdfinfo fig.pdf | grep "Page size"        # 宽度 ÷ 72 = 目标英寸
pdfimages -list fig.pdf                   # 每张嵌入位图的像素数和 x-ppi / y-ppi
pdftoppm -gray -r 200 -png fig.pdf gray   # 灰度预览
python figcheck.py --widths 3.487,7.140 figs/*.pdf paper.pdf   # 宽度 + 字体 + 位图一次查完
```

- Matplotlib 默认设置导出的 PDF，`pdffonts` 显示 Type 3；用本模板后显示 CID TrueType，emb 和 sub 两列都是 yes。经 pdfLaTeX 引入后字体类型不变。
- `figcheck.py` 会递归检查被 `\includegraphics` 嵌进论文的每张图，所以对最终的 `paper.pdf` 跑一遍能抓出漏网的旧图。
- RAS 会议的投稿系统写明 Type 3 字体不可接受，字体检查不过的文件无法上传；IEEE Xplore 和 ICME 2027 都要求所有字体嵌入。

## 5. 参考图拆解模板与“宽版 / 长文 → 紧凑双栏”降维取舍

参考图按图型归档，只记可以迁移的语法；压版面时保住“一个锚点、一句结论、一个数字”，其余按顺序删、并、换、下沉。

### 5.1 参考图归档字段

| 字段 | 填什么 | 示例（虚构） |
| --- | --- | --- |
| 图型 | 第 1 节 9 类之一 | 关键帧条带 + 力曲线 |
| 出处 | 会议、年份、图号和链接 | 某双栏会议 Fig. 3 |
| 论证痛点 | 这张图替作者解决了读者的哪个“不信” | 读者不信接触瞬间的力峰值被压住了 |
| 版面 | 栏宽、高度、面板数 | 通栏，高约 2.3 in，5 帧 + 1 条曲线 |
| 配色与层级亮点 | 用了几个高饱和色，主角怎么突出 | 全图只有接触帧的边框和曲线峰值用同一个强调色 |
| 可借鉴语法 | 与素材无关、能迁移的规则 | 帧与曲线共用时间轴，竖线把每一帧钉在曲线上 |
| 不可照搬元素 | 独特插画、硬件渲染构图、图标 | 机械臂的渲染视角和手绘图标 |
| 用到我的哪张图 | 论文与图号 | 当前论文 Fig. 4 |

- 按图型建目录或标签（`refs/filmstrip/`、`refs/dumbbell/`），不按机构。
- 每张参考图只提 1–2 条可迁移语法，提不出来就不归档。
- 可以学的四样：构图（主角位置、阅读顺序）、层级（谁上色、谁变灰）、图型映射（什么数据关系用什么图）、标注逻辑（在哪直标、标什么）。
- 不照搬的四样：具体插画、渲染视角与构图、图标、成套的配色与字体搭配。
- 公开仓库里只放许可允许再分发的原图（如 CC BY），并写明作者、出处、许可和改动；许可不允许的只放链接。

### 5.2 压进紧凑双栏的取舍

先按 3.5 节的公式算出图表总预算，再按下表分配。

| 动作 | 对象 | 做法 |
| --- | --- | --- |
| 保 | 头图里那一处反差；方法图里本文改动的模块；主结果图 | 锚点面板的印刷尺寸不缩。宁可删掉旁边的面板，也不整体缩小 |
| 删 | 头图里的方法流程、装饰性渲染、第 2 个以后的示例场景；架构图里标准组件的内部结构、张量维度、超参数；重复的图例和轴标签 | 删之前做“遮挡测试”：遮住它，标题里的结论还成立，就删 |
| 并 | 多张同构小图；头图与方法概览；多张小表 | 同构小图并成共享 y 轴的小图矩阵，只留一组刻度标签。头图与方法概览并成一张通栏图，左 1/3 放冲突、右 2/3 放方法。小表并成一张表加一个胜负矩阵 |
| 换 | 占地大的图型 | 分组柱换哑铃图（每行 0.20 in）。多条训练曲线换成终值点图加一条代表曲线。雷达图换胜负矩阵。4 × 6 的定性网格换成 1 行关键帧条带 |
| 下沉 | 全量定性结果、逐任务曲线、超参数表、失败案例全集、次要消融 | 放附录、补充材料或项目页，正文留一句指向（“per-task curves in Appendix B”） |

- 通栏架构图从高 3.5 in 压到 2.0–2.4 in：模块 ≤ 7 个，单行从左到右，箭头不折返，每个框 ≤ 3 个词。
- 超大 Teaser 压成单栏、高 2.2–2.6 in：只留“1 个场景 × 2 种结果 + 1 个数字”。多任务展示挪到实验节的关键帧条带。
- 字号不随版面缩小。压缩后按新宽度重新 1:1 出图，仍是 8 / 7 / 7。把 5.5 in 的宽版图直接用 `width=\columnwidth` 塞进 3.49 in 的栏，缩放比是 0.63，9 pt 会变成 5.7 pt。
- 压缩顺序按收益从大到小：合并头图与方法概览 → 定性网格换条带 → 分组柱换哑铃图或表 → 小图矩阵共享轴 → 表格并列。
- 下沉之前先查目标会议的规则。ICME 2027 的补充材料是可选的，审稿人没有义务看，所以支撑主结论的证据不能只放在补充材料里。
- 删面板不能悄悄改变结论的适用范围。删掉失败案例或表现差的任务时，正文保留它的数字，或明确指向附录。

## 6. 出图后“3 秒盲测”与投前 QA 检查清单

每张图先过 3 秒盲测，再过技术排查和一致性核对；诚信红线任何一条不过，图不进论文。

### 6.1 3 秒盲测

把 PDF 按 100% 缩放显示，或按实际尺寸打印；遮住正文，只看图和图注 3 秒，然后回答：

- [ ] 这张图的结论是什么？能复述出标题或图注第一句。
- [ ] 谁和谁在比，哪一方更好？能指出本文和对照，并说出方向。
- [ ] 差多少，单位是什么？能说出一个带单位的数字。

找一位不做这个课题的人来测。任何一题答不出，回到第 1、2 节改图，不要靠改图注补救。

### 6.2 技术与排版排查

- [ ] `S.save(..., strict=True)` 无报错：没有文字越界、重叠、缺字。
- [ ] 最小字号 ≥ 7 pt（条带内辅助文字 ≥ 6 pt），全图不超过 3 档字号。
- [ ] 页面宽度等于实测栏宽或版心宽：`python figcheck.py --widths <栏宽>,<版心宽> figs/*.pdf` 全部 OK。
- [ ] 同一栏宽的图物理宽度完全一致；LaTeX 里只有 `width=\columnwidth` 和 `width=\textwidth` 两种写法。
- [ ] `pdffonts paper.pdf` 没有 Type 3，emb 列全是 yes。
- [ ] 灰度预览下每条序列仍能分开；色弱模拟下主对比双色能分开。
- [ ] 单张图的高饱和色不超过 2 个身份色 + 1 个强调色；颜色语义与全文其他图表一致。
- [ ] 没有线穿过文字；标记没有被轴线切掉；柱图的数值轴从 0 起。
- [ ] 位图源像素达标：照片和渲染 ≥ 300 × 印刷英寸，线稿和截图 ≥ 600 × 印刷英寸。
- [ ] 指标方向、单位、参照线名称、Real / Sim 标识、放大倍数都写在图里。
- [ ] 按 100% 尺寸打印一页，正常阅读距离下最小的文字能读清。
- [ ] 双盲投稿：照片和截图里没有实验室名、机构标志、可识别的人脸、带作者信息的路径或水印。

### 6.3 学术一致性核对

- [ ] 图中每个数字与正文、表格逐一相同，舍入位数相同。图和表由同一个结果文件生成。
- [ ] 图中方法和任务的顺序与表格相同；按 Δ 重排时在图注里说明。
- [ ] 负号是 U+2212（−），不是连字符；百分点和百分比没有混用。
- [ ] 直接标注和图例里的方法名与正文、表格拼写完全相同，包括大小写和连字符。
- [ ] 误差棒或区间带写明是 SD、SEM、95% CI 还是 min–max，并写明 n 是种子数还是真机试次数。
- [ ] 成功率写出 k/n；各方法的 n 不同时分别标注。
- [ ] 标题里的结论对图中每一行都成立，例外已写明。
- [ ] 平滑窗口、归一化基准、截取的时间段都写在图注里。

### 6.4 诚信红线

- [ ] 坐标轴没有不当截断：柱图从 0 起；非 0 起点的轴有显眼标注；并排对比的面板共用同一轴范围。
- [ ] 没有隐藏失败种子或异常试次：个体点全部可见；确有排除的，写明排除规则和数量。
- [ ] 关键帧和定性样例不是只挑有利的：写明选取规则（如“20 次试验中的第 3 次，随机抽取”），并呈现失败样例。
- [ ] 对比双方条件可比：试次数、训练预算、硬件相同；不可比的分面呈现并标注。
- [ ] 差分放大、对比度增强、裁切都在图或图注里写明，并且对所有方法一致。
- [ ] 误差棒的定义没有省略；未平滑的原始曲线能在附录里查到。

## 7. 非数据图的画法：头图、框图、关键帧条带

头图、框图和条带与数据图用同一套字号、色板和 1:1 宽度；下面先列 8 篇论文里这三类图的做法，再给共同规则和配套模板。

### 7.1 参考图观察

以下每张图都在 2026-12-24 打开原图看过，只记可迁移的语法。

| 论文与图 | 图型 | 解决的论证痛点 | 可借鉴的语法 |
| --- | --- | --- | --- |
| [UMI](https://arxiv.org/html/2402.10329) Fig. 1 | 头图 | 一眼说明“手持采集的数据能迁移到多环境、多动作、多机器人” | 各块的小标题连起来是一句话；左侧一张主照片约占 1/4 宽，右侧用等大的小图铺量；每张小图左下角一个词的标签；输入侧标题灰色、能力侧标题蓝色 |
| [UMI](https://arxiv.org/html/2402.10329) Fig. 5 | 框图（时序） | 多路传感器的延迟怎么对齐 | 时间轴当骨架；每路信号左侧放图标和频率（10 / 30 / 125 Hz）；观测一种颜色、动作一种颜色；延迟用虚线加双向箭头标出 |
| [UMI](https://arxiv.org/html/2402.10329) Fig. 7 | 关键帧条带 | 长时程任务每一步做了什么 | 一行一个任务，行标题在左上角加粗；每帧底部半透明白条写步骤，首帧 Init、末帧 Final；帧上叠运动箭头；泛化变体用绿色边框加标签；跳过的步骤用省略号 |
| [OpenVLA](https://arxiv.org/html/2406.09246) Fig. 2 | 框图 | 模型由哪三部分组成，数据怎么流 | 浅灰圆角容器，名称在左上角；模块是圆角框，token 是小药丸；颜色按模态分且全图一致；输入用真实缩略图和带引号的指令；编号 ①②③ 与图注逐条对应；主干画成最大的中性色块 |
| [OpenVLA](https://arxiv.org/html/2406.09246) Fig. 3 | 柱图 + 任务照片 | 每类泛化测的到底是什么 | 每组柱子正下方放一张该类任务的照片；汇总组加灰色底带；组名下用括号小字解释 |
| [π0](https://arxiv.org/html/2410.24164) Fig. 1 | 头图 | 数据 → 模型 → 三类结果 | 三栏“输入 → 模型 → 结果”；容器用米色、模型块用蓝色，全图只有一处高饱和；每个结果标题里只有一个关键词上色；每类结果配 5 帧小条带 |
| [π0](https://arxiv.org/html/2410.24164) Fig. 3 与微调结果柱图 | 框图；柱图 | 主干与动作头怎么拼；同一模型三种训练方式谁好 | 主干画成横跨 token 块的白色长条，编码器画成梯形，输入从下进、输出从上出；柱图用同一色相，以实心、斜线、空心区分变体 |
| [Octo](https://arxiv.org/html/2405.12213) 模型架构图 | 框图 | 微调时哪些部分是新加的 | 用细线和大号灰字把图分成“预训练 / 微调”两段；微调段里没变的部分整体变淡，新增部分保持饱和并用虚线框 |
| [HIL-SERL](https://arxiv.org/html/2410.21845) Fig. 2 | 系统闭环框图 | 多进程系统里数据怎么循环 | 浅灰容器分进程；细节面板用放大楔形连到它展开的方框；两种数据来源各一种颜色，贯穿时间轴、箭头和缓存；循环频率写在环形箭头里；可选模块用虚线框 |
| [Adaptive Compliance Policy](https://arxiv.org/html/2410.09309) Fig. 1 | 头图 | 为什么需要各方向不同的刚度 | 照片旁配同视角的线稿，弹簧、力和轨迹只画在线稿上 |
| [Adaptive Compliance Policy](https://arxiv.org/html/2410.09309) Fig. 6、Fig. 8 | 曲线 + 条带；对比条带 | 刚度在哪一刻、沿哪个轴变化；基线具体怎么失败 | 曲线在上、帧在下，共用时间轴并按预测段分格，帧里坐标轴的颜色与曲线颜色一一对应。对比条带的行是方法、列是过程帧加前后对比，失败原因用一个上色短语写在失败行上方，失败区域用同色线圈出 |
| [FACTR](https://arxiv.org/html/2502.17432) Fig. 1 与注意力分析图 | 头图；曲线 + 条带 | 力反馈遥操作加策略泛化；策略何时从看图转向看力 | 头图左半一张系统大图、右半任务网格，“实线 = 力、虚线 = 运动”的箭头图例只定义一次。分析图里基线与本文并排两个容器，本文标题加粗，关键帧用粗边框并用同色箭头连到曲线上的交叉点 |
| [3D-ViTac](https://arxiv.org/html/2410.24091) Fig. 1、Fig. 3、Fig. 4 | 头图；框图；条带 | 触觉信号长什么样、怎么与视觉融合、用在哪 | 每张任务照片角上贴同一时刻的触觉读数小图，全图同一色图；框图里容器底色分模态，罗马数字把照片里的传感器、2D 信号、3D 点一一对应，大括号表示融合；条带里用虚线圈标目标位置，局部放大图用虚线框加引线 |
| [GR00T N1](https://arxiv.org/html/2503.14734) Fig. 2、Fig. 3 | Bento / 系统总览 | 双系统架构与跨本体模块如何解耦 | 两块极简大圆角浅灰主干区分 System 2 与 System 1；彩色方块 Token 竖列贯穿数据流；仅特化模块填浅薄荷绿，冻结主干贴雪花图标，底部虚线回路标迭代步数 |
| [ASPIRE](https://arxiv.org/html/2607.00272) Fig. 1 | Bento Overview | 闭环代码进化与海量技能库真机迁移 | 上半蓝/橙双环闭环（嵌真实 Git-diff 代码框与搜索树），下半绿色 `Skill Library` 从 150+ 缩略墙虚线放大出 4 帧带函数名的关键帧再连真机 |
| [T-Rex](https://arxiv.org/html/2606.17055) Fig. 1、Fig. 3 | Bento Overview（骨架 A） | 多源预训练、三专家模型与触觉异步频率 | 首页左数据 KPI + 中三专家/数据集 + 右任务网格零留白排布；Fig. 3 底部拆出级联去噪卡和 5 Hz / 20 Hz 异步时间轴卡，图例独立虚线框 |
| [Cosmos 3](https://arxiv.org/html/2606.02800) Fig. 1、[RoboTTT](https://arxiv.org/html/2607.15275) Fig. 2 | Bento 能力矩阵；双栏架构 | 全模态能力一眼扫清；训练与推理快权重差异 | 纯 TikZ 线性模态图标复用到 6 张能力卡；RoboTTT 左训练右推理对照，网格色阶加深 + 闪电图标画快权重更新 |
| [Robota-RSI](https://arxiv.org/html/2612.13193) Fig. 1、Fig. 2、[Narcissus](https://arxiv.org/abs/2612.26114) Fig. 1 | Bento Overview（骨架 B） | 一套框架横跨多仿真、多本体与量化增益 | 顶/底 10–12 帧多本体缩略 Dock + 中央浅绿渐变核心卡（燕尾进度条 + 代码药丸）+ 底部带色条竖杠的证据微卡（直嵌微柱图与 `+10.9 pts`、`1.49× faster` 胶囊） |
| [Cosmos-Latent-Policy](https://arxiv.org/abs/2612.23913) Fig. 1 | Bento Overview（骨架 A） | 一图讲完数据、双阶段网关、成绩单与开源 | `01 / 02 / 03` 三栏浅底 Bento 卡片：左栏数据量圆形 KPI，中栏深绿核心网关加 `STAGE 1/2` 对比，右栏直嵌迷你真机成绩表和开源清单 |
| [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172) Fig. 1、Fig. 2 | Bento Overview（骨架 C）；方法对比 | 效率倍率、成功率与零样本真机同框证明 | Fig. 1 中央真机俯拍主场 + 左右四联极简灰红量化微柱（`29.2× fewer`、`25× faster`）+ 底栏 7 帧真机带；Fig. 2 旧方法整体压成浅灰降噪，仅本文上色 |

这些图里不照搬的部分：具体的机器人照片与渲染视角、手绘图标和吉祥物、成套的配色与字体搭配。原图的存放：OpenVLA、Octo、HIL-SERL、Adaptive Compliance Policy、FACTR、3D-ViTac、ASPIRE、T-Rex、Cosmos 3、RoboTTT、GR00T N1 这 11 篇在 arXiv 上以 CC BY 4.0 发布，表中对应的 18 张原图按图型放在仓库的 `refs/` 目录（含 `refs/bento/`），作者、出处和许可见 `refs/README.md`。UMI、π0、Robota-RSI、PyRUA-Coder 1.0、Narcissus、Cosmos-Latent-Policy 用的是 arXiv 非独占分发许可，没有授予第三方再分发的权利，仓库里只给链接。

### 7.2 头图的画法

- 结构三选一。能力展示型：标题行连成一句话，一张主照片加小图网格。系统型：输入 → 模型 → 结果三栏。冲突型：照片 → 机理线稿 → 反差曲线（配套模板 `demo_teaser.py`）。
- 主照片占图宽 25%–40%；其余小图等宽等高，图间距 0.03–0.06 in，组与组之间 ≥ 0.12 in。
- 每张小图一个 1–3 词的标签，压在底部半透明白条上（高 0.17 in，不透明度 0.85）。
- 圈注只圈一处，1.5 pt 强调色。同一组对比图圈同一个位置。
- 高饱和色不超过 2 个。完整看过的 5 张头图都没有放数字；冲突型头图要放数字时只放 1 个，并且从数据里算出来。
- 物理量（力、刚度、轨迹）画在线稿上，不直接画在照片上；线稿与照片用两条细线连起来。

### 7.3 框图的画法

- 方向：数据从左到右，token 或层级从下到上，反馈回路沿底边绕回输入。
- 元素只有四种。模块是圆角框（高 0.30–0.50 in，圆角 0.05 in，线宽 0.8 pt）；数据或 token 是小药丸（0.13 × 0.07 in）；真实输入是缩略图或带引号的文字；分组是浅底色容器，不画边线，标题在左上角加粗。
- 全图只有本文新增或替换的模块用主色实底加白字，其余白底灰边。没变或冻结的部分用虚线框或整体变淡。
- 颜色如果用来区分模态或数据来源，同一类在模块、药丸、箭头上用同一个颜色。
- 连线 0.9 pt 深灰，箭头头部 6 pt，走直角，不交叉。跨容器的线写上信号内容；频率写在容器标题或输入角标里（“Policy · 10 Hz”“1 kHz”）。
- 方框里的文字 ≤ 3 个词、≤ 2 行、7 pt。模块总数通栏 ≤ 9 个，单栏 ≤ 5 个。
- 编号圆标 ①②③ 不超过 4 个，图注按编号逐条解释。

### 7.4 关键帧条带的画法

- 行是方法或任务，列是时刻，每行 4–6 帧。对比的两行取同一组时刻。
- 帧宽 1.1–1.7 in，宽高比 4:3 或 3:2，帧间距 0.05 in。
- 每帧底部一条 1–3 词的说明；右上角时间戳（6.5 pt 白字深底）；首帧左上角标 Real 或 Sim。
- 关键帧用 1.5 pt 强调色边框，曲线上同一时刻画同色竖带，帧与曲线之间用细线钉住。
- 帧等距排列时，曲线 x 轴按“每英寸秒数 = 首末帧的时间差 ÷ 首末帧中心的距离”设置范围，每一帧就正好悬在它那个时刻的正上方。
- 失败只写一个短语，写在失败的那一帧上，边框或圈线用同一个颜色。
- 传感器读数贴在帧的角上，同一组图用同一色图和同一数值范围。
- 选帧规则写进图注：第几次试验、共几次、怎么选的。

### 7.5 全景 Bento Overview（2026 首页一图流）的画法

2026 年英伟达与北美大组的首页 Fig. 1 普遍从“单张框图”进化为 **Bento 卡片式全景仪表盘**，一图同时交代数据规模、核心机制、量化收益与跨本体泛化。按论证重点四选一骨架：

- **骨架 A：`01 / 02 / 03` 三栏全包仪表盘**（`examples/demo_bento_triad.py`，对标 `Cosmos-Latent-Policy`、`T-Rex`）：左栏数据缩略图 + KPI 胶囊（约占 28% 宽），中栏冻结主干 → 本文唯一高亮网关 → 下游策略（约占 40%），右栏内嵌真坐标轴微柱图 + 真机缩略与交付清单（约占 30%）。适合“数据 + 模型 + 开源生态”三位一体的基础模型论文。
- **骨架 B：顶/底多本体 Dock + 中央核心卡 + 底栏三联证据微卡**（`examples/demo_bento_dock.py`，对标 `Robota-RSI`、`Narcissus`、`ASPIRE`）：顶栏 6–10 帧等宽缩略图一行铺开跨本体广度；中段左右输入输出夹中央高亮主卡（配 `Pre-train > Consolidate > Post-train` 燕尾阶段条与代码药丸）；底栏 3–4 张带主色左竖杠的证据微卡，最后一张内嵌微柱图与倍率胶囊。适合通用框架、Harness、Sim-to-Real 进化系统。
- **骨架 C：中央真机主场 + 左右极简量化微柱 + 底栏任务带**（`examples/demo_bento_hero.py`，对标 `PyRUA-Coder 1.0`）：中间放一张洁净真机工作台照 + 方法名 + 双胶囊核心卖点；左翼放 2 组效率/延迟微横柱并直标倍率（`26× fewer`、`16× faster`）；右翼放 2 组域内/零样本微竖柱；底栏 6–7 帧零样本真机任务条带。适合主打实时性、效率倍率或零样本跨硬件冲击力的系统论文。
- **骨架 D：暖米灰具身大模型全景 Bento**（`examples/demo_bento_vla.py`，对标 Physical Intelligence `π0`、Stanford `OpenVLA / LIBERO` 及硅谷具身基础模型 Tech Report）：左列多源机器人数据栈 → 中上燕麦暖米灰 `Pre-Training` / `Post-Training` 双卡（极细虚线十字无外框分割，配可训练火焰/冻结雪花纯矢量状态标与 DPO 偏好对）→ 中下 `Evaluation` 内嵌 3 张圆顶无轴框微柱卡 → 右列纯白底跨本体硬件剪影卡 → 底栏 `Sim & Real` 四步部署时间轴（`t=0 → Grab → Move → Place ✔`）。适合 VLA 预训练 + 后训练对齐旗舰工作。

五条硬性 Bento 规则：

- **浅底细边卡片，禁粗黑框**：卡片底色 `#F6F7F9`、细边 `#DFE3E8`（0.6 pt）、圆角 0.07 in、卡片间距 0.08–0.12 in；用 `01/02/03` 编号徽章或标题前 `0.032 in` 主色短竖杠引导扫视，不靠加粗边框抢戏。
- **单主色 + 旧方法灰化降噪**：全图仍严格遵守 1 个高饱和主色（`#004488`，只给本文核心模块、本文微柱、主增益胶囊）+ 灰阶；冻结模块用虚线框或雪花标，旧范式整体压浅灰。
- **内嵌微柱必须是真坐标轴**：所有定量微图一律通过 `D.plot_axes` 创建真实 Matplotlib Axes 绘制，数值轴从 0 起、最多 2–4 根柱、柱顶直标数字、关掉多余边框与刻度，严禁手画假长度矩形。
- **胶囊徽章克制使用**：每张证据微卡最多 1 个主色或浅底增益胶囊（如 `+10.9 pts`、`1.5× faster`、`zero-shot`），数字必须与正文和实验表逐位一致。
- **Dock 条带统一裁切与角标**：多本体 / 多任务缩略图等宽等高，统一左上角深底白字 6.5 pt 短标签（1–2 词），不在小图上叠加长句。

### 7.6 暖米灰大模型体系、三层莫兰迪语义框图与压暗轨迹叠加

除经典的“白底灰边 + 单一深蓝主色”范式外，针对 **具身基础模型（Foundation-Model VLA）** 与 **多层级闭环长程操作顶刊论文（IEEE T-RO / RSS）**，`style_setup.py` 与 `schematic.py` 内置了三套北美旗舰实验室同源的高级视觉原语：

#### 7.6.1 暖米灰具身大模型 Bento 体系（`S.OATMEAL_BENTO`）

硅谷具身实验室（Physical Intelligence、Stanford、Berkeley 联署 Tech Report）之所以一眼区别于传统工科流程图，核心在于五项克制的平面设计语法（配套模板 [`examples/demo_bento_vla.py`](../examples/demo_bento_vla.py)）：

1. **现代几何无衬线字体栈 + 等宽代码字体**：正文标签统一采用干净的现代无衬线体（`Graphik` / `Inter` / `Helvetica Neue` / `Arial`，严禁混用 `Comic Sans` 等手写体）；张量偏好对或 API 标识切换等宽字体（`JetBrains Mono` / `Consolas` / `DejaVu Sans Mono`）。
2. **燕麦暖米灰圆角容器与低饱和语义色板（`S.OATMEAL_BENTO`）**：
   - 主卡片填燕麦暖米灰 `#EFECE4`、细边 `#D6D1C4`（0.6 pt，圆角 `0.09 in`），卡片内部的子图/指令框填浅象牙白 `#F8F6F1`（`inset_fc`），形成温润的双层纸感；
   - 模块按功能角色赋低饱和粉彩色：丁香淡紫主干 `#E4D3EC`（描边 `#6D597A`）、蜂蜜琥珀动作专家/解码器 `#F6D280`（描边 `#B8841E`）、冷冻视觉编码器冷灰蓝 `#C5D6E2`（描边 `#5A7D95`）；全图最高明度反差留给**深鼠尾草青绿 `#3F7062`**（世界模型 / 本文后训练模块 / 主胜率柱），负向干扰或基线误差用低饱和珊瑚陶土红 `#D87A68`。
3. **极细虚线无外框十字分割**：多阶段训练与评测并排时，绝不在最外围套粗黑大框，只用一纵一横两条 `0.75 pt` 暖灰虚线（`#C4BEB0`，`ls=(0, (3, 2))`）切分象限，卡片顶边挂居中悬浮圆角标题签。
4. **纯矢量可训练/冻结状态标（`D.train_badge`）**：严禁在 Matplotlib 里直接渲染操作系统 Emoji 字体（`🔥` / `❄️` 在导出 PDF 时极易退化为缺字方框或触发 RAS 投稿系统拒收的 Type 3 位图字体）。一律调用 `D.train_badge(ax, x, y, mode="train"|"frozen")` 绘制双层 Bezier 矢量火焰或六枝矢量雪花，或传入 `label="Train"` / `"Frozen"` 自动生成矢量状态胶囊。
5. **圆顶无轴框微柱评测卡（`D.rounded_bar_card`）**：去掉上、右、左三条坐标轴线（Despine），仅保留从 `0` 起的 **3 个干净 Y 轴刻度**（如 `0 / 45 / 90`）与极淡水平参考线；柱体采用底边直角、顶边等比圆角的矢量路径（画在英寸画布上，圆角绝不因坐标轴长宽比而拉伸变形），右上角放浅灰基准名，底部收拢单行紧凑色块图例。

#### 7.6.2 三层莫兰迪语义色系统框图（`S.MORANDI_TIERS`）

当系统横跨“高层 VLM 符号推理 + 中层空间可供性/碰撞规划桥接 + 底层 1 kHz 阻抗控制与闭环恢复”超过 7 个子模块时，单一主色容易让读者迷失层级。此时切换为 **三层莫兰迪语义色分区范式**（配套模板 [`examples/demo_semantic_arch.py`](../examples/demo_semantic_arch.py)）：

- **三层高明度莫兰迪粉彩底区（`S.MORANDI_TIERS`）**：不画压迫感强的深色框，按架构职责将模块填入三套高明度粉彩语义色——`Agent Level` 蜜桃橘（底 `#FFF6F1`、块 `#FCE8DF`、边 `#E09F83`）、`Bridge Level` 鼠尾草绿（底 `#F3FAF4`、块 `#E4F2E6`、边 `#7BB284`）、`Robot Level` 天空蓝（底 `#F2F8FD`、块 `#E3EFFA`、边 `#7BAEDB`）。
- **右下角显式层级色图例 + `① → ④` 彩色编号阶段箭头（`D.tier_legend`）**：在框图右下角固定开辟一块白底细边图例区，上半部分列出 `1 → 4` 四阶段彩色编号箭头（如 `1 State Graph Init`、`2 VLM Planning`、`3 Skill Execution`、`4 Verify & Recover`，用纯矢量圆圈加数字避免特殊字体缺字），下半部分列出三层语义色块钥匙，把复杂闭环画成建筑施工图般秩序井然的阅读动线。
- **内嵌微缩概率先验曲线与等宽 JSON 状态块**：不要在框图里干写公式符号——在 `Bridge Level` 模块内部直接用 `ax.plot` + `ax.fill_between` 画出微缩双峰先验分布曲线 `p(a|s)` 并标出碰撞自由峰值点；在 `Agent Level` 状态图模块内嵌白底深边 `monospace` 等宽 JSON 代码块（如 `{"obj": "red_mug", "pose": [0.42,-0.15], "state": "verified"}`），让审稿人不翻正文即看懂数据结构与先验物理直觉。

#### 7.6.3 压暗真机底图叠荧光轨迹 + 定量胶囊（`D.trajectory_overlay`）

展示后训练对齐（如 DPO / RL）或闭环纠偏对真机动作质量的改善时，拒绝“干放两张静态截图”，改用 **Berkeley / Stanford 经典高对比轨迹叠加画法**（见 [`examples/demo_semantic_arch.py`](../examples/demo_semantic_arch.py) 右栏）：

- **背景压暗 35%（`dim=0.35`）**：将实拍真机照片整体乘 `0.65` 压暗，主动压低实验室背景杂物、线缆与反光干扰，确保前景轨迹达到最高视觉信噪比；对比组必须共用同一机位与同一压暗比例。
- **时间渐变荧光轨迹（紫 → 青 → 黄）**：将末端二维投影轨迹按弧长重采样后，沿时间映射为 `电光紫 (#7029A3) → 荧光青 (#21B8BD) → 柠檬黄 (#FAE838)` 连续渐变线（底层垫一条 `2.3 pt` 半透明暗描边防浅色背景撞色），一眼看出何处停顿、何处折返抖动。
- **起止锚点与右上角定量胶囊**：起点标蓝底白边圆点 + `START` 白底胶囊；基线失败终点标白底红叉 `✕` + `END`，本文成功终点标白底绿五角星 `★` + `END`；面板右上角打一颗**黑底黄边黄字高对比定量胶囊**（如基线 `Strokes: 40` 反复试探抖动 vs. 本文 `Strokes: 8` 一气呵成），让定性真机图瞬间具备定量杀伤力。

### 7.7 配套模板与积木

| 文件 | 图型 | 版面（in） |
| --- | --- | --- |
| `examples/demo_bento_triad.py` | 2026 Bento 骨架 A：`01 / 02 / 03` 三栏全包仪表盘 | 通栏 7.14 × 2.55 |
| `examples/demo_bento_dock.py` | 2026 Bento 骨架 B：顶栏多本体 Dock + 中央核心卡 + 底栏三联微卡 | 通栏 7.14 × 2.82 |
| `examples/demo_bento_hero.py` | 2026 Bento 骨架 C：中央真机主场 + 左右四联量化微柱 + 底栏任务带 | 通栏 7.14 × 2.76 |
| `examples/demo_bento_vla.py` | 2026 Bento 骨架 D：暖米灰具身大模型全景卡（火焰/雪花矢量标 + 圆顶微柱 + 部署时间轴） | 通栏 7.14 × 3.52 |
| `examples/demo_semantic_arch.py` | 顶刊三层莫兰迪语义色系统框图（JSON 块 + 微缩先验 + 显式图例）+ 压暗轨迹定量对比 | 通栏 7.14 × 2.96 |
| `examples/demo_teaser.py` | 头图（冲突型）：照片 → 线稿 → 反差曲线 | 通栏 7.14 × 2.25 |
| `examples/demo_pipeline.py` | 系统框图加反馈回路 | 通栏 7.14 × 2.35 |
| `examples/demo_filmstrip.py` | 两行关键帧条带，下挂力曲线 | 通栏 7.14 × 3.05 |
| `examples/demo_diagnostics.py` | 胜负矩阵 + 失败模式堆叠条 | 通栏 7.14 × 2.05 |
| `examples/demo_gallery.py` | 哑铃图、阶梯柱、响应曲线、帕累托散点 | 通栏 7.14 × 2.25 |

模板里的照片位是灰色或合成像素占位，数据是示例。十个模板合起来覆盖第 1 节与 7.6 节的全部主流图型。

`schematic.py` 提供非数据图的积木，全部画在“英寸画布”上：坐标单位就是印刷英寸，方框高 0.34 印出来就是 0.34 in。

| 函数 | 作用 |
| --- | --- |
| `D.canvas(fig)` | 铺满整张图、以英寸为单位的 Axes |
| `D.plot_axes(fig, x, y, w, h)` | 在英寸坐标处嵌一个普通数据 Axes（曲线或 Bento 微柱） |
| `D.bento_card(ax, x, y, w, h, title, step, accent_bar)` | 2026 浅底细边 Bento 卡片，支持 `01/02/03` 编号徽章或主色左竖杠 |
| `D.pill_tag(ax, x, y, text, role)` | 圆角胶囊徽章（KPI、倍率增益、状态标签或等宽代码 API 药丸） |
| `D.stage_chevrons(ax, x, y, w, h, labels, active)` | 横向互锁燕尾阶段条，`active` 阶段主色高亮 |
| `D.dock_strip(ax, x, y, w, h, tags, title, note)` | 顶/底多本体或多任务等宽缩略图 Dock 条带 |
| `D.train_badge(ax, x, y, mode, label)` | 纯矢量可训练双层火焰（`"train"`）/ 冻结六枝雪花（`"frozen"`）状态标或胶囊，零 Type 3 风险 |
| `D.rounded_bar_card(ax, x, y, w, h, groups, values, ...)` | 无轴框圆顶微柱评测卡：3 个干净 Y 轴刻度、等比圆顶柱体、右上角基准签与底部紧凑图例 |
| `D.tier_legend(ax, x, y, w, h, tiers, phases)` | 右下角显式三层莫兰迪语义色图例 + `① → ④` 彩色编号阶段箭头图例 |
| `D.trajectory_overlay(ax, x, y, w, h, points, strokes_text, ...)` | 35% 压暗场景底图 + 紫→青→黄时间渐变轨迹 + `START`/`END` 矢量标记 + 右上角黑底黄字定量胶囊 |
| `D.box(ax, x, y, w, h, text, role)` | 圆角方框；`role` 支持 `plain`、`new`、`soft`、`data`、`ghost`，以及 `lilac`、`amber`、`world`、`slate`、`agent`、`bridge`、`robot` |
| `D.container(ax, x, y, w, h, title)` | 浅底色分组容器 |
| `D.arrow(ax, p0, p1, text)`、`D.route(ax, points, text)` | 直线箭头；折线箭头，用于直角走线和反馈回路 |
| `D.pills(ax, x, y, n, color)` | 一排 token 药丸 |
| `D.badge(ax, x, y, n)` | 编号圆标 |
| `D.image_slot(ax, x, y, w, h, image, caption, tag, time, border)` | 图像位：居中裁切显示照片，或画占位；带说明条、角标、时间戳、高亮边框 |
| `D.callout(ax, x, y, w, h)` | 图像上的圈注框 |

```python
import matplotlib.pyplot as plt
import style_setup as S
import schematic as D

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)
fig = plt.figure(figsize=S.figsize("text", 2.3))
ax = D.canvas(fig)                                   # 坐标单位 = 英寸
D.container(ax, 1.2, 0.2, 3.2, 2.0, title="Policy · 10 Hz")
enc = D.box(ax, 1.3, 0.4, 0.8, 0.34, "Force encoder", role="new")
trunk = D.box(ax, 2.9, 0.3, 0.7, 1.7, "Transformer\nbackbone")
D.arrow(ax, enc["r"], (2.9, 0.57), color=S.C["ours"])
S.save(fig, "figs/fig2_pipeline.pdf", strict=True, min_pt=6.0)
```

### 7.8 用外部工具画的时候

插画多、需要自由排版的头图和框图，用矢量工具（Figma、Illustrator、draw.io、PowerPoint、TikZ）更快。规则与 Matplotlib 图相同：

- 画布宽度设成实测栏宽或版心宽，导出后用 `pdfinfo` 核对页面宽度。
- 字号直接用 pt（8 / 7），字体与数据图相同。
- 线宽 0.6–1.5 pt，不细于 0.4 pt。
- 图里的数据面板不在外部工具里重画：用 Matplotlib 按面板的实际宽度出 PDF，再原尺寸置入。
- 照片按“最终印刷英寸 × 300”准备像素。
- 导出 PDF 并嵌入字体，同样用 `pdffonts` 和 `figcheck.py --widths` 检查。

## 8. 配套三线表与北美四段式引言修辞模板

顶会与顶刊（RSS / CoRL / IEEE T-RO / ICRA）的图表冲击力必须与**无心智负担的增益三线表**及**锋利的北美漏斗式引言**咬合。下面两套模板与 `S.OATMEAL_BENTO` 色板严格同源，可直接复制进论文工程。

### 8.1 三线表底栏 `(Improvement)` 浅绿增益行 LaTeX 模板

核心语法：
- 全表零竖线（`booktabs`），按任务分布（In-Domain vs. Unseen OOD）用极浅暖灰 `#F8F6F1` 弱分组；
- 表尾汇报 `Average` 与 `Average (Unseen)` 后，紧跟一行**浅薄荷青绿底色（`#DCEBE6`，与 `OATMEAL_BENTO["world_soft"]` 同色）的 `(Improvement)` 差值行**，替审稿人算好相对于最强基线的净增百分点（`+15.0` / `+16.1`）；
- 表注中对未见干扰物或关键评测条件用低饱和珊瑚陶土红（`#C95B48`）语义高亮。

```latex
% 导言区需加载：\usepackage{booktabs, multirow, array}
%               \usepackage[table]{xcolor}
\definecolor{oatmealRow}{HTML}{F8F6F1}
\definecolor{gainMint}{HTML}{DCEBE6}
\definecolor{gainText}{HTML}{275347}
\definecolor{coralNote}{HTML}{C95B48}

\begin{table*}[t]
  \centering
  \caption{%
    Real-robot manipulation success rates (\%) across seen tasks and unseen
    distractor scenes (\textcolor{coralNote}{\texttt{[apple, soda\_can, mug]}}
    placed within $12\,\mathrm{cm}$ of the target; $20$ trials per task).
    The bottom row highlights absolute gains over the strongest baseline.%
  }
  \label{tab:real_eval}
  \setlength{\tabcolsep}{6.5pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}l ccc ccc cc@{}}
    \toprule
    \multirow{2}{*}{\textbf{Method}}
      & \multicolumn{3}{c}{\textbf{In-Domain Tasks (\%) $\uparrow$}}
      & \multicolumn{3}{c}{\textbf{Unseen Clutter \& OOD (\%) $\uparrow$}}
      & \multicolumn{2}{c}{\textbf{Summary (\%) $\uparrow$}} \\
    \cmidrule(lr){2-4} \cmidrule(lr){5-7} \cmidrule(l){8-9}
      & Pick-Can & Stack-Cup & Insert-Peg
      & Clutter-Sort & Unseen-Bowl & Deform-Cloth
      & \textbf{Avg.} & \textbf{Avg. (Unseen)} \\
    \midrule
    $\pi_0$ (Zero-Shot)        & 55.0 & 40.0 & 30.0 & 35.0 & 30.0 & 25.0 & 35.8 & 30.0 \\
    OpenVLA-SFT                & 70.0 & 60.0 & 45.0 & 50.0 & 45.0 & 40.0 & 51.7 & 45.0 \\
    \rowcolor{oatmealRow}
    VLA-Flow (Strongest Base)  & 75.0 & 65.0 & 55.0 & 55.0 & 55.0 & 45.0 & 58.3 & 51.7 \\
    \midrule
    \textbf{Ours (w/o DPO)}    & 80.0 & 75.0 & 65.0 & 65.0 & 65.0 & 55.0 & 67.5 & 61.7 \\
    \textbf{Ours (Full)}       & \textbf{90.0} & \textbf{80.0} & \textbf{75.0}
                               & \textbf{75.0} & \textbf{70.0} & \textbf{60.0}
                               & \textbf{75.0} & \textbf{68.3} \\
    \rowcolor{gainMint}
    \textcolor{gainText}{\textbf{\textit{(Improvement vs.\ Best Base)}}}
      & \textcolor{gainText}{\textbf{+15.0}}
      & \textcolor{gainText}{\textbf{+15.0}}
      & \textcolor{gainText}{\textbf{+20.0}}
      & \textcolor{gainText}{\textbf{+20.0}}
      & \textcolor{gainText}{\textbf{+15.0}}
      & \textcolor{gainText}{\textbf{+15.0}}
      & \textcolor{gainText}{\textbf{+16.7}}
      & \textcolor{gainText}{\textbf{+16.6}} \\
    \bottomrule
  \end{tabular}
\end{table*}
```

### 8.2 北美四段式引言「二元困境 → 斜体核心科学问题」英文修辞模板

Stanford / UC Berkeley / CMU / MIT 机器人论文在 `1. Introduction` 中极少罗列零散缺点，而是严格遵守 **“主流红利 → 尖锐二元结构性矛盾 → 段尾全句斜体核心科学问题（Italicized Core Question）→ 正交破局机制”** 的四段式漏斗节奏：

1. **Paragraph 1（肯定主流范式红利，锚定大舞台）**：用 3–4 句肯定大规模预训练 VLA 或世界模型带来的跨场景泛化红利，迅速把读者带入高价值问题域。
2. **Paragraph 2（切出二元结构性困境 + 段尾全句斜体核心科学问题）**：不写“Method A is slow, Method B needs tuning”这类流水账，而是立起两派路线之间的**根本性张力（Fundamental Tension / Dilemma）**，并在段尾用**整句斜体**抛出全文唯一的科学锚点。
3. **Paragraph 3（`To bridge this divide, we propose [System]...`）**：用明确的边界定位词（如 *a plug-and-play test-time scaling framework* / *a bi-level operational graph* / *reward-aligned post-training*）亮出方法名，以 `First, ... Second, ...` 拆成 2–3 个正交技术支柱（与 `Fig. 1 / Fig. 2` 模块一一对应），段尾直接报出核心真机增益数字。
4. **Paragraph 4（紧凑三点贡献闭环）**：分别对应“新表征/框架”“新算法/闭环机制”“跨本体/未见场景真机实证与开源”。

可直接套用的英文句式骨架：

```latex
% --- Paragraph 1: Mainstream Dividend & Grand Promise ---
Vision-language-action (VLA) models pre-trained on internet-scale multimodal corpora
and cross-embodiment robot trajectories have emerged as a promising generalist paradigm
for open-world manipulation~\cite{...}. By mapping raw visual observations and natural-language
instructions directly to continuous motor chunks, recent foundation policies demonstrate
remarkable semantic generalization across diverse objects and tabletop scenes.

% --- Paragraph 2: Sharp Binary Dilemma -> Italicized Core Question ---
Despite this progress, deploying generalist policies in long-horizon, contact-rich tasks
exposes a fundamental structural dilemma between \emph{semantic adaptability} and
\emph{closed-loop physical precision}. On one hand, end-to-end reactive VLAs rely purely on
imitation of demonstration distributions; lacking lookahead physical verification, they
accumulate compounding drift and exhibit errant zig-zag retries under unseen clutter.
On the other hand, classical hierarchical task-and-motion planners enforce strict geometric
constraints, yet remain brittle to open-world perceptual ambiguity and fail to recover once
contact slip invalidates symbolic preconditions.
\emph{This dilemma raises a core question: How can we endow generalist manipulation policies
with structured spatial priors and closed-loop physical verification at execution time without
sacrificing their zero-shot open-world generality?}

% --- Paragraph 3: "To bridge this divide..." + Orthogonal Pillars + Headline Metric ---
To bridge this divide, we propose \textbf{\textsc{SystemName}}, a [bi-level operational /
reward-aligned post-training] framework that couples high-level multimodal reasoning with
verified low-level manipulation control (Fig.~\ref{fig:overview}).
\textbf{First}, at the representation level, we introduce [...Module A...], transforming raw
RGB-D observations into a compact semantic-operational state graph that grounds VLM planning
in actionable 3D affordances.
\textbf{Second}, at the execution bridge, we design [...Module B...], leveraging [world-model
preference rollouts / multimodal affordance priors] to prune collision-prone action modes and
trigger autonomous failure recovery.
Across [N] real-world manipulation tasks spanning seen benchmarks and unseen clutter,
\textsc{SystemName} improves average success rate by \textbf{+16.6 percentage points} over the
strongest VLA baseline while reducing corrective gripper strokes by \textbf{5.0$\times$}.

% --- Paragraph 4: Three Orthogonal Contributions ---
In summary, our contributions are threefold:
(1) a [framework/representation] that unifies [...];
(2) a [training/inference mechanism] that enables [...]; and
(3) extensive simulation and real-robot evaluations across [M] embodiments, with code,
checkpoints, and hardware interfaces released at \url{https://...}.
```

## 附：拿到具体论文的脚本或成图后的审查流程

先扫描，再按“硬伤 → 可读性 → 审美”出优先级清单，最后给最小改动补丁；已定稿的图型和配色体系不动。

1. 确认目标：会议与年份、模板实测宽度、页数上限，登记到 3.1 节的表里。
2. 扫描脚本（对照第 3、4 节）：`figsize` 是否等于实测宽度；有没有 `bbox_inches="tight"` 或 `tight_layout()`；`pdf.fonttype` 的值；有没有低于 7 pt 的字号；LaTeX 里 `\includegraphics` 的 `width` 写法。
3. 扫描成图（对照 4.4 节和第 6 节）：`python figcheck.py --widths … figs/*.pdf paper.pdf`、`pdffonts`、灰度预览、100% 尺寸目视。
4. 核对数字：图中每个数字对照正文和表格。
5. 输出优先级清单：

| 级别 | 包含什么 | 处理方式 |
| --- | --- | --- |
| P0 硬伤 | 标签被裁切、文字重叠、Type 3 或未嵌入字体、图中数字与正文或表格不一致、误差棒没有定义、坐标轴不当截断 | 必改。逐条给出文件、行号和补丁 |
| P1 可读性 | 字号低于 7 pt、同栏图物理宽度不统一、缺指标方向 / 单位 / 参照、只靠颜色区分、图例可改成直接标注、标题是报幕式 | 建议改。给补丁 |
| P2 审美 | 网格与边框的减法、间距与对齐、线宽和标记的微调 | 可选。合并成一个补丁 |

最小改动补丁的四条原则：

- 只改参数和标注，不换图型，不换配色体系。确实需要换图型时，单独列为建议，由作者决定。
- 补丁用 unified diff 给出，一类问题一个补丁，每个补丁后附改前和改后的 `figcheck` 输出。
- 已定稿的配色与本规范的色板不同时保留原配色，只补冗余编码（线型、标记、纹理）和对比度不够的文字颜色。
- 图中数字与正文不一致时，不擅自改任何一方，列出两处出处，由作者确认哪个是对的。

## 来源与核实说明

查阅过的页面（2026-12-24）：

- [ICME 2027 Initial Author Instructions](https://2027.ieeeicme.org/authors/initial-author-instructions)：6 页上限（含参考文献）、US Letter、IEEE SPS 模板、双盲、字体必须嵌入、补充材料规则。
- [IEEE Signal Processing Society Conference and Workshop Template](https://www.overleaf.com/latex/templates/ieee-signal-processing-society-conference-and-workshop-template/xdqvgfmfghwj)：`ieeeconf.cls`，栏宽约 3.49 in、版心约 7.14 × 9.31 in、正文 10 pt、图注 8 pt，图须在黑白打印下可读。
- [IEEE Author Center: Improve Your Graphics](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/improve-your-graphics/)：推荐字体、图内文字约 9–10 pt、3.5 / 7.16 in、颜色与形状并用、直接标注。
- [IEEE Author Center: Resolution and Size](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/)：彩色和灰度图 300 dpi 以上、黑白线稿 600 dpi 以上；21 / 43 picas。
- [IEEE Author Center: Meet IEEE Xplore Requirements](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/meet-ieee-xplore-requirements/)：PDF eXpress 检查字体是否全部嵌入或子集化。
- [RAS PaperPlaza: PDF 合规说明](https://ras.papercept.net/conferences/support/general.php)：Type 3 字体不可接受；彩色和灰度图 300 dpi、单色图 600 dpi。
- [CVPR author kit](https://github.com/cvpr-org/author-kit)（commit 7f4a6a1，2026-11-27）：编译实测栏宽和版心宽。
- [Fonts in Matplotlib](https://matplotlib.org/stable/users/explain/text/fonts.html)：Type 1、Type 3、TrueType 三类字体与子集化。

第 7.1 节的参考图来自 8 篇论文的 arXiv HTML 版（链接在该节表格里），每张都打开原图看过。各篇的许可于 2026-12-24 取自 arXiv 摘要页。

本文档里实跑验证过的内容（Python 3.13、Matplotlib 3.11.2）：

- `style_setup.py` 与 `figcheck.py` 全部代码；Type 3 与 TrueType 的对比；1:1 引入 LaTeX 后的缩放比；`bbox_inches="tight"` 造成的宽度差异；`imshow` 的重采样行为。
- 色板的亮度、对比度和色觉模拟色差，用 `colorspacious` 计算。色值选自常见的色盲友好色板，出处未逐一核对，性质以这里的实测为准。

没有核实的内容：

- ICRA、IROS、RA-L、RSS、CoRL、NeurIPS、ICLR、T-RO、IJRR 当年的栏宽和页数上限。
- ICME 2027 的栏宽取自模板说明文字，没有在本地编译 `ieeeconf.cls` 实测。
- 测试环境没有 Arial，实际渲染用的是度量兼容的 Liberation Sans。
