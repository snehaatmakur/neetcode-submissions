class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        n, m = len(grid), len(grid[0])
        max_area = 0

        def dfs(r, c):
            # Return 0 if out of bounds or on water
            if r < 0 or c < 0 or r >= n or c >= m or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            area = 1
            
            for dr, dc in directions:
                area += dfs(r + dr, c + dc)
                
            return area          


        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i, j))
        
        return max_area