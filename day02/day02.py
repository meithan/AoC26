# Day 02: Fulminating Farmland

from collections import Counter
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
  robot_program = f.readline().strip()

# ------------------------------------------------------------------------------
# Part 1

waypts = list("roygbv")
to_num = {c:i for i, c in enumerate(waypts)}

def execute_program(program, start='r'):
  pos = to_num[start]
  for inst in program:
    while True:
      pos += 1
      if waypts[pos % 6 ] == inst:
        break  
  return pos

distance1 = execute_program(robot_program)

print("Part 1:", distance1)

# ------------------------------------------------------------------------------
# Part 2

# Determine new program order
avail = dict(Counter(robot_program))
for c in waypts:
  if c not in avail: avail[c] = 0
new_program = []
pos = 0
for i in range(len(robot_program)):
  for d in range(6, 0, -1):
    next_c = waypts[(pos + d) % 6]
    if avail[next_c] > 0:
      avail[next_c] -= 1
      new_program.append(next_c)
      pos += d
      break

distance2 = execute_program(new_program)

print("Part 2:", distance2)
