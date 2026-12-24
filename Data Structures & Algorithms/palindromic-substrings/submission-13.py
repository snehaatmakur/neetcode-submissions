class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        for i in range(len(s)):
            for j in range(i, len(s)):
                if s[i] == s[j] and s[i+1:j] == s[i+1:j][::-1]:
                    count += 1

        return count