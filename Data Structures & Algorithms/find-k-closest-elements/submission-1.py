class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left, right = 0, len(arr) - 1
        # [0, 1, 2, 3, 4]

        # k = 2
        # 0, 4
        while right - left >= k:
            rDist = abs(arr[right] - x)
            lDist = abs(arr[left] - x)

            if lDist > rDist:
                left += 1
            else:
                right -= 1

        return arr[left:right + 1]
    