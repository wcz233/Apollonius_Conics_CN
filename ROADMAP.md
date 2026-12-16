# 《阿波罗尼奥斯〈圆锥曲线论〉（现存七卷全本）暨欧托基奥斯古注与哈雷卷 VIII 重构》翻译、公有拆分与 Lean 4 形式化项目路线声明

> **文档性质**：本项目三阶段总体路线、LaTeX 与矢量几何作图结构化输入规范、双册公有化策略与 Lean 4 后置验证声明（定稿）  
> **工作区根目录**：`d:/NT/Math/Apollonius/`  
> **已归档原典底本**：见 [references/README.md](./references/README.md)（32 个文件，593.05 MB，含 SHA-256 清单 [语料来源与SHA256.json](./语料来源与SHA256.json)）

---

## 一、核心指导思想与三阶段总览

古典综合几何的 Lean 4 形式化——尤其是追求**“排除现代解析坐标与微积分概念污染”**的古希腊斜圆锥截面本体论、面积贴合术（$\pi\alpha\rho\alpha\beta\omicron\lambda\acute{\eta} / \dot{\upsilon}\pi\varepsilon\rho\beta\omicron\lambda\acute{\eta} / \acute{\varepsilon}\lambda\lambda\varepsilon\iota\psi\iota\varsigma$）及顺序/凸凹隐含前提严密建模——探索周期极长，极易在局部陷入冗长调试。因此，本项目参照《丢番图〈算术〉》工程经验，明确实行**“先译后证、文图码分离、以洁净 LaTeX 与参数化几何图喂给 Lean、再以 Lean 反向修书”**的三大阶段路线：

1. **第一阶段：全七卷完整版 + 古代核心附带文献 LaTeX 翻译、矢量重绘与结构化编纂（纯 LaTeX + TikZ/Asymptote，不做 Lean，仅个人研究）**
   - 一气呵成完成**阿波罗尼奥斯《圆锥曲线论》现存全部七卷（387 题：希腊语卷 I–IV 计 226 题 + 阿拉伯语存世卷 V–VII 计 161 题）+ 哈雷 1710 卷 VIII 重构（33 题）+ 欧托基奥斯古注（卷 I–IV）+ 帕普斯《数学汇编》卷 VII 导述与引理 + 巴努·穆萨序言/前言 + 塞雷诺斯《圆柱与圆锥截线论》（可选附录）**的原著忠实直译（配现代解析/综合旁注与自主重绘矢量几何图），输出本地个人研究完整版 PDF。
   - **双重目标**：既是一部忠实古希腊综合几何原貌的高可读中文译注全本，更是一份**格式统一、点标清晰、图形参数化、零 OCR 噪声、显式标注《几何原本》引用与限定条件（$\delta\iota\omicron\rho\iota\sigma\mu\acute{\omicron}\varsigma$）的 LaTeX 标准输入库**，彻底取代杂乱古籍扫描件，为第三阶段 Lean 4 形式化铺平道路。
2. **第二阶段：人类公有版独立拆分与公开发布（保障千年人类公有知识完整自由共享）**
   - **本作相比《丢番图〈算术〉》的重大公有优势**：《圆锥曲线论》不仅**卷 I–IV 拥有全套 100% 公有领域古希腊/拉丁底本**（Heiberg 1891–1893、First1KGreek XML、Commandino 1566、Halley 1710），而且**阿拉伯语存世卷 V–VII 同样拥有全套 100% 公有领域一手与经典底本**——包括牛津博德利图书馆 **公元 1070 年阿拉伯文主抄本 `MS. Marsh 667`（358 页全本官方 IIIF 影像）**、**Halley 1710 直接据该抄本译出的完整拉丁直译本**、**Borelli & Ecchellensis 1661 首印拉丁本**、**Nix 1889 萨比特阿拉伯原文印刷校勘本**、**Balsam 1861 全八卷完整德译本**与 **Heath 1896 全七卷改写导论本**。
   - 因此，只要第一阶段在 `public_chapters/` 中严守底本纯度，第二阶段即可**零删减、零残缺地拆出涵盖全部七卷 387 题 + 哈雷重构卷 VIII 33 题 + 欧托基奥斯古注 + 帕普斯卷 VII 引理 + 巴努·穆萨序言 + 塞雷诺斯两书的完整《人类公有版 PDF》**自由公开发布；
   - 将依赖现代受版权保护著作（Toomer 1990、Green Lion Press / Taliaferro 1952 / Fried 2002、Rashed / Decorps-Foulquier / Federspiel 2008–2014、朱恩宽 2014 & 2018 等）的现代学术校勘笔记、现代导论评述与非公有附录，独立保留于**个人研究增补专册 PDF**，与人类公有版彻底物理分离、绝不混发。
