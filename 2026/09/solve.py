# %%
import os

from zmq import has

f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/sample2.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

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

possible_tiles = [
    dirs["up"] | dirs["right"],
    dirs["up"] | dirs["left"],
    dirs["down"] | dirs["right"],
    dirs["down"] | dirs["left"],
    dirs["up"] | dirs["down"],
    dirs["left"] | dirs["right"],
]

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


def get_status(r, c):
    blocked = []
    empty = []
    connections = []

    check_connection(r - 1, c, dirs["up"], blocked, empty, connections)
    check_connection(r + 1, c, dirs["down"], blocked, empty, connections)
    check_connection(r, c - 1, dirs["left"], blocked, empty, connections)
    check_connection(r, c + 1, dirs["right"], blocked, empty, connections)

    assert len(blocked) + len(empty) + len(connections) == 4, "Invalid cell state"

    return blocked, empty, connections


def figure_out_cell(r, c):
    blocked, empty, connections = get_status(r, c)

    if len(blocked) > 2:
        return 0, True

    if len(connections) == 2:
        return connections[0] | connections[1], False
    elif len(blocked) == 2:
        return all_dirs & ~(blocked[0] | blocked[1]), False

    return 0, False


def figure_out():
    changed = []
    for r, row in enumerate(board):
        for c, cell in enumerate(row):
            if cell == 0:
                new_val, has_error = figure_out_cell(r, c)
                if has_error:
                    return True, changed
                if new_val != 0:
                    board[r][c] = new_val
                    changed.append((r, c))
    return False, changed


def figure_out_all():
    all_changed = []
    has_error = False
    while True:
        has_error, changed = figure_out()
        all_changed.extend(changed)

        if has_error or changed == []:
            break

    for r in range(L):
        for c in range(L):
            if board[r][c] == 0:
                blocked, empty, connections = get_status(r, c)
                if len(blocked) > 2 or len(connections) > 2:
                    has_error = True
                    break
        if has_error:
            break

    if has_error:
        for change in all_changed:
            r, c = change
            board[r][c] = 0

    return has_error, all_changed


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


figure_out_all()
p()
print("part 1:", get_board_cost())


# %%
def count_empty_cells():
    count = 0
    for r in range(L):
        for c in range(L):
            if board[r][c] == 0:
                count += 1
    return count


def count_loops():
    visited = set()
    loops = 0
    for r in range(L):
        for c in range(L):
            if (r, c) not in visited and board[r][c] != 0:
                stack = [(r, c, None)]
                has_cycle = False
                while stack:
                    cr, cc, parent = stack.pop()
                    if (cr, cc) in visited:
                        has_cycle = True
                        continue
                    visited.add((cr, cc))
                    blocked, empty, connections = get_status(cr, cc)
                    for conn in connections:
                        dr, dc = {
                            dirs["up"]: (-1, 0),
                            dirs["down"]: (1, 0),
                            dirs["left"]: (0, -1),
                            dirs["right"]: (0, 1),
                        }[conn]
                        nr, nc = cr + dr, cc + dc
                        if board[nr][nc] != 0 and (nr, nc) != parent:
                            stack.append((nr, nc, (cr, cc)))
                loops += has_cycle

    return loops


def is_valid_board():
    empty = count_empty_cells()
    loops = count_loops()
    if empty > 0:
        return loops == 0
    else:
        return loops == 1


def revert(all_changed):
    for change in all_changed:
        r_change, c_change = change
        board[r_change][c_change] = 0


def backtrack():
    for r in range(L):
        for c in range(L):
            if board[r][c] == 0:
                blocked, empty, connections = get_status(r, c)

                assert len(connections) <= 2
                assert len(blocked) <= 2

                possible_values = [val for val in possible_tiles]
                if len(connections) == 1:
                    possible_values = [
                        val
                        for val in possible_values
                        if val & connections[0] == connections[0]
                    ]

                if len(blocked) == 1:
                    possible_values = [
                        val for val in possible_values if val & blocked[0] == 0
                    ]

                for val in possible_values:
                    board[r][c] = val

                    has_error, all_changed = figure_out_all()
                    all_changed.append((r, c))
                    is_valid = is_valid_board()

                    if has_error or not is_valid:
                        revert(all_changed)
                        continue

                    if not has_error:
                        if backtrack():
                            return True
                        else:
                            revert(all_changed)
                return False

    return True


# %%
print("Backtrack result:", backtrack())
p()
print("part 2:", get_board_cost())

# %%
