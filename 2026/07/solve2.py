# %%
from sympy import *
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
# f = open(os.path.dirname(__file__) + "/sample2.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]

keys = set()
instructions = []

for line in lines:
    parts = line.split(" ")
    name = parts[0]
    keys.add(name)
    if "is at" in line:
        coords = tuple(int(x) for x in parts[3].split(","))
        instructions.append(("eq", name, coords))

    if " from " in line:
        other = parts[4]
        coords = tuple(int(x) for x in parts[2].split(","))
        keys.add(other)
        instructions.append(("delta", name, other, coords))

    if " between " in line:
        keys.add(parts[3])
        keys.add(parts[5])
        instructions.append(("mid", name, parts[3], parts[5]))


# %%


def generate_equations(coord):
    equations = []
    for instr in instructions:
        if instr[0] == "eq":
            _, name, coords = instr
            equations.append(f"{name} = {coords[coord]}")
        elif instr[0] == "delta":
            _, name, other, coords = instr
            val = coords[coord]
            if val >= 0:
                equations.append(f"{name} = {other} + {val}")
            else:
                equations.append(f"{name} + { -val} = {other}")
        elif instr[0] == "mid":
            _, name, first, second = instr
            equations.append(f"2*{name} = {first} + {second}")
    return equations


x_equations = generate_equations(0)
y_equations = generate_equations(1)


def solve(equations):
    sympy_eqs = []
    local_syms = {key: Symbol(key) for key in keys}

    for eq in equations:
        lhs, rhs = eq.split("=")
        sympy_eqs.append(
            Eq(
                parse_expr(lhs, local_dict=local_syms),
                parse_expr(rhs, local_dict=local_syms),
            )
        )

    variables = sorted(set().union(*(e.free_symbols for e in sympy_eqs)), key=str)
    A, b = linear_eq_to_matrix(sympy_eqs, variables)
    solution = next(iter(linsolve((A, b), variables)))
    X = next(s for s in variables if str(s) == "X")
    result = solution[variables.index(X)]
    return result


print(f"part2: {solve(x_equations)},{solve(y_equations)}")
