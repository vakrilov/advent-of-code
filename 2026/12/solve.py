# %%
import os
import math
from heapq import heappop, heappush
from itertools import product

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]
L = len(lines[2])
M = L // 2
recursive_rooms = {}
mundane_rooms = {}

for i in range(len(lines)):
    line = lines[i]
    parts = line.split('"')
    if len(parts) > 1:
        name = parts[1]

        idx = i + 2
        recursive_room = []
        while lines[idx] != "":
            recursive_room.append(lines[idx])
            idx += 1
        recursive_rooms[name] = recursive_room

        idx += 1
        mundane_room = []
        while idx < len(lines) and lines[idx] != "":
            mundane_room.append(lines[idx])
            idx += 1
        mundane_rooms[name] = mundane_room

        i = idx + 1


# %%
dirs = ["left", "right", "up", "down"]
rev_dirs = {"left": "right", "right": "left", "up": "down", "down": "up"}
dir_deltas = {
    "left": (0, -1),
    "right": (0, 1),
    "up": (-1, 0),
    "down": (1, 0),
}


def get_cost(board, row, col, fr, to):
    return board[row][col][(fr, to)]


# %%


def iter_board():
    return product(range(L), repeat=2)


def create_mundane_room_graph(room):
    graph = {}

    valid = lambda r, c: 0 <= r < L and 0 <= c < L and room[r][c] == "."
    for r, c in iter_board():
        if room[r][c] == ".":
            graph[(r, c)] = [
                ((r + delta_r, c + delta_c), 1)
                for delta_r, delta_c in dir_deltas.values()
                if valid(r + delta_r, c + delta_c)
            ]

    return graph


# %
def dijkstra(graph, fr):
    queue = [(0, fr)]
    distances = {fr: 0}

    while queue:
        current_distance, current_node = heappop(queue)
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph.get(current_node, []):
            distance = current_distance + weight
            if distance < distances.get(neighbor, math.inf):
                distances[neighbor] = distance
                heappush(queue, (distance, neighbor))

    return distances


# %%
dir_to_coord = {
    "left": (M, 0),
    "right": (M, L - 1),
    "up": (0, M),
    "down": (L - 1, M),
}
dir_to_coord_recursive = {d: (*dir_to_coord[d], d) for d in dirs}


def reduce_graph(room_graph, ports):
    reduced_graph = {}
    for fr in dirs:
        distances = dijkstra(room_graph, ports[fr])
        for to in dirs:
            if to != fr and ports[to] in distances:
                reduced_graph.setdefault(fr, []).append((to, distances[ports[to]]))

    return reduced_graph


# %%
reduced_mundane_room_graphs = {
    name: reduce_graph(create_mundane_room_graph(room), dir_to_coord)
    for name, room in mundane_rooms.items()
}


# %%
def create_recursive_room_graph(room, prev_level_cells):
    graph = {}

    for r, c in iter_board():
        for d, (dr, dc) in dir_deltas.items():
            graph[(r, c, d)] = [((r + dr, c + dc, rev_dirs[d]), 1)]

        for fr, to_list in prev_level_cells[room[r][c]].items():
            for to, dist in to_list:
                graph[(r, c, fr)].append(((r, c, to), dist))

    return graph


# %%
reduced_graphs_per_level = {0: reduced_mundane_room_graphs}

for level in range(1, 10):
    prev_level_cells = reduced_graphs_per_level[level - 1]
    reduced_graphs_per_level[level] = {
        name: reduce_graph(
            create_recursive_room_graph(room, prev_level_cells), dir_to_coord_recursive
        )
        for name, room in recursive_rooms.items()
    }


print("part 1:", reduced_graphs_per_level[9]["T"])
# %%
