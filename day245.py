# Day 245 - Traffic Signal

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"


if __name__ == "__main__":
    timer = int(input("Enter timer: "))

    solution = Solution()
    result = solution.trafficSignal(timer)

    print(result)
