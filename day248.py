from collections import Counter


def kth_distinct(arr, k):
    freq = Counter(arr)

    for s in arr:
        if freq[s] == 1:
            k -= 1
            if k == 0:
                return s

    return ""


if __name__ == "__main__":
    n = int(input("Enter number of strings: "))
    arr = []

    print("Enter the strings:")
    for _ in range(n):
        arr.append(input().strip())

    k = int(input("Enter k: "))

    result = kth_distinct(arr, k)
    print("Kth distinct string:", result)
