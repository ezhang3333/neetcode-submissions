from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for word in strs:
            charArr = [0] * 26
            for char in word:
                charArr[ord(char) - ord('a')] += 1

            anagrams[tuple(charArr)].append(word)

        return [anagrams[key] for key in anagrams.keys()]
