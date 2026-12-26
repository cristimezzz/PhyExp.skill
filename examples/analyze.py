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
k0 = (i @ u) / (i @ i)
r0 = 1000*k0
delta = r0 - resistance
residual0 = u - k0*i
b_se = np.sqrt(cov[1, 1])
book = Workbook()
raw = book.active
raw.title = "模拟记录"
raw.append(["I / mA", "U / V", "来源"])
calc = book.create_sheet("计算")
calc.append(["R / Ω", "斜率标准误换算 / Ω", "截距 / V"])
calc.append([resistance, standard, b])
calc.append(["过原点 R / Ω", "电阻变化 / Ω", "截距标准误 / V"])
calc.append([r0, delta, b_se])
calc.append(["序号", "自由截距残差 / V", "过原点残差 / V"])
for n, (x, y) in enumerate(rows, 1):
    raw.append([x, y, f"simulated.csv 第 {n+1} 行"])
    raw.cell(n+1, 2).number_format = "0.000"
    calc.append([n, residual[n-1], residual0[n-1]])
for sheet in book:
    sheet.freeze_panes = "A2"
    for col in "ABC":
        sheet.column_dimensions[col].width = 28
book.save(root / "data.xlsx")
plt.rcParams["pdf.fonttype"] = 42
fig, (ax, err) = plt.subplots(1, 2, figsize=(6.1, 2.25), layout="constrained")
x = np.array([min(i), max(i)])
ax.scatter(i, u, color="#126082")
ax.plot(x, k*x+b, color="#A24220", label=f"Free: {resistance:.2f} Ω")
ax.plot(x, k0*x, "--", color="#285E46", label=f"Zero: {r0:.2f} Ω")
ax.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1), ncols=2, borderaxespad=0)
ax.set(xlabel="I / mA", ylabel="U / V")
err.axhline(0, color="0.4", lw=0.8)
err.scatter(i, residual*1000, color="#A24220", label="Free")
err.scatter(i, residual0*1000, marker="x", color="#285E46", label="Zero")
err.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1), ncols=2, borderaxespad=0)
err.margins(y=0.12)
err.set(xlabel="I / mA", ylabel="(U − fit) / mV")
(root / "figures").mkdir(exist_ok=True)
fig.savefig(root / "figures/fit.pdf")
(root / "results.tex").write_text(
    rf"自由拟合得 $R=({resistance:.2f}\pm{standard:.2f})\,\Omega$，"
    rf"$b=({1000*b:.2f}\pm{1000*b_se:.2f})\,\mathrm{{mV}}$。"
    r"仅列拟合标准误。\par" "\n"
    r"过原点时 $R_0=\sum I_j U_j/\sum I_j^2"
    rf"={r0:.2f}\,\Omega$。"
    rf"差值 $R_0-R={delta:+.2f}\,\Omega$。"
    r"由最小二乘正规方程可得 $R_0-R=b\sum I_j/\sum I_j^2$。"
    r"两次拟合共用数据，"
    r"差值只描述模型敏感性。\par" "\n"
    rf"首点残差从 $e_1={1000*residual[0]:+.2f}$ mV 变为 "
    rf"$e'_1={1000*residual0[0]:+.2f}$ mV。"
    r"模拟截距不能证明仪器存在零偏。可在扫流前后重复测量零电流电压，"
    r"若稳定且与截距相容，检验校零后两种估计是否趋同。",
    encoding="utf-8")
