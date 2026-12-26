# 赵一鸣 · Yiming Zhao

研究方向包括无人机视觉语言导航、基于雷达与相机融合的无人机三维检测，以及低空飞行风险评估。

**目前正在寻找无人机自主系统、具身智能等方向的博士后岗位或科研实习机会。**

**[中文主页](https://zhaoyiming.github.io/research-cv/zh.html)** · [English](https://zhaoyiming.github.io/research-cv/) · [中文简历](赵一鸣_CV_CN.pdf) · [English CV](Yiming_Zhao_CV_EN.pdf) · [Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ) · [邮箱](mailto:yzhao517@connect.hkust-gz.edu.cn)

## 教育与工作经历

| 时间 | 单位 | 经历 |
| :--- | :--- | :--- |
| 2024 年至今 | 香港科技大学（广州） | 物联网学域博士研究生 |
| 2022 – 2024 | 蔚来汽车 | 语音算法 |
| 2021 | 腾讯 AI Lab | 语音算法实习生 |
| 2020 – 2023 | 南京航空航天大学 | 软件工程硕士 |
| 2018 – 2019 | 元智大学 | 资讯工程专业交换生 |
| 2016 – 2020 | 河南大学 | 网络工程学士 |

**学术服务** · ICRA 2027 审稿人

## 近期论文

- **2026 年 10 月** · [LightVLN](https://arxiv.org/abs/2610.05024) · 发布预印本，已投稿至 ICRA 2027
- **2026 年 10 月** · [Sensing in Low-altitude Wireless Networks](https://doi.org/10.1109/MCOM.001.2600143) · 发表于 IEEE Communications Magazine
- **2026 年 9 月** · [SRCF-UAV](https://doi.org/10.1109/ICRA57385.2026.11696672) · ICRA 2026 论文收录于 IEEE Xplore
- **2026 年 9 月** · [SQRCF-UAV](https://zhaoyiming.github.io/research-cv/zh.html#sqrcf-paper) · 投稿至 ICRA 2027

[全部论文与稿件](https://zhaoyiming.github.io/research-cv/zh.html#publications) · [研究项目](https://zhaoyiming.github.io/research-cv/zh.html#research) · [LightVLN 飞行演示](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4) · [SRCF-UAV 数据集](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[English README](README.md)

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
