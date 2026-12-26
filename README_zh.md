# 赵一鸣 · 科研简历

[English](README.md) · **简体中文**

[English PDF](Yiming_Zhao_CV_EN.pdf)　·　[中文 PDF](赵一鸣_CV_CN.pdf)　·　[English TeX](main.tex)　·　[中文 TeX](main_zh.tex)

中英文科研简历涵盖空中视觉语言导航、雷达与相机融合和声学感知。两版均保留论文原题、作者顺序和通讯作者标记。

## 用 XeLaTeX 编译

使用包含 TeX Gyre 和 Fandol 字体的 TeX Live。

```sh
latexmk -xelatex -jobname=Yiming_Zhao_CV_EN main.tex
latexmk -xelatex -jobname=赵一鸣_CV_CN main_zh.tex
```

也可以选定相应的 TeX 文件，连续运行两次 `xelatex -interaction=nonstopmode -halt-on-error`。

## Overleaf

上传项目 ZIP，选择 XeLaTeX 编译器，将英文 `main.tex` 或中文 `main_zh.tex` 设为主文件。源码使用 TeX Live 自带字体。

## 内容范围

简历基于 2026 年 9 月 16 日的原稿。日期及录用、投稿状态按原稿保留，不列期刊排名和影响因子。LightVLN 条目于 9 月 18 日依据当时稿件更新了模型规模、基准结果和硬件在环推理速率。其他数值与论文状态来自原稿，未单独复核。

公开版保留工作邮箱和 GitHub，省略私人电话、生日、微信和空白章节。此处不分发原始模板和原简历。
