# robotics-paper-kit

机器人论文的 Matplotlib 绘图规范、统一样式和出图体检脚本，跨课题、跨会议复用。

![样式示例](examples/demo_gallery.png)

*样式示例（通栏 7.14 in）：哑铃图、阶梯柱加个体点、响应曲线、帕累托散点。数据由固定随机种子生成，不是实验结果。*

## 内容

| 文件 | 作用 |
| --- | --- |
| [`docs/figure-style-guide.md`](docs/figure-style-guide.md) | 《机器人论文 Matplotlib 绘图规范与检查清单》：9 类图型决策矩阵、视觉语法、1:1 尺寸与字号、导出 QA、版面压缩取舍、投前检查清单 |
| [`style_setup.py`](style_setup.py) | rcParams 模板、色板、1:1 `figsize`、面板字母、直接标注、固定边距等辅助函数 |
| [`figcheck.py`](figcheck.py) | 导出前查文字越界、重叠、字号过小、缺字；导出后查页面宽度、Type 3 字体、位图分辨率 |
| [`examples/demo_gallery.py`](examples/demo_gallery.py) | 四种统计图型的最小示例，生成上面的示例图 |

## 用法

1. 在目标会议当年的 LaTeX 模板里实测栏宽，编译后从 `.log` 读出 pt 值：

   ```latex
   \typeout{columnwidth=\the\columnwidth, textwidth=\the\textwidth}
   ```

2. 绘图脚本开头载入样式，结尾用 `S.save` 导出：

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

3. LaTeX 里按 1:1 引入，不再缩放：

   ```latex
   \includegraphics[width=\columnwidth]{figs/fig3_force_curve.pdf}
   ```

4. 投稿前检查所有图和整篇论文：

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
