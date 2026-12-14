from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count_one_direction(matrix):
            dp = [[0] * n for _ in range(m)]
            total = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if matrix[i][j] == 1:
                        dp[i][j] = 1

                        if i + 1 < m and 0 < j < n - 1:
                            dp[i][j] += min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )

                        total += dp[i][j] - 1

            return total

        normal_pyramids = count_one_direction(grid)
        inverse_pyramids = count_one_direction(grid[::-1])

        return normal_pyramids + inverse_pyramids


if __name__ == "__main__":
    # Input format:
    # First line: m n
    # Next m lines: n binary values separated by spaces
    #
    # Example:
    # 2 4
    # 0 1 1 0
    # 1 1 1 1

    m, n = map(int, input().split())
    grid = []

    for _ in range(m):
        row = list(map(int, input().split()))
        grid.append(row)

    solution = Solution()
    print(solution.countPyramids(grid))
