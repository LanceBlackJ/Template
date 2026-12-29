# Mono · 黑白学术汇报模板

中文标题使用原生粗体，封面、章节页和正文标题采用不同字号。打印模式和分步模式仍由 settings.tex 控制。

16∶9 中文 Beamer 模板。黑白两色，使用 XeLaTeX 编译。独立使用，无需其他主题文件夹。

## 开始

1. 复制整个文件夹，编辑 main.tex 中的标题、姓名、单位和日期。封面标题允许用 \\ 主动分成两行。方括号内的短标题显示在页脚。
2. 在 settings.tex 中设置活动名和个人首字母。首字母留空可隐藏字标。
3. 使用 \FormaSection{研究方法}{Methods} 添加黑底章节页。若希望保持白底连续讲解，可用 \section{研究方法}，目录仍然有效。
4. 在 main.tex 中添加普通 frame，或用下面的版式替换空白正文。需要同一版式多次时，复制其中的 frame 或另存为新的文件。
5. 双击 build.cmd 编译 main.pdf。preview.cmd 单独编译版式预览 gallery.pdf。命令行可在本目录运行三遍 xelatex main.tex，确保页码与定位更新。

## 放映与打印

- 运行 print.cmd 编译 main.tex 的白底版，输出 print.pdf。打印版保留黑色文字和图形，关闭反白背景、进度线和分步。每次编辑主文件后可重新生成。
- 在 settings.tex 取消 \MonoStepstrue 前的注释，连续推导分三步，编码层分两步。自己的内容可写成 \MonoStep{2}{第二步起显示的内容}。steps.tex 是独立示例，可用 build.cmd steps 编译。
- 点目录章节名跳到章节页，点普通正文右上角返回所属章节。标题下方横线的粗段表示逻辑页进度，分步放映不增加编号。可在 settings.tex 启用 \MonoProgressfalse 隐藏进度。
- 需要答辩备查时，在 main.tex 末尾启用结束页和 backup，再在 settings.tex 启用 \newcommand\MonoHasBackup{}。结束页的“补充材料”与备查页的“返回答疑页”可相互跳转。备查页计入总页数。
- 目录和下表的页码以关闭分步的 gallery.pdf 为准。正式汇报只需添加需要的版式。示例选取同一份训练数据展示黑底和白底两种排法，通常任选其一。

目录会从 \FormaSection 的两个参数中取出中文和英文节名。若希望只显示中文，第二个参数可写成 {}。使用 2 至 6 个 \FormaSection 章节时，黑底章节页下方可点击节名跳转，粗线表示当前节。需要关闭时，在 settings.tex 中取消 \MonoNavfalse 的注释。添加、删除或重排章节后，请用 build.cmd 或 preview.cmd 重新编译以更新目录和导航。

## 版式索引

| 页码 | 用途 | 插入方式 |
|---|---|---|
| 1 | 中英文封面 | `\FormaCover` |
| 2 | 可点击目录 | `\input{layouts/contents}` |
| 3、9、18、29 | 章节页 | `\FormaSection{中文标题}{English Title}` |
| 4 | 研究问题 | `\input{layouts/question}` |
| 5 | 黑白分栏 | `\input{layouts/split}` |
| 6 | 方法对照 | `\input{layouts/compare}` |
| 7 | 文献精读 | `\input{layouts/reading}` |
| 8 | 论文原图与解读 | `\input{layouts/paperfig}` |
| 10 | 公式与符号 | `\input{layouts/formula}` |
| 11 | 反白公式 | `\input{layouts/equation}` |
| 12 | 连续推导 | `\input{layouts/derivation}` |
| 13 | 残差连接 | `\input{layouts/residual}` |
| 14 | Transformer 编码层 | `\input{layouts/encoder}` |
| 15 | 整页模型架构 | `\input{layouts/architecture}` |
| 16 | 注意力矩阵 | `\input{layouts/attention}` |
| 17 | 检索算法与伪代码 | `\input{layouts/algorithm}` |
| 19 | 并排双图 | `\input{layouts/pair}` |
| 20 | 主图与旁注 | `\input{layouts/aside}` |
| 21 | 三线表与解读 | `\input{layouts/table}` |
| 22 | 多组实验与差值图 | `\input{layouts/benchmarks}` |
| 23 | 单项指标 | `\input{layouts/number}` |
| 24 | 训练曲线 | `\input{layouts/loss}` |
| 25 | 反白训练曲线 | `\input{layouts/negative}` |
| 26 | 消融实验 | `\input{layouts/ablation}` |
| 27 | 准确率与延迟 | `\input{layouts/tradeoff}` |
| 28 | 全屏图 | `\input{layouts/full}` |
| 30 | 三条总结 | `\input{layouts/summary}` |
| 31 | 一句话结论 | `\input{layouts/statement}` |
| 32 | 参考文献 | `\input{layouts/references}` |
| 33 | 结束与答疑 | `\FormaEnd{谢谢聆听}{Questions \& Discussion}` |
| 34 | 补充材料与返回链接 | `\input{layouts/backup}` |
| 另附 | 整栏大图 | `\input{layouts/figure}` |

