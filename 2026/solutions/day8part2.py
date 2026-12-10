with open("2026/files/day8input.txt") as file:
    fileLines = file.readlines()

seed = fileLines[0].strip().split()[-1]
passStart = int(fileLines[1].strip().split()[-1]) + 100000000000000
passLength = int(fileLines[2].strip().split()[-1])

# sum of n numbers = n(n+1)/2 => length after n iterations is len(seed) + n(n+1)/2
# how many iterations (how many n) are needed to reach the index of the start of the password?
# can figure that out with simple while loop
# The letters being added in round n are coming from index n - 1
# So to get the index of the letters in the real string we have to find the index in that section
# We do that with abs(index - n(n+1)/2 + len(seed) - 1) = indexinn
# Abs as by definition n(n+1)/2 is greater than index
# So to get real index we do n - 1 + indexinn
# Repeat until we get a reasonable index

# Seems to break once you get really low? idk so I made it just go down to 1000 and it works idk
def getNindex(index, seedlen):
    n = 1
    while index > (seedlen + ((n * (n+1)) / 2)):
        n += 1
    return n

def findReasonableIndex(index, seedlen):
    n = getNindex(index, seedlen)
    newIndex = n - 1 + abs(index - (n * (n+1)/2 + seedlen - 1))
    if newIndex >= 1000: return findReasonableIndex(newIndex, seedlen)
    return newIndex

indices = [int(findReasonableIndex(passStart + i - 1, len(seed))) for i in range(16)]

count = 0
while len(seed) < 1000:
    substring = seed[count:count + count + 1]
    seed += substring[::-1]
    count += 1

print("".join(seed[i] for i in indices))