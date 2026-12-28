from typing import List
import ast


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        intervals = []

        # Find the range illuminated by every existing working bulb.
        for i, radius in enumerate(lights):
            if radius > 0:
                left = max(0, i - radius)
                right = min(n - 1, i + radius)
                intervals.append((left, right))

        # Merge overlapping or adjacent illuminated intervals.
        intervals.sort()
        merged = []

        for left, right in intervals:
            if not merged or left > merged[-1][1] + 1:
                merged.append([left, right])
            else:
                merged[-1][1] = max(merged[-1][1], right)

        # Every additional bulb can illuminate at most 3 consecutive
        # uncovered positions, so a gap of length g needs ceil(g / 3) bulbs.
        answer = 0
        next_position = 0

        for left, right in merged:
            gap = left - next_position
            answer += (gap + 2) // 3
            next_position = right + 1

        # Count any uncovered positions after the last existing interval.
        gap = n - next_position
        answer += (gap + 2) // 3

        return answer


if __name__ == "__main__":
    # Enter the array like: [0, 0, 0, 0]
    lights = ast.literal_eval(input("Enter lights array: "))

    solution = Solution()
    result = solution.minLights(lights)

    print("Minimum additional bulbs required:", result)
