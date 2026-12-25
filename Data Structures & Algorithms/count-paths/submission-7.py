class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        
        def dfs(col, row):
            if col == n - 1 and row == m - 1:
                return 1
            if col >= n or row >= m:
                return 0
            
            state = (col, row)
            if state in memo:
                return memo[state]

            down = dfs(col, row + 1)
            right = dfs(col + 1, row)
            memo[state] = down + right
            return memo[state]

        return dfs(0, 0)