# %%
from operator import le
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

L = len(lines)
TO = 1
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

# %%
reversed_instructions = list(reversed(instructions))


def merge_ranges(ranges):
    if not ranges:
        return []
    ranges.sort()

    merged = [ranges[0]]
    for start, length in ranges[1:]:
        last_start, last_length = merged[-1]
        if start <= last_start + last_length:
            merged[-1] = (last_start, max(last_length, start + length - last_start))
        else:
            merged.append((start, length))
    return merged


current_ranges = [(2026, 1)]
for i, instr in enumerate(reversed_instructions):
    # print(f"[{i}] RANGE Processing instruction: {instr}", len(current_ranges))
    new_ranges = []

    for r_start, r_len in current_ranges:
        if instr[0] == "add":
            previous_r_start = r_start - instr[1]
        elif instr[0] == "sub":
            previous_r_start = instr[1] - (r_start + r_len - 1)

        if len(instr) > 2:
            threshold = instr[3]
            r_end = r_start + r_len - 1
            previous_r_end = previous_r_start + r_len - 1

            if instr[2] == "<":
                applied_bounds = (previous_r_start, min(previous_r_end, threshold - 1))
                skipped_bounds = (max(r_start, threshold), r_end)

            elif instr[2] == ">":
                applied_bounds = (max(previous_r_start, threshold + 1), previous_r_end)
                skipped_bounds = (r_start, min(r_end, threshold))

            for lo, hi in (applied_bounds, skipped_bounds):
                if lo <= hi:
                    new_ranges.append((lo, hi - lo + 1))
        else:
            new_ranges.append((previous_r_start, r_len))

    if len(instr) > 2:
        current_ranges = merge_ranges(new_ranges)
    else:
        current_ranges = new_ranges


print("part2:", sum(r_len for _, r_len in current_ranges))
