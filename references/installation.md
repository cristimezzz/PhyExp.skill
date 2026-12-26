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

## 检查与更新

1. 新开会话，使用对应调用方式并要求“只读取 phyexp，说明 writing.md 对开放结论的要求，列出 simulated.csv 第一行数据，找到交大模板入口”。预期读到证据缺口和验证方案、1 mA 与 0.102 V、assets/templates/sjtu/main.tex。检查回答是否来自实际文件。
2. 无法识别时检查是否多套了一层仓库目录、技能是否启用、项目根目录是否正确。已有同名目录时先核对来源及修改。Git 安装可在确认来源且工作区干净后执行 `git pull --ff-only`。导入包更新前先备份自定义内容，按客户端指引替换旧版本。
3. 完整交付需额外验证 Python、表格与绘图库、XeLaTeX、模板及 PDF 查看能力。按 [模拟示例](../README.md#运行模拟示例) 运行。不能执行时可提供分析思路、代码或草稿，并逐项说明未生成或未核验的文件。

上述客户端路径依据链接资料整理。检查通过前，仅将相应路径视为候选安装方式。
