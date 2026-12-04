with open("../input.txt", "r") as fp:
    grid = fp.read().strip().splitlines()

maxR = len(grid)
maxC = len(grid[0])

def checkSquare(r,c,spacing):
    # Out of bounds
    if r + spacing >= maxR:
        return 0
    if c + spacing >= maxC:
        return 0
    # Check other corners
    if grid[r][c+spacing] == '.':
        return 0
    if grid[r+spacing][c] == '.':
        return 0
    if grid[r+spacing][c+spacing] == '.':
        return 0
    return 1



squares = 0
for r, row in enumerate(grid):
    for c, column in enumerate(row):
        # if square then check for squares till the end of row then check offsets
        if column == '#':
            for o, sub in enumerate(row[c:]):
                squares += checkSquare(r,c,o+1)

print(squares)
