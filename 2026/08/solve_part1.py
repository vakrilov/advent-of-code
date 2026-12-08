# %%
seed = "rbpvndfg"
pass_start = 1626
pass_len = 16

# seed = "abcde"
# pass_start = 60
# pass_len = 8


step = 0
while len(seed) < pass_start + pass_len:
    seed = seed + seed[step : step * 2 + 1][::-1]
    step += 1

print("part1:", seed[pass_start - 1 : pass_start + pass_len - 1])
print(seed)
# %%
