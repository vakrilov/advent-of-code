# %%
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

print(len(lines))
print(len(lines[0]))

L = len(lines)
board = [[c for c in l] for l in lines]

dirs = {"up": 1, "down": 2, "left": 4, "right": 8, "block": 16}
all_dirs = dirs["up"] | dirs["down"] | dirs["left"] | dirs["right"]


def reverse_dir(direction):
    if direction == dirs["up"]:
        return dirs["down"]
    elif direction == dirs["down"]:
        return dirs["up"]
    elif direction == dirs["left"]:
        return dirs["right"]
    elif direction == dirs["right"]:
        return dirs["left"]
    return direction


tileMap = {"L": "└", "J": "┘", "F": "┌", "7": "┐", "|": "│", "-": "─"}
tileToDirection = {
    "L": dirs["up"] | dirs["right"],
    "J": dirs["up"] | dirs["left"],
    "F": dirs["down"] | dirs["right"],
    "7": dirs["down"] | dirs["left"],
    "|": dirs["up"] | dirs["down"],
    "-": dirs["left"] | dirs["right"],
    "#": dirs["block"],
}
tileToVisual = {
    dirs["up"] | dirs["right"]: "└",
    dirs["up"] | dirs["left"]: "┘",
    dirs["down"] | dirs["right"]: "┌",
    dirs["down"] | dirs["left"]: "┐",
    dirs["up"] | dirs["down"]: "│",
    dirs["left"] | dirs["right"]: "─",
    dirs["block"]: "█",
    0: ".",
}

board = [[tileToDirection.get(c, 0) for c in row] for row in board]
L = len(board)


def p():
    print("\n".join("".join(tileToVisual.get(c, c) for c in row) for row in board))
    print()


# %%


def check_connection(row, col, direction, blocked, free, connections):
    if row < 0 or row >= L or col < 0 or col >= L:
        return blocked.append(direction)

    cell = board[row][col]
    if cell == dirs["block"]:
        return blocked.append(direction)
    if cell == 0:
        return free.append(direction)
    elif cell & reverse_dir(direction):
        return connections.append(direction)
    else:
        return blocked.append(direction)


def figure_out_cell(r, c):
    # -1 block, 0 empty, 1 connection

    blocked = []
    empty = []
    connections = []

    check_connection(r - 1, c, dirs["up"], blocked, empty, connections)
    check_connection(r + 1, c, dirs["down"], blocked, empty, connections)
    check_connection(r, c - 1, dirs["left"], blocked, empty, connections)
    check_connection(r, c + 1, dirs["right"], blocked, empty, connections)

    assert len(blocked) + len(empty) + len(connections) == 4, "Invalid cell state"

    if len(connections) == 2:
        return connections[0] | connections[1]
    elif len(blocked) == 2:
        return all_dirs & ~(blocked[0] | blocked[1])

    return 0


def figure_out():
    continue_flag = False

    for r, row in enumerate(board):
        for c, cell in enumerate(row):
            if cell == 0:
                new_val = figure_out_cell(r, c)
                if new_val != 0:
                    board[r][c] = new_val
                    continue_flag = True
    return continue_flag


while figure_out():
    pass

p()
# %%
figure_out_cell(0, 1)

# %%
base_cost = {
    dirs["up"] | dirs["down"]: 2,
    dirs["right"] | dirs["left"]: 3,
    dirs["down"] | dirs["right"]: 5,
    dirs["down"] | dirs["left"]: 7,
    dirs["up"] | dirs["right"]: 11,
    dirs["up"] | dirs["left"]: 13,
}


def get_cost(r, c):
    cell = board[r][c]
    base = base_cost.get(cell, 0)
    return base * (1 + r + 1000 * c)


def get_board_cost():
    total = 0
    for r in range(L):
        for c in range(L):
            total += get_cost(r, c)
    return total


print("part 1:", get_board_cost())

# %%
