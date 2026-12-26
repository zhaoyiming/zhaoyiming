<a href="https://zhaoyiming.github.io/research-cv/zh.html"><img align="right" src="assets/campus.png" width="29%" alt="LightVLN 三维校园重建模型"></a>

# 赵一鸣 · Yiming Zhao

香港科技大学（广州）物联网学域博士研究生。

我研究无人机如何理解语言指令并自主导航，也关注如何融合雷达与相机观测，发现无人机并评估飞行风险。

**[中文科研主页](https://zhaoyiming.github.io/research-cv/zh.html)**　·　[English](https://zhaoyiming.github.io/research-cv/)　·　[中文简历](赵一鸣_CV_CN.pdf)　·　[English CV](Yiming_Zhao_CV_EN.pdf)

<br clear="right">

## 代表性研究

[**LightVLN**](https://zhaoyiming.github.io/research-cv/zh.html#navigation)　机载视觉语言导航<br>
[预印本](https://arxiv.org/abs/2610.05024) · [代码](https://github.com/zhaoyiming/LightVLN) · [飞行演示](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4)

[**SRCF-UAV**](https://zhaoyiming.github.io/research-cv/zh.html#fusion)　稀疏雷达与相机融合三维检测<br>
[ICRA 2026 论文](https://doi.org/10.1109/ICRA57385.2026.11696672) · [代码与权重](https://github.com/zhaoyiming/SRCF-UAV) · [数据集](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[**SQRCF-UAV**](https://zhaoyiming.github.io/research-cv/zh.html#stream)　流式无人机三维检测

[**H²MAR**](https://zhaoyiming.github.io/research-cv/zh.html#risk)　无人机风险评估与预警

[论文与稿件](https://zhaoyiming.github.io/research-cv/zh.html#publications)　·　[Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ)　·　[邮箱](mailto:yzhao517@connect.hkust-gz.edu.cn)　·　[English README](README.md)

<details>
<summary>编译简历与生成网页</summary>

使用 XeLaTeX，所需的 Libertinus Serif、TeX Gyre Heros 和 Fandol 均随 TeX Live 提供。两份简历共用 `design.tex` 和 `papers.tex`。在 Overleaf 中上传四个 TeX 文件，选择 `main_zh.tex` 或 `main.tex` 为主文件。

```sh
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
python3 build_site.py
```

脚本从论文清单和双语网页文案生成静态网页。网页使用仓库内的图片、视频和两份 PDF。Inter 与 Newsreader 字体的许可文件位于 `assets/` 目录。

</details>
