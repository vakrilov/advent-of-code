# %%
import os
from collections import Counter
from math import prod

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

counts = Counter(int(x) for x in f.read().split())

# sort by (count, number) so ties break deterministically
ranked = sorted(counts, key=lambda n: (counts[n], n))

print("part 1:", prod(ranked[-3:]))
print("part 2:", prod(ranked[:3]))

# %%
