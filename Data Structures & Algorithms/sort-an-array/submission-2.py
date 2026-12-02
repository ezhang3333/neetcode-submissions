class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(leftArr, rightArr):
            LEFTLEN, RIGHTLEN = len(leftArr), len(rightArr)
            i, j = 0, 0
            res = []

            while i < LEFTLEN and j < RIGHTLEN:
                if leftArr[i] < rightArr[j]:
                    res.append(leftArr[i])
                    i += 1
                else:
                    res.append(rightArr[j])
                    j +=1

            for m in range(i, LEFTLEN):
                res.append(leftArr[m])
            for n in range(j, RIGHTLEN):
                res.append(rightArr[n])        

            return res
        
        def dfs(left, right):
            if left == right:
                return [nums[left]]
            
            mid = (left + right) // 2
            
            leftArr = dfs(left, mid)
            rightArr = dfs(mid + 1, right)

            return merge(leftArr, rightArr)

        return dfs(0, len(nums) - 1)