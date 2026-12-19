class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []

        for i in range(len(nums)):
            
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            k = i + 1
            j = len(nums) - 1

            while k < j:
                total = nums[i] + nums[k] + nums[j]
                
                if total > 0:
                    j -= 1
                elif total < 0:
                    k += 1
                else:
                    res.append([nums[i], nums[k], nums[j]])
                    k += 1
                    while nums[k] == nums[k - 1] and k < j:
                        k += 1

        
        return res
            

