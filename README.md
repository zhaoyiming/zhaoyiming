<a href="https://zhaoyiming.github.io/research-cv/"><img align="right" src="assets/campus.png" width="29%" alt="LightVLN campus reconstruction"></a>

# Yiming Zhao · 赵一鸣

PhD student in Internet of Things at the Hong Kong University of Science and Technology (Guangzhou).

I study how drones follow language instructions and how ground sensors detect aircraft and assess flight risk.

**[Academic homepage](https://zhaoyiming.github.io/research-cv/)**　·　[中文主页](https://zhaoyiming.github.io/research-cv/zh.html)　·　[English CV](Yiming_Zhao_CV_EN.pdf)　·　[中文简历](赵一鸣_CV_CN.pdf)

<br clear="right">

## Selected research

[**LightVLN**](https://zhaoyiming.github.io/research-cv/#navigation)　Onboard navigation from language instructions<br>
[Preprint](https://arxiv.org/abs/2610.05024) · [Code](https://github.com/zhaoyiming/LightVLN) · [Flight demo](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4)

[**SRCF-UAV**](https://zhaoyiming.github.io/research-cv/#fusion)　Sparse radar-camera fusion for 3D detection<br>
[ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696672) · [Code and weights](https://github.com/zhaoyiming/SRCF-UAV) · [Dataset](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[**SQRCF-UAV**](https://zhaoyiming.github.io/research-cv/#stream)　Streaming 3D detection from sequential sensor observations

[**H²MAR**](https://zhaoyiming.github.io/research-cv/#risk)　UAV risk assessment and early warning

[Publications and manuscripts](https://zhaoyiming.github.io/research-cv/#publications)　·　[Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ)　·　[Email](mailto:yzhao517@connect.hkust-gz.edu.cn)　·　[中文说明](README_zh.md)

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
