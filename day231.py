# Day 231 - Replace Digits in a String

def replaceDigits(s):
    result = list(s)

    for i in range(1, len(s), 2):
        shift = int(s[i])
        result[i] = chr(ord(s[i - 1]) + shift)

    return ''.join(result)


# User input
s = input("Enter the string: ")

print("Result:", replaceDigits(s))
