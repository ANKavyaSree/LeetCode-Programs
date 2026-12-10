# day228 - LeetCode 2295: Replace Elements in an Array

class Solution:
    def arrayChange(self, nums, operations):
        pos = {}

        # Store each number and its index
        for i, num in enumerate(nums):
            pos[num] = i

        # Apply all replacement operations
        for old, new in operations:
            index = pos[old]
            nums[index] = new

            del pos[old]
            pos[new] = index

        return nums


# User input
if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    nums = list(map(int, input("Enter array elements: ").split()))

    m = int(input("Enter number of operations: "))
    operations = []

    print("Enter each operation as: old new")
    for _ in range(m):
        old, new = map(int, input().split())
        operations.append([old, new])

    solution = Solution()
    result = solution.arrayChange(nums, operations)

    print("Updated array:", *result)
