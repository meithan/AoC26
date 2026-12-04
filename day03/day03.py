# Day 03: Foggy Forest

import sys
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
grid = []
with open(input_fname) as f:
  for line in f:
    row = [x for x in line.strip()]
    grid.append(row)

# ------------------------------------------------------------------------------
# Part 1

NX = len(grid[0])
NY = len(grid)

squares = 0
for i0 in range(NX-1):
  for j0 in range(NX-1):
    if grid[i0][j0] != "#": continue
    for d in range(1, min(NX-i0, NY-j0)):
      if grid[i0+d][j0+d] == "#" and grid[i0+d][j0-d] == "#" and grid[i0][j0+d] == "#":
        squares += 1

print("Part 1:", squares)

# ------------------------------------------------------------------------------
# Part 2

squares = set()
for i0 in range(NX-1):
  for j0 in range(NX-1):
    if grid[i0][j0] != "#": continue
    for d1 in range(0, max(NX, NY)):
      for d2 in range(0, max(NX, NY)):
        if d1 == d2 == 0: continue
        i1, j1 = i0+d1, j0+d2
        i2, j2 = i1-d2, j1+d1
        i3, j3 = i2-d1, j2-d2
        if 0 <= i1 < NX and 0 <= j1 < NY and 0 <= i2 < NX and 0 <= j2 < NY and 0 <= i3 < NX and 0 <= j3 < NY and grid[i1][j1] == "#" and grid[i2][j2] == "#" and grid[i3][j3] == "#":
          square = tuple(sorted([(i0, j0), (i1, j1), (i2, j2), (i3, j3)]))
          if square not in squares:
            squares.add(square)

print("Part 2:", len(squares))
