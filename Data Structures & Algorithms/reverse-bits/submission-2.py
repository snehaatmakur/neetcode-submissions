class Solution:
    def reverseBits(self, n: int) -> int:
        bin_str = f"{n:032b}"      # Convert int to 32-bit binary string
        rev_str = bin_str[::-1]
        return int(rev_str, 2)