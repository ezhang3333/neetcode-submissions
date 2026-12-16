class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        queue = deque()
        one, two = 0, 0

        while one < m and two < n:
            if nums1[one] <= nums2[two]:
                queue.append(nums1[one])
                one += 1
            else:
                queue.append(nums2[two])
                two += 1

        if one < m:
            while one < m:
                queue.append(nums1[one])
                one += 1
        
        if two < n:
            while two < n:
                queue.append(nums2[two])
                two += 1

        for i in range(m + n):
            nums1[i] = queue.popleft()