class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        output = 0

        for idx in range(len(s)):
            # smaller before larger means subtract
            if idx + 1 < len(s) and values[s[idx]] < values[s[idx + 1]]:
                output -= values[s[idx]]
            else:
                output += values[s[idx]]

        return output
