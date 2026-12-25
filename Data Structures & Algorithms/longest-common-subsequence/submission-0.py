class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dfs(s1, s2):
            if not s1 or not s2:
                return 0
            
            state = (s1, s2)
            if state in memo:
                return memo[state]
            
            if s1[0] == s2[0]:
                # First characters match: count 1 and advance both strings
                memo[state] = 1 + dfs(s1[1:], s2[1:])
            else:
                # No match: try skipping the first character of s1 OR s2
                skip_s1 = dfs(s1[1:], s2)
                skip_s2 = dfs(s1, s2[1:])
                
                memo[state] = max(skip_s1, skip_s2)
            
            return memo[state]

        return dfs(text1, text2)

        