# %%
import math

ADD = 100_000_000_000_000

seed = "rbpvndfg"
pass_start = 1626
pass_len = 16

pass_start += ADD

needed_steps = int(math.ceil(math.sqrt(2 * (pass_start + pass_len))) + 1)
needed_template_len = needed_steps * 2 + 1

# print("needed_steps:", needed_steps)
# print("needed_template_len:", needed_template_len)
step = 0
template = seed
while len(template) < needed_template_len:
    template = template + template[step : step * 2 + 1][::-1]
    step += 1

# print(len(template))
# print(template[0:100])

current_end = len(seed)
step = 0
while current_end + step + 1 <= pass_start:
    step += 1
    current_end += step


current_patch = template[step : step * 2 + 1][::-1]
# %%
from_index = pass_start - current_end - 1
to_index = from_index + pass_len
# print("current_end:", current_end)
# print("step:", step)
# print("from_index:", from_index)
# print("to_index:", to_index)
# print("current_patch length:", len(current_patch))
answer = current_patch[from_index:to_index]
# %
print("part 2:", answer)

# %%
