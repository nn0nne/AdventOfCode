import fileinput

grid = []

for line in fileinput.input():
    grid.append(str(line.rstrip()))

x = 0
y = 0

grid_len = len(grid)
col = grid_len
row = grid_len
sum = 0

for x in range(row):
    for y in range(col):
        for d in range(1, grid_len):
            if x + d < grid_len and y + d < grid_len:
                square = (
                    grid[x][y] + grid[x][d + y] + grid[x + d][y] + grid[x + d][d + y]
                )
                if square == "#" * 4:
                    sum += 1
print(sum)
