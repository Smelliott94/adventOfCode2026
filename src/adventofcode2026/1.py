from math import prod
# https://adventofcode.com/2026/day/1
# can speed up with nlarget/nsmallest heap instead of sorting but don't need to


example_input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


n = 3


def common(item_ids, n: int, reverse: bool):
    counts: dict[int, int] = {}
    for i in item_ids:
        counts[i] = counts.get(i, 0) + 1
    return sorted(counts, key=counts.get, reverse=reverse)[:n]


print(f"{n} MOST COMMON")
ans = common(example_input, n, True)
print(prod(ans))


with open("1_input.txt", mode="r") as f:
    item_ids = [int(i) for i in f.readlines()]

ans = common(item_ids, n, True)
print(prod(ans))

print(f"\n{n} LEAST COMMON")

ans = common(example_input, n, False)
print(prod(ans))

ans = common(item_ids, n, False)
print(prod(ans))
