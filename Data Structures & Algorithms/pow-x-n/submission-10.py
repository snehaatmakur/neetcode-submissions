class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x = 1 / x
            n = -n

        def fast_pow(base: float, exp: int) -> float:
            if exp == 0:
                return 1.0
            
            # Recursively compute half the power
            half = fast_pow(base, exp // 2)
            
            if exp % 2 == 0:
                return half * half
            else:
                return base * half * half

        return fast_pow(x, n)
