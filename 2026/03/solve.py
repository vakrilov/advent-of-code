# %%
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

R = len(lines)
C = len(lines[0])
L = C
board = [[c for c in l] for l in lines]

result = 0
for r in range(L - 1):
    for c in range(L - 1):
        if board[r][c] == "#":
            fr = max(r, c)
            for d in range(1, L - fr):
                if (
                    board[r + d][c] == "#"
                    and board[r][c + d] == "#"
                    and board[r + d][c + d] == "#"
                ):
                    result += 1
print("part 1:", result)

# %%
