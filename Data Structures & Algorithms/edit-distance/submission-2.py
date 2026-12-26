class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dfs(i, j):
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i

            state = (i, j)
            if state in memo:
                return memo[state]

            if word1[i] == word2[j]:
                # Characters match: 0 operations needed
                memo[state] = dfs(i + 1, j + 1)
            else:
                # Try all 3 operations and pick the minimum cost
                insert = dfs(i, j + 1)
                delete = dfs(i + 1, j)
                replace = dfs(i + 1, j + 1)
                memo[state] = 1 + min(insert, delete, replace)

            return memo[state]
        
        return dfs(0, 0)