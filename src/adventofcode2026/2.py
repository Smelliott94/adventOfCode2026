# part 2 can be improved by just taking the count of each instruction rather than sorting
# the entire program O(n log n) > O(n)
# from collections import Counter

# counts = Counter(program)
# current = 'r'
# total = 0

# for color in 'rvbgyo':
#     count = counts[color]
#     if count:
#         total += distance(current, color) + 6 * (count - 1)
#         current = color

# print(total)

example_tests = {"roygbv": 11, "vbgyor": 30, "vvvvvv": 35}
program = "vygyrrvgvggvyogooyvgrygvygyyyygvyyvgogyyrgvrggoyyvgvgvrovvygoyrygroggyvgvoyyorggoygovgygvgygvyrvyrryyvyvgyyorvvyyvrygvvvvyggvggygvovygogyvyvovyoyggvrvgvvggyogvvooyryyggyvyygrgygvgvgryyyyvvvyogrvyyoggyyvvovrvygrvyvgrgrvvovvygrrvogrgggryyvggvyggogyoryvgyyvovvggyvgvyoogygroyvvggyoyvgvoogvgyyygrgyvvrrgoovgyggogryryvgygvyrgvorygyyogggovyyyyvyvgyvgyvygoovgvooryroyygvvvvovgoyyygvyrovrvggovvgooyygovyovgyrgyyvygyovoygvyvggoyrygrygoryrvryvvyrryoygggovvyyvgogyyyovvygvygggyoyyvvryyvyggvrygyvgoyygvvgogvvooyvyyygyvvvvoovvvgrvgvgyvgvygvyyvvvgoyyoygovgvrgygggroygyoooyvrggvoyggyvrvvyryyoyygvyvgroyvyvoyovrvvvvvyygyvvrvyygrvvryvrovvoyoyyooyygggvvrrgygvvvygyoyyyyovggyvyyyvvvryogyygyvggvgoyrggyyyoorvygyvgogyrggggggyroogvgygvgggyyyyrovoygovrrrggggyyvvrvgygyyvvvvvyoggryrogyvrgvygrggrryyrvvogvgggyvvygoryygogovgyyyooyvvyggyrgryogvoyvryggovvvrrrgyggvrrgryyoryvgryoyyvyvvoovygvrgvooygyvyyryvgvvyrvvyygrrrygoryrvgvorvroyrvygggyygyvyyyrygyrvgyoyyyvgvyyvyvgryygvoggyyrygyoryroyyygvgyggovyyvgvvyvygvroyyygggvgvrygrrvrgyogyogvygroyvgy"

set_cycle = "roygbv"


def distance(start: str, target: str, cycle=set_cycle):
    if start == target:
        return len(cycle)
    return (cycle.index(target) - cycle.index(start)) % len(cycle)


def count_steps(program: list | str, cycle=set_cycle):

    total = 0
    for i in range(len(program)):
        if i == 0:
            start = cycle[i]
        else:
            start = program[i - 1]

        total += distance(start, program[i])

    return total


for k, v in example_tests.items():
    ans = count_steps(k)
    assert ans == v

print(count_steps(program))


def build_order(cycle=set_cycle):
    """First in cycle always farthest then best is the rest of the cycle reversed"""
    cycle_list = list(reversed(cycle))
    cycle_list.pop()
    return {cycle[0]: 0, **{w: i + 1 for i, w in enumerate(cycle_list)}}


order = build_order()
print(build_order())

p = "vrvbvg"

print(sorted(p, key=lambda c: order[c]))


sorted_program = sorted(program, key=lambda c: order[c])
print(count_steps(sorted_program))
