from math import sqrt

class Node:
    def __init__(self, id):
        self.id = id
        self.edges = []

    def addEdge(self, node):
        self.edges.append(node)

with open("2026/files/day6input.txt") as file:
    fileLines = file.readlines()

fileLines = [line.strip() for line in fileLines]
nodes = {int(line[:line.index("-")]): Node(int(line[:line.index("-")])) for line in fileLines}

for line in fileLines:
    nodeid, nodeconnections = line.split("-")
    nodeid = int(nodeid)
    nodeconnections = [int(id) for id in nodeconnections.split(",")]

    for connection in nodeconnections:
        if connection not in nodes.keys():
            nodes[connection] = Node(connection)
        if nodes[connection] not in nodes[nodeid].edges:
            nodes[nodeid].addEdge(nodes[connection])
            nodes[connection].addEdge(nodes[nodeid])

def getEdgecount(nodes):
    edgecount = {}
    for node in nodes.values():
        edgecount[node.id] = len(node.edges)
    return edgecount

# Side length of a square with N equally spaced points inside it is N^(1/2). Just to be sure I tested this and it works on both example input and real
nodemap = [[0 for i in range(int(sqrt(len(nodes))))] for j in range(int(sqrt(len(nodes))))]

def fillOuterRing(currentNode, xincrement, yincrement, pos):
    global visitedNodes

    visitedNodes.append(currentNode)

    newPos = (pos[0] + yincrement, pos[1] + xincrement)
    for node in nodes[currentNode].edges:
        if node.id not in visitedNodes:
            if node.id in corners:
                nodemap[newPos[0]][newPos[1]] = node.id

                temp = yincrement
                yincrement = xincrement
                xincrement = -1 * temp

                fillOuterRing(node.id, xincrement, yincrement, newPos)
                break
            elif node.id in outers:
                nodemap[newPos[0]][newPos[1]] = node.id
                fillOuterRing(node.id, xincrement, yincrement, newPos)
                break
    return

def printnodemap():
    for i in range(len(nodemap)):
        for j in range(len(nodemap[i])):
            numprint = str(nodemap[i][j])
            while len(numprint) < 4: numprint = " " + numprint
            print(numprint, end = " ")
        print()
    print()

edgecount = getEdgecount(nodes)
corners = [nodeid for nodeid in nodes.keys() if edgecount[nodeid] == 2]
outers = [nodeid for nodeid in nodes.keys() if edgecount[nodeid] == 3]

visitedNodes = [corners[0]]
nodemap[0][0] = corners[0]

fillOuterRing(corners[0], 1, 0, (0, 0))
for nodeid in nodes.keys(): nodes[nodeid].edges = [conn for conn in nodes[nodeid].edges if conn.id not in visitedNodes]

for i in range(len(nodemap) - 2):
    parentNodes = nodemap[i][1:-1]
    for j in range(len(parentNodes)):
        nodemap[i+1][j+1] = nodes[parentNodes[j]].edges[0].id
        visitedNodes.append(nodes[parentNodes[j]].edges[0].id)
    for nodeid in nodes.keys(): nodes[nodeid].edges = [conn for conn in nodes[nodeid].edges if conn.id not in visitedNodes]

def get2dIndex(id):
    for i in range(len(nodemap)):
        for j in range(len(nodemap[i])):
            if nodemap[i][j] == id: return (i, j)

def coordDifference(coord1, coord2):
    return (coord1[0] - coord2[0], coord1[1] - coord2[1])

def checkCorrectOrientation():
    realid1coords = get2dIndex(1)
    realid2coords = get2dIndex(2)
    realid3coords = get2dIndex(3)

    if coordDifference(realid2coords, realid1coords) == coordDifference(ID2COORDS, ID1COORDS) and coordDifference(realid3coords, realid1coords) == coordDifference(ID3COORDS, ID1COORDS):
        return True
    return False

def getCorrectRotation():
    global nodemap
    for i in range(4):
        nodemap = list(zip(*nodemap[::-1]))
        if checkCorrectOrientation(): return
    
    nodemap = list(reversed(nodemap))

    for i in range(4):
        nodemap = list(zip(*nodemap[::-1]))
        if checkCorrectOrientation(): return

# Constants from puzzle input
ID1COORDS = (47, 30)
ID2COORDS = (29, 59)
ID3COORDS = (56, 35)

getCorrectRotation()
id2026coords = get2dIndex(2026)
offset = coordDifference(ID1COORDS, get2dIndex(1))
print(id2026coords[0] + offset[0], id2026coords[1] + offset[1])