class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m = len(matrix)
        n = len(matrix[0])

        if m == 1 and n == 1:
            return target == matrix[m-1][n-1]

        window = []


        for i in range(m):

            if target <= matrix[i][n-1]:
                window = matrix[i]
                break
        
        if not len(window):
            return False
        
        left, right = 0, n - 1

        while left <= right:

            mid = (left + right) // 2 

            if target < window[mid]:
                right = mid - 1
            
            elif target > window[mid]:
                left = mid + 1

            elif target == window[mid]:
                return True


        return False