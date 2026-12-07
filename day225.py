def minimumBuckets(hamsters):
    n = len(hamsters)
    hamsters = list(hamsters)
    buckets = 0

    for i in range(n):
        if hamsters[i] != 'H':
            continue

        # This hamster is already fed by a bucket on its left.
        if i > 0 and hamsters[i - 1] == 'B':
            continue

        # Prefer placing a bucket on the right.
        if i + 1 < n and hamsters[i + 1] == '.':
            hamsters[i + 1] = 'B'
            buckets += 1

        # Otherwise, try placing a bucket on the left.
        elif i > 0 and hamsters[i - 1] == '.':
            hamsters[i - 1] = 'B'
            buckets += 1

        # No empty neighboring position is available.
        else:
            return -1

    return buckets


if __name__ == "__main__":
    hamsters = input().strip()
    print(minimumBuckets(hamsters))
