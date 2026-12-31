# Day 249 - LeetCode 1791: Find Center of Star Graph

class Solution:
    def findCenter(self, edges):
        a, b = edges[0]
        c, d = edges[1]

        if a == c or a == d:
            return a
        return b


# User input
m = int(input("Enter number of edges: "))

edges = []
print("Enter each edge as two integers (u v):")
for _ in range(m):
    u, v = map(int, input().split())
    edges.append([u, v])

solution = Solution()
print("Center of the star graph:", solution.findCenter(edges))
