class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # invert the rows
        mLen = len(matrix)
        median = mLen // 2
        for i in range(median):
            matrix[i], matrix[mLen - i - 1] = matrix[mLen - i - 1], matrix[i]

        for m in range(mLen):
            for n in range(m + 1, mLen):
                matrix[m][n], matrix[n][m] = matrix[n][m], matrix[m][n]
        
        return