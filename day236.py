from collections import deque


def minimumCost(nums, cost, k):
    n = len(nums)

    prefix_nums = [0] * (n + 1)
    prefix_cost = [0] * (n + 1)

    for i in range(n):
        prefix_nums[i + 1] = prefix_nums[i] + nums[i]
        prefix_cost[i + 1] = prefix_cost[i] + cost[i]

    inf = float("inf")
    prev = [inf] * (n + 1)
    prev[0] = 0
    answer = inf

    for groups in range(1, n + 1):
        hull = deque()
        curr = [inf] * (n + 1)

        def add_line(m, b):
            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]

                if ((b2 - b1) * (m2 - m) >=
                        (b - b2) * (m1 - m2)):
                    hull.pop()
                else:
                    break

            hull.append((m, b))

        def query(x):
            while len(hull) >= 2:
                m1, b1 = hull[0]
                m2, b2 = hull[1]

                if m2 * x + b2 <= m1 * x + b1:
                    hull.popleft()
                else:
                    break

            m, b = hull[0]
            return m * x + b

        for j in range(groups, n + 1):
            l = j - 1

            if prev[l] != inf:
                add_line(-prefix_cost[l], prev[l])

            x = prefix_nums[j] + k * groups
            curr[j] = x * prefix_cost[j] + query(x)

        answer = min(answer, curr[n])
        prev = curr

    return answer


if __name__ == "__main__":
    nums = list(map(int, input("Enter nums: ").split()))
    cost = list(map(int, input("Enter cost: ").split()))
    k = int(input("Enter k: "))

    if len(nums) != len(cost):
        print("Invalid input: nums and cost must have the same length.")
    else:
        print("Minimum Cost:", minimumCost(nums, cost, k))
