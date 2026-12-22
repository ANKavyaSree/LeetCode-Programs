# Day 240 - Minimum Deletions for At Most K Distinct Characters

def min_deletion(s, k):
    # Count the frequency of each character.
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    # Remove characters with the smallest frequencies first.
    frequencies = sorted(freq.values())
    extra = max(0, len(frequencies) - k)

    return sum(frequencies[:extra])


if __name__ == "__main__":
    s = input("Enter the string: ").strip()
    k = int(input("Enter k: "))

    result = min_deletion(s, k)
    print("Minimum deletions required:", result)
