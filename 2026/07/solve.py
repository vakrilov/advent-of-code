# %%
import math
import os
from collections import defaultdict

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]


vals = defaultdict(lambda: (0, 0))
instructions = dict()

for line in lines:
    parts = line.split(" ")
    name = parts[0]
    if "is at" in line:
        coords = tuple(int(x) for x in parts[3].split(","))
        instructions[name] = ("at", coords)

    if " from " in line:
        other = parts[4]
        coords = tuple(int(x) for x in parts[2].split(","))
        instructions[name] = ("from", other, coords)

    if " between " in line:
        instructions[name] = ("between", parts[3], parts[5])


# %%
precalc = dict()


def eval(k):
    if k in precalc:
        return precalc[k]

    if not k in instructions:
        precalc[k] = None
        return precalc[k]

    instr = instructions[k]

    if instr[0] == "at":
        precalc[k] = instr[1]
    elif instr[0] == "from":
        otherVal = eval(instr[1])
        if not otherVal is None:
            precalc[k] = (otherVal[0] + instr[2][0], otherVal[1] + instr[2][1])
    elif instr[0] == "between":
        other1Val = eval(instr[1])
        other2Val = eval(instr[2])
        if not other1Val is None and not other2Val is None:
            precalc[k] = (
                int((other1Val[0] + other2Val[0]) / 2),
                int((other1Val[1] + other2Val[1]) / 2),
            )
    if not k in precalc:
        precalc[k] = None

    return precalc[k]


print("part 1:", eval("SHOVEL"))

# %%
