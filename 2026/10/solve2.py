# %%
from inspect import stack
from math import prod
import os

# f = open(os.path.dirname(__file__) + "/sample.txt", "r", encoding="utf-8")
f = open(os.path.dirname(__file__) + "/input.txt", "r", encoding="utf-8")

lines = [l.removesuffix("\n") for l in f.readlines()]


regions = []
region = []
for l in lines:
    if l == "":
        regions.append(region)
        region = []
    else:
        region.append(l)
regions.append(region)

# %%


def is_valid(region, row, col):
    return (
        0 <= row < len(region) and 0 <= col < len(region[0]) and region[row][col] != "#"
    )


def are_all_at_targets(region, robots):
    return all(region[r][c] == "S" for r, c in robots)


def single_bfs(region, row, col):
    queue = [(row, col, 0)]
    is_in_queue = set()
    is_in_queue.add((row, col))

    while queue:
        r, c, d = queue.pop(0)
        if not is_valid(region, r, c):
            continue
        if region[r][c] == "S":
            return d
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in is_in_queue and is_valid(region, nr, nc):
                queue.append((nr, nc, d + 1))
                is_in_queue.add((nr, nc))


def greedy_evaluate(robots, bfs_cache):
    return tuple(bfs_cache[(r, c)] for r, c in robots)


def total_evaluation(robots, bfs_cache):
    return sum(bfs_cache[(r, c)] for r, c in robots)


def get_bfs_cache(region):
    bfs_cache = {}
    for row, line in enumerate(region):
        for col, c in enumerate(line):
            if c != "#":
                bfs_cache[(row, col)] = single_bfs(region, row, col)
    return bfs_cache


TOTAL_DISTANCE_BOUND = 25  # this works :shrug:


def simultaneous_bfs(region, robots):

    bfs_cache = get_bfs_cache(region)

    is_in_queue = set()
    tuple_robots = tuple(((r, c) for r, c in robots))
    is_in_queue.add(tuple_robots)
    queue = [tuple_robots]
    depth_queue = [0]
    # eval_queue = [greedy_evaluate(robots, bfs_cache)]
    # total_eval_queue = [total_evaluation(robots, bfs_cache)]

    max_depth = 0

    min_total_eval = float("inf")
    while queue:
        robots_positions = queue.pop(0)
        depth = depth_queue.pop(0)
        # eval = eval_queue.pop(0)
        total_eval = total_evaluation(robots_positions, bfs_cache)
        if total_eval < min_total_eval:
            min_total_eval = total_eval
        # print("depth:", depth, "in_queue length:", len(is_in_queue))

        # if depth > max_depth:
        #     print(
        #         "new max depth:",
        #         depth,
        #         "visited:",
        #         len(is_in_queue),
        #         "queue length:",
        #         len(queue),
        #     )
        #     max_depth = depth

        if are_all_at_targets(region, robots_positions):
            return depth

        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            new_positions = []
            for r, c in robots_positions:
                row, col = r + dr, c + dc
                if is_valid(region, row, col):
                    new_positions.append((row, col))
                else:
                    new_positions.append((r, c))

            new_positions = tuple(new_positions)
            if new_positions in is_in_queue:
                # print("already in queue:", new_position)
                continue

            # new_eval = greedy_evaluate(new_positions, bfs_cache)
            new_total_eval = total_evaluation(new_positions, bfs_cache)

            if new_total_eval > min_total_eval + TOTAL_DISTANCE_BOUND:
                continue

            # if all(n > e for n, e in zip(new_eval, eval)):
            #     continue

            is_in_queue.add(new_positions)
            queue.append(new_positions)
            depth_queue.append(depth + 1)
            # eval_queue.append(new_eval)
            # total_eval_queue.append(new_total_eval)


def process_region(region):
    robots = []
    for row, line in enumerate(region):
        for col, c in enumerate(line):
            if c == "@":
                robots.append((row, col))
    print("region:\n", "\n".join(region))
    # print("robots:", robots)
    region_result = simultaneous_bfs(region, robots)
    print("region result:", region_result)
    return region_result


# for region in regions:
#     process_region(region)
# process_region(regions[1])

print("part 2", prod((process_region(region) for region in regions)))
# L = len(lines)
# board = [[int(c) for c in l] for l in lines]

# %%