3. **第三阶段：Lean 4 形式化验证、开源发布与“以码修书”（延迟启动）**
   - 直接以第一阶段产出的统一结构化 LaTeX 为权威输入源，在独立开源仓库 `formal/` 中开展 Lean 4 形式化，**衔接你既有的《几何原本》公理与比例论底座**，兼顾**“纯综合圆锥几何本体论（去解析坐标污染）”**与**“实欧氏空间解析模型桥接验证”**；
   - 向 GitHub 公开发布 **Lean 4 源码及其合规数学衍生物**（Blueprint 蓝图、跨《几何原本》与《圆锥曲线论》的命题依赖图谱、验证覆盖率看板、机器核验历史几何勘误与隐含前提总表）；
   - 最后依据机器核验通过的 Lean 证明与勘误日志，集中回头精修第一、二阶段的 LaTeX 全书，激活并回填双向定理锚点与严密校注。

---

## 二、全书收录范围与版权拆分归属总表

第一阶段按**阿波罗尼奥斯原书八卷历史正序**编纂全本，每道命题以 **Heiberg（卷 I–IV）/ Halley & Toomer（卷 V–VII）标准题号**为主号，并按需标注 **Heath 1896 / Borelli 1661 对照题号**；同时从第一天起在目录层面区分版权属性，确保第二阶段无痛拆分：

