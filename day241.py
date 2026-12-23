# Day 241 - LeetCode 2262: Total Appeal of A String

def appeal_sum(s):
    n = len(s)
    last = [-1] * 26
    result = 0

    for i, ch in enumerate(s):
        index = ord(ch) - ord('a')

        # Count how many substrings get this character
        # as a new distinct character.
        result += (i - last[index]) * (n - i)

        last[index] = i

    return result


# User input
s = input("Enter a lowercase string: ")

print("Total appeal:", appeal_sum(s))
