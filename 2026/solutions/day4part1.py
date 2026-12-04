from itertools import product

with open("2026/files/day4input.txt") as file:
    fileLines = file.readlines()

fileLines = [line.strip() for line in fileLines]
maxLength = max([len(line) for line in fileLines])
print(maxLength)

def compareString(string1, string2):
    if len(string1) < len(string2): return False
    if len(string1) > len(string2): string1 = string1[:len(string2)]

    for i in range(len(string1)):
        if string2[i] == "?": continue
        if string1[i] != string2[i]: return False

    return True

def patternWorks(pattern, string):
    fullPattern = pattern * maxLength
    return compareString(fullPattern, string)

def generatePatterns(length):
    return list(set(list("".join(l) for l in product('roygbv', repeat = length))))

total = 0
count = 1

for line in fileLines:
    lineLength = len(line)
    patternFound = False

    print(count, "/", 4001)

    for i in range(lineLength):
        patterns = generatePatterns(i + 1)

        for pattern in patterns:
            if patternWorks(pattern, line):
                patternFound = True
                total += len(pattern)
                break

        if patternFound: break

    count += 1


print(total)