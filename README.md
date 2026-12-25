# robotics-paper-kit

机器人论文的 Matplotlib 绘图规范、统一样式、示意图积木和出图体检脚本，跨课题、跨会议复用。

> **参考范围限定**：本仓库的视觉语法、图型拆解与 [`refs/`](refs) 参考图库，**只参考北美机器人与具身智能头部课题组及共创机构**发表在 RSS、CoRL、IJRR、*Science Robotics*、IEEE T-RO、ICRA 的代表作。重点对标课题组：
>
> - **Stanford（斯坦福）**：IRIS Lab（Chelsea Finn）、REAL Lab（Shuran Song）、ILIAD Lab（Dorsa Sadigh）、IPRL（Jeannette Bohg）、SVL / PAIR（Fei-Fei Li、Jiajun Wu、C. Karen Liu、Marco Pavone）
> - **UC Berkeley（伯克利 BAIR）**：RAIL Lab（Sergey Levine）、RLL（Pieter Abbeel）、AUTOLab（Ken Goldberg）、Malik / Darrell / Hybrid Robotics（Koushil Sreenath）
> - **CMU（卡内基梅隆 RI）**：Pathak Lab（Deepak Pathak）、R-Pad Lab（David Held）、IAM Lab（Oliver Kroemer）、LeCAR / AirLab（Guanya Shi、Sebastian Scherer、Katerina Fragkiadaki、Ruslan Salakhutdinov）
> - **MIT（麻省理工 CSAIL）**：Robot Locomotion Group（Russ Tedrake）、Improbable AI Lab（Pulkit Agrawal）、LIS（Leslie Kaelbling、Tomás Lozano-Pérez）、MCube / GelSight（Alberto Rodriguez、Edward Adelson）
> - **Princeton / Columbia / Cornell / UPenn / NYU**：Princeton IRoM Lab（Anirudha Majumdar）、Columbia Manipulation & CAIR（Yunzhu Li、Matei Ciocarlie）、Cornell EmPRISE & PoET（Tapomayukh Bhattacharjee、Sanjiban Choudhury）、UPenn GRASP Lab（Vijay Kumar、Kostas Daniilidis、Dinesh Jayaraman）、NYU CILVR（Lerrel Pinto）
> - **UW / UT Austin / UCSD / GaTech / Toronto & Mila**：UW RSE & WEIRD Lab（Dieter Fox、Siddhartha Srinivasa、Abhishek Gupta）、UT Austin RPL（Yuke Zhu、Roberto Martín-Martín、Peter Stone）、UCSD Su Lab（Hao Su、Xiaolong Wang）、Georgia Tech（Danfei Xu、Sehoon Ha）、U of Toronto & Mila（Animesh Garg、Florian Shkurti、Liam Paull）
> - **北美旗舰具身研究机构（与上述高校课题组深度联署）**：Physical Intelligence（π）、TRI（Toyota Research Institute）、Google DeepMind Robotics、NVIDIA Seattle Robotics Lab / GEAR、RAI Institute

十个模板覆盖论文里常用的 11 类图（含 4 套 2026 Bento 全景 Overview 骨架，以及顶刊三层莫兰迪语义架构 + 压暗轨迹定量对比模板）。所有照片位都是灰色或合成像素占位，数据都是示例，不是实验结果。

**2026 Bento 全景 Overview · 骨架 A（三栏仪表盘）**：`01 数据规模 → 02 核心网关 → 03 真坐标轴微柱与交付`，一页讲全。[`examples/demo_bento_triad.py`](examples/demo_bento_triad.py)

![Bento 骨架 A 示例](examples/demo_bento_triad.png)

**2026 Bento 全景 Overview · 骨架 B（多本体 Dock + 燕尾核心卡）**：顶栏多本体缩略 Dock + 中央燕尾进度条与代码药丸 + 底栏三联证据微卡。[`examples/demo_bento_dock.py`](examples/demo_bento_dock.py)

![Bento 骨架 B 示例](examples/demo_bento_dock.png)

