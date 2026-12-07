import z3

with open("2026/files/day7input.txt") as file:
    fileLines = file.readlines()

fileLines = [line.strip() for line in fileLines]

ats =  [line for line in fileLines if "at" in line]
froms = [line for line in fileLines if "from" in line]
betweens = [line for line in fileLines if "between" in line]

s = z3.Solver()
variables = {}

for atstr in ats:
    key = atstr.split(" ")[0]
    variables[f"{key}1"] = z3.Real(f"{key}1")
    variables[f"{key}2"] = z3.Real(f"{key}2")

    pos = tuple(int(coord) for coord in atstr.split(" ")[-1].split(","))
    s.add(variables[f"{key}1"] == pos[0], variables[f"{key}2"] == pos[1])

def assignFromPos(string, solver):
    key = string.split(" ")[0]
    parentPoint = string.split(" ")[-1]
    vector = tuple(int(coord) for coord in string.split(" ")[2].split(","))

    if f"{key}1" not in variables.keys():
        variables[f"{key}1"] = z3.Real(f"{key}1")
        variables[f"{key}2"] = z3.Real(f"{key}2")

    if f"{parentPoint}1" not in variables.keys():
        variables[f"{parentPoint}1"] = z3.Real(f"{parentPoint}1")
        variables[f"{parentPoint}2"] = z3.Real(f"{parentPoint}2")

    solver.add(variables[f"{key}1"] == variables[f"{parentPoint}1"] + vector[0])
    solver.add(variables[f"{key}2"] == variables[f"{parentPoint}2"] + vector[1])

def assignBetweenPos(string, solver):
    key = string.split(" ")[0]
    parentPoint1 = string.split(" ")[-3]
    parentPoint2 = string.split(" ")[-1]

    if f"{key}1" not in variables.keys():
        variables[f"{key}1"] = z3.Real(f"{key}1")
        variables[f"{key}2"] = z3.Real(f"{key}2")

    if f"{parentPoint1}1" not in variables.keys():
        variables[f"{parentPoint1}1"] = z3.Real(f"{parentPoint1}1")
        variables[f"{parentPoint1}2"] = z3.Real(f"{parentPoint1}2")

    if f"{parentPoint2}1" not in variables.keys():
        variables[f"{parentPoint2}1"] = z3.Real(f"{parentPoint2}1")
        variables[f"{parentPoint2}2"] = z3.Real(f"{parentPoint2}2")

    solver.add(variables[f"{key}1"] == (variables[f"{parentPoint1}1"] + variables[f"{parentPoint2}1"]) / 2)
    solver.add(variables[f"{key}2"] == (variables[f"{parentPoint1}2"] + variables[f"{parentPoint2}2"]) / 2)

for fromstr in froms: assignFromPos(fromstr, s)
for betweenstr in betweens: assignBetweenPos(betweenstr, s)

# Only works if you use reals for some reason
s.check()
model = s.model()
print(str(model[variables["X1"]]) + "," + str(model[variables["X2"]]))