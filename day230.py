# LeetCode 3732: Maximum Product of Three Elements After One Replacement
# User-input Python 3 program

def maxProduct(nums):
    LIMIT = 100000

    # Find the two largest absolute values.
    largest = second_largest = 0

    for num in nums:
        value = abs(num)

        if value >= largest:
            second_largest = largest
            largest = value
        elif value > second_largest:
            second_largest = value

    # Replace a third element with +LIMIT or -LIMIT,
    # choosing the sign that makes the product positive.
    return LIMIT * largest * second_largest


if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    nums = list(map(int, input("Enter array elements: ").split()))

    if len(nums) != n:
        raise ValueError("Please enter exactly n elements.")

    print("Maximum product:", maxProduct(nums))
