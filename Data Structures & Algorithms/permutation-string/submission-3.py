class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        n1, n2 = len(s1), len(s2)

        # Check every contiguous window of size n1 in s2
        for i in range(n2 - n1 + 1):
            smaller_str = list(s1)  # Convert to list so .remove() works

            # Check characters inside the current window
            for j in range(i, i + n1):
                if s2[j] in smaller_str:
                    smaller_str.remove(s2[j])
                else:
                    break  # Stop early if a character doesn't match

            # Check if all characters were matched after the window finishes
            if not smaller_str:
                return True

        return False