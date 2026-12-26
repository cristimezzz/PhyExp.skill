# PhyExp.skill

为 Codex 准备的中文物理实验报告写作技能。从手写记录、仪器导出和课程要求出发，生成可复算的 Excel、分析与绘图代码、报告源工程和 PDF。

## 安装

在终端运行以下命令，然后在新的 Codex 会话中调用 `$phyexp`。已有同名目录时请先核对内容。

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git "$HOME/.agents/skills/phyexp"
```

## 使用示例

> 用 $phyexp 整理当前目录的讲义和记录，标出存疑读数，按交大模板完成报告，附 Excel、计算与绘图代码、完整源工程和 PDF。

> 用 $phyexp 按附件中的课程模板重排报告，保留核验过的工作簿，重新计算并检查图表和结论。

> 用 $phyexp 只把这三页手写记录转成 Excel，空项留空，复算值单列。

默认使用 [交大模板](assets/templates/sjtu)，版式取自《液氮比汽化热测量》定稿。自定义模板沿用相同的数据处理和复核流程。详见 [Skill 入口](SKILL.md) 和 [模板说明](references/formatting.md)。请在单独的实验工程中填写身份信息、放置原始记录与校标。仓库不分发校标、个人材料或真实数据。

## 运行模拟示例

在仓库根目录运行。需要 Python 3.10 或更高版本和含 XeLaTeX、SJTUTeX、ctex、Fandol 的 TeX 发行版。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib openpyxl
.venv/bin/python scripts/demo.py build/demo
```

输出目录须尚不存在。`build/demo/sjtu` 和 `build/demo/custom` 各含一份模拟伏安练习、工作簿、矢量图与独立源工程。两份示例使用相同的五组模拟数据，拟合电阻约为 99.7 Ω。示例演示数据同步，真实实验的模型、误差评定与章节由 Skill 按材料确定。

在任一示例工程中用安装过上述依赖的 Python 运行 `python analyze.py`，再运行两遍 `xelatex -no-shell-escape -halt-on-error main.tex` 即可复算并重排。分析脚本会覆盖该示例目录中的派生文件。
