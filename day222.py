# Day 222 - First Matching Character From Both Ends

def firstMatchingIndex(s):
    n = len(s)

    for i in range(n):
        if s[i] == s[n - i - 1]:
            return i

    return -1


if __name__ == "__main__":
    s = input().strip()
    print(firstMatchingIndex(s))
