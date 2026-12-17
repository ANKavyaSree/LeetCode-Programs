from typing import List
import ast


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]
        m = len(diff)

        left = [1] * m
        right = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(2, max(left) + 1))

        # Replace an interior element.
        for i in range(m - 1):
            total = diff[i] + diff[i + 1]

            if total % 2 == 0:
                d = total // 2
                l = 0
                r = 0

                if i > 0 and diff[i - 1] == d:
                    l = left[i - 1]

                if i + 2 < m and diff[i + 2] == d:
                    r = right[i + 2]

                ans = max(ans, l + r + 3)

        # Extend an arithmetic run by replacing one adjacent element.
        for i in range(m - 1):
            if diff[i] != diff[i + 1]:
                ans = max(ans, left[i] + 2)
                ans = max(ans, right[i + 1] + 2)

        return min(ans, n)


if __name__ == "__main__":
    # Enter the array in Python list format, for example:
    # [9, 7, 5, 10, 1]
    nums = ast.literal_eval(input("Enter nums: "))

    solution = Solution()
    print("Maximum arithmetic subarray length:", solution.longestArithmetic(nums))
