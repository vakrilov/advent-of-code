# %%
import math
import os
from collections import defaultdict

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
# f = open(os.path.dirname(__file__) + "/sample2.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

calculated = dict()
instructions = defaultdict(list)
keys = set()

for line in lines:
    parts = line.split(" ")
    name = parts[0]
    keys.add(name)
    if "is at" in line:
        coords = tuple(int(x) for x in parts[3].split(","))
        calculated[name] = coords

    if " from " in line:
        other = parts[4]
        coords = tuple(int(x) for x in parts[2].split(","))
        keys.add(other)
        instructions[name].append(("from", other, coords))

    if " between " in line:
        keys.add(parts[3])
        keys.add(parts[5])
        instructions[name].append(("between", parts[3], parts[5]))

# %%


def eval(k):
    if k in calculated:
        return calculated[k]

    if not k in instructions:
        assert False, f"No instructions for key {k}"

    instr = instructions[k][0]

    if instr[0] == "from":
        otherVal = eval(instr[1])
        if not otherVal is None:
            calculated[k] = (otherVal[0] + instr[2][0], otherVal[1] + instr[2][1])
    elif instr[0] == "between":
        other1Val = eval(instr[1])
        other2Val = eval(instr[2])
        if not other1Val is None and not other2Val is None:
            calculated[k] = (
                int((other1Val[0] + other2Val[0]) / 2),
                int((other1Val[1] + other2Val[1]) / 2),
            )
        else:
            assert False, f"Cannot evaluate between instruction for key {k}"

    return calculated.get(k)


print("part 1:", eval("SHOVEL"))

# %%
