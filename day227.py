from collections import defaultdict

def matchReplacement(s, sub, mappings):
    n = len(s)
    m = len(sub)

    mapping = defaultdict(set)

    for old, new in mappings:
        mapping[old].add(new)

    for i in range(n - m + 1):
        for j in range(m):
            if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                break

            if j == m - 1:
                return True

    return False


# User input
s = input("Enter string s: ")
sub = input("Enter substring sub: ")

k = int(input("Enter number of mappings: "))

mappings = []
print("Enter each mapping as two characters separated by space:")
for _ in range(k):
    old, new = input().split()
    mappings.append([old, new])

result = matchReplacement(s, sub, mappings)
print(result)
