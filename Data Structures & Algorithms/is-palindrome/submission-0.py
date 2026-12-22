import re
class Solution:
    def isPalindrome(self, s: str) -> bool:

        cleaned = re.sub(r'[^a-z0-9]+', '', s.lower())
        clean_swap = cleaned[::-1]

        return cleaned == clean_swap