class Solution:
    def jump(self, nums: List[int]) -> int:
        left = 0
        right = 0
        res = 0
        while right < len(nums) - 1:
            maxf = 0
            for i in range(left, right + 1):
                maxf = max(maxf, i + nums[i])
            left = right + 1
            right = maxf
            res += 1
        return res