# 更新六组科研图表

查看预览或编译空白模板不需要 Python。只有替换数据和重绘时需要 Python 3、NumPy 和 Matplotlib。

1. 参考 demo 里的文件名、首行表头及每列含义，在 my-data 文件夹放入自己的 UTF-8 CSV。可以只做一组。请勿将模拟数值用于研究结论。
2. 在项目根目录运行 python charts/make_figures.py --data charts/my-data，或双击 update-charts.cmd。保留还在使用的数据文件，脚本会按本次输入重建指标。
3. 在 main.tex 对应章节加上所需的载入命令，双击 build.cmd。主文件读取 charts/live，预览文件读取 charts/rendered。缺少相应数据或本次绘图失败时，重新编译主文件会显示占位区，不会沿用上一次的图。切勿把 gallery.tex 顶端的 \newcommand\PrismGallery{} 复制进正式汇报。
4. 默认同时输出浅色和深色矢量 PDF。可在版式中切换标准 frame 和 PrismNight。图中文字采用表头和行名，建议标签尽量简短，必要时同步修改说明文字、坐标单位和图例。

| 数据文件 | 输入约定 | 版式 |
|---|---|---|
| attention.csv | 首行键名称，首列查询名称，中间为缩放后、归一化前的分数，脚本计算逐行 softmax。输入已归一化的权重会再次归一化，请使用原始分数。 | attention |
| loss.csv | 轮次严格递增、训练损失、验证损失。自动标出首次达到最低验证损失的轮次。 | loss |
| confusion.csv | 真实类别为行、预测类别为列。两轴的类别与顺序必须一致。填非负整数计数，每个真实类别至少一个样本。 | confusion |
| ablation.csv | 实验名称、百分制准确率。第一行数据为完整模型。 | ablation |
| models.csv | 模型简称、单次延迟（毫秒）、百分制准确率。第一行数据用星形突出。 | models |
| reference.csv、estimate.csv | 分别为参考值、估计值。两份同尺寸的二维数值矩阵，不带表头和索引。脚本计算绝对误差和 MAE。 | inspection |

热力图建议 4 到 8 个类别。散点标签密集时请调整 charts/make_figures.py 的 compare 函数。图表支持的数据结构和说明绑定，改变指标后请相应修改文案。若运行报错，请修正数据后重新生成，不要使用上次的输出。

不带 --data 参数执行 make_figures.py 可重建 gallery 使用的模拟图。曲线、热力图、条形图、散点及重建示意均为样式演示。旧版的 sigmoid.pdf 和 curves.py 仍可单独使用。