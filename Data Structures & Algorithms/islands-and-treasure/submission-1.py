class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return
        
        inf = 2147483647
        n, m = len(grid), len(grid[0])
        queue = deque()
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        # 1. Add all treasure chests (0s) to the queue as starting points
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    queue.append((i, j))

        # 2. Spread outward layer by layer from all chests at once
        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # Only update valid, unvisited land cells (inf)
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == inf:
                    grid[nr][nc] = grid[r][c] + 1
                    queue.append((nr, nc))