| 完整版顺序 | 模块内容 | 底本依据 | 第二阶段归属与公有化策略 |
| --- | --- | --- | --- |
| **卷首** | 古代生平与文献证言（Heiberg 卷 2 *Testimonia*）、帕普斯卷 VII《圆锥曲线论》总评、巴努·穆萨《圆锥曲线论》总序、1566 Commandino / 1710 Halley 历史序言精选、全书术语与希腊-拉丁点标凡例 | Heiberg 卷 2；Pappus Hultsch 卷 2；MS. Marsh 667（阿拉伯原抄本）& Nix 1889；Commandino 1566；Halley 1710 | **人类公有版（纯公有直译，可公开）** |
| **第一编** | **卷 I（60 题）**：致欧德摩斯总序、第一组定义（8 条）、斜圆锥截线生成与特征关系（`I.1–16`）、直径/切线/纵坐标线、第二组定义（3 条）、直径变换与截线作图（`I.17–60`）+ 随文挂接**欧托基奥斯卷 I 古注** | Heiberg 卷 1–2 为主；参 Commandino 1566、Barrow 1675、Halley 1710、Balsam 1861、Heath 1896、Zeuthen 1886 | **人类公有版（纯公有直译，可公开）** |
| **第二编** | **卷 II（53 题）**：致欧德摩斯短简、双曲线渐近线理论（`II.1–14`）、对置截线与共轭双曲线（`II.15–23`）、直径/中心/轴与切线作图问题（`II.24–53`）+ 随文挂接**欧托基奥斯卷 II 古注** | 同第一编（纯公有底本直译） | **人类公有版（纯公有直译，可公开）** |
| **第三编** | **卷 III（56 题）**：切线与弦所围图形面积等式（`III.1–29`）、调和分割与极点极线（`III.30–40`）、切线交点、**焦点理论（`III.45–52`）**及**三线与四线轨迹（`III.53–56`）** + 随文挂接**欧托基奥斯卷 III 古注** | 同第一编（纯公有底本直译） | **人类公有版（纯公有直译，可公开）** |
| **第四编** | **卷 IV（57 题）**：致阿塔罗斯信、直线与圆锥截线调和分割续论（`IV.1–23`）、**两圆锥截线相交与相切最多交点数的完整分类讨论（`IV.24–57`）** + 随文挂接**欧托基奥斯卷 IV 古注** | Heiberg 卷 2 + `First1KGreek` 洁净 Unicode TEI XML（卷 IV 全 57 题）；参 Commandino 1566、Halley 1710、Balsam 1861、Heath 1896 | **人类公有版（纯公有直译，可公开）** |
| **第五编** | **卷 V（77 题，阿拉伯语存世）**：致阿塔罗斯信、**点到圆锥截线的极小与极大线段（`V.1–26`）、法线与垂直性（`V.27–43`）、法线条数判定条件与渐屈线前身（`V.44–63`）、极值比较（`V.64–77`）** | **纯公有直译主轨**：Halley 1710（据 MS. Marsh 667 直译拉丁本）+ **牛津 `MS. Marsh 667`（1070 年阿拉伯原抄本 IIIF 影像）逐疑直核** + Nix 1889（卷 V 序言与 1–7 题阿拉伯校本）+ Borelli 1661 + Balsam 1861 + Heath 1896 + Zeuthen 1886 | **人类公有版（纯公有直译，可公开）**；另见下方“现代版权校勘专册”对读注 |
| **第六编** | **卷 VI（33 题，阿拉伯语存世）**：致阿塔罗斯信、11 条定义、圆锥截线的全等与相似性（`VI.1–27`）以及**在给定直圆锥上截出给定圆锥曲线之构造问题（`VI.28–33`）** | 同第五编（Halley 1710 + MS. Marsh 667 核校 + Borelli 1661 + Balsam 1861 + Heath 1896） | **人类公有版（纯公有直译，可公开）** |
| **第七编** | **卷 VII（51 题，阿拉伯语存世）**：致阿塔罗斯信、**同源线与共轭直径和差/平方和差/乘积的定值与极值不等式（`VII.1–51`）**（原为已佚卷 VIII 奠基） | 同第五编（Halley 1710 + MS. Marsh 667 核校 + Borelli 1661 + Balsam 1861 + Heath 1896） | **人类公有版（纯公有直译，可公开）** |
| **第八编** | **卷 VIII（已佚 · 哈雷 1710 重构本，33 题）**：据帕普斯卷 VII 引理重构的共轭直径与截线作图问题全 33 题 | Halley 1710 拉丁原本 + Balsam 1861 德译对照 + Pappus 卷 VII 引理互证 | **人类公有版（纯公有直译，可公开）** |
| **第九编** | **古代核心附带文献与总索引**：阿波罗尼奥斯《圆锥曲线论》残篇（Heiberg 卷 2）、帕普斯《数学汇编》卷 VII 全部《圆锥曲线论》引理（Hultsch 卷 2）、塞雷诺斯《圆柱截线论》与《圆锥截线论》（Heiberg 1896）、**Heiberg / Halley / Heath / Borelli 全书题号总对照表**及**《几何原本》跨书引用总索引** | 全部 100% 公有领域原典（Heiberg 卷 2、Pappus Hultsch 卷 2、Serenus Heiberg 1896、Halley 1710、Borelli 1661、Heath 1896、Balsam 1861 牛顿《原理》附录选注） | **人类公有版（纯公有直译，可公开）** |
| **现代校勘专册** | 涉及现代受版权保护著作之专题对勘与译介笔记：Toomer (1990) / 朱恩宽 (2014) 阿拉伯校勘异文详评及附录 C/D（希拉齐前言、惠更斯解帕普斯问题）、Green Lion Press / Taliaferro (1952) / Fried (2002) / 朱恩宽 (2018) 现代导论与三线/四线轨迹考析、Rashed / Decorps-Foulquier / Federspiel (2008–2014) 新校勘比较笔记 | 现代版权文献（本地私用） | **受版权个人专册（仅本地私用，与公有版彻底物理隔离）** |

---

