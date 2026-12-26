# `html_svg/`：用 HTML 和 SVG 按 1:1 尺寸出图

头图和框图里有照片、文字和自由排版时，用 HTML/SVG 画，再用无头浏览器导出成矢量 PDF：尺寸精确，字体嵌入，没有 Type 3。

> 这里只有空白起始页，没有版式模板。版式按自己的内容设计，规则见 [`AGENTS.md`](../AGENTS.md)。

| 文件 | 作用 |
| --- | --- |
| [`render_html_figure.py`](render_html_figure.py) | 按给定英寸导出单页 PDF 和 300 DPI 的 PNG，并检查宽度、字体和位图分辨率。自动查找 Edge、Chrome 或 Chromium |
| [`starter.html`](starter.html) | 空白起始页，只演示尺寸、字号和颜色变量怎么写，不是版式模板 |
| [`crop_ccby_assets.py`](crop_ccby_assets.py) | 从 [`../refs/`](../refs) 的 CC BY 4.0 原图里裁出示例照片，存到 [`assets/`](assets) |

```bash
python html_svg/render_html_figure.py html_svg/starter.html --width-in 3.487 --height-in 2.200
python figcheck.py --widths 3.487,7.140 html_svg/*.pdf
```

## 画图规则

1. **没有外框，没有长句。** 分区只用无描边的浅底（`#F4F6F8`、`#E8F2FA`、`#FFF1E4`），不加阴影。图里只放短标签，解释放图注。
2. **照片优先。** 机器人用真机照片，不用几何图形拼。照片按"印刷英寸 × 300"准备像素。
3. **字体用 Arial，公式用 Times 斜体。** 不用手写体、卡通字体和表情符号。
4. **图标要有用。** 代表本文里的某样东西，不看图注也认得出；做不到就不放。
5. **版式自己设计。** 先写下这张图要让人记住的一句话，再决定放什么。不照着某一篇论文的图描。

## 示例照片的出处

照片只作排版试用，投稿时换成自己实验台的照片。全部裁自以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发布的论文：

- **`acp_*.png`**：Yifan Hou et al., *Adaptive Compliance Policy*, [arXiv:2410.09309v2](https://arxiv.org/abs/2410.09309v2), Fig. 1 和 Fig. 8。其中 `acp_spatial_*`、`acp_vis_*` 是处理过的派生图。
- **`openvla_sink_obs.png`**：Moo Jin Kim et al., *OpenVLA*, [arXiv:2406.09246v3](https://arxiv.org/abs/2406.09246v3), Fig. 2。
- **`vitac_*.png`**：Binghao Huang et al., *3D-ViTac*, [arXiv:2410.24091v2](https://arxiv.org/abs/2410.24091v2), Fig. 1 和 Fig. 4。
- **`factr_*.png`**：Jason Jingzhou Liu et al., *FACTR*, [arXiv:2502.17432v2](https://arxiv.org/abs/2502.17432v2), Fig. 1。
