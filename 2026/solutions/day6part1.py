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
edges = []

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
        
        edges.append([nodeid, connection])
        edges.append([connection, nodeid])

INF = 100000000000000000
# https://en.wikipedia.org/wiki/Floyd-Warshall_algorithm 
def floydWarshall(nodes, edges):
    distances = {nodes[node].id: {nodes[node].id: INF for node in nodes.keys()} for node in nodes.keys()}
    for edge in edges:
        # Unweighted edges
        distances[edge[0]][edge[1]] = 1
    for node in nodes.keys():
        distances[node][node] = 0

    keys = list(distances.keys())
    for k in range(len(keys)):
        print(k + 1, "/", len(keys))
        for i in range(len(keys)):
            for j in range(len(keys)):
                if distances[keys[i]][keys[j]] > distances[keys[i]][keys[k]] + distances[keys[k]][keys[j]]:
                    distances[keys[i]][keys[j]] = distances[keys[i]][keys[k]] + distances[keys[k]][keys[j]]
    return distances

def minEccentricity(distances):
    minMax = INF
    minMaxid = None
    keys = list(distances.keys())
    for i in range(len(keys)):
        if max(distances[keys[i]].values()) < minMax:
            minMax = max(distances[keys[i]].values())
            minMaxid = keys[i]

    print(minMaxid)

minEccentricity(floydWarshall(nodes, edges))