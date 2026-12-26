# Yiming Zhao · Research CV

**English** · [简体中文](README_zh.md)

[English PDF](Yiming_Zhao_CV_EN.pdf)　·　[中文 PDF](赵一鸣_CV_CN.pdf)　·　[English TeX](main.tex)　·　[中文 TeX](main_zh.tex)

Academic CVs covering aerial navigation, radar–camera fusion and acoustic sensing. Both editions preserve the original paper titles, author order and corresponding-author markers.

## Build with XeLaTeX

Use TeX Live with TeX Gyre and Fandol fonts.

```sh
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
```

Or run `xelatex -interaction=nonstopmode -halt-on-error` twice with the desired `.tex` file.

## Overleaf

Upload the project ZIP to Overleaf, choose **XeLaTeX**, and set `main.tex` (English) or `main_zh.tex` (中文) as the main document. The source is self-contained and uses fonts included in TeX Live.

## Content

Content is adapted from Yiming Zhao's resume dated September 16, 2026. Author order, corresponding-author markers, source entry dates, and accepted/submitted distinctions are preserved. Venue rankings and impact factors are omitted. The LightVLN research entry was updated on September 18, 2026 from the latest author-provided manuscript, including model size, benchmark results, and hardware-in-the-loop inference rates. Other quantitative results and publication statuses reflect the supplied resume. These claims have not been independently revalidated.

The public CV includes professional email and GitHub contact details. Personal telephone, birth date, and WeChat ID are omitted. Empty template sections are removed. The source template and original resume are not redistributed in this repository.
