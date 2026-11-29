# day217 - Process Restricted Friend Requests (LeetCode 2076)

n = int(input("Enter number of people: "))

r = int(input("Enter number of restrictions: "))
restrictions = []
print("Enter restriction pairs:")
for _ in range(r):
    restrictions.append(list(map(int, input().split())))

q = int(input("Enter number of friend requests: "))
requests = []
print("Enter request pairs:")
for _ in range(q):
    requests.append(list(map(int, input().split())))

parent = list(range(n))

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

result = []

for u, v in requests:
    pu = find(u)
    pv = find(v)

    if pu == pv:
        result.append(True)
        continue

    valid = True
    for x, y in restrictions:
        px = find(x)
        py = find(y)

        if (px == pu and py == pv) or (px == pv and py == pu):
            valid = False
            break

    if valid:
        parent[pu] = pv
        result.append(True)
    else:
        result.append(False)

print("Result:", result)
