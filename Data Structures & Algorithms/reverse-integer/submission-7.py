class Solution:
    def reverse(self, x: int) -> int:
        if x > ((2 ** 31) - 1):
            return 0
        
        negative = True if str(x)[0] == "-" else False

        if negative:
            num_rev = str(x)[1:][::-1]
        else:
            num_rev = str(x)[::-1]
        
        if int(num_rev) > ((2 ** 31) - 1):
            return 0
        
        return int(("-" * negative) + num_rev)