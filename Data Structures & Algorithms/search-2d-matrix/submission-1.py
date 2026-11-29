class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left =0
        m= len(matrix)
        n= len(matrix[0])
        right = m*n -1

        while left<=right:
            
            center_idx = (left+right)//2
            center_row= center_idx //n
            center_col = center_idx - center_row*n

            ele = matrix[center_row][center_col]
            print("center_row, center_col", center_row, center_col)
            if ele == target:
                return True
            elif ele< target:
                left= center_idx+1
            else: right = center_idx- 1

        return False