# %%
import os
from collections import Counter

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")
line = f.readline().removesuffix("\n")

remains = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def dist(current: int, target: int):
    if target > current:
        return target - current
    else:
        return (target + 6) - current


pos = 0
for ch in line:
    pos += dist(pos % 6, remains[ch])


print("part 1:", pos)

# %%

counts = Counter(ch for ch in line)
# print(counts)
# print("part 2:", 223 * 6 + 5 + 176 * 6 + 5 + 175 * 6 + 5 + 293 * 6 + 4 + 199 * 6)


pos = 0
while len(counts) > 0:
    maxKey = ""
    maxKeyDist = -1
    for k in counts.keys():
        keyDist = dist(pos % 6, remains[k])
        if keyDist > maxKeyDist:
            maxKeyDist = keyDist
            maxKey = k

    pos += maxKeyDist
    pos += (counts[maxKey] - 1) * 6
    counts.pop(maxKey)

print("part 2:", pos)

# %%
