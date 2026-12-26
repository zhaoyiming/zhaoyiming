# 赵一鸣 · Yiming Zhao

简历和学术主页统一在 [zhaoyiming/research-cv](https://github.com/zhaoyiming/zhaoyiming/tree/main/research-cv) 维护。

- **[具身智能](https://zhaoyiming.github.io/research-cv/zh.html#embodied-ai)** · 视觉语言导航、机载推理与机载部署。
- **[无人机低空智能](https://zhaoyiming.github.io/research-cv/zh.html#low-altitude)** · 雷达与相机融合、无人机三维检测与飞行风险评估。
- **[大语言模型（LLM）](https://zhaoyiming.github.io/research-cv/zh.html#llm)** · RUA 与多智能体推理。

**目前正在寻找无人机自主系统、具身智能等方向的博士后岗位或科研实习机会。**

**[中文主页](https://zhaoyiming.github.io/research-cv/zh.html)** · [English](https://zhaoyiming.github.io/research-cv/) · [中文简历](赵一鸣_CV_CN.pdf) · [English CV](Yiming_Zhao_CV_EN.pdf) · [Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ) · [邮箱](mailto:zym736531683@gmail.com)

## 近期论文

- **2026 年 10 月** · [LightVLN](https://arxiv.org/abs/2610.05024) · 发布预印本，已投稿至 ICRA 2027（CCF-B）
- **2026 年 10 月** · [Sensing in Low-altitude Wireless Networks](https://doi.org/10.1109/MCOM.001.2600143) · 发表于 IEEE Communications Magazine（2025 年影响因子 8.4）
- **2026 年 9 月** · [SRCF-UAV](https://doi.org/10.1109/ICRA57385.2026.11696672) · ICRA 2026（CCF-B）论文收录于 IEEE Xplore
- **2026 年 9 月** · [SQRCF-UAV](https://zhaoyiming.github.io/research-cv/zh.html#sqrcf-paper) · 投稿至 ICRA 2027（CCF-B）

[全部论文与稿件](https://zhaoyiming.github.io/research-cv/zh.html#publications) · [研究项目与实验平台](https://zhaoyiming.github.io/research-cv/zh.html#research) · [LightVLN 导航演示](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4) · [SRCF-UAV 数据集](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[English README](README.md)

<details>
<summary>编译简历与生成网页</summary>

在本文件所在目录使用 XeLaTeX 编译，所需的 TeX Gyre Termes 和 Fandol 均随 TeX Live 提供。两份简历共用 `design.tex` 和 `papers.tex`。在 Overleaf 中上传四个 TeX 文件，选择 `main_zh.tex` 或 `main.tex` 为主文件。

```sh
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
python3 build_site.py
```

脚本从论文清单和双语网页文案生成静态网页。网页使用仓库内的图片、视频和两份 PDF。Inter 与 Newsreader 字体的许可文件位于 `assets/` 目录。

</details>
