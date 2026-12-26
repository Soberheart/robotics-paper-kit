# `latex_templates/`：双栏论文骨架

一份**只有提示、没有样文**的骨架：每段是一句"这里写什么"，数字都是 `XX`，图是按印刷尺寸留的灰框。版心 `252.0 / 516.0 pt`（`3.487 / 7.140 in`）。

![骨架预览](na_layout_preview.png)

| 文件 | 说明 |
| --- | --- |
| [`na_robotics_conference.tex`](na_robotics_conference.tex) | 骨架源码。`\todo{}` 是提示，投稿前全部删掉；`\figbox{宽}{高}{说明}` 是图的占位框 |
| [`na_robotics_conference_preview.pdf`](na_robotics_conference_preview.pdf) | 编译结果 |
| [`WRITING_AND_LAYOUT_GUIDE.md`](WRITING_AND_LAYOUT_GUIDE.md) | 每一节写什么、排版细节、表格规则 |

正式投稿时换成目标会议自己的模板，骨架只用来搭结构。

```bash
tectonic -X compile latex_templates/na_robotics_conference.tex -o latex_templates   # 或 pdflatex 跑两遍
python figcheck.py --widths 3.487,7.140 latex_templates/na_robotics_conference_preview.pdf
```
