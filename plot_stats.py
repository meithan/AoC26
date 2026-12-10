import matplotlib.pyplot as plt
import matplotlib.cm as cm
from matplotlib.colors import Normalize
import matplotlib.colors as mcolors
import matplotlib.ticker as mticker
import numpy as np
import sys

fname = sys.argv[1] if len(sys.argv) > 1 else "stats.txt"
problems = []
with open(fname) as f:
  for line in f:
    tokens = line.strip().split()
    problems.append((int(tokens[1]), (int(tokens[2]))))
problems = list(reversed(problems))

pct_both = [100*a/(a+b) if a+b != 0 else None for a,b in problems]
pct_both = [x for x in pct_both if x is not None]

colors = [(0.0, 'red'), (0.25, 'red'), (0.75, 'yellow'), (1.0, 'green')]
cmap = mcolors.LinearSegmentedColormap.from_list("Custom", colors)
# cmap = cm.viridis
norm = Normalize(0, 100)
colors = cmap(norm(pct_both))

plt.figure(figsize=(8,5))

xs = range(1, len(pct_both)+1)
bars = plt.bar(xs, pct_both, color=colors, edgecolor='k')

ax = plt.gca()
ax.bar_label(bars, fmt='%.1f%%')
plt.xlabel("Day")
plt.grid(axis="y")
plt.ylim(0, 100)
ax.set_axisbelow(True)
ax.yaxis.set_major_formatter('{x:.0f}%')
ax.set_xticks(xs)
plt.title("AoC 2026 Part 2 difficulty (% that got both stars)")

plt.tight_layout()

if "--save" in sys.argv:
  plt.savefig("part2_difficulty.png")
else:
  plt.show()