## 排版与导航

- main.tex 仅有封面、章节和空白正文。gallery.tex 用于挑选版式。预览中的标题、公式和图像可替换。请保留 main.tex 中的设置，避免将 gallery.tex 的 \MonoGallery 开关复制进正文。
- 普通正文页右上角的章节名可返回本节，左下角的短标题返回封面。目录自动显示 \FormaSection 的起始页码，使用普通 \section 时只显示章节名与编号。单页目录建议最多六节。
- 封面标题较长时，保留简短的方括号标题，用 \\ 把长标题分成两行。建议最多两行。settings.tex 中的 \FormaInitial 使用 L 时显示定制字标，换成其他字母时使用粗体，留空隐藏。brand 中有透明底的黑色、白色字标。
- 主图与旁注读取 assets/aside.pdf，大图默认读取 assets/model.pdf，双图读取 assets/left.pdf 和 assets/right.pdf。全屏图读取 assets/full.pdf，建议 16∶9，标题和说明位于左上方，均可留空。外部图片保留原色，缺图时出现占位提示。预览第 19、20、28 页是函数图像，无实验含义。第 28 页的 r 为到原点的距离，图中绘制等间隔截面。

## 替换版式中的内容

- 封面和结束页共用右侧的 L，打印时统一为黑字白底。标题区可容纳约七个大号汉字，长标题会按比例缩小，也可在合适的地方用 \\ 分行。隐藏字标后可用整行宽度。
- 第 8 页放置论文原图。将矢量图放到 assets/paper.pdf，在 layouts/paperfig.tex 的两个 \else 分支里填写图号、来源和个人解读。预览用自绘函数图演示。
- 第 12 页的三行公式与解释同步出现。settings.tex 中启用 \MonoStepstrue 即可分步放映。第 31 页的核心结论可用 \\[2mm] 分两行，底部留给条件或证据。
- 第 15 页在 layouts/architecture.tex 中提供可改的 TikZ 示意图。也可放入 assets/architecture.pdf 覆盖示意图，记得修改页标题和底部说明。
- 第 22 页在 layouts/benchmarks.tex 的 \else 分支修改 \MonoResultRow{序号}{数据集名称}{基线准确率}{本文准确率}。序号从 1 到 4，数值均填百分数的数值部分，如 72.3 和 84.6，建议保留一位小数。图和差值会自动更新。没有数据时将两个数值同时留空。此页不依赖 Python。
- 第 33 页右下角可跳转到备查页，点左上角的短标题可返回封面。

## 使用自己的数据

模板和预览附有矢量图，不需要 Python 即可直接编译。生成科研图表需要 Python 3、NumPy 和 Matplotlib。图表用黑白线型、空心及实心标记、斜纹区分系列。

1. 参照 data/demo 里的表头，在 data/live 放入自己的 UTF-8 CSV。可以只制作一张图，保留所有还在使用的数据文件。
2. Windows 双击 update-charts.cmd，或在模板根目录运行 python make_charts.py。脚本输出 PDF 和 values.tex，列入本次生成清单的图表才会载入。若数据格式不正确请先修正，再重新运行。
3. 在 main.tex 启用相应版式，双击 build.cmd。更改数据后需重新运行绘图脚本和编译。正式文件没有对应的图表时显示占位区。图内的模型简称建议使用简短的英文，密集的标签可在 make_charts.py 里调整偏移量。
4. 演示图单独存放在 data/demo 中。执行 python make_charts.py --demo 可重新生成演示图与函数图。

| 文件 | 列名与数据含义 |
|---|---|
| loss.csv | epoch 为严格递增的非负整数，train 和 valid 为训练与验证损失。标出验证损失第一次达到最小值的位置。 |
| ablation.csv | model 为模型名，accuracy 为 0 到 100 的百分数。首行为完整模型，末行为基线，中间为移除模块后的模型。 |
| tradeoff.csv | model 为模型名，latency 为毫秒，accuracy 为 0 到 100 的百分数。首行用实心方块表示。 |
| attention.csv | 第一行是列名，首列是查询名，其余是归一化权重。每个值非负，每行之和为 1，误差容许 0.001。圆面积表示权重。 |

第 23 页的差值由 ablation.csv 的首行减末行得出，单位为百分点。第 24、25 页的曲线由同一份 loss.csv 生成。建议采用简短英文的轴标签，注意力矩阵建议 4 至 8 行或列。

## 环境

需要 ctex、beamer、TikZ、booktabs。优先使用微软雅黑、Arial、DIN Next LT Pro Bold 和 Arial Black，缺少字体时使用 Fandol、TeX Gyre Heros 或默认无衬线粗体。其他电脑可能出现细微字宽差异。
