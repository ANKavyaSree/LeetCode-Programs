from collections import defaultdict

def validArrangement(pairs):
    graph = defaultdict(list)
    indegree = defaultdict(int)
    outdegree = defaultdict(int)

    # Build the directed graph
    for u, v in pairs:
        graph[u].append(v)
        outdegree[u] += 1
        indegree[v] += 1

    # Find the starting node of the Eulerian path
    start = pairs[0][0]
    for node in outdegree:
        if outdegree[node] - indegree[node] == 1:
            start = node
            break

    # Hierholzer's algorithm (iterative)
    stack = [start]
    path = []

    while stack:
        node = stack[-1]

        if graph[node]:
            next_node = graph[node].pop()
            stack.append(next_node)
        else:
            path.append(stack.pop())

    path.reverse()

    # Convert the node path into pairs
    answer = []
    for i in range(len(path) - 1):
        answer.append([path[i], path[i + 1]])

    return answer


# User input
n = int(input("Enter number of pairs: "))
pairs = []

print("Enter each pair (start end):")
for _ in range(n):
    u, v = map(int, input().split())
    pairs.append([u, v])

result = validArrangement(pairs)

print("Valid arrangement:")
print(result)
