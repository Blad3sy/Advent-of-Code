with open("2026/files/day4input.txt") as file:
    fileLines = file.readlines()

fileLines = [line.strip() for line in fileLines]

barcode = ""
for line in fileLines: barcode += line

def buildPattern(length, string):
    pattern = ["?" for i in range(length)]
    slices = [string[x:x+length] for x in range(0, len(string), length)]
    for slice in slices:
        sliceList = list(slice)
        for i in range(len(sliceList)):
            if sliceList[i] != "?":
                if pattern[i] == "?": pattern[i] = sliceList[i]
                elif pattern[i] != sliceList[i]: return []

    return pattern

for i in range(1, len(barcode)):
    pattern = "".join(buildPattern(i, barcode))
    if pattern != "": break

print(len(pattern))