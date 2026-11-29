import heapq

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        sortedDict = {}

        def sortedInsert(sortedDict, k, v):
            if k not in sortedDict:
                sortedDict[k] = [v]
            else:
                arr = sortedDict[k]
                left, right = 0, len(arr)

                while left < right:
                    mid = (left + right) // 2
                    if arr[mid] < v:
                        left = mid + 1
                    else:
                        right = mid
                
                arr.insert(left, v)    
                  
        for source, dest in tickets:
            sortedInsert(sortedDict, source, dest)

        for key in sortedDict:
            sortedDict[key] = sortedDict[key][::-1]
        
        res = []
        stack = ["JFK"]
        while stack:
            curr = stack[-1]

            if curr in sortedDict and len(sortedDict[curr]) > 0:
                stack.append(sortedDict[curr].pop())
            else:
                res.append(stack.pop())
        
        return res[::-1]


        

            