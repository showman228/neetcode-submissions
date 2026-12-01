from functools import lru_cache
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        @lru_cache(None)
        def dfs(i: int):
            if i == len(nums) - 1:
                return True
            end = min(len(nums) - 1, i + nums[i])
            for j in range(i + 1, end + 1):
                if dfs(j):
                    return True
            return False


        return dfs(0) 