## 三、面向“人读 + 图形复现 + Lean 解析”三友好的 LaTeX 工程规范

第一阶段的核心产出是一套**干净、统一、强结构化的 LaTeX 文本与矢量图库**，同时满足古典几何美感、精准作图可视化与第三阶段 Lean 4 形式化的结构化输入需求：

### 1. 统一的目录与分册编译架构
```text
d:/NT/Math/Apollonius/
├── ROADMAP.md                          # 本文档：三阶段总体路线与工程规范
├── 语料来源与SHA256.json                # 32 份文献完整来源、版权属性与 SHA-256 清单
├── references/                         # 已归档原典底本（详见 references/README.md）
│   ├── original/                       # 9 册 100% 公有领域一手原典与校勘本 PDF
│   ├── translations/                   # 公有译本（Balsam 1861, Heath 1896）与本地版权参考译本
│   ├── secondary/                      # 公有数学史经典专著（Zeuthen 1886）
│   └── text/                           # First1KGreek 卷 IV XML、MS. Marsh 667 IIIF 清单及 14 份 OCR
├── book/
│   ├── macros/                         # 排版宏、古希腊综合几何记号宏、结构化命题环境、预留 Lean/Euclid 锚点宏
│   ├── figures/                        # 【自主源码重绘】TikZ / Asymptote 参数化几何插图源码（按卷分目录，100% 原创公有）
│   ├── public_chapters/                # 【100% 公有领域源文】卷首、卷 I–VII（387 题）、欧托基奥斯古注、哈雷卷 VIII、帕普斯引理、塞雷诺斯
│   ├── copyrighted_chapters/           # 【受版权保护衍生源文】Toomer/Green Lion/Fried/Rashed/朱恩宽等现代校勘对读笔记与非公有附录
│   ├── main_complete_personal.tex      # 【第一阶段主目标】完整个人研究版 PDF（合并 public + copyrighted，仅本地私用）
│   ├── main_public_domain.tex          # 【第二阶段拆分目标 A】人类公有全本独立 PDF（严禁引入 copyrighted_chapters/，完整覆盖七卷+卷 VIII+古注，可公开）
│   └── main_private_supplement.tex     # 【第二阶段拆分目标 B】现代版权校勘对读增补专册 PDF（仅本地私用）
└── formal/                             # 【第三阶段启用】独立公开 Git 仓库：Lean 4 形式化源码及合规衍生物
```

### 2. 为第三阶段 Lean 综合几何建模而设计的单题结构化写法
每道命题、每条定义与每段欧托基奥斯古注均采用统一语义宏与清晰分块，使后续人工或 AI 编写 Lean 4 代码时，能直接提取“空间/平面对象—构造假设—限定条件（Diorismos）—比例/面积推导链—结论—所引《几何原本》定理”：

1. **唯一规范锚点**：每题绑定固定 ID（如 `\apollid{I.11}`、`II.14`、`III.45`、`IV.25`、`V.51`、`VI.11`、`VII.12`、`VIII.1`、`Eut.I.11`、`Papp.VII.L1`、`Ser.Cyl.1`），并按需双标 **Heath 1896 / Borelli 1661 对照题号**。
2. **希腊-拉丁-阿拉伯点标统一映射约定**：
   - 古希腊文（卷 I–IV）原始字母 $\mathrm{A},\mathrm{B},\Gamma,\Delta,\mathrm{E},\mathrm{Z},\mathrm{H},\Theta,\mathrm{I},\mathrm{K},\Lambda,\mathrm{M},\mathrm{N},\Xi,\mathrm{O},\Pi,\mathrm{P},\Sigma,\mathrm{T},\Upsilon,\Phi,\mathrm{X},\Psi,\Omega$ 与阿拉伯文（卷 V–VII）字母序列（*abjad*）在跨卷与跨语对照中极易错位；
   - 确立全书统一的点标转写规范（每题题头明示底本字母与图版字母对应），确保插图字母、中文正文、现代旁注与未来 Lean 变量名 **100% 一一对应**。
