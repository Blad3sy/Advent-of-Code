with open("2026/files/day2input.txt") as file:
    fileLines = file.readlines()

colourIndex = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
def getDistance(startColour: str, endColour: str) -> int:
    startingIndex = colourIndex[startColour]
    endingIndex = colourIndex[endColour]

    if startingIndex < endingIndex: return endingIndex - startingIndex
    if startingIndex >= endingIndex: return 6 + endingIndex - startingIndex

program = [i for i in fileLines[0].strip()]
colour = "r"
total = 0

for i in range(len(program)):
    total += getDistance(colour, program[i])
    colour = program[i]

print(total)