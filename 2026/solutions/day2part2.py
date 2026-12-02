with open("2026/files/day2input.txt") as file:
    fileLines = file.readlines()

colourIndex = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
def getDistance(startColour: str, endColour: str) -> int:
    startingIndex = colourIndex[startColour]
    endingIndex = colourIndex[endColour]

    if startingIndex < endingIndex: return endingIndex - startingIndex
    if startingIndex >= endingIndex: return 6 + endingIndex - startingIndex

def getFurthest(colour: str, colourBank: dict) -> str:
    colours = list(colourBank.keys())

    for i in range(6):
        if colourBank[colour] > 0:
            colourBank[colour] -= 1
            return colour
        colour = colours[colours.index(colour) - 1]
    
    return "END"

program = [i for i in fileLines[0].strip()]
colour = "r"

colourBank = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
for char in program:
    colourBank[char] += 1

newprogram = []
colour = "r"

while True:
    colour = getFurthest(colour, colourBank)
    if colour == "END": break
    newprogram.append(colour)

colour = "r"
total = 0

for i in range(len(newprogram)):
    total += getDistance(colour, newprogram[i])
    colour = newprogram[i]

print(total)