class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        trimmedTriplets = []

        for triple in triplets:
            a, b, c = triple[0], triple[1], triple[2]

            if a > target[0] or b > target[1] or c > target[2]:
                continue
            else:
                trimmedTriplets.append(triple)
        
        trip = [0, 0, 0]
        for triple in trimmedTriplets:
            trip[0] = max(trip[0], triple[0])
            trip[1] = max(trip[1], triple[1])
            trip[2] = max(trip[2], triple[2])
        

        return trip == target