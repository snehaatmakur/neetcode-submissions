class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        
        memo = {}

        def dfs(i, j):
            if i == len(s1) and j == len(s2):
                return True

            state = (i, j)
            if state in memo:
                return memo[state]

            # Option 1: Match current s3 character using s1[i]
            take_s1 = (i < len(s1) and s1[i] == s3[i + j]) and dfs(i + 1, j)

            # Option 2: Match current s3 character using s2[j]
            take_s2 = (j < len(s2) and s2[j] == s3[i + j]) and dfs(i, j + 1)

            memo[state] = take_s1 or take_s2
            return memo[state]

        return dfs(0, 0)

