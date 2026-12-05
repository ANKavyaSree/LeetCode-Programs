# day223 - LeetCode 3561: Resulting String After Adjacent Removals

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(ch))

                # Consecutive letters, including circular pair a and z
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        return "".join(stack)


if __name__ == "__main__":
    s = input("Enter a lowercase string: ")

    solution = Solution()
    result = solution.resultingString(s)

    print("Result:", result)
