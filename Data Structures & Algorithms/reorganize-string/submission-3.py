class Solution:
    def reorganizeString(self, s: str) -> str:
        # count the (freq, char) for all unique values in string
        # create a maxHeap of those tuples

        charCount = {}
        for char in s:
            if char in charCount:
                charCount[char] += 1
            else:
                charCount[char] = 1
        
        maxHeap = [(-count, char) for char, count in charCount.items()]
        heapq.heapify(maxHeap)

        res = ""
        prev = None
        
        while maxHeap or prev:
            if prev and len(maxHeap) == 0:
                return ""

            count, char = heapq.heappop(maxHeap)
            res += char
            count +=1

            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None
            
            if count != 0:
                prev = (count, char)

        return res