# Day 250 - LeetCode 278: First Bad Version
# User-input Python 3 program

def isBadVersion(version):
    return version >= bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n

        while left < right:
            mid = left + (right - left) // 2

            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1

        return left


if __name__ == "__main__":
    n = int(input("Enter total number of versions: "))
    bad = int(input("Enter first bad version: "))

    if not (1 <= bad <= n):
        print("Invalid input: bad version must be between 1 and n.")
    else:
        solution = Solution()
        print("First bad version:", solution.firstBadVersion(n))
