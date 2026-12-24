# 参考图库

规范第 7.1 节用到的参考图原图，按图型存放。只收录在 arXiv 上以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发布的论文；每张图下面写明作者、出处、许可和改动。

这些图的版权归各自作者所有，这里按 CC BY 4.0 的署名要求转载，用于学习构图、层级和标注逻辑。许可信息于 2026-12-24 取自各论文的 arXiv 摘要页，对应下面标注的版本。

重新下载：`python refs/fetch_refs.py`。

## 头图 / Teaser

### Adaptive Compliance Policy · Fig. 1

![Adaptive Compliance Policy Fig. 1](teaser/acp_fig1_compliance-requirements.png)

- 可借鉴的语法：照片旁配同视角的线稿，弹簧、力和轨迹只画在线稿上。
- 出处：Yifan Hou, Zeyi Liu, Cheng Chi, Eric Cousineau, Naveen Kuppuswamy, Siyuan Feng, Benjamin Burchfiel, Shuran Song. “Adaptive Compliance Policy: Learning Approximate Compliance for Diffusion Guided Control”. [arXiv:2410.09309v2](https://arxiv.org/abs/2410.09309v2)，Fig. 1。原图：<https://arxiv.org/html/2410.09309v2/complance-teaser-v5.png>
- 许可：CC BY 4.0。改动：无。

### FACTR · Fig. 1

![FACTR Fig. 1](teaser/factr_fig1_teaser.jpg)

- 可借鉴的语法：左半一张系统大图，右半任务网格；“实线 = 力、虚线 = 运动”的箭头图例只定义一次，全图通用。
- 出处：Jason Jingzhou Liu, Yulong Li, Kenneth Shaw, Tony Tao, Ruslan Salakhutdinov, Deepak Pathak. “FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning”. [arXiv:2502.17432v2](https://arxiv.org/abs/2502.17432v2)，Fig. 1。原图：<https://arxiv.org/html/2502.17432v2/images/main_teaser.jpg>
- 许可：CC BY 4.0。改动：由 8072×4078 等比缩小到 2400×1212。

### 3D-ViTac · Fig. 1

![3D-ViTac Fig. 1](teaser/3d-vitac_fig1_teaser.png)

- 可借鉴的语法：每张任务照片角上贴同一时刻的触觉读数小图，全图同一色图。
- 出处：Binghao Huang, Yixuan Wang, Xinyi Yang, Yiyue Luo, Yunzhu Li. “3D-ViTac: Learning Fine-Grained Manipulation with Visuo-Tactile Sensing”. [arXiv:2410.24091v2](https://arxiv.org/abs/2410.24091v2)，Fig. 1。原图：<https://arxiv.org/html/2410.24091v2/teaser_3.png>
- 许可：CC BY 4.0。改动：无。

## 系统框图 / Pipeline

### OpenVLA · Fig. 2

![OpenVLA Fig. 2](pipeline/openvla_fig2_architecture.png)

- 可借鉴的语法：浅灰圆角容器，名称在左上角；模块是圆角框，token 是小药丸；颜色按模态分且全图一致；输入用真实缩略图和带引号的指令；编号 ①②③ 与图注逐条对应。
- 出处：Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj Nair, Rafael Rafailov, Ethan Foster, Grace Lam, Pannag Sanketi, Quan Vuong, Thomas Kollar, Benjamin Burchfiel, Russ Tedrake, Dorsa Sadigh, Sergey Levine, Percy Liang, Chelsea Finn. “OpenVLA: An Open-Source Vision-Language-Action Model”. [arXiv:2406.09246v3](https://arxiv.org/abs/2406.09246v3)，Fig. 2。原图：<https://arxiv.org/html/2406.09246v3/openvla_model.png>
- 许可：CC BY 4.0。改动：无。

### Octo · 模型架构图

![Octo 模型架构图](pipeline/octo_architecture.png)

- 可借鉴的语法：用细线和大号灰字把图分成“预训练 / 微调”两段；微调段里没变的部分整体变淡，新增部分保持饱和并用虚线框。
- 出处：Octo Model Team, Dibya Ghosh, Homer Walke, Karl Pertsch, Kevin Black, Oier Mees, Sudeep Dasari, Joey Hejna, Tobias Kreiman, Charles Xu, Jianlan Luo, You Liang Tan, Lawrence Yunliang Chen, Pannag Sanketi, Quan Vuong, Ted Xiao, Dorsa Sadigh, Chelsea Finn, Sergey Levine. “Octo: An Open-Source Generalist Robot Policy”. [arXiv:2405.12213v2](https://arxiv.org/abs/2405.12213v2)，模型架构图。原图：<https://arxiv.org/html/2405.12213v2/architecture.png>
- 许可：CC BY 4.0。改动：无。

### HIL-SERL · Fig. 2

![HIL-SERL Fig. 2](pipeline/hil-serl_fig2_overview.png)

- 可借鉴的语法：浅灰容器分进程；细节面板用放大楔形连到它展开的方框；两种数据来源各一种颜色，贯穿时间轴、箭头和缓存；循环频率写在环形箭头里。
- 出处：Jianlan Luo, Charles Xu, Jeffrey Wu, Sergey Levine. “Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning”. [arXiv:2410.21845v3](https://arxiv.org/abs/2410.21845v3)，Fig. 2。原图：<https://arxiv.org/html/2410.21845v3/fig2_1.png>
- 许可：CC BY 4.0。改动：无。

### 3D-ViTac · Fig. 3

![3D-ViTac Fig. 3](pipeline/3d-vitac_fig3_policy.png)

- 可借鉴的语法：容器底色分模态；罗马数字把照片里的传感器、2D 信号、3D 点一一对应；大括号表示融合。
- 出处：Binghao Huang, Yixuan Wang, Xinyi Yang, Yiyue Luo, Yunzhu Li. “3D-ViTac: Learning Fine-Grained Manipulation with Visuo-Tactile Sensing”. [arXiv:2410.24091v2](https://arxiv.org/abs/2410.24091v2)，Fig. 3。原图：<https://arxiv.org/html/2410.24091v2/method_v5.png>
- 许可：CC BY 4.0。改动：无。

## 关键帧条带 / Filmstrip

### Adaptive Compliance Policy · Fig. 6

![Adaptive Compliance Policy Fig. 6](filmstrip/acp_fig6_flipping-stiffness.png)

- 可借鉴的语法：曲线在上、帧在下，共用时间轴并按预测段分格；帧里坐标轴的颜色与曲线颜色一一对应。
- 出处：Yifan Hou, Zeyi Liu, Cheng Chi, Eric Cousineau, Naveen Kuppuswamy, Siyuan Feng, Benjamin Burchfiel, Shuran Song. “Adaptive Compliance Policy: Learning Approximate Compliance for Diffusion Guided Control”. [arXiv:2410.09309v2](https://arxiv.org/abs/2410.09309v2)，Fig. 6。原图：<https://arxiv.org/html/2410.09309v2/Flipup_curves_v2.png>
- 许可：CC BY 4.0。改动：无。

### Adaptive Compliance Policy · Fig. 8

![Adaptive Compliance Policy Fig. 8](filmstrip/acp_fig8_wiping-comparison.png)

- 可借鉴的语法：行是方法，列是过程帧加前后对比；失败原因用一个上色短语写在失败行上方，失败区域用同色线圈出。
- 出处：Yifan Hou, Zeyi Liu, Cheng Chi, Eric Cousineau, Naveen Kuppuswamy, Siyuan Feng, Benjamin Burchfiel, Shuran Song. “Adaptive Compliance Policy: Learning Approximate Compliance for Diffusion Guided Control”. [arXiv:2410.09309v2](https://arxiv.org/abs/2410.09309v2)，Fig. 8。原图：<https://arxiv.org/html/2410.09309v2/wiping_motion.png>
- 许可：CC BY 4.0。改动：无。

### FACTR · 注意力分析图

![FACTR 注意力分析图](filmstrip/factr_attention-analysis.png)

- 可借鉴的语法：基线与本文并排两个容器，本文标题加粗；关键帧用粗边框，并用同色箭头连到曲线上的交叉点。
- 出处：Jason Jingzhou Liu, Yulong Li, Kenneth Shaw, Tony Tao, Ruslan Salakhutdinov, Deepak Pathak. “FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning”. [arXiv:2502.17432v2](https://arxiv.org/abs/2502.17432v2)，注意力分析图。原图：<https://arxiv.org/html/2502.17432v2/rollout_analysis.png>
- 许可：CC BY 4.0。改动：无。

### 3D-ViTac · Fig. 4

![3D-ViTac Fig. 4](filmstrip/3d-vitac_fig4_rollout.png)

- 可借鉴的语法：一行一个任务，首列是初始状态；每帧底部一条步骤说明；虚线圈标目标位置，局部放大图用虚线框加引线。
- 出处：Binghao Huang, Yixuan Wang, Xinyi Yang, Yiyue Luo, Yunzhu Li. “3D-ViTac: Learning Fine-Grained Manipulation with Visuo-Tactile Sensing”. [arXiv:2410.24091v2](https://arxiv.org/abs/2410.24091v2)，Fig. 4。原图：<https://arxiv.org/html/2410.24091v2/quantative_result_2.png>
- 许可：CC BY 4.0。改动：无。

## 结果图 / Results

### OpenVLA · Fig. 3

![OpenVLA Fig. 3](results/openvla_fig3_bridge-results.png)

- 可借鉴的语法：每组柱子正下方放一张该类任务的照片；汇总组加灰色底带；组名下用括号小字解释。
- 出处：Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj Nair, Rafael Rafailov, Ethan Foster, Grace Lam, Pannag Sanketi, Quan Vuong, Thomas Kollar, Benjamin Burchfiel, Russ Tedrake, Dorsa Sadigh, Sergey Levine, Percy Liang, Chelsea Finn. “OpenVLA: An Open-Source Vision-Language-Action Model”. [arXiv:2406.09246v3](https://arxiv.org/abs/2406.09246v3)，Fig. 3。原图：<https://arxiv.org/html/2406.09246v3/bridge_results.png>
- 许可：CC BY 4.0。改动：无。

## 只给链接的图

下面两篇在 arXiv 上用的是 [arXiv 非独占分发许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/)，没有授予第三方再分发的权利，所以原图不放进仓库。

| 论文与图 | 图型 | 可借鉴的语法 | 原图链接 |
| --- | --- | --- | --- |
| UMI Fig. 1 | 头图 | 各块的小标题连起来是一句话；一张主照片约占 1/4 宽，其余用等大的小图铺量；每张小图左下角一个词的标签 | <https://arxiv.org/html/2402.10329v3/UMI-Teaser.png> |
| UMI Fig. 5 | 框图（时序） | 时间轴当骨架；每路信号左侧放图标和频率；观测一种颜色、动作一种颜色 | <https://arxiv.org/html/2402.10329v3/UMI-method.png> |
| UMI Fig. 7 | 关键帧条带 | 一行一个任务；每帧底部半透明白条写步骤；帧上叠运动箭头；泛化变体用绿色边框加标签 | <https://arxiv.org/html/2402.10329v3/UMI-Task.png> |
| π0 Fig. 1 | 头图 | 三栏“输入 → 模型 → 结果”；全图只有一处高饱和；每个结果标题里只有一个关键词上色 | <https://arxiv.org/html/2410.24164v4/teaser_fig.png> |
| π0 Fig. 3 | 框图 | 主干画成横跨 token 块的白色长条，编码器画成梯形，输入从下进、输出从上出 | <https://arxiv.org/html/2410.24164v4/overview.png> |
| π0 微调结果柱图 | 柱图 | 同一色相，以实心、斜线、空心区分变体 | <https://arxiv.org/html/2410.24164v4/figures/complex_finetune.png> |

想在本机离线查看这 6 张图，可以运行 `python refs/fetch_refs.py --local`。它们会下载到 `refs/_local/`，这个目录已写进 `.gitignore`，不要提交。
