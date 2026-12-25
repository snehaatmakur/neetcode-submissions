class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dfs(i, j):
            if i >= len(text1) or j >= len(text2):
                return 0
            state = (i, j)
            if state in memo:
                return memo[state]
            
            if text1[i] == text2[j]:
                memo[state] = 1 + dfs(i + 1, j + 1)
            else:
                memo[state] = max(dfs(i+1,j), dfs(i, j+1))
            
            return memo[state]
                
        return dfs(0, 0)