# Day 10: Icy Expanse

from collections import defaultdict
from queue import Queue
from queue import PriorityQueue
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

# Returns the list of positions of 'symbol' in the given maze
def find_symbols(maze, symbol):
  NR = len(maze)
  NC = len(maze[0])
  result = []
  for r in range(NR):
    for c in range(NC):
      if maze[r][c] == symbol:
        result.append((r,c))
  return result

# Returns the valid next positions from position (r0,c0)
def get_neighbors(maze, r0, c0):
  neighs = []
  for dr, dc in [(+1,0), (-1,0), (0,+1), (0,-1)]:
    if maze[r0+dr][c0+dc] in ".@S": neighs.append((r0+dr,c0+dc))
  return neighs

# Solves the maze using traditional BFS, returning (one of) the shortest
# path from the given start to a (any) goal ('S')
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

# Now we just go over every region and every robot within a region,
# solve the maze for that robot, and tally up the path lengths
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

# We solve the maze again, but this time we track simultaneous moves
# for all robots. We use A* to accelerate the search. As heuristic, we
# use the minimum Manhattan distance to the goal of all robots.

# Search nodes are defined by the positions of the robots
# The goal node is having all robots in their safe place
inst_direcs = {'L': (0,-1), 'R': (0,+1), 'U': (-1,0), 'D': (+1,0)}
class Node:
  
  def __init__(self, maze, robot_positions, path):
    self.maze = maze
    self.robots = tuple(robot_positions)
    self.path = path
    self.NR = len(maze)
    self.NC = len(maze[0])
    self.goals = find_symbols(self.maze, 'S')

  def __eq__(self, other):
    return self.robots == other.robots

  def __lt__(self, other):
    return len(self.path) <= len(other.path)
  
  def __hash__(self):
    return hash(self.robots)

  def __repr__(self):
    return f"<Search node, robots: {self.robots}, path: {''.join(self.path)}>"

  def get_neighbors(self):
    neighs = []
    for inst in "LRUD":
      dx, dy = inst_direcs[inst]
      new_robots = []
      for xr, yr in self.robots:
        newx = xr + dx
        newy = yr + dy
        if self.maze[newx][newy] in ".S":
          # Robots moves
          new_robots.append((newx,newy))
        else:
          # Robot stays in place
          new_robots.append((xr,yr))
      neighs.append(Node(self.maze, new_robots, self.path + [inst]))
    return neighs

  def is_goal(self):
    for pos in self.robots:
      if pos not in self.goals: return False
    return True

  def get_heuristic(self):
    dists = []
    for x, y in self.robots:
      d = min((abs(x-xg)+abs(y-yg) for xg,yg in self.goals))
      dists.append(d)
    return max(dists)
  
  def show(self):
    for x in range(self.NR):
      for y in range(self.NC):
        c = self.maze[x][y]
        for xr,yr in self.robots:
          if x == xr and y == yr:
            c = '@'
        print(c, end="")
      print()


# A* implementation
# Start must be a Node
def solve_maze(start):
  
  pq = PriorityQueue()
  pq.put((None, start))
  open_set = set([start])

  # g is the minimum known cost to a node
  g_score = defaultdict(lambda: float("infinity"))
  g_score[start] = 0

  # f is the estimate of the remaining cost to the goal
  f_score = defaultdict(lambda: float("infinity"))
  f_score[start] = start.get_heuristic()

  while not pq.empty():

    _, current = pq.get()
    # print(current)

    if current.is_goal():
      return current.path
    open_set.remove(current)     
    
    for neighbor in current.get_neighbors():
      new_g_score = g_score[current] + 1
      if new_g_score < g_score[neighbor]:
        g_score[neighbor] = new_g_score
        f_score[neighbor] = new_g_score + neighbor.get_heuristic()
        if neighbor not in open_set:
          pq.put((f_score[neighbor], neighbor))
          open_set.add(neighbor)

# -------------------------------

# Now solve each region (maze)
ans2 = 1
for maze in regions:
 
  # Get robots positions and sanitize maze
  robots = find_symbols(maze, '@')
  for x in range(len(maze)):
    maze[x] = maze[x].replace('@', '.')

  start = Node(maze, robots, [])
  solution = solve_maze(start)
  print(len(solution), "".join(solution))

  ans2 *= len(solution)

print("Part 2:", ans2)
