# Yiming Zhao · 赵一鸣

The CVs and academic site are maintained in [zhaoyiming/research-cv](https://github.com/zhaoyiming/zhaoyiming/tree/main/research-cv).

- **[Embodied AI](https://zhaoyiming.github.io/research-cv/#embodied-ai)** · Vision-and-language navigation, onboard inference, and onboard deployment.
- **[Low-altitude UAV intelligence](https://zhaoyiming.github.io/research-cv/#low-altitude)** · Radar–camera fusion, 3D UAV detection, and flight risk assessment.
- **[LLM](https://zhaoyiming.github.io/research-cv/#llm)** · RUA and multi-agent reasoning.

**I am seeking postdoctoral positions and research internships in UAV autonomy, embodied AI, and related areas.**

**[Academic homepage](https://zhaoyiming.github.io/research-cv/)** · **[中文主页](https://zhaoyiming.github.io/research-cv/zh.html)** · [English CV](Yiming_Zhao_CV_EN.pdf) · [中文简历](赵一鸣_CV_CN.pdf) · [Google Scholar](https://scholar.google.com/citations?user=BeujiMAAAAAJ) · [Email](mailto:zym736531683@gmail.com)

## Recent papers

- **Oct 2026** · [LightVLN](https://arxiv.org/abs/2610.05024) · Preprint, submitted to ICRA 2027 (CCF-B)
- **Oct 2026** · [Sensing in Low-altitude Wireless Networks](https://doi.org/10.1109/MCOM.001.2600143) · IEEE Communications Magazine (2025 IF 8.4)
- **Sep 2026** · [SRCF-UAV](https://doi.org/10.1109/ICRA57385.2026.11696672) · ICRA 2026 (CCF-B), added to IEEE Xplore
- **Sep 2026** · [SQRCF-UAV](https://zhaoyiming.github.io/research-cv/#sqrcf-paper) · Submitted to ICRA 2027 (CCF-B)

[All publications and manuscripts](https://zhaoyiming.github.io/research-cv/#publications) · [Research projects and platforms](https://zhaoyiming.github.io/research-cv/#research) · [LightVLN navigation demo](https://zhaoyiming.github.io/research-cv/assets/lightvln.mp4) · [SRCF-UAV dataset](https://huggingface.co/datasets/mingmingmo/SRCF-UAV)

[中文说明](README_zh.md)

<details>
<summary>Build the CVs and website</summary>

Run the commands in this directory with XeLaTeX, TeX Gyre Termes and Fandol from TeX Live. Both editions share `design.tex` and `papers.tex`. In Overleaf, upload the four TeX files and choose `main.tex` or `main_zh.tex` as the main document.

```sh
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
python3 build_site.py
```

The Python script generates both static pages from the paper list and bilingual website copy. The website uses the local assets and two PDFs. Inter and Newsreader are distributed under the SIL Open Font License in `assets/`.

</details>
