# Day 05: Rhythmic Factory

from itertools import product
from math import floor
import sys
CLR = r"\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
with open(input_fname) as f:
  buttons = f.readline().split()
    
# ------------------------------------------------------------------------------
# Part 1

# Returns the the result of pressing button with he given display
def press_button(button, display):
  if "oct" in button:
    return oct(int(display))[2:]
  elif "bksp" in button:
    if len(display) == 1: return "0"
    else: return display[:-1]
  elif "->" in button:
    A, B = button[1:-1].split("->")
    return display.replace(A, B)
  elif "/" in button:
    A = int(button[2:-1])
    return str(floor(int(display)/A))
  elif "*" in button:
    A = int(button[2:-1])
    return str(int(display)*A)
  else:
    A = button[1:-1]
    if display == "0": return A
    else: return display + A

# Generate all sequences of buttons from length 1 to 3, and record
# all the unique numbers reached
numbers = set()
count = 0
for length in range(1, 3+1):
  for sequence in product(buttons, repeat=length):
    count += 1
    display = "0"
    for button in sequence:
      #print(display, button)
      display = press_button(button, display)
      #print(display)
    numbers.add(int(display))

ans1 = sum(numbers)

print("Part 1:", ans1)

# ------------------------------------------------------------------------------
# Part 2

# Return all distinct displays reachable from the given display and buttons
def get_neighbors(buttons, display):
  neighs = set()
  for button in buttons:
    display2 = press_button(button, display)
    if len(display2) >= 5: display2 = display
    neighs.add(display2)
  return neighs

# Start from "0" and generate all possible numbers reachable using
# DFS, where we only keep going on numbers not previously seen
numbers = set()
to_check = ["0"]
while len(to_check) > 0:
  display = to_check.pop()
  numbers.add(display)
  neighs = get_neighbors(buttons, display)
  for neigh in neighs:
    if neigh not in numbers:
      to_check.append(neigh)

ans2 = sum([int(n) for n in numbers])

print("Part 2:", ans2)
