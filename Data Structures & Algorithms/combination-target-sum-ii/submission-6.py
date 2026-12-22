class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def dfs(i, path, target):
            #base case 1
            if target == 0:
                result.append(path.copy())
                return    

            if target < 0 or i >= len(candidates):
                return

            #use num
            path.append(candidates[i])
            dfs(i+1, path, target - candidates[i])

            #dont use num
            path.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, path, target)

        dfs(0, [], target)
        return result
        