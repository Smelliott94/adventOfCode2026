example_tests = {'roygbv': 11, 'vbgyor': 30, 'vvvvvv': 35}
program = 'vygyrrvgvggvyogooyvgrygvygyyyygvyyvgogyyrgvrggoyyvgvgvrovvygoyrygroggyvgvoyyorggoygovgygvgygvyrvyrryyvyvgyyorvvyyvrygvvvvyggvggygvovygogyvyvovyoyggvrvgvvggyogvvooyryyggyvyygrgygvgvgryyyyvvvyogrvyyoggyyvvovrvygrvyvgrgrvvovvygrrvogrgggryyvggvyggogyoryvgyyvovvggyvgvyoogygroyvvggyoyvgvoogvgyyygrgyvvrrgoovgyggogryryvgygvyrgvorygyyogggovyyyyvyvgyvgyvygoovgvooryroyygvvvvovgoyyygvyrovrvggovvgooyygovyovgyrgyyvygyovoygvyvggoyrygrygoryrvryvvyrryoygggovvyyvgogyyyovvygvygggyoyyvvryyvyggvrygyvgoyygvvgogvvooyvyyygyvvvvoovvvgrvgvgyvgvygvyyvvvgoyyoygovgvrgygggroygyoooyvrggvoyggyvrvvyryyoyygvyvgroyvyvoyovrvvvvvyygyvvrvyygrvvryvrovvoyoyyooyygggvvrrgygvvvygyoyyyyovggyvyyyvvvryogyygyvggvgoyrggyyyoorvygyvgogyrggggggyroogvgygvgggyyyyrovoygovrrrggggyyvvrvgygyyvvvvvyoggryrogyvrgvygrggrryyrvvogvgggyvvygoryygogovgyyyooyvvyggyrgryogvoyvryggovvvrrrgyggvrrgryyoryvgryoyyvyvvoovygvrgvooygyvyyryvgvvyrvvyygrrrygoryrvgvorvroyrvygggyygyvyyyrygyrvgyoyyyvgvyyvyvgryygvoggyyrygyoryroyyygvgyggovyyvgvvyvygvroyyygggvgvrygrrvrgyogyogvygroyvgy'

set_cycle = 'roygbv'

def distance(start: str, target: str, cycle=set_cycle):
    if start == target:
        return len(cycle)
    count = 0
    offset = 0
    waypoint = cycle[0]
    while waypoint != start:
        offset += 1
        waypoint = cycle[offset]
    for waypoint in cycle:
        if waypoint != target:
            count += 1
        else:
            distance_bi = count - offset
            if distance_bi > 0:
                return distance_bi
            return  distance_bi + len(cycle)

def count_steps(program: list | str, cycle=set_cycle):

    total = 0
    for i in range(len(program)):
        if i == 0:
            start = cycle[i]
        else:
            start = program[i-1]

        total += distance(start, program[i])

    return total

for k, v in example_tests.items():
    ans = count_steps(k)
    assert ans == v

print(count_steps(program))

def build_order(cycle=set_cycle):
    '''First in cycle always farthest then best is the rest of the cycle reversed'''
    cycle_list  = list(reversed(cycle))
    cycle_list.pop()
    return {
        cycle[0]:0,
        **{w: i+1 for i, w in enumerate(cycle_list)}
    }


order = build_order()
print(build_order())

p = 'vrvbvg'

print(sorted(p, key=lambda c: order[c]))



sorted_program = sorted(program, key=lambda c: order[c])
print(count_steps(sorted_program))