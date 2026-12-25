class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        memo = {}

        def dfs(i, remaining):
            if i >= len(coins) or remaining < 0:
                return 0
            if remaining == 0:
                return 1
            
            state = (i, remaining)
            if state in memo:
                return memo[state]
            
            # use
            use = dfs(i, remaining - coins[i])
            
            # 2. Don't use
            no_use = dfs(i + 1, remaining)

            memo[state] = use + no_use

            return memo[state]
        
        return dfs(0, amount)
        