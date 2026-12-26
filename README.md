# PhyExp.skill

跨 Agent 的中文大学物理实验技能。可转录手写记录、整理 Excel、复算与绘图，也可交付完整 LaTeX 工程和 PDF。每份完整报告至少深入研究一个有物理意义的问题。证据有限时，说明已知结论、待检验的解释和下一步验证方法。

## 安装

| 平台 | 目录或导入方式 | 调用 |
|---|---|---|
| [Codex](references/installation.md#codex) | `~/.agents/skills/phyexp` | `$phyexp` |
| [Claude Code](references/installation.md#claude-code) | `~/.claude/skills/phyexp` | `/phyexp` |
| [DeepSeek Harness](references/installation.md#deepseek-harness) | `.dsh/skills/phyexp` 或复用项目的 `.agents/skills/phyexp` | 在项目中指定 phyexp |
| [Qoder](references/installation.md#qoder) | `.qoder/skills/phyexp` 或支持上传的界面 | 在技能列表选择 |
| [豆包工作](references/installation.md#豆包工作) | 本地导入或自建，个人版格式待验证 | 选择自定义技能 |
| [其他 Agent](references/installation.md#其他-agent-与手动使用) | 完整目录或手动加载配套文件 | 按平台指引 |

[查看安装命令、更新方法和验证步骤](references/installation.md)。已有 ZIP 可直接用于支持导入的客户端，或解压至对应的 phyexp 目录。从源码生成 ZIP 时，在仓库根目录用 Python 3.10+ 执行 `python3 scripts/package_skill.py`，输出为 `build/phyexp.zip`。打包只用标准库。

## 使用示例

按上表选中技能，再描述任务。

> 整理当前目录的讲义和记录，标出存疑读数，按交大模板完成报告，附 Excel、计算与绘图代码、完整源工程和 PDF。

> 按附件中的课程模板重排报告，保留核验过的工作簿，重新计算并检查图表和结论。

> 只把这三页手写记录转成 Excel，空项留空，复算值单列。

默认使用 [交大模板](assets/templates/sjtu)，版式取自《液氮比汽化热测量》定稿。自定义模板沿用相同的数据处理和复核流程。详见 [Skill 入口](SKILL.md) 和 [模板说明](references/formatting.md)。请在单独的实验工程中填写身份信息、放置原始记录与校标。仓库不分发校标、个人材料或真实数据。

## 运行模拟示例

在仓库根目录运行。需要 Python 3.10 或更高版本和含 XeLaTeX、SJTUTeX、ctex、Fandol 的 TeX 发行版。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib openpyxl
.venv/bin/python scripts/demo.py build/demo
```

输出目录须尚不存在。`build/demo/sjtu` 和 `build/demo/custom` 各含一份模拟伏安练习、工作簿、矢量图与独立源工程。两份示例使用相同的五组模拟数据，自由截距拟合得到 99.70 Ω，强制过原点得到 100.11 Ω。示例解释两者为何相差 0.41 Ω，并提出独立零点测量方案。计算、图表与正文同步更新，真实实验的模型、误差评定与章节由 Skill 按材料确定。

在任一示例工程中用安装过上述依赖的 Python 运行 `python analyze.py`，再运行两遍 `xelatex -no-shell-escape -halt-on-error main.tex` 即可复算并重排。分析脚本会覆盖该示例目录中的派生文件。
