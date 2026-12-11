# Day 08: Word Pass

from math import sqrt, ceil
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
  pswd_start = int(f.readline().split(":")[1])
  pswd_length = int(f.readline().split(":")[1])

L = len(seed)

# ------------------------------------------------------------------------------
# Part 1

def extend_string(s, min_len):
  N = 1
  new_s = s
  while len(new_s) < min_len:
    new_s += "".join(reversed([new_s[i] for i in range(N-1, 2*N-1)]))
    N += 1
  return new_s

extended = extend_string(seed, pswd_start+pswd_length)
pswd = extended[pswd_start-1:pswd_start+pswd_length-1]

print("Part 1:", pswd)

# ------------------------------------------------------------------------------
# Part 2

# Returns the cycle number and local cycle position of the k-th position
# After N rounds of extension, the string has length L + N*(N+1)/2. Thus,
# the k-th char was generated in cycle N, given by N^2 + N - 2*(k - L) = 0.
# Note: k is 1-based
def calc_cycle_pos(k, L):
  if k <= L: return (0, k)
  else:
    N = ceil((sqrt(1+8*(k-L))-1)/2)
    lpos = int(k - (L + N*(N+1)/2 - N))
    return (N, lpos)  

# Determine the k-th character of the expanded string
# This is done by identifying how many cycles are required to generate
# the k-th char, then seeing what position that corresponds to within
# the chars generated in that cycle. This allows to determine from which
# previous char it was copied from. From there, we repeat the calculation
# until we arrive at a char in the original seed.
# Note: k is 1-based
def char_at(k, seed):
  L = len(seed)
  if k <= L:
    return seed[k-1]
  else:
    N, lpos = calc_cycle_pos(k, L)
    k1 = N + N-lpos
    while k1 > L:
      N, lpos = calc_cycle_pos(k1, L)
      k1 = N + N-lpos
    return seed[k1-1]

# Now it's just a matter of generating the password
pswd_start += 100000000000000
pswd = ""
for k in range(pswd_start, pswd_start+pswd_length):
  pswd += char_at(k, seed)

print("Part 2:", pswd)
