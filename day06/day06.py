# Day 06: Obscured Airfield

from math import sqrt
from queue import Queue
import sys
from xmlrpc.client import FastMarshaller
CLR = "\33[2K\r"

# ==============================================================================

# Get filename of input as CLI arg. If not given, default to "input"
if len(sys.argv) == 1:
  input_fname = "input"
else:
  input_fname = sys.argv[1]

# Read and parse input
neighbors = {}
with open(input_fname) as f:
  for line in f:
    tokens = line.strip().split('-')
    light = int(tokens[0])
    others = [int(x) for x in tokens[1].split(',')]
    neighbors[light] = set()
    for other in others:
      neighbors[light].add(other)
      if other not in neighbors: neighbors[other] = set()
      neighbors[other].add(light)

lights = list(neighbors.keys())

# Add missing back links
for light in lights:
  for other in neighbors[light]:
    if light not in neighbors[other]:
      # print(f"Link {light} -> {other} has no back-link")
      neighbors[other].add(light)

# ------------------------------------------------------------------------------
# Part 1

if False:
  import matplotlib.pyplot as plt
  import networkx as nx
  G = nx.Graph()
  for light in neighbors:
    G.add_node(light)
  for light in neighbors:
    others = neighbors[light]
    for other in others:
      G.add_edge(light, other)
  print(G)
  print(nx.is_connected(G))
  positions = nx.spring_layout(G, iterations=500, seed=42)
  plt.figure(figsize=(6, 6))
  nx.draw(G, positions, with_labels=True, node_color="skyblue", node_size=500, font_size=8, edge_color="gray")
  plt.show()

# Compute all-to-all shortest distances using BFS
distances = {}
for i,start in enumerate(lights):
  print(f"{CLR}{i+1} / {len(lights)}", end="")
  dist = {light: None for light in lights}
  dist[start] = 0
  queue = Queue()
  queue.put(start)
  count = 0
  while not queue.empty():
    node = queue.get()
    count += 1
    for other in neighbors[node]:
      if dist[other] is None:
        dist[other] = dist[node] + 1
        queue.put(other)
  # print(count); input()
  distances[start] = dist
print()

for light in lights:
  for other in lights:
    if distances[light][other] is None:
      print(f"No distance from {light} and {other}!")

# The middle light is the one that is closest to all
# others, in the sense that it has the lowest max
# disance to all other lights 
min_max_dist = None
for light in lights:
  max_dist = max(distances[light][other] for other in lights)
  if min_max_dist is None or max_dist < min_max_dist:
    min_max_dist = max_dist
    middle = light

print("Part 1:", middle)

# ------------------------------------------------------------------------------
# Part 2

ref_lights = [(1,(47,30)),(2,(29,59)),(3,(56,35))]
target_light = 2026
# ref_lights = [(1,(11,20)),(2,(10,22)),(3,(12,20))]
# target_light = 7

def find_coords(light, ref_lights):
  coords = []
  for x in range(200):
    for y in range(200):
      checks = []
      for n,(x1,y1) in ref_lights:
        d = distances[light][n]
        checks.append(abs(x-x1) + abs(y-y1) == d)
      if all(checks):
        coords.append((x,y))
  return coords  

# Find points that have a single coords candidate
known = {}
for light in lights:
  coords = find_coords(light, ref_lights)
  if len(coords) == 1:
    known[light] = coords[0]
for light in known:
  x, y = known[light]
  ref_lights.append((light,(x,y)))

# Now use the given reference lights plus the other known 
# points to determine the target coordinates
ans2 = None
coords = find_coords(target_light, ref_lights)
if len(coords) == 1:
  ans2 = f"{coords[0][0]},{coords[0][1]}"

if False:
  import matplotlib.pyplot as plt
  plt.figure(figsize=(9,9))
  for corner in corners:
    xs = []; ys = []
    for corner in corner_coords[corner]:
      xs.append(corner[0]); ys.append(corner[1])
    plt.scatter(xs, ys)
  colors = ["red", "green", "blue"]
  for i,(n,(x,y)) in enumerate(ref_lights):
    d = distances[n][target_light]
    corners = [(x+d,y), (x,y+d), (x-d,y), (x,y-d)]
    plt.scatter([x], [y], s=50, color=colors[i])
    for j in range(len(corners)):
      x1, y1 = corners[j%4]
      x2, y2 = corners[(j+1)%4]
      plt.plot([x1,x2], [y1,y2], color=colors[i])
  for x,y in candidates:
    plt.scatter([x], [y], color="k")
  plt.gca().set_aspect("equal")
  plt.tight_layout()
  plt.show()

print("Part 2:", ans2)
