class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        nums = {"1":1, "2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "0":0}
        nums1_int = [nums[d] for d in num1]
        nums2_int = [nums[d] for d in num2]

        m, n = len(nums1_int), len(nums2_int)
        res = [0] * (m + n)

        # Loop backwards just like doing math on paper
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = nums1_int[i] * nums2_int[j]
                
                # Add to whatever is already in that spot
                total = product + res[i + j + 1]
                
                # Keep the single digit, carry the rest to the left
                res[i + j + 1] = total % 10
                res[i + j] += total // 10

        # Strip the leading zero if there is one, then join into a string
        while res[0] == 0:
            res = res[1:]
            if not res:
                res = [0]
                break
        
        return "".join(str(d) for d in res)