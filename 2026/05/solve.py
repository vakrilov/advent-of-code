# %%
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

commands = []


def executeReplace(num, fr, to):
    return int(str(num).replace(str(fr), str(to)))


def executeOct(num):
    return int(oct(num)[2:])  # '10'


def createAdd(value):
    return lambda num: num * 10 + value


def createMul(value):
    return lambda num: num * value


def createDiv(value):
    return lambda num: num // value


def createReplace(fr, to):
    return lambda num: int(str(num).replace(fr, to))


for btnStr in lines[0].split(" "):
    btnStr = btnStr[1:-1]

    if len(btnStr) == 1:
        commands.append(createAdd(int(btnStr)))

    if btnStr[0] == "*":
        commands.append(createMul(int(btnStr[1])))

    if btnStr[0] == "/":
        commands.append(createDiv(int(btnStr[1])))

    if btnStr[1:3] == "->":
        commands.append(createReplace(btnStr[0], btnStr[3]))

    if btnStr == "oct":
        commands.append(executeOct)

    if btnStr == "bksp":
        commands.append(lambda num: num // 10)

# %%

results = set()


def traverse(num, depth):
    if depth >= 3:
        return

    for cmd in commands:
        res = cmd(num)
        results.add(res)
        traverse(res, depth + 1)


traverse(0, 0)
print("part1:", sum(results))


# %%

visited = set()
queue = [0]

while len(queue) > 0:
    num = queue.pop()
    for cmd in commands:
        res = cmd(num)
        if res < 10000 and not res in visited:
            visited.add(res)
            queue.append(res)

print("part2:", sum(visited))

# %%
