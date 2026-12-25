class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}  # Stores substrings we already know are True or False

        def dfs(remaining: str) -> bool:
            # Base case: empty string means we matched everything
            if not remaining:
                return True
            if remaining in memo:
                return memo[remaining]

            for word in wordDict:
                if remaining.startswith(word):
                    # Slice off the matched prefix and recurse on the rest
                    if dfs(remaining[len(word):]):
                        memo[remaining] = True
                        return True

            memo[remaining] = False
            return False

        return dfs(s)