class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        currSubstringList = [] # must contain valid palindromes

        def isPalindrome(word: str) -> bool:
            for i in range(len(word) // 2):
                if word[i] != word[-i - 1]:
                    return False
            
            return True

        def dfs(i):
            if i == len(s):
                if isPalindrome(currSubstringList[-1]):
                    result.append(currSubstringList.copy())
                return
            
            if not currSubstringList or isPalindrome(currSubstringList[-1]):
                currSubstringList.append(s[i])
                dfs(i + 1)
                currSubstringList.pop()

            if currSubstringList:
                currSubstringList[-1] += s[i]
                dfs(i + 1)
                currSubstringList[-1] = currSubstringList[-1][:-1]            

            return

        dfs(0)
        return result