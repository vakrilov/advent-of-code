# %%
from operator import le
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

print(len(lines))

L = len(lines)

instructions = []

for line in lines:
    parts = line.split()
    instr = []
    if line.startswith("acc = acc"):
        instr.append("add")
        instr.append(int(parts[4]))
    else:
        instr.append("sub")
        instr.append(int(parts[2]))

    if len(parts) > 7:
        instr.append(parts[7])
        instr.append(int(parts[8]))

    instructions.append(instr)

for instr in instructions:
    print(instr)

# %%


current_value = 2026

for instr in instructions:
    if len(instr) > 2:
        if instr[2] == ">" and current_value <= instr[3]:
            continue
        elif instr[2] == "<" and current_value >= instr[3]:
            continue

    if instr[0] == "add":
        current_value += instr[1]
    elif instr[0] == "sub":
        current_value = instr[1] - current_value

print("part1:", current_value)

# %%
