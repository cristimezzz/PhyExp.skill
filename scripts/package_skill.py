"""Build a portable PhyExp ZIP from distribution files only."""
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = """
README.md SKILL.md agents/openai.yaml
assets/templates/sjtu/body.tex assets/templates/sjtu/main.tex assets/templates/sjtu/metadata.tex
examples/analyze.py examples/body.tex examples/custom.tex examples/simulated.csv
references/data-processing.md references/formatting.md references/installation.md
references/plotting.md references/quality-check.md references/workflow.md references/writing.md
scripts/demo.py scripts/package_skill.py
""".split()


def check(root):
    for name in FILES:
        path = root / name
        if not path.is_file():
            raise FileNotFoundError(f"缺少 {path}，请检查技能目录层级和文件清单")
        if path.resolve() != path.absolute():
            raise ValueError(f"不打包符号链接 {path}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():
                    raise ValueError(f"{name} 引用无效 {link}")


if __name__ == "__main__":
    check(ROOT)
    output = ROOT / "build/phyexp.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for name in FILES:
            archive.write(ROOT / name, name)
    print(output)
