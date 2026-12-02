# Day 01: Dusty Shed

from collections import Counter
from functools import reduce
import sys
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
data = []
with open(input_fname) as f:
  for line in f:
    data.append(int(line.strip()))

# ------------------------------------------------------------------------------
# Part 1

counts = Counter(data)
counts_sorted = counts.most_common()

top = [x[0] for x in counts_sorted[:3]]
ans1 = reduce(lambda x, y: x*y, top)

print("Part 1:", ans1)

# ------------------------------------------------------------------------------
# Part 2

bottom = [x[0] for x in counts_sorted[-3:]]
ans2 = reduce(lambda x, y: x*y, bottom)

print("Part 2:", ans2)
