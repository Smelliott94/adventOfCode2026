# https://adventofcode.com/2026/day/3


# count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
# e.g. this is two squares
# #..#
# .##.
# .##.
# #..#


example_map = '#..#\n.##.\n.##.\n#..#'
example_map = example_map.splitlines()

with open('3_input.txt') as f:
    grid = f.read().splitlines()


# assert i've not messed up the input somehow
for i, row in enumerate(grid):
    assert len(row) == len(grid)

for i, row in enumerate(example_map):
    assert len(row) == len(example_map)

# Part 1
# binary stuff
print(example_map)
example = [int(row.replace('#','1').replace('.', '0'),2) for row in example_map]
print(example)
for i in example:
    print(f"{i:04b}")

# [9, 6, 6, 9]
# 1001
# 0110
# 0110
# 1001

# AND rows to see where corners line up vertically
# 1001
# 1001
#=1001
# shift right by how many indices the rows are apart
# 0001
# AND again to see how many corners still line up
# 0001 = 1 square exists between rows 0 and 3

squares = 0
for i, top in enumerate(example):
    for j in range(i+1, len(example)):
        print(f'comparing rows {i} and {j}')
        row_dist = j-i
        common = top & example[j]
        result = common & (common >> row_dist)
        print(f'{result:04b}')
        if result:
            print('hit!')
            squares += result.bit_count()

squares = 0
grid = [int(row.replace('#','1').replace('.', '0'),2) for row in grid]
for i, top in enumerate(grid):
    for j in range(i+1, len(grid)):
        row_dist = j-i
        common = top & grid[j]
        result = common & (common >> row_dist)
        if result:
            # print(f'hit comparing rows {i} and {j}')
            # print(f'{result:0140b}')
            squares += result.bit_count()

print(squares)
n = len(grid)
squares = 0
# Part 2
# Start at the top corner A. To reach the next corner B, move a columns
# right and b rows down. Turn that movement 90 degrees to reach C from A:
# move b columns left and a rows down. These two equal-length sides form
# a square. Follow both movements to reach the opposite corner D.
#
# Relative to A, the four corners are:
#       columns    rows
#   A      0         0
#   B     +a        +b
#   C     -b        +a
#   D     a-b       a+b
#
# Try every a > 0 and b >= 0. When b is zero, the square is grid-aligned;
# otherwise it is tilted. Each square is counted once using its top corner
# (the top-left corner when b is zero). D is a+b rows below A, so the y loop
# stops before D would fall outside the grid.
#
# As in part one, shift the rows so all four corner bits line up with A.
# B is a columns to the right, so shift its row left by a.
# C is b columns to the left, so shift its row right by b.
# D is a-b columns to the right, so shift left by a-b, or right if b > a.
# The left/right shift directions match the map because its leftmost column
# is stored in the highest bit.
#
# After the shifts, a bit survives A & B & C & D only if all four corners
# have trees. bit_count() counts those squares across the whole row at once.
for a in range(1, n):
    for b in range(n - a):
        for y in range(n - a - b):
            A = grid[y]
            B = grid[y + b] << a
            C = grid[y + a] >> b
            D = grid[y + a + b]

            if a >= b:
                D <<= a - b
            else:
                D >>= b - a

            squares += (A & B & C & D).bit_count()

print(squares)