3. **语义分块环境（还原古典几何六段结构 + 现代旁注层）**：
   - **题述（Protasis / Enunciation）与限定/判别条件（Diorismos）**：清晰分离一般命题陈述、存在性条件（如卷 V 法线条数判别界、卷 VI 圆锥截入条件）与分类情形（如卷 IV 同侧/异侧、凸凹朝向）；
   - **几何对象与参数化矢量图 `\apollfig{...}`**：列出全部给定与构造对象，配 100% 自主编写的 TikZ/Asymptote 矢量图（每页或随题重复排图，方便长证明对照阅读）；
   - **正文直译层**：忠实保留阿波罗尼奥斯的前现代综合几何语言与术语体系——如“贴合（$\pi\alpha\rho\alpha\beta\omicron\lambda\acute{\eta}$，抛物线）”、“超出（$\dot{\upsilon}\pi\varepsilon\rho\beta\omicron\lambda\acute{\eta}$，双曲线）”、“亏缺（$\acute{\varepsilon}\lambda\lambda\varepsilon\iota\psi\iota\varsigma$，椭圆）”、“对置截线（$\dot{\alpha}\nu\tau\iota\kappa\varepsilon\acute{\iota}\mu\varepsilon\nu\alpha\iota$）”、“正焦弦/直边（$\dot{\omicron}\rho\theta\acute{\iota}\alpha$，*latus rectum*）”、“横径（$\pi\lambda\alpha\gamma\acute{\iota}\alpha$，*latus transversum*）”、“纵坐标线/序引线（$\tau\varepsilon\tau\alpha\gamma\mu\acute{\varepsilon}\nu\omega\varsigma\ \kappa\alpha\tau\eta\gamma\mu\acute{\varepsilon}\nu\eta$）”、“特征关系（$\sigma\acute{\upsilon}\mu\pi\tau\omega\mu\alpha$）”、“矩形所围面积 $\mathrm{AB}\cdot\mathrm{B}\Gamma$”、“正方形 $\mathrm{B}\Delta^2$”与复合比（*ratio composita*），不以现代代数方程覆盖古本推演；
   - **跨书逻辑依赖标签 `\euclidref{...}` / `\apollref{...}`**：正文与旁注同步标注每一步隐含或显式引用的《几何原本》命题（如 `Eucl. I.47`、`Eucl. II.5`、`Eucl. V.16`、`Eucl. VI.4`、`Eucl. XI.3`）及前文《圆锥曲线论》命题，直接生成跨书依赖图谱的初始骨架；
   - **现代符号与解析旁注层**：与直译同步给出等价斜坐标系方程（如 $y^2 = px$、$y^2 = px \pm \frac{p}{d}x^2$）、解析/射影几何释义与直观图解（既是读者的理解拐杖，也是第三阶段 Lean 实欧氏模型验证的直接规格书）；
   - **待核勘误钩子 `\erratanote{...}`**：第一阶段遇到疑似抄本讹误、点标错漏、隐含顺序/凸凹/退化假设（如 I.38 系的著名漏洞、卷 IV 分情况遗漏、Halley 1710 与 MS. Marsh 667 分歧）时仅作轻量标记，不陷入耗时深挖，留待第三阶段由 Lean 机器终裁；
   - **静默形式化接口 `\leanref{...}` 与 `formalcomment`**：第一、二阶段静默隐藏，第三阶段激活并批量回填 Lean 定理名、隐含几何公理前提与机器核验结论。

> **第一阶段底本纯度自律**：凡写入 `public_chapters/` 的全部卷 I–VII（387 题）、哈雷卷 VIII（33 题）、欧托基奥斯古注、帕普斯引理与塞雷诺斯正文及脚注，**必须直接且仅据公有领域原典**（Heiberg 1891–1893、First1KGreek XML、Halley 1710、牛津 `MS. Marsh 667` 1070 年阿拉伯抄本、Commandino 1566、Borelli 1661、Barrow 1675、Nix 1889、Pappus Hultsch 1877、Serenus Heiberg 1896、Balsam 1861、Heath 1896、Zeuthen 1886）独立起草译文与重绘矢量图，绝不混入现代版权译文原句、版权插图或现代评注，确保第二阶段零返工即可干净拆出**全七卷完整人类公有版**。

