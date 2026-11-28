class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        n = len(nums)
        i = 0
        while i < n and nums[i] != "_":
            if nums[i] == val:
                num = nums.pop(i)
                nums.append("_")
            else:
                k += 1
            i += 1
        
        return k
        
        