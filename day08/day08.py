# Day 08: Word Pass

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
  seed = f.readline().split(":")[1].strip()
  start = int(f.readline().split(":")[1])
  length = int(f.readline().split(":")[1])

# ------------------------------------------------------------------------------
# Part 1

def extend_string(s, min_len):
  N = 1
  new_s = s
  while len(new_s) < min_len:
    new_s += "".join(reversed([new_s[i] for i in range(N-1, 2*N-1)]))
    N += 1
  return new_s

extended = extend_string(seed, start+length)
pswd = extended[start-1:start+length-1]

print("Part 1:", pswd)

# ------------------------------------------------------------------------------
# Part 2

# After N rounds of extension, the string has length L + N*(N+1)/2.
# The distance between the copied-from and copied-to sub-strings is first
# 5 (N=1) and 4 (N=2), then grows arithmetically: 4 (N=3), 5 (N=4), 7 (N=5),
# 10 (N=6), 14 (N=7), etc. Thus, after N steps, this distance is
# 
def find_char_at(k):
  while k >= len(seed):
    pass  
  return seed[k]

for i in range(6):
  print(find_char_at(i))

start += 100000000000000



print("Part 2:", None)
