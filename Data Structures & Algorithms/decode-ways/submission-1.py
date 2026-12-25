class Solution:
    def numDecodings(self, s: str) -> int:
        # chr(num + 64)
        memo = {}

        def dfs(i, s):
            if i == len(s) or i > len(s) - 1:
                return 1
                return 0
            if s[i] == "0":
                return 0 
            if i in memo:
                return memo[i]
            else:
                ways = dfs(i + 1, s)
                if 10 <= int(s[i : i + 2]) <= 26:
                    ways += dfs(i + 2, s)
            
            memo[i] = ways
            return ways
        
        return dfs(0, s)