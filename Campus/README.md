# Campus · 学校与机构学术汇报模板

16∶9 中文 Beamer 模板，公开示例使用虚构校名和几何纹样。编译方式为 XeLaTeX。

## 新建一份汇报

1. 复制整个模板文件夹，打开 [main.tex](main.tex)，修改标题、姓名、院系和日期。
2. 在 [layouts](layouts/) 编辑正文，在 [figures](figures/) 放插图。默认保留 6 页。五种可选正文页已在主文件中注释，去掉对应行开头的百分号即可启用。页面顺序由 `main.tex` 中的 `\input` 决定。
3. 双击 [build.cmd](build.cmd) 生成 `main.pdf`。脚本自动编译两次，中间文件放在 `build/`。也可在根目录连续运行两次 `xelatex main.tex`。

## 调整外观

Campus 的三个样式共用同一份正文、学校配置和编译脚本。

| 样式 | 图案 | 排版 |
| --- | --- | --- |
| [A](docs/styles.pdf#page=1) | 校徽刻纹 | 标题左对齐，右侧为标志局部，示例使用几何刻纹 |
| [B](docs/styles.pdf#page=3) | 弧形锦纹 | 标题居中，两侧有连续弧纹 |
| [C](docs/styles.pdf#page=5) | 秩序柱廊 | 标题居中，底边有拱形线条 |

四个参数位于 main.tex 开头。默认答疑页跟随封面，只需修改第一行的字母。

~~~tex
\TideFinish{A}            % A 校徽刻纹 / B 弧形锦纹 / C 秩序柱廊
\TideEndFinish{same}      % same 跟随封面，也可单独指定 A、B、C
\TidePatternStrength{100} % 封面与答疑页纹样
\TideHeaderStrength{100}  % 正文页眉纹样
~~~

浓度填 0 至 150 的整数。0 隐藏纹样，100 保留原设计。校标始终保留。A 每行适合约 10 个汉字，B、C 每行约 15 个。长标题可按语义分行，方括号内保留不换行的短标题。

```tex
\title[网络韧性恢复]{基于深度强化学习的\TideBreak{}高阶网络韧性恢复优化}
\subtitle[Network Resilience]{Resilience-Oriented Recovery of Higher-Order Networks\TideEnBreak{}via Deep Reinforcement Learning}
```

## 预览与示例

| 文件 | 用途 |
| --- | --- |
| [docs/styles.pdf](docs/styles.pdf) | 用书签切换 A、B、C 的封面与答疑页 |
| [docs/institutions.pdf](docs/institutions.pdf) | 比较三套机构配色及校名排版 |
| [docs/layouts.pdf](docs/layouts.pdf) | 九种正文版式的占位稿，页码与完整示例对应 |
| [docs/gallery.pdf](docs/gallery.pdf) | 查看含公式、图表和结论的完整示例 |
| [sample/gallery.tex](sample/gallery.tex) | 独立的示例源码，外观参数与主稿分开 |
| [sample/preview.cmd](sample/preview.cmd) | 重新编译示例，更新本地 `preview/gallery.pdf` |

`docs/` 内是公开的静态预览。请勿用个人版编译结果覆盖这些文件。示例数据由四个假设分数计算。编译示例时从根目录执行 `build.cmd gallery`，或双击 `sample/preview.cmd`。只编写主稿时可以不复制 `sample/` 和 `docs/`。

## 正文与插图

| 预览页码 | 正文文件 | 布局 | 默认图片 |
| --- | --- | --- | --- |
| 02 | [problem](layouts/problem.tex) | 问题、公式与右侧示意图 | figures/problem.pdf |
| 03 | [workflow](layouts/workflow.tex) | 输入、方法与评估三个阶段 | 无 |
| 04 | [method](layouts/method.tex) | 横向架构图与两栏说明 | figures/method.pdf |
| 05 | [derivation](layouts/derivation.tex) | 三步推导，左侧公式、右侧解释 | 无 |
| 06 | [pair](layouts/pair.tex) | 对照组和实验组并排比较 | figures/left.pdf、figures/right.pdf |
| 07 | [evidence](layouts/evidence.tex) | 结果图、表格与指标 | figures/results.pdf |
| 08 | [matrix](layouts/matrix.tex) | 全宽比较表与结论 | 无 |
| 09 | [focus](layouts/focus.tex) | 左侧核心数字、右侧证据图 | figures/focus.pdf |
| 10 | [summary](layouts/summary.tex) | 核心发现与分条结论 | 无 |

插图缺失时保留占位区。使用 PNG 或 JPG 时，在对应正文文件里改图片路径。要增加一页，可复制版式文件并在 `main.tex` 中加入一行 `\input{layouts/新文件名}`。点击正文左下角的短标题可返回封面。进度线开关在 `institution.tex` 末尾。

## 切换学校或机构

[institution.tex](institution.tex) 提供 `demo`（蓝色几何刻纹）、`school`（绿色双语）、`lab`（长机构名）和 `custom`（自定义）四个预设。公开版默认使用 `demo`。

### 只在本机使用个人标志

将获准使用的素材放入 [brand/](brand/)，在 `main.tex` 同一目录新建 `institution.local.tex`。可参考以下内容，路径相对 Campus 目录。

~~~tex
\providecommand{\ActiveInstitution}{personal}
\TideProfile{personal}{
 name={机构全称}, english={Example Institute}, short={机构简称},
 primary=245077, mode=wordmark,
 logo={brand/logo.png}, logoWhite={brand/logo-white.png},
 seal={brand/seal.pdf}, sealWhite={brand/seal-white.pdf}
}
~~~

本地配置会优先加载。只想使用预设时，文件中仅需一行 `\providecommand{\ActiveInstitution}{school}`。要恢复公开版，可将本地配置移出模板目录再编译。

仓库的 `.gitignore` 排除了本地配置、`brand/` 中的个人素材、Campus 目录下直接生成的 PDF 以及 `preview/`。直接复制文件夹或手工打包时仍会包含这些文件。分享前请核对文件清单，避免把个人素材放入 `docs/` 或 `sample/`。

| 字段 | 含义 |
| --- | --- |
| `name`、`english`、`short` | 正式名称、可选英文名、正文简称。简称留空时使用全称 |
| `primary` | 六位十六进制主色，不带井号。可参考 demo 配置指定其他颜色 |
| `logo`、`logoWhite` | 白底用的普通标志、深色背景用的反白标志，支持 PDF、PNG、JPG。文件缺失时显示机构文字 |
| `mode` | `auto` 自动判断，`wordmark` 完整横标，`emblem` 徽章配文字，`text` 纯文字 |
| `seal`、`sealWhite` | A 版右侧大图案使用的方形普通版和反白版。素材不全时自动切换为 B |
| `trim`、`trimWhite`、`sealTrim` | 可选的裁切量，按左、下、右、上排列。方形校徽无需设置 `sealTrim` |

增加预设时，在 `\TideUse` 之前复制一段 `\TideProfile`，指定新的英文代号。切换机构后重新编译。

## 排版命令

- \TStage{序号}{阶段名称}{中间结果}{说明} 用于三栏流程。
- \TDerive{公式}{步骤名}{解释} 生成一行推导，公式直接写数学内容，无需美元符号。
- \TPairLabel{条件}{指标} 生成对照图标题。比较两张图时建议统一坐标范围。
- \TFocus{数值}{指标名}{解释}{右侧图或表} 突出一项结果。


- \TCover 和 \TEnd{中文致谢}{英文致谢} 调用封面和结束页。
- \TPart{小标题}{内容} 组合标题与正文，\TStrip{内容} 生成浅色结论区。
- \TFig{图片路径}{最大高度}{占位说明} 等比放置图片，\TCap{图注} 生成图注。
- \TideName、\TideEnglish、\TideShort 可在正文引用已配置的全称、英文名和简称。

## 字体

封面和答疑页的中文标题使用华文中宋，英文副标题使用 Times New Roman 斜体。缺少时分别使用 FandolSong 和 TeX Gyre Termes。正文优先选用微软雅黑和 Arial，缺少时使用 Fandol 和 TeX Gyre Heros。

## 编译环境与素材

模板依赖 ctex、Beamer、TikZ 和 booktabs。 公开示例的刻度图案由 [sample/dial.tex](sample/dial.tex) 绘制，预置两份矢量 PDF，无需自行编译。示例名称和图案不代表任何真实机构。
