grid = []

with open('Day4/input.txt') as file:
    for line in file:
        grid.append(line.strip())


rows = len(grid)
cols = len(grid[0])

def countAdjacent(r,c):
    count = 0
    _dirs = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))

    for dr, dc in _dirs:
        tr = r + dr
        tc = c + dc

        if 0 <= tr < rows and 0 <= tc < cols:
            if grid[tr][tc] == "@":
                count += 1

    return count

accessible = 0

for r in range(rows):
    for c in range(cols):

        if grid[r][c] == "@" and countAdjacent(r, c) < 4:
            accessible += 1

print("Task 1: ", accessible)