**2026 Bento 全景 Overview · 骨架 C（中央真机主场 + 左右量化微柱）**：中间洁净真机照配双胶囊，左右四联效率/成功率微柱，底栏零样本任务带。[`examples/demo_bento_hero.py`](examples/demo_bento_hero.py)

![Bento 骨架 C 示例](examples/demo_bento_hero.png)

**2026 Bento 全景 Overview · 骨架 D（暖米灰具身大模型全景卡）**：左列多源机器人数据栈 → 中上燕麦暖米灰预训练/后训练双卡（极细虚线十字无外框分割、可训练火焰/冻结雪花纯矢量标、DPO 偏好对）→ 中下圆顶无轴框微柱评测卡 → 右列跨本体硬件剪影卡 → 底栏虚实部署时间轴。[`examples/demo_bento_vla.py`](examples/demo_bento_vla.py)

![Bento 骨架 D 示例](examples/demo_bento_vla.png)

**顶刊三层莫兰迪语义框图 + 压暗轨迹定量对比**：左区三层莫兰迪粉彩语义分区（`Agent / Bridge / Robot`、等宽 JSON 状态块、内嵌微缩概率分布先验、右下角显式三层 + `①→④` 阶段箭头图例），右区 35% 压暗真机底图叠紫→青→黄时间渐变轨迹与 `Strokes: 40 vs. 8` 定量胶囊。[`examples/demo_semantic_arch.py`](examples/demo_semantic_arch.py)

![三层莫兰迪语义框图与轨迹对比示例](examples/demo_semantic_arch.png)

**头图（Teaser）**：照片 → 机理线稿 → 反差曲线，三段小标题连成一句话。[`examples/demo_teaser.py`](examples/demo_teaser.py)

![头图示例](examples/demo_teaser.png)

**系统框图**：只有本文新增的通路上色，连线上写信号和频率，反馈回路沿底边绕回。[`examples/demo_pipeline.py`](examples/demo_pipeline.py)

![框图示例](examples/demo_pipeline.png)

**关键帧条带**：两行同一组时刻，每一帧悬在力曲线对应时刻的正上方。[`examples/demo_filmstrip.py`](examples/demo_filmstrip.py)

![条带示例](examples/demo_filmstrip.png)

**胜负矩阵与失败模式**：符号同时变形状和颜色；失败用水平堆叠条，写出失败数和总试次。[`examples/demo_diagnostics.py`](examples/demo_diagnostics.py)

![诊断图示例](examples/demo_diagnostics.png)

**数据图**：哑铃图、阶梯柱加个体点、响应曲线、帕累托散点。[`examples/demo_gallery.py`](examples/demo_gallery.py)

![数据图示例](examples/demo_gallery.png)

## 内容

| 文件 | 作用 |
| --- | --- |
| [`docs/figure-style-guide.md`](docs/figure-style-guide.md) | 《机器人论文 Matplotlib 绘图规范与检查清单》：图型决策矩阵、视觉语法、1:1 尺寸与字号、导出 QA、2026 Bento 全景 Overview（含暖米灰大模型体系）、三层莫兰迪语义框图、压暗荧光轨迹叠加，以及配套浅绿增益三线表 LaTeX 模板与北美四段式引言修辞骨架 |
| [`style_setup.py`](style_setup.py) | rcParams 模板、色板（含经典高对比色板、`OATMEAL_BENTO` 暖米灰大模型色板、`MORANDI_TIERS` 三层莫兰迪语义色板）、1:1 `figsize`、面板字母、直接标注、固定边距等辅助函数 |
| [`schematic.py`](schematic.py) | 非数据图与 Bento 积木：英寸画布、Bento 卡片、胶囊徽章、燕尾阶段条、多本体 Dock、可训练/冻结矢量标（`train_badge`）、圆顶微柱评测卡（`rounded_bar_card`）、三层语义与阶段图例（`tier_legend`）、压暗轨迹叠加（`trajectory_overlay`）、圆角方框、容器、箭头与回路、图像位 |
| [`figcheck.py`](figcheck.py) | 导出前查文字越界、重叠、字号过小、缺字；导出后查页面宽度、Type 3 字体、位图分辨率 |
| [`examples/`](examples) | 上面十张图的脚本和输出 |
| [`refs/`](refs) | 参考图库：11 篇北美大组论文的 18 张原图（CC BY 4.0，含 `refs/bento/`），按图型存放，附可借鉴的语法和出处 |

