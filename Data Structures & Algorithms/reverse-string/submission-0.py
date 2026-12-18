class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        LEN = len(s)
        for i in range(LEN // 2):
            s[i], s[LEN - i - 1] = s[LEN - i - 1], s[i]
        