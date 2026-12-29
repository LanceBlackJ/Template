# Prism · 星芒学术汇报模板

浅色页的说明文字使用深靛色，深色页使用浅紫白。页脚、图注和图表刻度已放大。预览图表使用示例数据，重新生成时沿用相同的配色和字号。

使用 XeLaTeX，画幅 16∶9。main.tex 是仅含封面、章节页和空白正文的起点。gallery.tex 是可删减的占位版式目录。正式汇报只需编辑 main.tex 和自己选中的版式。

## 使用

1. 先复制整个文件夹作为新汇报。修改 main.tex 中的标题、英文副标题、姓名、单位和日期。标题的方括号内容用于页脚。短日期同时用于封面和页脚。
2. 深色封面用 \PlumeCover，浅色封面用 \PrismLightCover，二选一。需要目录时，在封面后加 \PrismContents。
3. 用 \PlumeSection{中文标题}{English Title} 新建章节。将原来的空白 frame 替换成下表的载入命令，例如 \input{layouts/model}。在对应 .tex 文件里替换占位文字。重复使用某个版式时，先另存为新文件名或复制其中的 frame，避免重复编辑同一份内容。
4. Windows 下双击 build.cmd 编译自己的 main.tex。双击 preview.cmd 编译预览 gallery.tex。也可以手动在项目目录连续运行三遍 xelatex main.tex，更新跳转、页码和星芒进度。
5. 在 settings.tex 修改活动名称和强调色。放入 assets/logo.pdf 后可开启校徽。若不需要章节页，将 \PlumeDividerstrue 改为 \PlumeDividersfalse。


## 本版新增

主文件默认仍为三页。gallery.tex 用于预览，含 46 页，layouts 目录中有 34 个内容版式。七个正文章节和一组附录均为展示版式而设。旧版文件没有被改动。

- 标准正文使用 frame。深色展示页用 PrismNight，浅紫推导页用 PrismSoft。三者保留同一套页眉、进度及页脚。
- settings.tex 末尾的 \PrismEdgesfalse 可关闭上下两角的折射光，\PrismHalofalse 可关闭底纹。标题过长时会缩小字号，建议主动精简或拆页。
- 在 settings.tex 启用 \PrismRevealtrue 后，全连接网络和 Transformer 图分两步显示。用 \PrismStep{2}{内容} 添加第二步。分步增加 PDF 物理页数，逻辑页码不增加。
- charts/README.md 提供数据格式和更新步骤。预览中的模拟数值只用来说明图表样式。主文件默认不读取 charts/rendered 里的这六组演示图。

~~~tex
\begin{PrismNight}{标题}
  这里写正文。可用 \PlumePoint{小标题}{解释} 添加要点。
\end{PrismNight}

\begin{PrismSoft}{公式}
  \PrismMath{y=Wx+b}
\end{PrismSoft}
~~~

这两个环境适合普通正文和公式。如果要直接放置逐字代码，使用 layouts/code.tex 中的外部文件载入方式。

## 版式索引

预览页码对应初始 gallery.tex。预览有七个正文章节页，使用同一套自动章号版式。

| 预览页 | 用途 | 载入命令 |
|---|---|---|
| 01 | 夜色封面 | \PlumeCover |
| 02 | 浅色封面 | \PrismLightCover |
| 03 | 点击跳转的总目录 | \PrismContents |
| 04、10、16、22、27、33、39 | 自动编号的章节页 | \PlumeSection{章节标题}{Section Title} |
| 05 | 研究问题 | \input{layouts/question} |
| 06 | 左右双栏 | \input{layouts/columns} |
| 07 | 相关工作 | \input{layouts/literature} |
| 08 | 文献精读 | \input{layouts/brief} |
| 09 | 深色关键观点 | \input{layouts/keypoint} |
| 11 | 通栏模型图 | \input{layouts/model} |
| 12 | 三阶段流程 | \input{layouts/process} |
| 13 | 大图配说明 | \input{layouts/figure} |
| 14 | 公式推导与符号定义 | \input{layouts/derivation} |
| 15 | 伪代码与复杂度 | \input{layouts/algorithm} |
| 17 | 定义与引理 | \input{layouts/definition} |
| 18 | 定理与证明 | \input{layouts/theorem} |
| 19 | Python 高亮 | \input{layouts/code} |
| 20 | 可编辑残差连接图 | \input{layouts/network} |
| 21 | Matplotlib 曲线与公式 | \input{layouts/curve} |
| 23 | 深色全连接网络 | \input{layouts/neural} |
| 24 | Transformer 编码层 | \input{layouts/transformer} |
| 25 | 注意力权重 | \input{layouts/attention} |
| 26 | 计算量与存储开销 | \input{layouts/complexity} |
| 28 | 双图对比 | \input{layouts/comparison} |
| 29 | 两行三列样本矩阵 | \input{layouts/grid} |
| 30 | 实验表与观察 | \input{layouts/results} |
| 31 | 消融实验三线表 | \input{layouts/table} |
| 32 | 核心数字与趋势图 | \input{layouts/metrics} |
| 34 | 训练与验证损失 | \input{layouts/loss} |
| 35 | 混淆矩阵 | \input{layouts/confusion} |
| 36 | 消融实验对比 | \input{layouts/ablation} |
| 37 | 准确率与延迟 | \input{layouts/models} |
| 38 | 可视化重建误差 | \input{layouts/inspection} |
| 40 | 时间轴与计划 | \input{layouts/timeline} |
| 41 | 三栏小结与讨论 | \input{layouts/summary} |
| 42 | 浅色结论 | \input{layouts/conclusion} |
| 43 | 参考文献 | \input{layouts/references} |
| 44 | 结束页 | \PrismEnd{谢谢聆听}{Questions \& Discussion} |
| 45 | 附录起始页 | \PrismBackup |
| 46 | 备查问题 | \input{layouts/backup} |

