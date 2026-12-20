# Day 238 - LeetCode 2104: Sum of Subarray Ranges
# User-input Python program using a monotonic stack (O(n) time).

def sum_subarray_maximums(nums):
    n = len(nums)
    stack = []
    total = 0

    for i in range(n + 1):
        while stack and (i == n or nums[stack[-1]] < nums[i]):
            mid = stack.pop()
            left = mid - stack[-1] if stack else mid + 1
            right = i - mid
            total += nums[mid] * left * right

        if i < n:
            stack.append(i)

    return total


def sum_subarray_minimums(nums):
    n = len(nums)
    stack = []
    total = 0

    for i in range(n + 1):
        while stack and (i == n or nums[stack[-1]] > nums[i]):
            mid = stack.pop()
            left = mid - stack[-1] if stack else mid + 1
            right = i - mid
            total += nums[mid] * left * right

        if i < n:
            stack.append(i)

    return total


def sum_subarray_ranges(nums):
    return sum_subarray_maximums(nums) - sum_subarray_minimums(nums)


# Read input: enter array elements separated by spaces.
nums = list(map(int, input("Enter array elements: ").split()))

if not nums:
    print("Please enter at least one integer.")
else:
    print("Sum of subarray ranges:", sum_subarray_ranges(nums))
