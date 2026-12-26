# 版式选择

用户给出模板时先识别源文件、类、依赖、固定栏位及题目顺序。在副本中建立章节对应表，保留其页眉页脚、编号和样式。LaTeX 工程可以直接 `\input{results}` 并插入同源图表，见 [示例](../examples/custom.tex)。其他可编辑格式用原生样式和公式，交付相应源文件和 PDF。只有参考 PDF 时重建可编辑版并指出差异。检查陌生模板的外部命令，不运行未经确认的脚本。

## 默认交大模板

复制 [sjtu](../assets/templates/sjtu) 全部文件。编辑 `metadata.tex` 的课程、编号、标题和身份栏，`body.tex` 放正文。特殊字符需按 LaTeX 转义。校标由用户在本地提供黑色 `figures/sjtu-mark.pdf`，高 10.5 mm。缺失时保留空位并告知用户。

- XeLaTeX，SJTUTeX 的 sjtureport，Fandol 中文字体。A4 单面，无独立封面。左右 25 mm、上 26 mm、下 23 mm。首页信息栏下有分隔线。无页眉，首页无页脚，后续页左侧班级姓名、右侧页码。
- 正文 11 bp，行距 18 bp，首行缩进 2 em。`\major` 四号，`\minor` 小四号，`\lead` 用于段首短标题。正文、标题和题注黑色。重要公式用 equation 环境，公式、图、表分别连续编号。
- `\graph{fit}{图题}` 引入 figures/fit.pdf，图题在下。三线表题在上，例如

```tex
\tabtitle{测量结果}
\begin{tabular}{rr}
\toprule
序号 & 电压/V \\
\midrule
\input{rows.tex}
\bottomrule
\end{tabular}\tabend
```

由脚本写出 rows.tex，行末含 `\\`。图表与题注保持同页，必要时用 minipage 或调整分页。避免固定页数。附录入口默认仅插入 input/prelab.pdf 首页，多页时逐页使用 `\includegraphics[page=2,...]` 等命令并核对页数，保留原色和印章。
