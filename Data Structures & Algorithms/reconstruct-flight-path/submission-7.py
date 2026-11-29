import heapq

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        if len(tickets) == 1:
            return tickets[0]
        
        adjList = {}
        for source, dest in tickets:
            if source in adjList:
                adjList[source].append(dest)
            else:
                adjList[source] = [dest]
        
        for source in adjList:
            adjList[source].sort(reverse=True)
        
        stack = ["JFK"]
        res = []
        while stack:
            curr = stack[-1]
            if not adjList.get(curr):
                res.append(stack.pop())
            else:
                stack.append(adjList[curr].pop())
        return res[::-1]


            