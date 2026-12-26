# Yiming Zhao · 赵一鸣

My research focuses on aerial vision-and-language navigation, radar–camera fusion for 3D UAV detection, and risk assessment in low-altitude airspace.

**I am seeking postdoctoral positions and research internships in UAV autonomy, embodied AI, and related areas.**

**[Academic homepage](https://zhaoyiming.github.io/research-cv/)** · **[中文主页](https://zhaoyiming.github.io/research-cv/zh.html)** · [English CV](Yiming_Zhao_CV_EN.pdf) · [中文简历](赵一鸣_CV_CN.pdf) · [Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ) · [Email](mailto:yzhao517@connect.hkust-gz.edu.cn)

## Education and experience

| Period | Institution | Role |
| :--- | :--- | :--- |
| 2024 – present | HKUST (Guangzhou) | PhD student in Internet of Things |
| 2022 – 2024 | NIO | Speech algorithms |
| 2021 | Tencent AI Lab | Speech algorithm intern |
| 2020 – 2023 | Nanjing University of Aeronautics and Astronautics | Master’s in Software Engineering |
| 2018 – 2019 | Yuan Ze University | Exchange in Information Engineering |
| 2016 – 2020 | Henan University | Bachelor’s in Network Engineering |

**Academic service** · Reviewer for ICRA 2027

## Recent papers

- **Oct 2026** · [LightVLN](https://arxiv.org/abs/2610.05024) · Preprint, submitted to ICRA 2027
- **Oct 2026** · [Sensing in Low-altitude Wireless Networks](https://doi.org/10.1109/MCOM.001.2600143) · IEEE Communications Magazine
- **Sep 2026** · [SRCF-UAV](https://doi.org/10.1109/ICRA57385.2026.11696672) · ICRA 2026, added to IEEE Xplore
- **Sep 2026** · [SQRCF-UAV](https://zhaoyiming.github.io/research-cv/#sqrcf-paper) · Submitted to ICRA 2027

[All publications and manuscripts](https://zhaoyiming.github.io/research-cv/#publications) · [Research projects](https://zhaoyiming.github.io/research-cv/#research) · [LightVLN flight demo](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4) · [SRCF-UAV dataset](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[中文说明](README_zh.md)

<details>
<summary>Build the CVs and website</summary>

Use XeLaTeX with TeX Live, Libertinus Serif, TeX Gyre Heros and Fandol fonts. Both editions share `design.tex` and `papers.tex`. In Overleaf, upload the four TeX files and choose `main.tex` or `main_zh.tex` as the main document.

```sh
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
python3 build_site.py
```

The Python script generates both static pages from the paper list and bilingual website copy. The website uses the local assets and two PDFs. Inter and Newsreader are distributed under the SIL Open Font License in `assets/`.

</details>
