class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        n, m = len(grid), len(grid[0])
        visited = set()
        islands = 0

        def dfs(r, c):
            if (r < 0 or c < 0 or r >= n or c >= m or grid[r][c] == "0"):
                return

            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            


        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1" and (i, j) not in visited:
                    # check neighbors
                    dfs(i, j)
                    islands += 1
        
        return islands
                
        