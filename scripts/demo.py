"""Generate two isolated sample projects without replacing existing files."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
args = parser.parse_args()
if not shutil.which("xelatex"):
    if sys.platform == "darwin":
        distribution = "MacTeX https://tug.org/mactex/mactex-download.html"
        mirror = "mac/mactex/MacTeX.pkg"
    elif sys.platform == "win32":
        distribution = "TeX Live https://tug.org/texlive/windows.html"
        mirror = "texlive/tlnet/install-tl-windows.exe"
    else:
        distribution = "TeX Live https://tug.org/texlive/quickinstall.html"
        mirror = "texlive/tlnet/install-tl-unx.tar.gz"
    parser.error(
        "未找到 xelatex。完整示例需要 TeX 发行版，请检查当前环境的 PATH。\n"
        f"若尚未安装，推荐以下发行版，任选一个入口。\n官方下载 {distribution}\n"
        f"教育网联合镜像站 https://mirrors.cernet.edu.cn/CTAN/systems/{mirror}\n"
        "重启终端后运行 xelatex --version 验证，再重试。"
    )
args.output.mkdir(parents=True, exist_ok=False)
for mode in ("sjtu", "custom"):
    project = args.output / mode
    project.mkdir()
    if mode == "sjtu":
        for name in ("main.tex", "metadata.tex"):
            shutil.copy(root / "assets/templates/sjtu" / name, project)
        shutil.copy(root / "examples/body.tex", project)
        meta = project / "metadata.tex"
        meta.write_text(meta.read_text(encoding="utf-8").replace("实验名称", "伏安法模拟练习"),
                        encoding="utf-8")
    else:
        shutil.copy(root / "examples/custom.tex", project / "main.tex")
    for name in ("analyze.py", "simulated.csv"):
        shutil.copy(root / "examples" / name, project)
    subprocess.run([sys.executable, "analyze.py"], cwd=project, check=True)
    for _ in range(2):
        subprocess.run(["xelatex", "-no-shell-escape", "-halt-on-error",
                        "-interaction=nonstopmode", "main.tex"], cwd=project, check=True)
    print((project / "main.pdf").resolve())
