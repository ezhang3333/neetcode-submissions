class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowToInspect = 0
        for rowIndex in range(1, len(matrix)):
            rowFirstVal = matrix[rowIndex][0]
            if rowFirstVal == target:
                return True
            if rowFirstVal < target:
                rowToInspect = rowIndex
                continue
            else:
                break

        left, right = 0, len(matrix[0]) - 1
        while left <= right:
            mid = (left + right) // 2
            if matrix[rowToInspect][mid] == target:
                return True
            if matrix[rowToInspect][mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False