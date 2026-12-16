class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        oneEnd, twoEnd = m - 1, n - 1
        endPtr = m + n - 1

        while twoEnd >= 0:
            if oneEnd >= 0 and nums1[oneEnd] > nums2[twoEnd]:
                nums1[endPtr] = nums1[oneEnd]
                oneEnd -= 1
            else:
                nums1[endPtr] = nums2[twoEnd]
                twoEnd -= 1

            endPtr -= 1