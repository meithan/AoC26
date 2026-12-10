# Day 09: Peaceful Parlor

import copy
import random
import sys
CLR = "\33[2K\r"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
board = []
with open(input_fname) as f:
  for line in f:
    row = [x for x in line.strip()]
    board.append(row)

NR = len(board)
NC = len(board[0])

base_print_times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def tile_print_time(tile, r, c):
  base_time = base_print_times[tile]
  factor = 1 + r + 1000*c
  return base_time * factor

def total_print_time(board):
  total = 0
  for r in range(NR):
    for c in range(NC):
      tile = board[r][c]
      if tile == '#' or tile == '.': continue
      total += tile_print_time(tile, r, c)
  return total

nice_set = {'.': "\u2022", '#': "\u2593", '-': "\u2500", '|': "\u2502", 'F': "\u250C", '7': "\u2510", 'L': "\u2514", 'J': '\u2518'}
def print_board(board, new_tiles=None, nice=True):
  if new_tiles is None: new_tiles = set()
  NR = len(board)
  NC = len(board[0])
  for r in range(NR):
    for c in range(NC):
      t = board[r][c]
      if nice:
        t = nice_set[t]
      color = GREEN if (r,c) in new_tiles else ""
      print(f"{RESET}{color}{t}", end="")
    print()
  print(RESET)

# ------------------------------------------------------------------------------
# Part 1

def get_possible_at(_board, r, c):
  # Neighbors (we use 'E' at board edges)
  left = _board[r][c-1] if c > 0 else "E"
  right = _board[r][c+1] if c < NC-1 else "E"
  up = _board[r-1][c] if r > 0 else "E"
  down = _board[r+1][c] if r < NR -1 else "E"
  # Check if each value is possible
  possible = []
  if left != 'E' and right != 'E' and left in ".-FL" and left != '#' and right != '#' and right in ".-7J" and up not in "|F7" and down not in "|LJ": possible.append('-')
  if r != 0 and r != NR-1 and up != '#' and down != '#' and up in ".|F7" and down in ".|LJ" and left not in "-FL" and right not in "-J7": possible.append('|')
  if c != NC-1 and r != NR-1 and down != '#' and right != '#' and right in ".-7J" and down in ".|LJ" and left not in "-FL" and up not in "|F7": possible.append("F")
  if c != NC-1 and r != 0 and up != '#' and right != '#' and up in ".|F7" and right in ".-7J" and down not in "|JL" and left not in "-FL": possible.append("L")
  if c != 0 and r != NR-1 and left != '#' and down != '#' and left in ".-FL" and down in ".|LJ" and right not in "-7J" and up not in "|F7": possible.append("7")
  if c != 0 and r != 0 and left != '#' and up != '#' and left in ".-FL" and up in ".|F7" and right not in "-7J" and down not in "|LJ": possible.append("J")
  return possible

# print_board(board)

# Repeatedly go over empty spots and fill them if they are uniquely determined
filled = set()
while True:
  stop = True
  for r in range(NR):
    for c in range(NC):
      tile = board[r][c]
      if tile == '.':
        # Determine possibilities for this tile
        possible = get_possible_at(board, r, c)
        # Fill in tile if only one value is possible
        if len(possible) == 1:
          new_value = possible[0]
          # print(f"setting {new_value} at {r},{c}")
          board[r][c] = new_value
          filled.add((r,c))
          stop = False
  if stop: break

print_board(board, filled)

print("Part 1:", total_print_time(board))

# ------------------------------------------------------------------------------
# Part 2

def count_symbol(board, symbol):
  NR = len(board)
  NC = len(board[0])
  count = 0
  for r in range(NR):
    for c in range(NC):
      if board[r][c] == symbol: count += 1
  return count

def count_empty(board):
  return count_symbol(board, '.')

def find_empty(board):
  for r in range(NR):
    for c in range(NC):
      if board[r][c] == '.': return r, c

def stringify(board):
  s = ""
  for row in board:
    s += "".join(row)
  return s

def find_cycles(board, stop_on_first=False):
  cycles_lengths = []
  visited = set()
  for r in range(NR):
    for c in range(NC):
      if board[r][c] in "-|F7LJ" and (r,c) not in visited: 
        start = (r,c)
        # Try to find a cycle from this starting position
        length = 0
        pos = r, c
        last = pos
        while True:
          r, c = pos
          s = board[r][c]
          if s == "-": options = [(r,c-1), (r,c+1)]
          elif s == "|": options = [(r-1,c), (r+1,c)]
          elif s == "F": options = [(r+1,c), (r,c+1)]
          elif s == "7": options = [(r+1,c), (r,c-1)]
          elif s == "L": options = [(r-1,c), (r,c+1)]
          elif s == "J": options = [(r-1,c), (r,c-1)]
          # print(options)
          options = [opt for opt in options if opt not in visited and opt != last and board[opt[0]][opt[1]] in "-|F7LJ" ]
          if len(options) == 0:
            break
          else:
            last = pos
            pos = options[0]
            visited.add(pos)
            length += 1            
            if pos == start:
              # If we returned to the start, this is a cycle
              cycles_lengths.append(length)
              if stop_on_first: return cycles_lengths
              # print(f"Cycle of length {length}")
              break
  return cycles_lengths

# A solution is valid only if there is a single, full-length cycle
def check_solution(board):
  num_walls = count_symbol(board, '#')
  full_length = NR*NC - num_walls
  cycles_lengths = find_cycles(board)
  return len(cycles_lengths) == 1 and cycles_lengths[0] == full_length

# Solve the rest of the board using backtracking (DFS)
# For each empty spot, we try all possible values in sequence, backtrack
# when there's no longer a possible choice.
# The search nodes are the board states, and the end node is a board with
# no more empty spots.
# Addionally, we check for cycles in each potential next board, and discard
# boards with more than 1 cycle or a single cycle that is not full length
print()
full_length = NR*NC - count_symbol(board, '#')
to_search = [board]
visited = set()
count = 0
next_rep = 100 
while len(to_search) > 0:
  cur_board = to_search.pop()
  num_empty = count_empty(cur_board)
  visited.add(stringify(cur_board))
  count += 1
  if count == next_rep:
    print(f"opened={count}, stack={len(to_search)}, empty={num_empty}")
    next_rep += 100
  # If no empy tiles, solution is found!
  if num_empty == 0:
    # Should be valid, but check anyway
    if check_solution(cur_board):
      print(f"Solution FOUND!")
      print(f"{count} search nodes explored")
      break
  # Find first empty tile
  r, c = find_empty(cur_board)
  # Find possible values at this tile
  possible = get_possible_at(cur_board, r, c)
  # Generate and enqueue daughter boards if not previously enqueued
  random.shuffle(possible)
  for p in possible:
    new_board = copy.deepcopy(cur_board)
    new_board[r][c] = p
    cycles_lengths = find_cycles(new_board, stop_on_first=True)
    s = stringify(new_board)
    if s not in visited:
      visited.add(s)
      if len(cycles_lengths) == 0 or (len(cycles_lengths) == 1 and cycles_lengths[0] == full_length):
        to_search.append(new_board)

print_board(cur_board, nice=True)

print("Part 2:", total_print_time(cur_board))
