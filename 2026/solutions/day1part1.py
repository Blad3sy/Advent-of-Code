with open("2026/files/day1input.txt") as file:
    fileLines = file.readlines()

fileLines = [int(line.strip()) for line in fileLines]

freq = {}
for line in fileLines:
    if line not in freq.keys():
        freq[line] = 1
    else:
        freq[line] += 1

freq = dict(sorted(freq.items(), key = lambda item: item[1]))
keys = list(freq.keys())

print(keys[-1] * keys[-2] * keys[-3])