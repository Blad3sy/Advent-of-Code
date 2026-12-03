import functools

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

def vectorApply(coord, vector):
    return (coord[0] + vector[0], coord[1] + vector[1])

def vectorRotate(vector):
    return (vector[1], vector[0] * -1)

@functools.cache
def generateVectorSet(vector):
    vectors = [vector]
    for i in range(2): vectors.append(vectorRotate(vectors[-1]))

    return vectors

def checkSquare(coord, vector):
    vectors = generateVectorSet(vector)

    coords = [coord]
    for i in range(3): coords.append(vectorApply(coords[-1], vectors[i]))

    for i in range(4):
        if (coords[i][0] < 0 or
            coords[i][0] >= gridHeight or 
            coords[i][1] < 0 or
            coords[i][1] >= gridWidth): 
            return 0

        if (grid[coords[i][0]][coords[i][1]]) != "#": 
            return 0
              
    return 1

vectors = []
for i in range(gridHeight):
    for j in range(gridWidth):
        vectors.append((i, j))
        if (i == 0 or j == 0) and (j, i) in vectors: vectors.remove((i, j))

total = 0
for i in range(len(treeLocations)):
    print(i + 1, "/", len(treeLocations)) 
    for vector in vectors:
        total += checkSquare(treeLocations[i], vector)
print(total)