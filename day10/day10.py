# Day 10: Icy Expanse

from queue import Queue
import sys
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
regions = []
with open(input_fname) as f:
  region = []
  for line in f:
    if line.strip() == "":
      regions.append(region)
      region = []
    else:
      region.append(line.strip())
  if len(region) > 0:
    regions.append(region)

# ------------------------------------------------------------------------------
# Part 1

def find_symbols(maze, symbol):
  NR = len(maze)
  NC = len(maze[0])
  result = []
  for r in range(NR):
    for c in range(NC):
      if maze[r][c] == symbol:
        result.append((r,c))
  return result

def get_neighbors(maze, r0, c0):
  neighs = []
  for dr, dc in [(+1,0), (-1,0), (0,+1), (0,-1)]:
    if maze[r0+dr][c0+dc] in ['.', '@', 'S']: neighs.append((r0+dr,c0+dc))
  return neighs

# Solves the maze using BFS, returns (one of) the shortest path from
# the given start to a (any) goal ('S')
def solve_maze(maze, start):
  
  q = Queue()
  previous = {start: None}
  q.put(start)
  
  while not q.empty():
    
    current = q.get()
    r, c = current
    s = maze[r][c]
    # print(current, s)
    
    if s == 'S':
      # rebuild path
      path = []
      while current is not None:
        path.append(current)
        current = previous[current]
      return list(reversed(path))
    
    for neighbor in get_neighbors(maze, r, c):
      if neighbor not in previous:
        previous[neighbor] = current
        q.put(neighbor)
  
  return None
  
ans1 = 1
for region in regions:

  path_lengths = []
  robots = find_symbols(region, '@')
  for robot in robots:
    path = solve_maze(region, robot)
    path_lengths.append(len(path) - 1)

  tot_insts = sum(path_lengths)
  ans1 *= tot_insts

print("Part 1:", ans1)

# ------------------------------------------------------------------------------
# Part 2

print("Part 2:", None)
