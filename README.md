<h1 align="center">PhyExp.skill</h1>

<p align="center">从原始数据直接到实验报告，让 AI 减轻撰写物理实验报告的痛苦</p>

<p align="center">
  <a href="references/installation.md"><img src="https://img.shields.io/badge/Agent-Skills-0F766E?style=flat-square" alt="Agent Skills 安装指南" /></a>
  <a href="#运行模拟示例"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10+" /></a>
  <a href="references/formatting.md"><img src="https://img.shields.io/badge/TeX-XeLaTeX-008080?style=flat-square&amp;logo=latex&amp;logoColor=white" alt="XeLaTeX 排版说明" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MITNC--1.0-blue?style=flat-square" alt="MITNC-1.0 许可证" /></a>
  <a href="https://github.com/cristimezzz/PhyExp.skill/commits/main/"><img src="https://img.shields.io/github/last-commit/cristimezzz/PhyExp.skill?style=flat-square" alt="GitHub 最近提交" /></a>
</p>

PhyExp 是一款中文大学物理实验技能。你可以让 Agent 把手写记录整理成 Excel，复算数据、绘制图表，或根据课程模板生成完整的 LaTeX 工程和 PDF。

## 快速安装

> [!IMPORTANT]
> **用 PhyExp 编译 LaTeX 报告和运行完整示例需要安装 TeX 发行版**，默认使用 XeLaTeX。仅转录、复算或绘图无需安装 TeX。[查看环境检查与安装步骤](references/installation.md#tex-环境)

| 编译环境 | 推荐发行版 | 官方下载 | 教育网联合镜像站（CERNET） |
|---|---|---|---|
| Windows | TeX Live | [官方入口](https://tug.org/texlive/windows.html) | [install-tl-windows.exe](https://mirrors.cernet.edu.cn/CTAN/systems/texlive/tlnet/install-tl-windows.exe) |
| macOS | MacTeX | [官方入口](https://tug.org/mactex/mactex-download.html) | [MacTeX.pkg](https://mirrors.cernet.edu.cn/CTAN/systems/mac/mactex/MacTeX.pkg) |
| Linux 或 WSL | TeX Live | [官方入口](https://tug.org/texlive/quickinstall.html) | [install-tl-unx.tar.gz](https://mirrors.cernet.edu.cn/CTAN/systems/texlive/tlnet/install-tl-unx.tar.gz) |

把下面这段话复制到你正在使用的 Agent 中。

```text
请从 https://github.com/cristimezzz/PhyExp.skill 安装 PhyExp.skill。
按当前 Agent 的技能规范选择安装位置，保留参考文档、模板、脚本和示例。
如已有同名技能，请先核对来源，避免覆盖本地修改。
请检查编译环境能否运行 xelatex。若未安装 TeX，请按操作系统推荐发行版，同时提供官网和教育网联合镜像站的下载链接。
安装后检查能否识别 phyexp 并读取配套文件，告诉我如何调用及哪些步骤尚未验证。
```

自动安装需要 Agent 能访问 GitHub 并有权限安装技能。若当前环境只支持上传文件或无法写入技能目录，请看[手动安装](#手动安装)。

### 更新技能

```text
请从 https://github.com/cristimezzz/PhyExp.skill 更新已安装的 phyexp 至最新版本。
先核对安装来源，保留个人配置、本地修改和实验数据。遇到冲突时先告诉我。
更新后验证技能识别和配套文件读取，并说明更新结果。
```

## 使用示例

安装后，在新会话中[调用 phyexp](#支持的-agent)，再发送下面任一条任务。

> 整理当前目录的讲义和记录，标出存疑读数，按交大模板完成报告，附 Excel、计算与绘图代码、完整源工程和 PDF。

> 按附件中的课程模板重排报告，保留核验过的工作簿，重新计算并检查图表和结论。

> 只把这三页手写记录转成 Excel，空项留空，复算值单列。

## 核心特性

- **数据可追溯**。保留原始读数和精度，标记存疑项，让工作簿、图表和正文共用计算结果。
- **研究型写作**。每份完整报告至少深入探究一个物理问题。例如，强制伏安曲线通过原点会怎样改变电阻估计？证据不足时，说明推论边界并提出验证方案。
- **结果可复算**。完整工程包含分析脚本、图表和 LaTeX 源文件，支持交大模板和自定义课程模板。

## 支持的 Agent

点击平台名称查看对应的安装与验证步骤。

| 平台 | 目录或导入方式 | 调用 |
|---|---|---|
| [Codex](references/installation.md#codex) | `~/.agents/skills/phyexp` | `$phyexp` |
| [Claude Code](references/installation.md#claude-code) | `~/.claude/skills/phyexp` | `/phyexp` |
| [DeepSeek Harness](references/installation.md#deepseek-harness) | `.dsh/skills/phyexp` 或复用项目的 `.agents/skills/phyexp` | 在项目中指定 phyexp |
| [Qoder](references/installation.md#qoder) | `.qoder/skills/phyexp` 或支持上传的界面 | 在技能列表选择 |
| [豆包工作](references/installation.md#豆包工作) | 本地导入或自建，个人版格式待验证 | 选择自定义技能 |
| [其他 Agent](references/installation.md#其他-agent-与手动使用) | 完整目录或手动加载配套文件 | 按平台指引 |

## 手动安装

<details>
<summary>展开查看各平台的目录安装、ZIP 导入和手动加载方法</summary>

**目录安装**。在上表中选择对应平台的目标目录。以 Codex 为例，确认目标目录未被占用后运行以下命令。其他平台请替换命令末尾的路径，项目级安装请在项目根目录执行。

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git "$HOME/.agents/skills/phyexp"
```

**ZIP 导入**。已有 `phyexp.zip` 时，可在支持上传的 Qoder 客户端中选择「扩展 → 技能 → 添加技能 → 上传 Skill」。豆包工作可尝试本地导入，个人版支持的文件格式仍需验证。若要自行打包，在仓库根目录用 Python 3.10+ 运行 `python3 scripts/package_skill.py`，生成 `build/phyexp.zip`。打包只需标准库。

**手动加载**。若 Agent 仅支持对话附件，请上传 `SKILL.md` 和任务所需的参考文件、脚本及模板。目录安装后，检查 `phyexp/SKILL.md` 是否直接位于技能根目录，并确认 Agent 能读取 `references/writing.md`。

[查看完整安装指南、更新方法与验证步骤](references/installation.md)

</details>

## 运行模拟示例

默认使用 [交大模板](assets/templates/sjtu)。自定义模板沿用相同的数据处理和复核流程。详见 [Skill 入口](SKILL.md) 和 [模板说明](references/formatting.md)。请在单独的实验工程中填写身份信息、放置原始记录与校标。仓库不分发校标、个人材料或真实数据。

在仓库根目录运行。需要 Python 3.10 或更高版本和含 XeLaTeX、SJTUTeX、ctex、Fandol 的 TeX 发行版。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib openpyxl
.venv/bin/python scripts/demo.py build/demo
```

输出目录须尚不存在。`build/demo/sjtu` 和 `build/demo/custom` 各含一份模拟伏安练习、工作簿、矢量图与独立源工程。两份示例使用相同的五组模拟数据，自由截距拟合得到 99.70 Ω，强制过原点得到 100.11 Ω。示例解释两者为何相差 0.41 Ω，并提出独立零点测量方案。计算、图表与正文同步更新，真实实验的模型、误差评定与章节由 Skill 按材料确定。

在任一示例工程中用安装过上述依赖的 Python 运行 `python analyze.py`，再运行两遍 `xelatex -no-shell-escape -halt-on-error main.tex` 即可复算并重排。分析脚本会覆盖该示例目录中的派生文件。

## 许可证

本项目采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)。
