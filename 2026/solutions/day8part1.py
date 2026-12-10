with open("2026/files/day8input.txt") as file:
    fileLines = file.readlines()

seed = fileLines[0].strip().split()[-1]
passStart = int(fileLines[1].strip().split()[-1])
passLength = int(fileLines[2].strip().split()[-1])
seedFinalLength = passStart + passLength

count = 0
while len(seed) < seedFinalLength:
    substring = seed[count:count + count + 1]
    seed += substring[::-1]
    count += 1

print(seed[passStart - 1:passStart + passLength - 1])