---

## 四、知识产权与公开发布边界声明

1. **第一阶段产物（`main_complete_personal.pdf`）**：合并公有全本与现代版权校勘对读笔记，**仅限本地个人研究**，不公开发布。
2. **第二阶段拆分产物**：
   - **`Apollonius_Conics_PublicDomain.pdf`（人类公有完整版）**：经逐章版权纯度复核后，**可作为独立人类公有版自由公开发布**——因其卷 I–IV 直译自 Heiberg 等公有希腊/拉丁底本，卷 V–VII 直译自 Halley 1710 拉丁全本并经 1070 年牛津阿拉伯抄本 `MS. Marsh 667` 与 Nix 1889 / Borelli 1661 / Balsam 1861 核校，全部插图由作者自主以 TikZ/Asymptote 代码重绘，故**无需删节即可完整公开全部现存七卷 + 卷 VIII 重构 + 古注**。
   - **`Apollonius_ModernCommentary_PrivateStudy.pdf`（现代版权校勘专册）**：与人类公有版彻底物理分离，**永久仅限本地个人研究**，不公开、不入公开 Git 历史。
   - 本库受版权保护参考 PDF（`Great_Books_Vol11_1952`、`Zhu_Enkuan_2018`、`Zhu_Enkuan_2014` 及未来个人可能增购的 `Toomer 1990` / `Rashed 2008–2014` / `Green Lion 2013` / `Ver Eecke 1923` 等）永久排除于任何公开仓库之外。
3. **第三阶段公开产物（GitHub 独立仓库 `formal/`）**：
   - 仅公开发布自主编写的 **Lean 4 形式化源码**及其**合规数学衍生物**（Blueprint 证明蓝图、跨《几何原本》–《圆锥曲线论》依赖图谱、`doc-gen4` 文档站点、验证覆盖率看板、由 Lean 发现的历史几何隐含前提与勘误总表以及原创技术文档）。
   - 公开代码注释与衍生物严禁粘贴或逐句转译现代受版权保护书籍文本，一律采用作者原创数学描述及规范引证（必要时仅摘引公有领域古典原文）。

---

## 五、分阶段实施细则

### 第一阶段：全七卷完整版 + 古注 + 卷 VIII LaTeX 翻译与矢量重绘（纯 LaTeX，不做 Lean）
- **1.0 排版工程、术语表与结构化样张验收**：搭建 `book/` 模块化目录、排版/语义宏、统一术语对照表（确立希腊/拉丁/阿拉伯/中文术语映射与《几何原本》引用宏 `\euclidref`）与 TikZ/Asymptote 矢量图模板；以 **卷首总序 + 卷 I 两组定义 + 卷 I.11–14（抛物线、双曲线、椭圆与对置截线的诞生）+ 对应欧托基奥斯古注** 产出第一份双层直译+现代旁注+矢量图样张，确认人读体验与后续 Lean 可解析性双达标。
- **1.1 卷 I（60 题）+ 欧托基奥斯卷 I 古注**（写入 `public_chapters/`；现代 Green Lion/朱恩宽对读笔记按需记入 `copyrighted_chapters/`）。
- **1.2 卷 II（53 题，渐近线、对置截线与直径/切线作图）+ 欧托基奥斯卷 II 古注**（写入 `public_chapters/`）。
- **1.3 卷 III（56 题，面积定理、调和分割、焦点与三线/四线轨迹）+ 欧托基奥斯卷 III 古注**（写入 `public_chapters/`）。
- **1.4 卷 IV（57 题，交点与切点个数全分类）+ 欧托基奥斯卷 IV 古注**（优先基于 `First1KGreek` 洁净 Unicode 希腊文 XML 配合 Heiberg 卷 2 图版与校勘记，写入 `public_chapters/`）。
- **1.5 卷 V（77 题，极大极小线段与法线/渐屈线）**（纯公有直译层据 Halley 1710 + 牛津 `MS. Marsh 667` IIIF 逐疑核校 + Nix 1889 + Borelli 1661 + Balsam 1861 + Heath 1896，写入 `public_chapters/`；Toomer 1990 / 朱恩宽 2014 之现代校勘评注隔离写入 `copyrighted_chapters/`）。
- **1.6 卷 VI（33 题，相似/全等截线与圆锥截入）与卷 VII（51 题，共轭直径不等式）**（同 1.5 策略，公有直译入 `public_chapters/`，现代评注入 `copyrighted_chapters/`）。
- **1.7 哈雷 1710 卷 VIII 重构（33 题）与全套古代附带文献**：巴努·穆萨总序/前言、阿波罗尼奥斯古代残篇与证言、帕普斯《数学汇编》卷 VII 导述与引理、塞雷诺斯《圆柱与圆锥截线论》、多版本题号总对照表与《几何原本》引用总索引（写入 `public_chapters/`），编译输出完整的**本地个人研究全本 LaTeX 与 PDF**。

