# day220 - Smallest String With Swaps

def smallestStringWithSwaps(s, pairs):
    n = len(s)
    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        pa = find(a)
        pb = find(b)
        if pa != pb:
            parent[pa] = pb

    for a, b in pairs:
        union(a, b)

    groups = {}
    for i in range(n):
        root = find(i)
        groups.setdefault(root, []).append(i)

    result = list(s)
    for indices in groups.values():
        chars = sorted(s[i] for i in indices)
        for i, ch in zip(sorted(indices), chars):
            result[i] = ch

    return ''.join(result)


# User input
s = input().strip()
m = int(input())
pairs = []
for _ in range(m):
    a, b = map(int, input().split())
    pairs.append([a, b])

print(smallestStringWithSwaps(s, pairs))
