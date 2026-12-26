# 安装与验证 PhyExp

选择一种方式即可。目录安装应得到 `phyexp/SKILL.md`，同级保留 `references/`、`examples/`、`assets/` 和 `scripts/`。以下命令适用于 macOS 和 Linux。项目级命令在目标项目根目录执行。Windows 可用 Git 或文件管理器将完整目录放入相同的相对位置。

## Codex

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git "$HOME/.agents/skills/phyexp"
```

在新会话输入 `$phyexp` 并描述任务。仅供当前项目使用时，目标改为 `.agents/skills/phyexp`。[Codex 技能文档](https://developers.openai.com/codex/skills/)

## Claude Code

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git "$HOME/.claude/skills/phyexp"
```

项目级目标为 `.claude/skills/phyexp`。从项目根目录打开 Claude Code，输入 `/phyexp` 和任务描述。[Claude Code 技能文档](https://code.claude.com/docs/en/skills)

## DeepSeek Harness

先检查项目现有的 `.agents/skills/phyexp` 能否被发现。需独立安装时执行

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git .dsh/skills/phyexp
```

重新打开项目，请 Agent 使用 phyexp 完成下方检查。项目级 `.dsh/skills` 的优先级高于 `.agents/skills`，旧副本可能遮蔽更新。[技能发现与优先级](https://deepseek-harness.github.io/deepseek-harness/reference/subsystems/skills.html)

## Qoder

[Qoder IDE](https://docs.qoder.com/zh/extensions/skills) 可在项目中运行

```sh
git clone https://github.com/cristimezzz/PhyExp.skill.git .qoder/skills/phyexp
```

用户级可改为 `~/.qoder/skills/phyexp`。重启 IDE，输入 `/` 检查列表。有[技能管理界面](https://docs.qoder.com/zh/qoder/skills)时，可在「扩展 → 技能 → 添加技能 → 上传 Skill」选择 phyexp.zip。单传 SKILL.md 会遗漏参考文件。

## 豆包工作

在技能管理中查找本地技能导入。若当前版本接受 ZIP，尝试导入 phyexp.zip 并检查下列资源。若拒绝文件或无法访问配套目录，可自建技能，名称填写 phyexp，简介取自入口的 description，执行指令使用入口正文，并按界面能力添加参考资料、脚本和模板。无法保留目录时采用下方手动方式。[飞书功能介绍](https://www.feishu.cn/content/article/7677519271848610746) 提及本地导入，个人端接受的格式及运行权限仍需实测。

## 其他 Agent 与手动使用

有技能目录时遵循客户端说明放入完整 phyexp 目录。只有对话附件时，上传入口和任务需要的参考文件，明确要求按文件名对应相对引用。完整报告需提供全部流程规范及所用模板，单项转录只需入口和 workflow.md。先用模拟材料试用，上传前移除个人身份信息。

## TeX 环境

编译 LaTeX 报告和运行完整示例需要在**实际执行编译的环境**中安装 TeX 发行版。先运行 `xelatex --version`。若命令可用，沿用现有发行版。找不到命令时，先检查安装目录是否在 PATH 中，以及 Agent 是否运行在远端、容器或 WSL 中。本机安装的 TeX 未必能被这些环境调用。

若尚未安装，请根据编译环境同时向用户提供官方下载入口和[教育网联合镜像站](https://mirrors.cernet.edu.cn/)直链，任选其一即可。建议完整安装以减少中文排版组件缺失。

| 编译环境 | 推荐发行版 | 官方下载 | 教育网联合镜像站（CERNET） |
|---|---|---|---|
| Windows | TeX Live | [官方入口](https://tug.org/texlive/windows.html) | [install-tl-windows.exe](https://mirrors.cernet.edu.cn/CTAN/systems/texlive/tlnet/install-tl-windows.exe) |
| macOS | MacTeX | [官方入口](https://tug.org/mactex/mactex-download.html) | [MacTeX.pkg](https://mirrors.cernet.edu.cn/CTAN/systems/mac/mactex/MacTeX.pkg) |
| Linux 或 WSL | TeX Live | [官方入口](https://tug.org/texlive/quickinstall.html) | [install-tl-unx.tar.gz](https://mirrors.cernet.edu.cn/CTAN/systems/texlive/tlnet/install-tl-unx.tar.gz) |

Windows 运行安装程序，macOS 打开完整的 MacTeX 安装包，Linux 或 WSL 解压后按官方指南运行 `install-tl` 并配置 PATH。Windows 和 Linux 链接提供在线安装器，安装过程中仍需联网下载宏包。若镜像跳转失败，可改用官方入口或[查看 CTAN 镜像说明](https://help.mirrors.cernet.edu.cn/CTAN/)。

安装完成后重启终端和 Agent，再运行以下命令。第一条应显示版本，其余各条应返回文件路径。

```sh
xelatex --version
kpsewhich sjtureport.cls
kpsewhich ctexart.cls
kpsewhich FandolSong-Regular.otf
```

后三项分别检查交大模板的 SJTUTeX、中文排版的 ctex 和 Fandol 字体。缺少文件时，使用当前发行版的包管理器补装对应的 `sjtutex`、`ctex` 或 `fandol`。自定义模板只需检查它实际使用的引擎与依赖。若编译环境无法安装 TeX，可先交付源工程和复算材料，注明 PDF 尚未编译。

## 检查与更新

1. 新开会话，使用对应调用方式并要求“只读取 phyexp，说明 writing.md 对开放结论的要求，列出 simulated.csv 第一行数据，找到交大模板入口”。预期读到证据缺口和验证方案、1 mA 与 0.102 V、assets/templates/sjtu/main.tex。检查回答是否来自实际文件。
2. 无法识别时检查是否多套了一层仓库目录、技能是否启用、项目根目录是否正确。已有同名目录时先核对来源及修改。Git 安装可在确认来源且工作区干净后执行 `git pull --ff-only`。导入包更新前先备份自定义内容，按客户端指引替换旧版本。
3. 完整交付需额外验证 Python、表格与绘图库、XeLaTeX、模板及 PDF 查看能力。按 [模拟示例](../README.md#运行模拟示例) 运行。不能执行时可提供分析思路、代码或草稿，并逐项说明未生成或未核验的文件。

上述客户端路径依据链接资料整理。检查通过前，仅将相应路径视为候选安装方式。
