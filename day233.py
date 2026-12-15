from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m = len(land)
        n = len(land[0])

        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    r2 = i
                    c2 = j

                    # Find the bottom row of this farmland rectangle.
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    # Find the rightmost column of this farmland rectangle.
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    result.append([i, j, r2, c2])

                    # Mark this rectangle as visited.
                    for r in range(i, r2 + 1):
                        for c in range(j, c2 + 1):
                            land[r][c] = 0

        return result


if __name__ == "__main__":
    # Input format:
    # First line: m n
    # Next m lines: n space-separated values (0 or 1)
    m, n = map(int, input().split())

    land = []
    for _ in range(m):
        row = list(map(int, input().split()))
        land.append(row)

    solution = Solution()
    answer = solution.findFarmland(land)

    print(answer)
