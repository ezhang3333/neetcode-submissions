class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        if s is None:
            return []

        
        wordSet = set(wordDict)
        
        LEN = len(s)
        res = []
        iteration = []

        def dp(i):
            if i == LEN:
                res.append(" ".join(iteration))
                return
            
            for j in range(i + 1, LEN + 1):
                if s[i:j] in wordSet:
                    iteration.append(s[i:j])
                    dp(j)
                    iteration.pop()

        dp(0)  
        return res
    