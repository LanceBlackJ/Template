# Template · 中文 Beamer 演示模板

三套可独立使用的 16:9 中文模板。用 LaTeX 编写内容，使用 XeLaTeX 生成 PDF。点击封面或正文预览，查看对应的完整图册。

| [Prism · 星芒](Prism/README.md) | [Mono · 黑白](Mono/README.md) | [Campus · 机构](Campus/README.md) |
| :---: | :---: | :---: |
| [![Prism 深色星芒封面](Prism/assets/preview-cover.png)](Prism/gallery.pdf) | [![Mono 黑白字标封面](Mono/assets/preview-cover.png)](Mono/gallery.pdf) | [![Campus 示例大学几何刻纹封面](Campus/docs/cover.png)](Campus/docs/gallery.pdf) |
| [![Prism 深色网络结构图](Prism/assets/preview-content.png)](Prism/gallery.pdf) | [![Mono 曲面图与侧栏说明](Mono/assets/preview-content.png)](Mono/gallery.pdf) | [![Campus 关键数字与条形图](Campus/docs/content.png)](Campus/docs/gallery.pdf) |
| [46 页图册](Prism/gallery.pdf) · [分步示例](Prism/steps.pdf) | [34 页图册](Mono/gallery.pdf) · [分步示例](Mono/steps.pdf) | [11 页图册](Campus/docs/gallery.pdf) · [三款封面](Campus/docs/styles.pdf) |

- **Prism** 有深浅两款封面和 34 种内容版式。适合产品发布、作品展示，以及需要分步讲解图示的技术分享。
- **Mono** 用黑白、粗体标题和细线组织信息，提供 29 种版式。适合项目复盘、方案对比和培训，可单独导出白底讲义。
- **Campus** 提供 9 种正文版式。适合需要统一标志和配色的学校、实验室或机构。三款封面共用一份正文，切换时无需重新排版。

## 开始制作

1. 安装包含 XeLaTeX、Beamer、CTeX 和 TikZ 的 TeX 发行版，如 TeX Live 或 MiKTeX。只看上面的 PDF 图册无需安装。
2. 下载仓库，将选中的 **整个模板文件夹** 复制到新项目中。保留目录结构，让主题文件、插图和版式能按相对路径加载。
3. 在副本的 `main.tex` 中修改标题、作者、单位和日期。方括号里的短标题会出现在正文页脚。按需替换 `layouts/` 中的示例文字和图表。
4. 在 Windows 上双击副本中的 `build.cmd`，编译完成后打开同目录下的 `main.pdf`。

也可以在包含 `main.tex` 的目录中运行以下命令。Prism 和 Mono 连续运行三次，Campus 运行两次，以更新目录、跳转和页码。

~~~sh
xelatex -no-shell-escape -halt-on-error main.tex
~~~

## 从图册挑选版式

各模板的说明中都列出了版式和对应文件。以 Mono 图册第 20 页为例，将 `main.tex` 中的空白 `frame` 整段替换为下面一行，然后把插图保存为 `assets/aside.pdf`，在 [aside.tex](Mono/layouts/aside.tex) 的 `\else` 分支中填写标题和旁注。

~~~tex
\input{layouts/aside}
~~~

如果多页需要相同的布局，先将版式文件另存为不同文件名，再分别引入。图册里的模拟数据仅用于展示排版，正式使用前请替换。

## 常用设置

| 想调整的内容 | 修改位置 |
| --- | --- |
| Prism 的活动名、个人字标、强调色和边缘光效 | [Prism/settings.tex](Prism/settings.tex) |
| Mono 的活动名、个人字标、进度线和分步显示 | [Mono/settings.tex](Mono/settings.tex) |
| Mono 的白底讲义 | 在 Windows 上运行 [print.cmd](Mono/print.cmd)，生成 `print.pdf` |
| Campus 的学校、机构标志和主题色 | [Campus/institution.tex](Campus/institution.tex) |
| Campus 的封面、结束页和纹样浓度 | [Campus/main.tex](Campus/main.tex) |

Campus 公开版使用“示例大学”和几何刻纹。个人标志放入 `Campus/brand/`，配置写入 `Campus/institution.local.tex`。这两类本地文件和编译生成的 PDF 均由 Git 忽略。封面由 `\TideFinish{A}` 控制，可选 **A 校徽刻纹**、**B 弧形锦纹** 或 **C 秩序柱廊**。未配置校徽底纹时，A 自动使用 B。详见[机构配置说明](Campus/README.md)和[本地标志使用说明](Campus/brand/README.txt)。

## 在 Codex 中使用

可以直接在 Codex 中打开仓库，指定模板目录和新项目位置。若已另外安装 `slides` Skill，可以直接指定风格和交付格式。

> 用 $slides 和 Mono 模板，把这份项目记录整理成 8 页复盘。先讲结论，再对比两种方案，最后列出下一步。请交付 Beamer 源码和 PDF。

本仓库只包含三套模板及配套资源。克隆仓库不会安装 Skill，单独使用模板也无需 Codex。
