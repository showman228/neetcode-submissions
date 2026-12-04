from functools import lru_cache
class Solution:
    def jump(self, nums: List[int]) -> int:
        
        @lru_cache(None)
        def dfs(i: int):

            if i == (len(nums) - 1):
                return 0
            
            if nums[i] == 0:
                return float("inf")
            
            end = min(len(nums) - 1, i + nums[i])
            res = float("inf")
            for j in range(i + 1, end + 1):
                res = min(res, dfs(j) + 1)
            return res

        return dfs(0)