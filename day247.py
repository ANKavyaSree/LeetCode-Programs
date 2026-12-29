from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n

        # Store prerequisites for each node as a bitmask
        for u, v in edges:
            prereq[v] |= (1 << u)

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        # Bitmask DP
        for mask in range(size):
            if dp[mask] == -1:
                continue

            position = mask.bit_count() + 1

            for node in range(n):
                bit = 1 << node

                # Skip nodes that are already processed
                if mask & bit:
                    continue

                # A node can be processed when all prerequisites are done
                if (prereq[node] & mask) == prereq[node]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[node] * position
                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[size - 1]


# User input
n = int(input("Enter number of nodes: "))

m = int(input("Enter number of edges: "))
edges = []

print("Enter each edge as: u v")
for _ in range(m):
    u, v = map(int, input().split())
    edges.append([u, v])

print("Enter the scores of all nodes:")
score = list(map(int, input().split()))

if len(score) != n:
    raise ValueError("The number of scores must be equal to n.")

solution = Solution()
answer = solution.maxProfit(n, edges, score)

print("Maximum profit:", answer)
