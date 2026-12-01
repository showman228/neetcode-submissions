class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [float("-inf")] * len(nums)
        dp[-1] = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            dp[i] = dp[i + 1] + nums[i]
        
        return max(dp)