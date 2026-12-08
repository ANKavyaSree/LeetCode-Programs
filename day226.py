# Day 226 - LeetCode 2256: Minimum Average Difference

def minimumAverageDifference(nums):
    n = len(nums)
    total = sum(nums)

    prefix_sum = 0
    min_diff = float('inf')
    result = 0

    for i in range(n):
        prefix_sum += nums[i]

        left_avg = prefix_sum // (i + 1)

        if i == n - 1:
            right_avg = 0
        else:
            right_avg = (total - prefix_sum) // (n - i - 1)

        diff = abs(left_avg - right_avg)

        if diff < min_diff:
            min_diff = diff
            result = i

    return result


# User input
nums = list(map(int, input("Enter array elements separated by spaces: ").split()))

print("Minimum Average Difference Index:", minimumAverageDifference(nums))
