# Day 04: Perilous Pier

from itertools import product
import sys
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
barcodes = []
with open(input_fname) as f:
  for line in f:
    barcodes.append(line.strip())

# ------------------------------------------------------------------------------
# Part 1

colors = ['r', 'o', 'y', 'g', 'b', 'v']

def check_inst_for_barcode(inst, barcode):
  gen = gen_from_inst(inst, len(barcode))
  for i in range(len(barcode)):
    if barcode[i] == '?' or gen[i] == '?': continue
    if gen[i] != barcode[i]: return False
  return True

def gen_from_inst(inst, length):
  return "".join([inst[i%len(inst)] for i in range(length)])

def calc_min_instructions(barcode):
  
  # If all ?, return 1
  if barcode.count('?') == len(barcode):
    return 1
  
  # If only one color appears, any number of times, return 1
  num_dif_colors = len(set([c for c in barcode if c != '?']))
  if num_dif_colors == 1:
    return 1

  # Brute force it by trying all instructions starting from length-2
  # instructions up to length-8 instructions. For each possibility,
  # we generate the same-length sequence from the instruction, and check
  # if it satisfies the barcode
  # print(barcode)
  for size in range(2, 9):
    insts = list(product(colors, repeat=size))
    for inst in insts:
      valid = check_inst_for_barcode(inst, barcode)
      # print("".join(inst), gen_from_inst(inst, len(barcode)), valid)
      if valid: return len(inst)

  return None  

ans1 = 0
for barcode in barcodes:
  print(barcode, end=" ", flush=True)
  num_insts = calc_min_instructions(barcode)
  print(num_insts)
  ans1 += num_insts

print("Part 1:", ans1)

# ------------------------------------------------------------------------------
# Part 2

def is_valid2(inst, barcode):
  for i,c in enumerate(barcode):
    if c == '?': continue
    if c != inst[i%len(inst)]:
      if inst[i%len(inst)] != '?': return False
      elif inst[i%len(inst)] == '?':
        inst[i%len(inst)] = c
  return True

def calc_min_instructions2(barcode):
  for size in range(1, len(barcode)):
    inst = list(barcode[:size])
    if is_valid2(inst, barcode): return "".join(inst)

giant_barcode = "".join(barcodes)

min_inst = calc_min_instructions2(giant_barcode)

print("Part 2:", len(min_inst))
