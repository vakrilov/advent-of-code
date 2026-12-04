# %%
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]


def canPrint(line, l):
    letters = {}

    for i, ch in enumerate(line):
        if ch == "?":
            continue

        pos = i % l
        if not pos in letters:
            letters[pos] = ch
        elif letters[pos] != ch:
            return False

    return True


def processLine(line):
    for l in range(1, len(line)):
        if canPrint(line, l):
            return l

    return len(line)


print("part 1:", sum(processLine(l) for l in lines))
print("part 2:", processLine("".join(lines)))
# %%
