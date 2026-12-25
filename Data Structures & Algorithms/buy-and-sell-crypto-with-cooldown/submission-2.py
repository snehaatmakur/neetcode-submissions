class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # can have ONE coin at a time
        memo = {}

        def dfs(i, have_coin):
            if i >= len(prices):
                return 0

            state = (i, have_coin)
            if state in memo:
                return memo[state]
            
            # buy
            # profit becomes negativee
            if have_coin == False:
                buy_today = - prices[i] + dfs(i + 1, True)
                skip_today = dfs(i + 1, False)
                memo[state] = max(buy_today, skip_today)

            # sell, cannot buy the next day (skip 2)
            else:
                sell_today = prices[i] + dfs(i + 2, False)
                keep_coin = dfs(i + 1, True)
                memo[state] = max(sell_today, keep_coin)
            
            return memo[state]
        
        return dfs(0, False)