with open("2026/files/day3input.txt") as file:
    fileLines = file.readlines()

grid = [list(line.strip()) for line in fileLines]
treeLocations = []
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == "#":
            treeLocations.append((i, j))

gridHeight = len(grid)
gridWidth = len(grid[0])

def checkSquare(coords):
    length = 1
    coordsSet = ()
    total = 0

    while True:
        found = True
        coordsSet = [coords,
                     (coords[0], coords[1] + length), 
                     (coords[0] + length, coords[1] + length),
                     (coords[0] + length, coords[1])]

        for i in range(4):
            if (coordsSet[i][0] >= gridHeight or coordsSet[i][1] >= gridWidth): 
                return total

            if (grid[coordsSet[i][0]][coordsSet[i][1]]) != "#": 
                found = False
                break
                
        if found: 
            total += 1

        length += 1

total = 0
for tree in treeLocations:
    total += checkSquare(tree)
print(total)