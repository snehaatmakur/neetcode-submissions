from functools import lru_cache

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        results = []
        coins.sort()

        @lru_cache(None)
        def dfs(i, total):
            if total == 0:
                return 0
            if total < 0 or i >= len(coins):
                return float('inf')

            # Choice 1: Use coins[i] (+1 coin) and stay at index i
            use = 1 + dfs(i, total - coins[i])

            # Choice 2: Don't use coins[i] and move to the next index
            skip = dfs(i + 1, total)

            return min(use, skip)

        ans = dfs(0, amount)
        return ans if ans != float('inf') else -1