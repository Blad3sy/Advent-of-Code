with open("2026/files/day7input.txt") as file:
    fileLines = file.readlines()

def vectorAdd(position, vector):
    return (position[0] + vector[0], position[1] + vector[1])

def between(position1, position2):
    return (int((position1[0] + position2[0]) / 2), int((position1[1] + position2[1]) / 2))

fileLines = [line.strip() for line in fileLines]
positions = {line.split(" ")[0]: None for line in fileLines}

ats =  [line for line in fileLines if "at" in line]
froms = [line for line in fileLines if "from" in line]
betweens = [line for line in fileLines if "between" in line]

for atstr in ats:
    key = atstr.split(" ")[0]
    pos = tuple(int(coord) for coord in atstr.split(" ")[-1].split(","))
    positions[key] = pos

def getFromPos(string):
    key = string.split(" ")[0]
    parentPoint = string.split(" ")[-1]
    vector = tuple(int(coord) for coord in string.split(" ")[2].split(","))

    if parentPoint not in positions.keys():
        positions[parentPoint] = None
        return key, None
    
    if positions[parentPoint] == None: return key, None
    return key, vectorAdd(positions[parentPoint], vector)

def getBetweenPos(string):
    key = string.split(" ")[0]
    parentPoint1 = string.split(" ")[-3]
    parentPoint2 = string.split(" ")[-1]

    if parentPoint1 not in positions.keys():
        positions[parentPoint1] = None
        return key, None
    if parentPoint2 not in positions.keys():
        positions[parentPoint2] = None
        return key, None  

    if positions[parentPoint1] == None or positions[parentPoint2] == None: return key, None
    return key, between(positions[parentPoint1], positions[parentPoint2])

while None in positions.values():
    for fromstr in froms:
        key, pos = getFromPos(fromstr)
        positions[key] = pos

    for betweenstr in betweens:
        key, pos = getBetweenPos(betweenstr)
        positions[key] = pos

    if positions["SHOVEL"] != None:
        print(positions["SHOVEL"])
        break