### 第二阶段：人类公有版版权清查、独立拆分与公开发布
- **2.1 逐章版权纯度、图形原创性与断链审计**：核查 `public_chapters/` 与 `figures/` 零现代版权文本/图版混入、零内部断链引用、全部《几何原本》与命题交叉引用准确闭合。
- **2.2 独立双册编译与公开发布**：
  - 编译发布独立 **`Apollonius_Conics_PublicDomain.pdf`（人类公有全本）**，实现阿波罗尼奥斯现存全七卷（387 题）+ 哈雷重构卷 VIII（33 题）+ 欧托基奥斯古注 + 帕普斯引理 + 塞雷诺斯两书的 100% 公有自由共享；
  - 独立编译 **`Apollonius_ModernCommentary_PrivateStudy.pdf`（现代版权校勘专册）**，实现物理隔离。

### 第三阶段：以统一 LaTeX 为输入的 Lean 4 形式化、开源发布与“以码修书”
- **3.1 去现代污染公理化探索与分级形式化**：以第一阶段洁净结构化 `.tex` 与参数化对象清单为唯一规范输入源，在独立公开仓库 `formal/` 中开展 Lean 4 形式化——注重**衔接《几何原本》平面/立体几何与比例论公理底座**、建立贴合阿波罗尼奥斯三维斜圆锥与无坐标面积贴合术的本体论抽象，同时构建实欧氏空间 $\mathbb{R}^2/\mathbb{R}^3$ 模型解释以验证一致性；务实按三档推进：
  - **Level A（核心理论基石，零 `sorry`）**：卷 I–III 核心命题（圆锥截线生成与特征方程 `I.11–14`、切线与共轭直径、渐近线、调和分割、焦点理论与三线/四线轨迹）；
  - **Level B（分类完备性与极值法线，零 `sorry`）**：卷 IV 交点分类（57 题，机器审验顺序与凸凹穷举完备性）、卷 V 极大极小线段与法线判定条件（77 题，机器终裁全部 $\delta\iota\omicron\rho\iota\sigma\mu\acute{\omicron}\varsigma$ 边界）、卷 VI 相似/截入（33 题）与卷 VII 共轭直径不等式（51 题）；
  - **Level C（古注引理与重构校验）**：欧托基奥斯古注另证、帕普斯卷 VII 引理及哈雷卷 VIII 33 道重构作图题的可构造性与逻辑完备性核验。
- **3.2 GitHub 开源发布**：公开发布 Lean 4 源码、Blueprint 证明蓝图（呈现《几何原本》→《圆锥曲线论》跨书依赖全景）、覆盖率看板与机器核验历史几何勘误表。
- **3.3 以 Lean 反向精修全书**：汇总 Lean 形式化过程中暴露出的全部隐含顺序/凸凹/退化前提、古本抄写与标号讹误（如 I.38 系等经典疑点）以及 Halley 1710 与 MS. Marsh 667 阿拉伯原稿差异，统一回填至第一、二阶段的两套 LaTeX 源码（激活 `formalcomment` 与 `\leanref{...}`），输出最终机器核验定稿版全书。
