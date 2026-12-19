# Day 237 - LeetCode 1961: Check If String Is a Prefix of Array

def isPrefixString(s, words):
    result = ""

    for word in words:
        result += word

        if result == s:
            return True

        if len(result) > len(s):
            return False

    return False


# User input
s = input("Enter the string s: ")

n = int(input("Enter the number of words: "))
words = []

print("Enter the words:")
for i in range(n):
    words.append(input())

# Check and display the result
answer = isPrefixString(s, words)
print(answer)
