# Day 07: Lava Flows

import re
import sys
import numpy as np
from collections import deque
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
rules = []
with open(input_fname) as f:
  for line in f:
    m = re.match(r"(\w+) is at (\d+),(\d+)", line)
    if m:
      name = m.group(1)
      x = int(m.group(2))
      y = int(m.group(3))
      rules.append(("at", name, x, y))
      continue
    m = re.match(r"(\w+) is ([\+-]\d+),([\+-]\d+) from (\w+)", line)
    if m:
      name = m.group(1)
      dx = int(m.group(2))
      dy = int(m.group(3))
      other = m.group(4)
      rules.append(("offset", name, other, dx, dy))
      continue
    m = re.match(r"(\w+) is between (\w+) and (\w+)", line)
    if m:
      name = m.group(1)
      other1 = m.group(2)
      other2 = m.group(3)
      rules.append(("between", name, other1, other2))
      continue
    print("NO MATCH!"); sys.exit()

# ------------------------------------------------------------------------------
# Part 1

# Global cache to store known positions
positions = {}

# Returns the position of name depending on its rule,
# recursively getting the positions of those it depends on
rules_dict = {rule[1]: rule for rule in rules}
def get_position(name):
  if name in positions:
    return positions[name]
  if name not in rules_dict: return (None,None)
  rule = rules_dict[name]
  if rule[0] == "at":
    x, y = (rule[2], rule[3])
    positions[name] = (x,y)
    return (x,y)
  elif rule[0] == "offset":
    other, dx, dy = rule[2:]
    x1, y1 = get_position(other)
    if x1 is None: return (None, None)
    positions[other] = (x1,y1)
    x, y = x1+dx, y1+dy
    return (x, y)
  elif rule[0] == "between":
    other1, other2 = rule[2:]
    x1, y1 = get_position(other1)
    x2, y2 = get_position(other2)
    positions[other1] = (x1,y1)
    if x1 is None: return (None, None)
    positions[other2] = (x2,y2)
    if x2 is None: return (None, None)
    x, y = int((x1+x2)/2), int((y1+y2)/2)
    return (x,y)

x, y = get_position("SHOVEL")

print("Part 1:", f"{x},{y}")

# ------------------------------------------------------------------------------
# Part 2

# # Plot positions
# xs, ys = zip(*[positions[name] for name in positions])
# import matplotlib.pyplot as plt
# plt.figure(figsize=(9,9))
# plt.scatter(xs, ys)
# plt.gca().set_aspect("equal")
# plt.show()

from scipy.linalg import null_space
# Transform the rules into linear equations
# There are two linear systems, one for the x coord and another for y
# Each location name is a variable in each linear system. Each rule defines
# two linear equations, one for each coordinate.

# We first sweep all rules to determine all variable name and assign each
# and index, which corresponds to a column.
variables = set()
for rule in rules:
  if rule[0] == "at":
    name, x, y = rule[1:]
    variables.add(name)
  elif rule[0] == "offset":
    name, other, dx, dy = rule[1:]
    variables.add(name)
    variables.add(other)
  elif rule[0] == "between":
    name, other1, other2 = rule[1:]
    variables.add(name)
    variables.add(other1)
    variables.add(other2)
var_indices = {var: i for i,var in enumerate(variables)}
indices_vars = {i: var for i,var in enumerate(variables)}
nvars = len(var_indices)

# We then fill the matrices and the constant vectors that define the system
# A "NAME is at X, Y" defines the equations NAME_X = X and NAME_Y = Y,
# which correspond to rows with all zeros except for one position.
# A "NAME is DX,DY from OTHER" rule defines the equation NAME_X - OTHER_X = DX
# and a similar one for Y, rows with a +1, a -1 and the rest zeros.
# A "NAME is between OTHER1 and OTHER2" rule defines the eqyuation 
# NAME_X - 0.5*OTHER1_X - 0.5*OTHER2_X = 0, and a similar one for Y.
A = []; bx = []; by = []
for rule in rules:
  row = [0]*(nvars)
  if rule[0] == "at":
    name, x, y = rule[1:]
    row[var_indices[name]] = 1.0
    bx.append(x)
    by.append(y)
  elif rule[0] == "offset":
    name, other, dx, dy = rule[1:]
    row[var_indices[name]] = 1.0
    row[var_indices[other]] = -1.0
    bx.append(dx)
    by.append(dy)
  elif rule[0] == "between":
    name, other1, other2 = rule[1:]
    row[var_indices[name]] = 1.0
    row[var_indices[other1]] = -0.5
    row[var_indices[other2]] = -0.5
    bx.append(0)
    by.append(0)
  A.append(row)

print(f"{nvars} variables, {len(A)} equations")
A = np.array(A)
bx = np.array(bx)
by = np.array(by)

# Finally, we solve the underdetermined systems using least squares,
# and round the values found for X
xvec, residuals, rank, s = np.linalg.lstsq(A, bx)
yvec, residuals, rank, s = np.linalg.lstsq(A, by)
x = xvec[var_indices['X']]
y = yvec[var_indices['X']]
print(f"Found x={x}, y={y}")
x = int(round(x))
y = int(round(y))

print("Part 2:", f"{x},{y}")
