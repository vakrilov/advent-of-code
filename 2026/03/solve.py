# %%
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

R = len(lines)
C = len(lines[0])
L = C
board = [[c for c in l] for l in lines]


def check(r, c):
    if 0 <= r < L and 0 <= c < L and board[c][r] == "#":
        return True
    return False


# %%

result = 0
for r1 in range(L - 1):
    for c1 in range(L - 1):
        if check(r1, c1):
            fr = max(r1, c1)
            for d in range(1, L - fr):
                if check(r1 + d, c1) and check(r1, c1 + d) and check(r1 + d, c1 + d):
                    result += 1
print("part 1:", result)

# %%

result = 0
for r1 in range(L - 1):
    for c1 in range(L - 1):
        if check(r1, c1):
            for r2 in range(r1, L):
                for c2 in range(c1 + 1, L):
                    dr = r2 - r1
                    dc = c2 - c1
                    if (
                        check(r1 + dr, c1 + dc)
                        and check(r1 + dc + dr, c1 + dc - dr)
                        and check(r1 + dc, c1 - dr)
                    ):
                        result += 1


print("part 2:", result)

# %%