## 用法

1. 在目标会议当年的 LaTeX 模板里实测栏宽，编译后从 `.log` 读出 pt 值：

   ```latex
   \typeout{columnwidth=\the\columnwidth, textwidth=\the\textwidth}
   ```

2. 数据图：脚本开头载入样式，结尾用 `S.save` 导出。

   ```python
   import matplotlib.pyplot as plt
   import style_setup as S

   S.use(columnwidth_pt=252.0, textwidth_pt=516.0)        # 换成第 1 步的实测值
   fig, ax = plt.subplots(figsize=S.figsize("col", 2.4))  # 单栏宽，高 2.4 in
   line, = ax.plot(x, y, **S.style(0))
   S.label_line_end(ax, line, "Ours", key="ours")
   ax.set_xlabel("Normal force (N)")
   ax.set_ylabel("Tracking error (mm)")
   S.better(ax, "lower")
   ax.set_title("Error stays below 1 mm up to 8 N")
   S.save(fig, "figs/fig3_force_curve.pdf", strict=True)  # 先体检，有问题就不出图
   ```

3. 头图、框图、条带：在英寸画布上用积木搭，坐标单位就是印刷英寸。

   ```python
   import schematic as D

   fig = plt.figure(figsize=S.figsize("text", 2.3))
   ax = D.canvas(fig)
   D.container(ax, 1.2, 0.2, 3.2, 2.0, title="Policy · 10 Hz")
   enc = D.box(ax, 1.3, 0.4, 0.8, 0.34, "Force encoder", role="new")   # 本文新增的模块
   trunk = D.box(ax, 2.9, 0.3, 0.7, 1.7, "Transformer\nbackbone")
   D.arrow(ax, enc["r"], (2.9, 0.57), color=S.C["ours"])
   D.image_slot(ax, 0.1, 1.4, 0.9, 0.6, image=photo, caption="RGB image", tag="30 Hz")
   S.save(fig, "figs/fig2_pipeline.pdf", strict=True, min_pt=6.0)
   ```

4. LaTeX 里按 1:1 引入，不再缩放：

   ```latex
   \includegraphics[width=\columnwidth]{figs/fig3_force_curve.pdf}
   ```

5. 投稿前检查所有图和整篇论文：

   ```bash
   python figcheck.py --widths 3.487,7.140 figs/*.pdf paper.pdf
   pdffonts paper.pdf | grep -i "type 3"     # 没有输出才算通过
   ```

   `--widths` 填目标模板的栏宽和版心宽，单位 in（pt ÷ 72.27）。

## 依赖

- `pip install -r requirements.txt`（Matplotlib 3.7 以上、numpy、pypdf）
- 可选：poppler 的命令行工具 `pdffonts`、`pdfimages`、`pdfinfo`、`pdftoppm`
- 只在 Python 3.13 + Matplotlib 3.11.2 上测试过，更早的版本没有测

## 说明

- 版面宽度不写死在某个会议上。`S.PRESETS` 里的三档只是起点，以模板实测为准。
- 规范里哪些数值核实过、哪些没有，见文档末尾的“来源与核实说明”。
- 色板：本文 `#004488`、对照 `#D55E00`、强调 `#DDAA33`，其余灰阶；颜色、线型、标记同步变化，黑白打印下仍可区分。
- 参考别人的图只学构图、层级和标注逻辑。[`refs/`](refs) 里只收录以 CC BY 4.0 发布的论文原图，并写明作者、出处和许可；许可不允许再分发的只给链接。
