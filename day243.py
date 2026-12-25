# Day 243 - LeetCode 672: Bulb Switcher II

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        # Only the first 6 bulbs are needed because the patterns repeat.
        n = min(n, 6)
        states = set()

        # Each bit represents whether a button is pressed an odd number of times.
        for mask in range(16):
            count = bin(mask).count("1")

            # The remaining presses must be made in pairs.
            if count > presses or (presses - count) % 2 != 0:
                continue

            state = []

            for i in range(1, n + 1):
                bulb = 1  # All bulbs start ON.

                if mask & 1:       # Button 1: all bulbs
                    bulb ^= 1
                if mask & 2 and i % 2 == 0:  # Button 2: even bulbs
                    bulb ^= 1
                if mask & 4 and i % 2 == 1:  # Button 3: odd bulbs
                    bulb ^= 1
                if mask & 8 and i % 3 == 1:  # Button 4: positions 1, 4, 7, ...
                    bulb ^= 1

                state.append(bulb)

            states.add(tuple(state))

        return len(states)


if __name__ == "__main__":
    n = int(input("Enter number of bulbs: "))
    presses = int(input("Enter number of button presses: "))

    solution = Solution()
    result = solution.flipLights(n, presses)

    print("Number of different possible statuses:", result)
