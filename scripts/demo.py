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
