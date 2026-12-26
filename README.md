# robotics-paper-kit

机器人论文的**出图工具、双栏论文骨架、Matplotlib 数据图规范和出图体检脚本**，跨课题、跨会议复用。

> **先读 [`AGENTS.md`](AGENTS.md)。两条最要紧的：**
>
> 1. **画图只学一个组**：Stanford REAL Lab（Shuran Song 组）。不同的图学不同的组，颜色就会乱。
> 2. **全仓库只有一套颜色**：蓝 `#1170AA`、橙 `#C85200` / `#FC7D0B`，其余全灰。色值取自一篇论文（[Vision in Action](https://arxiv.org/abs/2506.15666)），不再从别处取色。
>
> 摘要怎么写，见 [`docs/figure-and-abstract-stats.md`](docs/figure-and-abstract-stats.md)。

---

## 套件一：`html_svg/`，带照片的头图和框图

用 HTML/SVG 排版，按 1:1 印刷尺寸导出矢量 PDF：字体嵌入，没有 Type 3。从 [`html_svg/starter.html`](html_svg/starter.html) 开始，规则见 [`html_svg/README.md`](html_svg/README.md)。

只提供起始页，不提供版式模板：版式按自己的内容设计。

---

## 套件二：`latex_templates/`，双栏论文骨架

每段是一句"这里写什么"，数字都是 `XX`，图是按印刷尺寸留的灰框。写作和排版规则见 [`latex_templates/WRITING_AND_LAYOUT_GUIDE.md`](latex_templates/WRITING_AND_LAYOUT_GUIDE.md)。

![双栏论文骨架预览](latex_templates/na_layout_preview.png)

---

## 套件三：Matplotlib 定量数据图与 Bento 仪表盘模板

八个纯 Python 脚本覆盖定量实验图与 Bento 骨架（所有照片位均为灰色占位，数据均为示例）：

**2026 Bento 全景 Overview · 骨架 A（三栏仪表盘）**：`01 数据规模 → 02 核心网关 → 03 真坐标轴微柱与交付`，一页讲全。[`examples/demo_bento_triad.py`](examples/demo_bento_triad.py)

![Bento 骨架 A 示例](examples/demo_bento_triad.png)

**2026 Bento 全景 Overview · 骨架 B（多本体 Dock + 燕尾核心卡）**：顶栏多本体缩略 Dock + 中央燕尾进度条与代码药丸 + 底栏三联证据微卡。[`examples/demo_bento_dock.py`](examples/demo_bento_dock.py)

![Bento 骨架 B 示例](examples/demo_bento_dock.png)

**2026 Bento 全景 Overview · 骨架 C（中央真机主场 + 左右量化微柱）**：中间洁净真机照配双胶囊，左右四联效率/成功率微柱，底栏零样本任务带。[`examples/demo_bento_hero.py`](examples/demo_bento_hero.py)

![Bento 骨架 C 示例](examples/demo_bento_hero.png)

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

| 文件 / 目录 | 作用 |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | **所有 agent 先读**：唯一参考、唯一色板、字体和图标、不照搬 |
| [`docs/figure-and-abstract-stats.md`](docs/figure-and-abstract-stats.md) | 参考统计：Shuran Song 组 6 篇的字体字号，26 篇斯坦福论文的摘要写法 |
| [`html_svg/`](html_svg) | HTML/SVG 按 1:1 尺寸导出矢量 PDF 的工具、空白起始页和示例照片 |
| [`latex_templates/`](latex_templates) | 双栏论文骨架（只有提示，没有样文）和写作排版指南 |
| [`docs/figure-style-guide.md`](docs/figure-style-guide.md) | 《机器人论文绘图规范与检查清单》：选图型、配色、尺寸和字号、Matplotlib 配置、导出检查、表格 |
| [`style_setup.py`](style_setup.py) | Matplotlib rcParams 模板、唯一色板、1:1 `figsize`、面板字母、直接标注、固定边距等辅助函数 |
| [`schematic.py`](schematic.py) | Matplotlib 英寸画布与 Bento 积木：Bento 卡片、胶囊徽章、燕尾阶段条、多本体 Dock、圆角方框、容器、直角箭头与回路、图像占位槽 |
| [`figcheck.py`](figcheck.py) | 导出前查 Matplotlib 文字越界、重叠、字号过小、缺字；导出后统一检查 Matplotlib / HTML-SVG / LaTeX 全文 PDF 的物理页面宽度、Type 3 字体与位图分辨率 |
| [`examples/`](examples) | 上面八张 Matplotlib 定量图与示意图的脚本和输出 |
| [`refs/`](refs) | 参考图库：18 张原图（CC BY 4.0）。只有 Adaptive Compliance Policy 是主参考；其余只看构图，不取颜色 |

## 用法

1. **在目标会议当年的 LaTeX 模板里实测栏宽**，编译后从 `.log` 读出 pt 值（或直接使用 [`latex_templates/na_robotics_conference.tex`](latex_templates/na_robotics_conference.tex) 的 `252.0 / 516.0 pt`）：

   ```latex
   \typeout{columnwidth=\the\columnwidth, textwidth=\the\textwidth}
   ```

2. **带照片的头图和框图**：复制 `html_svg/starter.html` 改成自己的图，再导出：

   ```bash
   python html_svg/render_html_figure.py my_figure.html --width-in 3.487 --height-in 2.200
   ```

3. **定量实验数据图（用 Matplotlib `style_setup.py` 1:1 导出）**：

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

4. **LaTeX 里按 1:1 引入**：

   ```latex
   \includegraphics[width=\columnwidth]{figs/fig1.pdf}   % 单栏图
   \includegraphics[width=\textwidth]{figs/fig2.pdf}     % 通栏图，放在 figure* 里
   ```

5. **投稿前统一检查所有单图与整篇论文 PDF（0 Type 3 字体）**：

   ```bash
   python figcheck.py --widths 3.487,7.140 html_svg/*.pdf examples/*.pdf latex_templates/na_robotics_conference_preview.pdf
   ```

   `--widths` 填目标模板的栏宽和版心宽，单位 in（pt ÷ 72.27）。

## 依赖

- `pip install -r requirements.txt`（Matplotlib 3.7 以上、numpy、pypdf）
- 可选：poppler 的命令行工具 `pdffonts`、`pdfimages`、`pdfinfo`、`pdftoppm`
- 只在 Python 3.13 + Matplotlib 3.11.2 上测试过，更早的版本没有测

## 说明

- 版面宽度不写死在某个会议上。`S.PRESETS` 里的三档只是起点，以模板实测为准。
- 规范里哪些数值核实过、哪些没有，见文档末尾的“来源与核实说明”。
- 色板：本文 `#1170AA`、对照 `#C85200`（大块填充 `#FC7D0B`），其余灰阶；颜色、线型、标记同步变化，黑白打印下仍可区分。
- 参考别人的图只学构图、层级和标注逻辑。[`refs/`](refs) 里只收录以 CC BY 4.0 发布的论文原图，并写明作者、出处和许可；许可不允许再分发的只给链接。
