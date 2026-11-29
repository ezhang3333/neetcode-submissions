class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        countT = {}
        window = {}

        for char in t:
            countT[char] = countT.get(char, 0) + 1

        have = 0
        need = len(countT)

        result = ""
        resultLen = float("inf")

        left = 0

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            # This character requirement just became satisfied
            if char in countT and window[char] == countT[char]:
                have += 1

            # Current window has everything we need
            while have == need:
                if right - left + 1 < resultLen:
                    result = s[left:right + 1]
                    resultLen = right - left + 1

                leftChar = s[left]
                window[leftChar] -= 1

                # Removing this character made the window invalid
                if leftChar in countT and window[leftChar] < countT[leftChar]:
                    have -= 1

                left += 1

        return result
            