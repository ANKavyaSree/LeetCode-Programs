# Day 251 - LeetCode 1796: Second Largest Digit in a String

def second_highest(s):
    digits = set()

    for ch in s:
        if ch.isdigit():
            digits.add(int(ch))

    digits = sorted(digits, reverse=True)

    if len(digits) < 2:
        return -1

    return digits[1]


# User input
s = input("Enter an alphanumeric string: ")

result = second_highest(s)
print("Second largest digit:", result)
