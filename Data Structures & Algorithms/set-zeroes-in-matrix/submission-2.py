class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zero_positions = []
        
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    zero_positions.append((row, col))
        
        for row, col in zero_positions:
            # Zero out the whole row
            for c in range(len(matrix[0])):
                matrix[row][c] = 0
                
            # Zero out the whole column
            for r in range(len(matrix)):
                matrix[r][col] = 0
