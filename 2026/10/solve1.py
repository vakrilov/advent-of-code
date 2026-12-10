# %%
from inspect import stack
from math import prod
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]


def is_valid(region, row, col):
    return (
        0 <= row < len(region) and 0 <= col < len(region[0]) and region[row][col] != "#"
    )


def bfs(region, row, col):
    queue = [(row, col, 0)]
    is_in_queue = set()
    is_in_queue.add((row, col))

    while queue:
        r, c, d = queue.pop(0)
        if not is_valid(region, r, c):
            continue
        if region[r][c] == "S":
            return d
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in is_in_queue and is_valid(region, nr, nc):
                queue.append((nr, nc, d + 1))
                is_in_queue.add((nr, nc))


region_results = []


def process_region(region):
    sum = 0
    for row, line in enumerate(region):
        for col, c in enumerate(line):
            if c == "@":
                depth = bfs(region, row, col)
                print("robot", row, col, "depth", depth)
                sum += depth
    print("sum of depths:", sum)
    region_results.append(sum)


region = []
for l in lines:
    if l == "":
        process_region(region)
        region = []
    else:
        region.append(l)
process_region(region)
print("region results:", region_results)
print("part 1", prod(region_results))
# L = len(lines)
# board = [[int(c) for c in l] for l in lines]

2  # %%

# %%
