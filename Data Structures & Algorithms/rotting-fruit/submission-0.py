class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        
        # question equivalent to number of bananas between farthest one vs. rotten ones
        n, m = len(grid), len(grid[0])
        rotten = deque()
        fresh = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    rotten.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1
        
        minutes = 0
        
        while rotten and fresh > 0:
            for _ in range(len(rotten)):
                r, c = rotten.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        rotten.append((nr, nc))
            
            minutes += 1

        return minutes if fresh == 0 else -1