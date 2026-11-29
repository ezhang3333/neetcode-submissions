class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        oneIdx, twoIdx = 0, 0
        lenOne, lenTwo = len(nums1), len(nums2)
        median = (lenOne + lenTwo) // 2
        isEven = (lenOne + lenTwo) % 2 == 0
        prev = 0
        
        for i in range(median + 1):
            if oneIdx == lenOne:
                curr = nums2[twoIdx]
                twoIdx += 1
            elif twoIdx == lenTwo:
                curr = nums1[oneIdx]
                oneIdx += 1
            elif nums1[oneIdx] > nums2[twoIdx]:
                curr = nums2[twoIdx]
                twoIdx += 1
            else:
                curr = nums1[oneIdx]
                oneIdx += 1
            
            if i == median:
                if isEven:
                    return (prev + curr) / 2
                else:
                    return curr

            prev = curr