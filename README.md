# 阿波罗尼奥斯《圆锥曲线论》（全八卷公有版）中文译注本

> **[翻译路线](ROADMAP.md)**　只据原著逐句直译为现代书面汉语，按原有数学概念转写现代符号。起草、定词和校对都不得查阅或沿用已有中译本及其衍生资料。下文记载现有成书与文件结构。

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

> **Conica / Κωνικά** — Apollonius of Perga（约公元前 200 年），附欧托基奥斯古注、帕普斯卷 VII 引理随文参注及哈雷 1710 卷 VIII 重构

## 项目说明

本项目为古希腊数学家佩尔格的阿波罗尼奥斯《圆锥曲线论》的**人类公有领域纯正底本直译本**，收录现存全七卷（387 题）与哈雷重构卷 VIII（33 题），全部几何插图均由自主 TikZ 参数化矢量源码重绘。

- **成书 PDF**：[`Apollonius_Conics_PublicDomain.pdf`](./Apollonius_Conics_PublicDomain.pdf)（共 **480 页**，XeLaTeX 零报错、零未定义引用编译）
- **法理底本（100% 公有领域）**：
  - 卷 I–IV（226 题）及欧托基奥斯古注：主据 J. L. Heiberg 校勘 Teubner 希拉对页标准本（1891–1893）直译；
  - 卷 V–VII（161 题）以阿拉伯文抄本 `MS. Marsh 667` 核对 Halley 1710 拉丁传译本。卷 VIII（33 题）为哈雷的拉丁文重构。
  - 参校 Commandino (1566)、Borelli (1661)、Balsam (1861)、Zeuthen (1886)、Nix (1889) 与 Heath (1896)。
- **版权纯度声明**：本仓库仅收录 100% 公有领域源文与原创矢量图，已与任何现代受版权保护参考译本及私人比勘笔记彻底物理隔离。详见 [`ROADMAP.md`](./ROADMAP.md)。

## 目录结构

- `Apollonius_Conics_PublicDomain.pdf`：人类公有全本 PDF（480 页）
- `book/main_public_domain.tex`：公有全本 XeLaTeX 主入口
- `book/macros/`：排版与古希腊综合几何语义宏
- `book/figures/`：全书 41 组自主编写 TikZ 矢量几何图源码
- `book/public_chapters/`：卷首凡例与卷 I–VIII 全部公有章节源码

## 英文字母点标版

[阅读补丁版 PDF](Apollonius_Conics_PublicDomain_LatinLabels.pdf)　·　[生成脚本](latin_labels.py)

正文、比例式与图中的几何标记按卷首表转写。大写 Γ、Ζ、Η、Θ 分别作 C、F、G、H，小写同序。卷二、卷三的补充字母 ϙ、ϡ、ϛ 分别作 j、z、s。保留坐标变量、函数和校勘所引的原文。

在本书仓库根目录运行 `python latin_labels.py`，使用 XeLaTeX 生成独立的补丁版。原稿和原版 PDF 保持不变。`--check` 可单独检查改写，`--source 新目录` 可导出排版用的 TeX 文件。

## 本地编译

进入 `book/` 目录执行两轮 XeLaTeX 编译：

```bash
cd book
xelatex -interaction=nonstopmode main_public_domain.tex
xelatex -interaction=nonstopmode main_public_domain.tex
```

## 许可证

本仓库中的中文译注、LaTeX 源码、TikZ 矢量图及脚本等原创内容采用 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)（`LicenseRef-MITNC-1.0`）许可协议（历史原典底本仍属公有领域）。
