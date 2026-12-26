"""Run in a copy of the example with simulated.csv next to this file."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook

root = Path(__file__).resolve().parent
with (root / "simulated.csv").open(encoding="utf-8") as stream:
    rows = [(float(r["I_mA"]), float(r["U_V"])) for r in csv.DictReader(stream)]
if len(rows) < 3 or not np.isfinite(rows).all():
    raise ValueError("至少需要三行完整的有限数值")
i, u = np.array(rows).T
if np.ptp(i) == 0:
    raise ValueError("电流没有变化")
(k, b), cov = np.polyfit(i, u, 1, cov=True)
residual = u - (k*i + b)
resistance, standard = 1000*k, 1000*np.sqrt(cov[0, 0])
book = Workbook()
raw = book.active
raw.title = "模拟记录"
raw.append(["I / mA", "U / V", "来源"])
calc = book.create_sheet("计算")
calc.append(["R / Ω", "斜率标准误换算 / Ω", "截距 / V"])
calc.append([resistance, standard, b])
calc.append(["序号", "残差 / V"])
for n, (x, y) in enumerate(rows, 1):
    raw.append([x, y, f"simulated.csv 第 {n+1} 行"])
    raw.cell(n+1, 2).number_format = "0.000"
    calc.append([n, residual[n-1]])
for sheet in book:
    sheet.freeze_panes = "A2"
    for col in "ABC":
        sheet.column_dimensions[col].width = 28
book.save(root / "data.xlsx")
plt.rcParams["pdf.fonttype"] = 42
fig, (ax, err) = plt.subplots(1, 2, figsize=(6.1, 2.25), layout="constrained")
x = np.array([min(i), max(i)])
ax.scatter(i, u, color="#126082")
ax.plot(x, k*x+b, color="#A24220", label=f"R = {resistance:.1f} Ω")
ax.legend(frameon=False)
ax.set(xlabel="I / mA", ylabel="U / V")
err.axhline(0, color="0.4", lw=0.8)
err.scatter(i, residual*1000, color="#126082")
err.set(xlabel="I / mA", ylabel="(U − fit) / mV")
(root / "figures").mkdir(exist_ok=True)
fig.savefig(root / "figures/fit.pdf")
(root / "results.tex").write_text(
    rf"模拟数据的拟合电阻为 $ {resistance:.1f}\,\Omega$，斜率标准误对应 "
    rf"$ {standard:.1f}\,\Omega$，未计入仪器误差。", encoding="utf-8")
