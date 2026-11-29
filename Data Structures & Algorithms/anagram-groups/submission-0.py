from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedWords = [''.join(sorted(word)) for word in strs]
        anagramToIndex = defaultdict(list)

        for index, anagram in enumerate(sortedWords):
            anagramToIndex[anagram].append(index)
        
        output = []
        for key in anagramToIndex.keys():
            indexes = anagramToIndex[key]
            listOfAnagrams = [strs[i] for i in indexes]
            output.append(listOfAnagrams)

        return output