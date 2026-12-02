# %%
import os
from collections import Counter

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

pos = 0
rems = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

lines = [l.removesuffix("\n") for l in f.readlines()]

for ch in lines[0]:
    current = pos % 6
    target = rems[ch]

    if target > current:
        pos += target - current
    else:
        pos += (target + 6) - current


print("part 1:", pos)

# %%

counts = Counter(ch for ch in lines[0])

# print(counts)
#                r         v             b             g             o
print("part 2:", 223 * 6 + 5 + 176 * 6 + 5 + 175 * 6 + 5 + 293 * 6 + 4 + 199 * 6)

# %%