## L 字标与导航

- 在 settings.tex 中保留 L 即可启用手绘轮廓。改为空值仅显示星芒，改为其他字母时使用字体排版。brand 中的 L-on-dark 适用于深色背景，L-on-light 适用于浅色背景。两款均有 SVG 和透明背景 PDF。
- 用 \PrismHalofalse 隐藏正文右上角的光晕，用 \PrismTrailfalse 隐藏章节定位点。定位点在 2 至 9 节时显示。星形代表当前节，实心点表示此前的章节。
- 启用附录时保留 \PrismEnd，然后在其后放 \PrismBackup 和答疑备查页。点结束页的“补充材料”进入附录，点备查页的“返回答疑页”返回。附录和封面都计入总页码。
- 定义、引理、定理在节内连续编号。使用 \PrismBest{数值}、\PrismSecond{数值} 手动标记最优和次优。正文引用用 \cite{method}，并在 references.tex 设置对应的 \bibitem{method}。预览里的书目信息均为占位。
- assets/snippet.py 是代码页使用的 Python 文件。建议使用英文注释，每行不超过 46 个字符。需安装 listings 宏包。
- 对于 17 至 21 页，定义、证明保留填写区，代码、图和曲线附可编辑的演示内容。这些页面不会自动出现在 main.tex 中。

## 科研图表

在项目根目录创建 Python 文件并载入样式。也可在其他目录传入样式文件的绝对路径。

~~~python
import matplotlib.pyplot as plt

with plt.style.context("charts/prism.mplstyle"):
    fig, ax = plt.subplots()
    ax.plot(x, y, label="Method")
    ax.legend()
    fig.savefig("assets/trend.pdf")
~~~

将 x 和 y 换成自己的数据。图表使用紫、粉、蓝、青、灰、深蓝，并配合不同线型。用 python charts/curves.py 重新生成温度曲线。已附生成的矢量图，编译幻灯片无需运行 Python。曲线是数学示意，未使用实验数据。

## 资料与导航

- 图片放进 assets，模型图为 model.pdf，图文页为 figure.pdf，双图为 left.pdf 与 right.pdf，趋势图为 trend.pdf。六图按行使用 a1.png、a2.png、a3.png 与 b1.png、b2.png、b3.png。也可直接在各文件中修改路径。文件存在时会按比例放入原图，否则显示浅色占位区。
- 目录显示前八节，章节页列出本节前五个条目。点击章节号、页脚短标题或目录条目可以跳转。长页标题可使用 \frametitle[目录短标题]{完整标题}。进度按 frame 计算，分步放映不增加进度。
- 建议深色封面标题不超过 24 个汉字，长标题可用 \\ 在合适位置断行。支持一至两行英文副标题。章节名建议 8 个汉字以内。表格数据和参考文献请自行替换。图注中的图号需按内容调整。
- 背景为 assets/prism.png 和 assets/daylight.png。无需修改图片即可编辑所有标题。目录中的文字和编号由 TeX 生成。字体优先使用 Noto Serif SC、微软雅黑、Calibri、Garamond 和 Source Code Pro，缺失时回退至 TeX 字体。建议安装含 ctex、beamer、TikZ、Fandol、booktabs 的 TeX 发行版。
