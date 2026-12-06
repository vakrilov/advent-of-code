# %%
import os
import math
from collections import Counter

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

neighbours = dict()

for line in lines:
    frStr, toStr = line.split("-")
    fr = int(frStr)
    toList = [int(x) for x in toStr.split(",")]

    for to in toList:
        l = neighbours.get(fr, [])
        l.append(to)
        neighbours[fr] = l

        l = neighbours.get(to, [])
        l.append(fr)
        neighbours[to] = l


L = int(math.sqrt(len(neighbours)))


# %%

corners = []
for n in neighbours:
    if len(neighbours[n]) == 2:
        corners.append(n)

# print(corners)

# %%


def bfs(start, depth):
    in_queue = set()
    in_queue.add(start)
    queue = [start]
    nextQueue = []

    for depth in range(depth):
        while len(queue) > 0:
            node = queue.pop()
            for next in neighbours[node]:
                if not next in in_queue:
                    nextQueue.append(next)
                    in_queue.add(next)
        queue = nextQueue
        nextQueue = []

    return queue


def get_layer(start, max_depth):
    return set(bfs(start, max_depth))


overlap = (
    get_layer(corners[0], L - 1)
    & get_layer(corners[1], L - 1)
    & get_layer(corners[2], L - 1)
    & get_layer(corners[3], L - 1)
)
print("part 1:", overlap.pop())


# %%


def put(value, row, col):
    board[row][col] = value
    put_nodes.add(value)


def figure_out(row, col):
    if row == 0:
        choose = neighbours[board[row][col - 1]]
        options = set(choose).difference(put_nodes)
        assert len(options) == 1
        put(options.pop(), row, col)

    elif col == 0:
        choose = neighbours[board[row - 1][col]]
        options = set(choose).difference(put_nodes)
        assert len(options) == 1
        put(options.pop(), row, col)

    else:
        choose1 = set(neighbours[board[row - 1][col]]).difference(put_nodes)
        choose2 = set(neighbours[board[row][col - 1]]).difference(put_nodes)
        options = choose1 & choose2
        assert len(options) == 1
        put(options.pop(), row, col)


def figure_out_board():
    row = 0
    for col in range(1, L):
        figure_out(0, col)
        figure_out(1, col)

    for row in range(2, L):
        for col in range(L):
            figure_out(row, col)


# %%


def find(value):
    for r in range(L):
        for c in range(L):
            if board[r][c] == value:
                return (r, c)


def check_board():
    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.
    one = find(1)
    two = find(2)
    three = find(3)
    return one[1] < three[1] < two[1] and two[0] < one[0] < three[0]


# each corner at the start
for corner in corners:
    print("Corner:", corner)

    put_nodes = set()
    board = [[0] * L for _ in range(L)]
    put(corner, 0, 0)
    put(neighbours[corner][0], 1, 0)
    figure_out_board()
    if check_board():
        print("Board found!")
        break

    put_nodes = set()
    board = [[0] * L for _ in range(L)]
    put(corner, 0, 0)
    put(neighbours[corner][1], 1, 0)
    figure_out_board()
    if check_board():
        print("Board found!")
        break

one = find(1)
target = find(2026)
# The light with ID 1 goes at coordinates 47,30.

target_x = 47 - one[0] + target[0]
target_y = 30 - one[1] + target[1]

print(f"part 2: {target_x},{target_y}")


# %%
